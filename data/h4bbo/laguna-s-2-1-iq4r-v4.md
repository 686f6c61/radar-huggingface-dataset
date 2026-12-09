# h4bbo/Laguna-S-2.1-iq4r-v4

## Resumen

Laguna-S-2.1-iq4r-v4 es una cuantizacion del modelo poolside/Laguna-S-2.1, un Mixture-of-Experts de 118B parametros totales y aproximadamente 8B activos, desarrollado por Poolside. La cuantizacion la firma el usuario h4bbo y se distribuye en un unico contenedor `.rad` (64,23 GiB) para el motor de inferencia radiance sobre AMD RDNA4 con ROCm. El modelo original resuelve generacion de texto y razonamiento con una ventana de contexto entrenada de 1.048.576 tokens, y esta version anade decodificacion especulativa mediante el drafter DFlash del mismo autor.

La relevancia de esta ficha reside en que es una de las pocas cuantizaciones de un MoE de 118B pensada explicitamente para hardware AMD consumer y profesional (gfx1201, RDNA4), con un esquema de cuantizacion poco habitual: solo se cuantizan los expertos enrutados (96,6% de los parametros) a 4 bits mediante codigos trellis calculados, mientras el trunk permanece en bf16. El resultado ocupa aproximadamente el 29% del checkpoint bf16 original de 235 GB.

