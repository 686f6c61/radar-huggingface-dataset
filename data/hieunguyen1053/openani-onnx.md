# hieunguyen1053/OpenANI-onnx

## Resumen

OpenANI-onnx es la exportación a ONNX Runtime del modelo OpenANI Base, un sistema de generación de movimiento corporal y animación facial a partir de audio mono. Lo publica el usuario hieunguyen1053 y su propósito es permitir la inferencia del modelo base en entornos donde no hay un stack de PyTorch completo, incluido el backend WebAssembly de ONNX Runtime, lo que abre la puerta a ejecución en navegador o en dispositivos de borde. El repositorio ocupa 0,1 GB y contiene cuatro grafos ONNX que cubren las etapas de predicción, decodificación, proyección y transición.

Los grafos usan opset 17, entradas float32 y tamaño de lote 1. La exportación fija la configuración de estilo facial 2, estilo corporal 76 y cuatro pasos de denoising, de modo que no expone los parámetros de muestreo del modelo original. Es relevante ahora porque separa la generación de coeficientes faciales y características corporales del pipeline de renderizado del anfitrión: el modelo produce representaciones intermedias y es la aplicación la que convierte esas características en poses y las mapea a un esqueleto.

No hay información pública sobre el número de parámetros, la arquitectura interna del modelo base ni los datos de entrenamiento en la documentación disponible; la ficha se limita a lo que el repositorio y la model card describen.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es una red audio-to-motion; la exportación se compone de cuatro grafos ONNX: predict, decode, project y release) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica en el sentido de LLM; ventana de audio de 18.250 muestras a 15 kHz (~1,22 s) por paso de streaming |
| Tipos de cuantización | No disponible (los grafos están exportados en float32; la model card no menciona cuantizaciones adicionales) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (opset 17), float32, batch size 1 |
| Tamaño del repositorio | 0,1 GB |
| Entrada de audio | Mono, `[1, 18250]` a 15 kHz |
| Salida por paso | 12 fotogramas de 52 coeficientes faciales, un latente corporal (`[1,9,32]`) y un prefijo (`[1,8,256]`) |
| Frecuencia de salida | 30 fps, avanzando 6.000 muestras cada 12 fotogramas |
| Configuración fijada | Estilo facial 2, estilo corporal 76, 4 pasos de denoising |
| Librería | onnxruntime (incluye backend WebAssembly) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base OpenANI. Lo que sí describe es la descomposición en cuatro grafos que se ejecutan en ONNX Runtime y que deben descargarse juntos para mantener sincronizadas las etapas de predicción, proyección y transición:

- `predict.onnx`: recibe audio mono, historial facial y corporal, ruido y controles de raíz; devuelve 12 fotogramas de 52 coeficientes faciales, un latente corporal y un prefijo.
- `decode.onnx`: recibe un latente de forma `[1,9,32]` y un prefijo `[1,8,256]`; devuelve características corporales `[1,12,558]` y el siguiente prefijo.
- `project.onnx`: recibe cuatro fotogramas de historial seguidos de 12 fotogramas de referencia (`[1,16,558]`); devuelve un latente corporal y un prefijo para reconstrucción.
- `release.onnx`: recibe historiales de inicio y fin (`[1,4,558]`) y una trayectoria (`[1,1,3]`); devuelve un latente de cinco bloques (`[1,45,32]`) y un prefijo inicial.

El esquema de streaming realimenta los últimos cuatro fotogramas faciales y corporales como historial en cada paso, lo que actúa como memoria temporal corta. Para volver a un movimiento de referencia se divide el latente de `release.onnx` en cinco bloques consecutivos de nueve tokens, se decodifican en orden pasando el `next_prefix` al bloque siguiente y se obtienen 60 fotogramas de características corporales. No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de decodificación más allá de los cuatro pasos de denoising fijados en la exportación.

## Capacidades

