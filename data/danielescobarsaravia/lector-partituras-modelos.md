# DanielEscobarSaravia/lector-partituras-modelos

## Resumen

`DanielEscobarSaravia/lector-partituras-modelos` es un repositorio de modelos ONNX que empaqueta el pipeline de reconocimiento óptico de partituras (optical music recognition, OMR) del proyecto **homr** para su ejecución en el navegador mediante **homr-ts 0.2.1**. No es un modelo de lenguaje: es un conjunto de tres grafos ONNX (segnet, encoder y decoder_loop) que convierten una imagen de partitura en una representación simbólica legible por máquina. El autor es DanielEscobarSaravia y la licencia es CC BY-SA 4.0.

El problema que resuelve es acotado pero técnico: ejecutar OMR completamente en cliente (WASM/Web) sin servidor, verificando la huella SHA-256 de cada peso antes de cargarlo. El repositorio ocupa 0,2 GB e incluye también el runtime `ort-wasm-simd-threaded.jsep.wasm` de onnxruntime-web 1.27.0 bajo licencia MIT.

Su relevancia práctica es de nicho: sirve a desarrolladores que quieran integrar lectura de partituras en una aplicación web, sin infraestructura de inferencia propia y con trazabilidad criptográfica de los artefactos. No hay información sobre arquitectura interna detallada, parámetros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para reconocimiento óptico de partituras (tarea OMR); composición interna no detallada (grafos `segnet`, `encoder` y `decoder_loop`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 (pesos de homr); MIT para `ort-wasm-simd-threaded.jsep.wasm` (onnxruntime-web 1.27.0) |
| Formato de pesos | ONNX (`.onnx`); runtime WASM (`.wasm`) |

Recursos del repositorio:

| Archivo | SHA-256 | origen |
|---|---|---|
| `segnet.onnx` | `6ed36640db4ef5d223098b6d5efe4eda97c66b24a2c72faab8a018c749003a8d` | homr, release `onnx_checkpoints` (segnet_308) |
| `encoder.onnx` | `de27b33554d89cc9aed2128188fc24c9ba69c1209cea7686cb9c344a72076c37` | homr, release `onnx_checkpoints` (encoder_pytorch_model_331) |
| `decoder_loop.onnx` | `d69e1536c26baa6713429d0d4585bffcda35779fe243f8c56af9082fe7a37777` | homr (decoder_pytorch_model_331), modificado por homr-ts |
| `ort-wasm-simd-threaded.jsep.wasm` | `78feeeb3d08f6bcee94d938ed322f69073bb8076b5f9d34697a574ffba8deb48` | onnxruntime-web 1.27.0 (MIT) |

## Arquitectura y entrenamiento

La model card describe únicamente la composición del artefacto, no la arquitectura de red propiamente dicha. Se distinguen tres grafos ONNX: `segnet.onnx`, que corresponde a `segnet_308` en el release `onnx_checkpoints` de homr; `encoder.onnx`, derivado de `encoder_pytorch_model_331`; y `decoder_loop.onnx`, construido a partir del decoder de homr (`decoder_pytorch_model_331`) y modificado por el proyecto homr-ts. La modificación consiste en envolver el grafo inalterado del decoder en un **ONNX Loop** y eliminar los inicializadores de una rama que no se utiliza.

Tampoco hay información sobre datos de entrenamiento (número de tokens o de imágenes, composición del corpus, uso de RLHF/DPO), innovaciones de inferencia adicionales, ni detalles de entrenamiento. Los pesos originales provienen de los contribuidores de homr y se distribuyen bajo CC BY-SA 4.0.

## Capacidades

- Reconocimiento óptico de partituras musicales: transforma imágenes de partituras en una representación simbólica mediante el pipeline segnet → encoder → decoder.
- Inferencia en el navegador: los grafos están exportados a ONNX y acompañados del runtime WASM `ort-wasm-simd-threaded.jsep.wasm` de onnxruntime-web 1.27.0.
- Verificación de integridad: el lector (`homr-ts`) comprueba la huella SHA-256 de cada modelo antes de cargarlo.
- Ejecución de decoder iterativa: el decoder está envuelto en un bucle ONNX Loop para decodificación paso a paso.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no es un modelo de texto).
- Capacidades multimodales adicionales (visión general, audio): no disponibles.