La publicacion tiene cero descargas y cero likes en el momento de la consulta, y depende de un plugin de arquitectura (`laguna@0.1.0`) que no esta integrado en el arbol principal de radiance, lo que limita su adopcion practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion global y sliding-window (48 capas: 12 globales, 36 sliding-window) |
| Parametros totales | 118B (modelo base) |
| Parametros activos | ~8B (MoE, top-10 de 256 expertos enrutados mas un experto compartido) |
| Longitud de contexto | 1.048.576 tokens entrenados; la config de ejemplo limita a 16.384 |
| Tipos de cuantizacion | Expertos enrutados a 4 bits (trellis calculado, ~4,13 bits/peso); trunk en bf16; activaciones int8 (`w8a8_fwht128`); KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Contenedor `.rad` (radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con 256 expertos enrutados (top-10) mas un experto compartido, 12 capas de atencion global y 36 de sliding-window, y un vocabulario de 100.352 tokens. La cuantizacion aplica GPTQ en orden de activacion sobre los pesos de los expertos enrutados (47 capas x 256 expertos, proyecciones `gate_up` y `down` fusionadas), con codigos trellis de 4 bits (`tcq=16`, `tcq_code=mad`, runs tail-biting de 128 filas) tras una rotacion Walsh-Hadamard de 128 puntos, una escala f32 por fila y por cada 128 columnas. Los estados del trellis (2^16) se calculan mediante un hash MAD en lugar de almacenarse, por lo que no se lee ninguna tabla de codebook en tiempo de servicio.

La calibracion se realizo con Gram matrices de entrada de las proyecciones de expertos, registradas por radiance ejecutando el checkpoint en bf16 sobre un corpus de 72 documentos y 171.615 tokens; un experto enrutado menos de 4096 veces se ajusta contra la Gram de su capa. El drafter DFlash se fusiona en el contenedor en bf16: 6 capas de sliding-attention (ventana 512, tamano de bloque 16) que capturan las capas objetivo 1, 10, 19, 29, 38 y 47, compartiendo embedding y lm_head con el modelo principal, y se sirve con 7 tokens especulativos por bloque. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento intercalado (etiquetas think preservadas entre turnos).
- Tool calling y function calling a traves de la API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Decodificacion especulativa con el drafter DFlash: 7 tokens por bloque, con lookup de prompt como respaldo.
- Contexto largo de hasta 1.048.576 tokens entrenados (limitado a 16.384 en la config de ejemplo).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistencia de codigo en local sobre GPUs AMD: el modelo puede integrarse en un servidor compatible con la API de OpenAI y servir autocompletado y chat de codigo en estaciones de trabajo con Radeon AI PRO R9700, sin depender de la nube.
- Razonamiento multi-paso con tool calling: el soporte de function calling y de razonamiento intercalado permite construir agentes que encadenan llamadas a herramientas conservando el estado de razonamiento entre turnos.
- Analisis de documentos largos: con hasta 1.048.576 tokens de contexto entrenado, es adecuado para resumir o consultar repositorios y expedientes extensos, aunque en la practica la config de ejemplo limita a 16.384 tokens.
- Despliegue en hardware AMD con ROCm: el contenedor esta pensado para RDNA4 (gfx1201) y permite aprovechar GPUs AMD en lugar de CUDA para inferencia de un MoE de 118B.
- Experimentacion con cuantizacion trellis: sirve como referencia tecnica para investigadores que estudian esquemas de cuantizacion post-entrenamiento con codigos calculados y rotaciones Hadamard.
- Prototipado de decodificacion especulativa: la integracion del drafter DFlash en el mismo contenedor facilita medir el impacto de la especulacion en latencia y throughput.
- Servicio de chat multi-turno con KV cache int8: la configuracion con `max-num-seqs: 2` y cache int8 esta orientada a cargas de baja concurrencia y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el contenedor no cabe entero en dos tarjetas de 32 GB; con la configuracion de ejemplo el motor mantiene los expertos mas calientes en VRAM y escala el resto a un pool de host fijado en memoria (unos 62 GiB) y a disco.
- GPU probadas: 2x Radeon AI PRO R9700 (gfx1201) con ROCm y kernels RDNA4 (`libr4d`).
- Almacenamiento: se recomienda NVMe rapido, ya que el tier de disco participa en el servicio del modelo.
- RAM del host: debe cubrir el pool fijado de aproximadamente 62 GiB.
- Despliegue: exclusivamente mediante el motor radiance con el plugin `laguna@0.1.0` y `w8a8_fwht128`; no hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor senala que los pasos de prefill estan limitados por el enlace PCIe al transmitir expertos desde el pool.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Laguna-S-2.1-iq4r-v4 (esta ficha) | 118B totales / ~8B activos | 1.048.576 entrenados (16.384 en config) | OpenMDW-1.1 | `.rad` | Solo AMD RDNA4/ROCm via radiance |
| poolside/Laguna-S-2.1 (base) | 118B totales / ~8B activos | 1.048.576 | OpenMDW-1.1 | bf16 (235 GB) | Requiere hardware de mayor capacidad |
| poolside/Laguna-S-2.1-DFlash (drafter) | no disponible | no disponible | OpenMDW-1.1 | no disponible | Drafter de 6 capas para decodificacion especulativa |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un plugin no integrado en el arbol principal de radiance (`laguna@0.1.0`), lo que complica la reproducibilidad y el soporte.
- Compatibilidad limitada a AMD RDNA4 con ROCm; no hay soporte indicado para CUDA ni para otros motores de inferencia.
- El contenedor no cabe completo en dos GPUs de 32 GB y depende de un pool de host y de un tier de disco, con latencia de prefill ligada al ancho de banda PCIe.
- La configuracion de ejemplo limita el contexto a 16.384 tokens pese a los 1.048.576 entrenados, y admite solo 2 secuencias concurrentes.
- Solo se cuantizan los expertos enrutados; el resto del modelo permanece en bf16, lo que condiciona el tamano final y el consumo de memoria.
- Riesgo de sesgos y alucinaciones inherente al modelo base: no se han publicado evaluaciones especificas en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion adicional.
- La licencia OpenMDW-1.1 debe revisarse en el repositorio del modelo base antes de cualquier uso comercial.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion independiente de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h4bbo/Laguna-S-2.1-iq4r-v4
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Drafter DFlash: https://huggingface.co/poolside/Laguna-S-2.1-DFlash
- Licencia OpenMDW-1.1: https://huggingface.co/poolside/Laguna-S-2.1/blob/main/LICENSE.md
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