- Generación de movimiento corporal a partir de audio mono (audio-to-motion).
- Animación facial: emisión de 52 coeficientes faciales por fotograma a 30 fps.
- Streaming incremental con avance de 6.000 muestras de audio cada 12 fotogramas y realimentación de historial de cuatro fotogramas.
- Control de raíz: desplazamiento (`cmd_root_xz`), orientación (`cmd_root_yaw`) e intensidad (`cmd_strength`) como entradas condicionantes.
- Transición y retorno a una secuencia de referencia de movimiento mediante el grafo `release.onnx` y decodificación por bloques.
- Reconstrucción/proyección de características corporales desde fotogramas de referencia (`project.onnx`).
- Ejecución en entornos con backends de ONNX Runtime, incluido WebAssembly, sin dependencia de PyTorch.
- No se documentan capacidades de texto, visión, código, tool calling ni razonamiento multi-paso.

## Casos de uso

- Avatares en tiempo real en navegador: el modelo puede ejecutarse sobre el backend WebAssembly de ONNX Runtime y emitir 52 coeficientes faciales y características corporales a 30 fps, de modo que la aplicación web solo necesita un reproductor de esqueleto.
- Animación de personajes en videojuegos o motores 3D: el pipeline de inferencia produce características corporales `[1,12,558]` que el anfitrión convierte a poses y mapea a un rig, evitando portar el modelo de PyTorch al motor.
- Doblaje o locución animada: a partir de una pista de voz mono a 15 kHz el modelo genera animación facial sincronizada por fotograma, útil para personajes en vídeos de marketing o formación.
- Control de raíz para desplazamientos en escenas: las entradas `cmd_root_xz`, `cmd_root_yaw` y `cmd_strength` permiten guiar la trayectoria y la intensidad del movimiento sin reentrenar el modelo.
- Streaming en dispositivos de borde: con un repositorio de 0,1 GB y grafos float32 de batch 1, la inferencia puede desplegarse en hardware modesto o en aplicaciones móviles vía ONNX Runtime.
- Transiciones entre clips de movimiento: `release.onnx` con `project.onnx` permite interpolar desde el movimiento actual a una secuencia de referencia en cinco bloques de nueve tokens (60 fotogramas), útil en herramientas de edición de animación.
- Integración en pipelines de captura facial/body tracking: `project.onnx` reconstruye un latente corporal a partir de doce fotogramas de referencia, habilitando reutilización de motiones capturados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB en float32 y el tamaño de los pesos no se detalla, por lo que la huella en memoria no puede calcularse a partir de la documentación.
- GPU recomendadas: no disponibles. La exportación está pensada para ONNX Runtime, incluido el backend WebAssembly, lo que indica compatibilidad con CPU y entornos ligeros además de GPU.
- Ejecución en GPU de consumo: no disponible; el repositorio no lista requisitos mínimos ni probados.
- Opciones de despliegue: ONNX Runtime (Python, C++, y backend WebAssembly), con ejecución en CPU, GPU o navegador. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo audio-to-motion.
- Latencia y throughput: no disponibles. Como referencia de diseño, la salida es de 30 fps consumiendo 6.000 muestras de audio (0,4 s a 15 kHz) por cada 12 fotogramas.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de OpenANI-onnx, y la información proporcionada no incluye modelos comparables de audio-to-motion en el ecosistema ONNX. Comparativa no disponible.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no puede garantizarse el uso comercial sin consultar al autor.
- La exportación fija estilo facial 2, estilo corporal 76 y cuatro pasos de denoising: no es posible cambiar esos parámetros sin reexportar el modelo.
- Batch size fijo a 1 y entradas float32; no hay versión cuantizada documentada.
- Requiere audio mono a exactamente 15 kHz y ventanas de 18.250 muestras; cualquier otro formato necesita remuestreo previo.
- Los cuatro grafos deben usarse juntos para mantener sincronizados predicción, proyección y transición; mezclar versiones puede producir resultados incoherentes.
- El modelo no produce poses finales ni mallas: la conversión de características a poses y el mapeo a esqueleto recaen en la aplicación anfitriona, lo que implica trabajo adicional de integración.
- No hay información sobre sesgos, calidad percibida del movimiento ni evaluación cualitativa publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni mantenimiento verificable.
- No se documenta ningún tipo de filtrado de seguridad ni de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/hieunguyen1053/OpenANI-onnx
- Modelo base: https://huggingface.co/hieunguyen1053/OpenANI
- Repositorio del proyecto: https://github.com/hieunguyen1053/OpenANI
- Grafos ONNX: `onnx/predict.onnx`, `onnx/decode.onnx`, `onnx/project.onnx`, `onnx/release.onnx` dentro del repositorio de Hugging Face