## Casos de uso

- Lectura de partituras en el navegador: integrar los tres grafos ONNX con onnxruntime-web para convertir una imagen de partitura en representación simbólica sin enviar datos a un servidor, lo que evita despliegue de infraestructura de inferencia.
- Aplicaciones de educación musical con privacidad por diseño: cargar la partitura en cliente, procesarla localmente y exportar el resultado, usando la comprobación SHA-256 para garantizar que los pesos no han sido manipulados.
- Editor web con transcripción automática: incorporar OMR directamente en el flujo del editor para digitalizar partituras escaneadas y pasarlas a MusicXML o formato interno.
- Archivo y catalogación de partituras: procesar lotes de digitalizaciones en un worker de navegador para extraer metadatos y notas del contenido impreso.
- Automatización de pipelines musicales (transposición, reproducción, análisis): alimentar librerías de notación con la salida del decoder para generar audio o análisis armónico.
- Prototipado rápido y demos: usar el bundle ONNX+WASM en demos de un solo archivo o entornos sin GPU, aprovechando que los tres modelos y el runtime caben en 0,2 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM dedicada: no disponible. La inferencia está planteada sobre onnxruntime-web (WASM), por lo que no requiere GPU dedicada.
- GPU recomendadas: no disponibles para este repositorio; el despliegue es compatible con cualquier navegador moderno con soporte WASM y SIMD de hilos.
- Compatibilidad con GPU de consumo: no aplica directamente; el artefacto está orientado a ejecución en CPU en cliente.
- Opciones de despliegue: onnxruntime-web 1.27.0 en el navegador, orquestado por homr-ts 0.2.1. No consta soporte para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 0,2 GB (incluye los tres ONNX y el WASM del runtime).

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|
| `DanielEscobarSaravia/lector-partituras-modelos` | OMR en ONNX | CC BY-SA 4.0 (pesos) / MIT (runtime) | Navegador (onnxruntime-web/WASM) | Repositorio HF y referencias a homr/homr-ts |
| homr (proyecto original) | OMR (PyTorch) | no disponible | Servidor/escritorio con Python | github.com/liebharc/homr |
| homr-ts | Cliente JS para OMR | no disponible | Navegador | github.com/qbm5/homr-ts |

Nota: este repositorio no compite con modelos de lenguaje; los comparables naturales son el proyecto homr original y su port homr-ts, que no aparecen en el índice de Hugging Face y por tanto no se pueden contrastar sus especificaciones numéricas. No se dispone de información sobre modelos OMR de terceros en el material proporcionado, por lo que no se incluyen.

## Limitaciones y advertencias

- No es un modelo generativo de texto: no aplican capacidades de chat, razonamiento ni tool calling; las etiquetas por defecto de la ficha (idiomas, contexto) no tienen equivalente aquí.
- Arquitectura y tamaño paramétrico no documentados en la model card: no se pueden estimar costes de inferencia más allá de las pruebas empíricas.
- Rendimiento OMR (precisión de notas, compases, símbolos) no publicado en este repositorio: es imprescindible validarlo con un conjunto propio antes de uso en producción.
- La licencia CC BY-SA 4.0 impone atribución y compartición de la obra derivada bajo la misma licencia: es una restricción relevante para modelos modificados o fine-tuned y debe revisarse antes de su uso comercial.
- Al ser un port a navegador, puede presentar diferencias de paridad numérica frente al homr original en PyTorch, especialmente en el decoder envuelto en ONNX Loop.
- El runtime WASM `ort-wasm-simd-threaded.jsep.wasm` es de onnxruntime-web 1.27.0 con licencia MIT; debe mantenerse la nota de copyright de Microsoft al redistribuirlo.
- La verificación SHA-256 es necesaria pero no suficiente para la seguridad global de la aplicación: no protege de fallos en el codec de imagen o en el manejo de entradas maliciosas.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: tracción mínima y mantenimiento del autor no garantizado.
- Sin documentación en la model card sobre manejo de errores, formatos de imagen soportados ni esquema de salida (no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/DanielEscobarSaravia/lector-partituras-modelos
- Proyecto homr: https://github.com/liebharc/homr
- Port homr-ts: https://github.com/qbm5/homr-ts
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/legalcode
- onnxruntime: https://github.com/microsoft/onnxruntime
