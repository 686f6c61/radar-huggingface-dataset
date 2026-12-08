# latentdivergence/fastwan22-ti2v-5b-i2v-npu-8gen3-49f

## Resumen

FastWan2.2-TI2V-5B-i2v-npu-8gen3-49f es una conversion on-device del modelo de generacion de video imagen-a-video FastWan2.2-TI2V-5B de FastVideo, publicada por el usuario latentdivergence y pensada para ejecutarse en la NPU Hexagon v75 del SoC Qualcomm Snapdragon 8 Gen 3. No es un modelo entrenado desde cero: es un artefacto de despliegue que empaqueta los pesos del DiT original en forma de contextos binarios QNN compilados para un chip concreto, acompanados del codificador de texto UMT5-XXL en int8 y del autoencoder taew2_2, ambos ejecutados en CPU.

El modelo subyacente es una destilacion DMD de 3 pasos del Wan2.2-TI2V-5B de Wan-AI, con alrededor de 5.000 millones de parametros en el transformer de difusion. La relevancia de esta publicacion radica en que demuestra la viabilidad de generar video en un telefono movil de gama alta sin conexion: produce 49 fotogramas a 480x480 (2 segundos a 24 fps) a partir de una sola foto y un prompt de movimiento, en unos 200 segundos medidos en un OnePlus 12.

El artefacto es muy especifico: los binarios de contexto estan compilados para el Snapdragon 8 Gen 3 con QAIRT 2.51 y no son portables a otros SoC ni a otras versiones del runtime QNN. La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 12,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con atencion completa, destilacion DMD de 3 pasos sobre Wan2.2-TI2V-5B |
| Parametros totales | aproximadamente 5.000 millones (modelo base TI2V-5B); desglose exacto no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; sin ventana de contexto de texto) |
| Tipos de cuantizacion | w8a16 en los grafos del DiT; int8 en los fragmentos del codificador de texto UMT5-XXL; autoencoder en ONNX sin cuantizar declarada |
| Idiomas soportados | no disponible (el prompt de texto se procesa con UMT5-XXL, multilingue, pero el autor no documenta idiomas) |
| Licencia | Apache-2.0 (componente taew2_2 bajo MIT) |
| Formato de pesos | ONNX (wrappers `model.onnx`) sobre contextos binarios QNN (`model.bin`); autoencoder y text encoder en ONNX |

## Arquitectura y entrenamiento

La arquitectura es un transformer de difusion (DiT) de tipo Wan2.2 con atencion completa, derivado del checkpoint Wan2.2-TI2V-5B de Wan-AI y posteriormente destilado por FastVideo mediante DMD (Distribution Matching Distillation) para reducir la muestizacion a 3 pasos. El proceso de muestreo usa los timesteps 1000, 757 y 522 sobre un schedule flow shift-5, sin guidance classifier-free. El latente tiene 13 fotogramas, y el decodificado expande a 49 fotogramas de video.

Esta publicacion concreta no entrena pesos: convierte el checkpoint de Diffusers al layout de Wan (se verificaron 756 de 756 tensores), exporta a ONNX estatico en fp32 con `WAN_FR=13` y `WAN_SPLIT=3`, calibra con 6 clips y 2 clips de validacion en bf16 usando el mismo text encoder y autoencoder que ejecuta el telefono, cuantiza a w8a16 y compila contextos QNN HTP para el Snapdragon 8 Gen 3 con QAIRT 2.51. La verificacion en hardware real reporto una similitud coseno de 0,9996 a 1,0 en las 11 partes del grafo (la peor, 0,99957) frente a la referencia bf16. El modelo se carga bloque a bloque (un grafo cada vez) para ajustarse a la memoria del dispositivo.

## Capacidades

- Generacion de video imagen-a-video: produce un clip de 49 fotogramas (2 s a 24 fps) a 480x480 a partir de una imagen y un prompt de movimiento.
- Muestreo acelerado: 3 pasos DMD fijos, lo que reduce el coste computacional frente a los 10 pasos del modelo base.
- Ejecucion on-device sin conexion en la NPU Hexagon v75 del Snapdragon 8 Gen 3 mediante ONNX Runtime con el execution provider QNN.
- Codificacion de texto multilingue potencial a traves de UMT5-XXL (el autor no documenta que idiomas funcionan bien).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general ni audio: es exclusivamente un generador de video a partir de imagen.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Animacion de fotos en aplicaciones moviles: la app puede tomar una foto del carrete y un prompt corto de movimiento ("camara acercandose lentamente") y generar un clip de 2 segundos en el propio telefono, sin subir la imagen a un servidor, lo que preserva la privacidad.
- Funciones de edicion creativa en Android: integracion en editores de video o apps de redes sociales que ofrezcan "dar vida" a una imagen fija con movimiento de camara suave, aprovechando la latencia de unos 200 s por clip en un OnePlus 12.
- Demostraciones y prototipado de producto: equipos que quieran validar experiencias de video generativo en hardware movil antes de invertir en infraestructura en la nube, usando este artefacto como referencia reproducible.
- Investigacion en eficiencia de modelos generativos: sirve como caso de estudio de cuantizacion w8a16 y compilacion QNN HTP de un DiT de 5.000 millones de parametros, con verificacion coseno documentada frente a bf16.
- Generacion de clips para previsualizacion de contenido: creadores que necesiten un storyboard animado rapido a partir de una imagen clave, aceptando la calidad limitada en manos y texto.
- Escenarios sin conectividad: aplicaciones de campo, educativas o de realidad aumentada que requieran generar video sin red, siempre que el dispositivo sea un Snapdragon 8 Gen 3 con QNN 2.51.
- Evaluacion de pipelines de conversion: el repositorio incluye las herramientas (`tools/model-build/wan22`) y los checksums, lo que permite reproducir el proceso de exportacion, calibracion y compilacion para otros modelos Wan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta mediciones de latencia en un OnePlus 12 (Snapdragon 8 Gen 3, Android 16, 7 de diciembre de 2026) para un clip de 2 segundos:

| Etapa | Tiempo |
|---|---|
| Codificacion de texto y configuracion inicial del filtro | 39,2 s |
| Codificacion de imagen | 1,3 s |
| 3 pasos de denoising | 101,4 s (33,8 s por paso) |
| Decodificacion y comprobaciones de contenido por fotograma | 57,9 s |
| Total | 199,8 s |

Memoria libre minima observada: 4,6 GB. Temperatura maxima de bateria: 26,6 grados Celsius. La verificacion numerica frente a bf16 dio coseno de 0,9996 a 1,0 en las 11 partes del grafo.

## Requisitos de hardware

- VRAM/RAM: requiere aproximadamente 4,6 GB de RAM libre en el dispositivo; el modelo se carga bloque a bloque, no completo en memoria.
- SoC obligatorio: Snapdragon 8 Gen 3 (Hexagon v75). Los contextos binarios son especificos del chip y no funcionan en otros SoC Qualcomm ni en generaciones anteriores o posteriores.
- Runtime: ONNX Runtime con el execution provider QNN, version 2.51 (los contextos se compilaron con QAIRT 2.51). Otras versiones pueden no cargar los binarios.
- GPU de escritorio: no aplica para este artefacto; el modelo esta compilado para NPU movil. Para ejecutar el modelo base en PC haria falta el checkpoint original de FastVideo/Wan, no esta conversion.
- Cabe en GPU consumer: no, en el sentido de que esta conversion no esta pensada para GPU; el modelo base de 5.000 millones en bf16 requeriria del orden de 10 GB o mas, pero ese dato no esta documentado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime con QNN EP en Android; el codificador de texto y el autoencoder se ejecutan en CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: 199,8 s por clip de 2 segundos en un OnePlus 12; aproximadamente 33,8 s por paso de denoising.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastWan2.2-TI2V-5B-i2v-npu-8gen3-49f (esta ficha) | aprox. 5.000 M | 480x480, 49 fotogramas | 3 (DMD) | Apache-2.0 | Hugging Face, solo Snapdragon 8 Gen 3 |
| FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers | aprox. 5.000 M | variable segun configuracion | 3 (DMD) | Apache-2.0 | Hugging Face, orientado a GPU |
| Wan-AI/Wan2.2-TI2V-5B | aprox. 5.000 M | variable segun configuracion | 10 | Apache-2.0 | Hugging Face, orientado a GPU |

Los dos modelos comparables son el checkpoint de FastVideo del que deriva esta conversion y el modelo original de Wan-AI. No se dispone de datos de benchmarks ni de comparaciones con otros modelos de video on-device en la informacion proporcionada.

## Limitaciones y advertencias

- Forma fija: solo genera video cuadrado de 480 px y 49 fotogramas; no admite otras resoluciones, relaciones de aspecto ni duraciones.
- Adherencia al prompt limitada: al ser un modelo destilado, sigue el prompt con menos fidelidad que el modelo base de 10 pasos, y el movimiento suele reducirse a un desplazamiento suave de camara.
- Detalle imperfecto en manos y texto, segun el propio autor.
- Alcance restringido a imagen-a-video; no genera video desde texto puro ni realiza otras tareas.
- Dependencia estricta de hardware y runtime: los binarios solo funcionan en Snapdragon 8 Gen 3 con QNN 2.51; cualquier cambio de chip o de version del runtime invalida los contextos compilados.
- Riesgo de alucinacion visual: el modelo puede generar movimiento o contenido no solicitado, aunque el autor no documenta sesgos especificos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Wan2.2, heredaria los sesgos del dataset de entrenamiento original, que no se detalla.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el componente taew2_2 esta bajo MIT y debe conservarse el aviso de atribucion; el autor incluye un archivo NOTICE con los creditos.
- Para produccion: la latencia de unos 200 s por clip y el consumo de memoria de 4,6 GB hacen necesario gestionar el ciclo de vida de la app con cuidado; ademas, el filtro de contenido por fotograma anade 57,9 s al proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/fastwan22-ti2v-5b-i2v-npu-8gen3-49f
- Modelo base (FastVideo): https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers
- Modelo original (Wan-AI): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Codificador de texto (UMT5-XXL): https://huggingface.co/google/umt5-xxl
- Autoencoder taew2_2: https://github.com/madebyollin/taehv
- Herramientas de construccion (Latent Studio, `tools/model-build/wan22`): repositorio no enlazado en la informacion disponible
- Paper o blog de FastVideo/Wan2.2: no disponible en la informacion proporcionada
