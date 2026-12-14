# loetmacht/Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE

## Resumen

Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE es un empaquetado (pack) en formato Basalt del modelo Qwen4-35B-A3B-Unbound, una variante sin censura del modelo Qwen4-35B-A3B de Qwen. Lo publica el usuario loetmacht y combina dos packs previos: los expertos calibrados con GPTQ-NVFP4 del pack de sandpies (v1.4, con MXFP8L6-Q8D) y la tabla de n-gramas (PLE, *per-layer token embedding*) en cuantización Q8_0 completa procedente del pack de nokeepai. El resultado es un único archivo Basalt de 49.043.252.228 bytes (unos 45,7 GiB) que no existía como descarga previa.

La relevancia de este pack es técnica: todos los packs publicados hasta ahora redondeaban la tabla de n-gramas a IQ4_NL (11,23 GiB) o la dejaban en Q8_0 sin calibrar (20,77 GiB). Este pack mantiene simultáneamente los expertos calibrados con GPTQ y la tabla Q8_0 completa, sin recuantizar ningún experto. El modelo base es un MoE de 35B de parámetros totales con 3B activos (según el identificador "A3B"), orientado a tareas de imagen-texto-a-texto por su pipeline declarado.

El pack está pensado para GPUs Blackwell con soporte de NVFP4 y se sirve con la herramienta Basalt. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun el identificador del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun el identificador del modelo base; no se detalla en la model card) |
| Parametros activos | 3B (segun el identificador "A3B"; no se detalla en la model card) |
| Longitud de contexto | 524.288 tokens (segun el ejemplo de ejecucion con `--max-model-len 524288`) |
| Tipos de cuantizacion | GPTQ-NVFP4 para expertos, MXFP8L6-Q8D, Q8_0 para la tabla de n-gramas (PLE) y para la seccion dense, IQ4_NL en el pack de origen |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (19 secciones, archivo de 49.043.252.228 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B de parámetros totales con 3B activos por token. La model card de este pack no detalla la arquitectura interna ni los datos de entrenamiento del modelo base; se limita a describir el proceso de fusión de dos packs Basalt.

El pack resultante se construye mediante una operación a nivel de bytes: se toma el pack objetivo (expertos GPTQ-NVFP4 calibrados, sección `dense` en Q8_0, `hc8`, `head`, drafter DFlash2, torre de visión, MTP, tokenizador e índices) y se sustituye únicamente el tensor `per_layer_token_embd.weight`, que es la tabla de n-gramas (PLE) y ocupa la última posición de la sección `gguf`. La tabla pasa de IQ4_NL (11.520.258.048 bytes) a Q8_0 (21.760.487.424 bytes), con forma `[128, 160003584]`, y la sección `gguf` crece de 14.903.988.224 a 25.144.217.600 bytes. El resto de secciones y tensores permanecen idénticos byte a byte, incluidos sus offsets. Ambos packs de origen comparten la misma revisión de checkpoint (`meta.checkpoint.config_sha256` idéntico y 33 shards con huellas coincidentes), lo que garantiza que la tabla de n-gramas es función del mismo checkpoint.

El pack incluye además un drafter DFlash2 (decodificación especulativa), torre de visión y MTP (multi-token prediction), según la lista de secciones conservadas.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión incluida en el pack.
- Decodificación especulativa mediante el drafter DFlash2 incluido.
- Predicción multi-token (MTP) incluida en el pack.
- Contexto largo de hasta 524.288 tokens según el ejemplo de ejecución.
- Variante "Unbound" sin censura (etiqueta `uncensored`), orientada a reducir rechazos en la generación.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Procesamiento de documentos largos con imagen y texto: el contexto de 524.288 tokens permite analizar informes extensos, contratos o expedientes con figuras intercaladas en una sola pasada, usando la torre de visión para extraer información de gráficos y tablas.
- Asistente de análisis visual en local: al incluir torre de visión y caber en GPUs Blackwell de 16 GB o más (con streaming de expertos desde RAM), se puede desplegar un asistente que describa capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Generación de texto sin filtros editoriales: la variante Unbound está pensada para casos donde se necesita que el modelo no rechace peticiones legítimas sobre temas sensibles (ficción, seguridad, análisis de contenido), con la advertencia de que la ausencia de censura aumenta el riesgo de contenido inapropiado.
- Servicio de inferencia de alto rendimiento en Blackwell: con `--kv nvfp4` y decodificación especulativa DFlash2, el pack está optimizado para servir a varios usuarios concurrentes (`--max-running 8`) con latencia reducida en GPUs con soporte NVFP4.
- Evaluación comparativa de cuantizaciones: al ser el único pack con expertos GPTQ calibrados y tabla PLE en Q8_0 completa, sirve como referencia para medir el impacto de la cuantización de la tabla de n-gramas frente a los packs IQ4_NL o Q8_0 sin calibrar.
- Investigación sobre tablas de n-gramas (PLE): el pack permite estudiar cómo afecta la precisión de la tabla `per_layer_token_embd.weight` a la calidad de generación, manteniendo constantes el resto de pesos.
- Despliegue en entornos con RAM abundante y VRAM limitada: con `--ple-io ram` se fijan unos 20,3 GiB de RAM para la tabla y los expertos se transmiten desde RAM en tarjetas de 16 GB, lo que permite usar el modelo en estaciones de trabajo con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El pack pesa 49.043.252.228 bytes (unos 45,7 GiB) en disco. Con `--ple-io ram` se reservan aproximadamente 20,3 GiB de RAM para la tabla PLE; en una GPU de 16 GB los expertos se transmiten desde RAM.
- GPU recomendadas: GPUs Blackwell con soporte NVFP4 (la etiqueta `blackwell` y el flag `--kv nvfp4` lo indican). El ejemplo de ejecución fija `--min-free-vram-mib 22000`, lo que sugiere unos 22 GiB de VRAM libre como mínimo para el modo indicado.
- Cabe en consumer GPU: sí, según la model card, en tarjetas de 16 GB con streaming de expertos desde RAM; el rendimiento en ese modo no se detalla.
- Opciones de despliegue: `basalt serve` (librería Basalt). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo configura `--max-running 8`, `--vision dynamic` y `--kv nvfp4`, pero no se dan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Tabla PLE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE (este pack) | 35B totales / 3B activos | 524.288 tokens | Q8_0 completa (21,76 GB) | Apache-2.0 | Hugging Face, formato Basalt |
| sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt (v1.4) | 35B totales / 3B activos | no disponible | IQ4_NL (11,23 GiB) | Apache-2.0 | Hugging Face, formato Basalt |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt (`…-NVFP4-PLE-Q8_0.basalt`) | 35B totales / 3B activos | no disponible | Q8_0 sin calibrar (20,77 GiB) | Apache-2.0 | Hugging Face, formato Basalt |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

La diferencia clave frente a los dos packs intermedios es que este combina los expertos calibrados con GPTQ del pack de sandpies y la tabla Q8_0 completa del pack de nokeepai, sin recuantizar expertos. Frente al modelo base, la variante Unbound elimina la censura y el pack añade cuantización NVFP4 y formato Basalt.

## Limitaciones y advertencias

- La variante Unbound está etiquetada como `uncensored`: puede generar contenido sensible o inapropiado que el modelo base rechazaría. No es apta para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad del pack; la cuantización NVFP4 de los expertos y el reemplazo de la tabla PLE pueden degradar la precisión respecto al modelo base en tareas que dependan de la tabla de n-gramas.
- La model card no documenta idiomas soportados, datos de entrenamiento ni benchmarks; no hay evidencia publicada del rendimiento tras la fusión.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los pesos derivan de dos packs de terceros y ninguno de los autores originales respalda esta fusión (según la propia model card).
- Requisitos de hardware restrictivos: el pack está orientado a GPUs Blackwell con NVFP4 y necesita unos 22 GiB de VRAM libre en el modo de ejemplo; en GPUs de 16 GB el streaming de expertos desde RAM puede degradar la latencia.
- El consumo de RAM con `--ple-io ram` sube a unos 20,3 GiB (frente a 10,73 GiB con la tabla IQ4_NL), lo que puede ser un cuello de botella en máquinas con poca memoria.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.
- La herramienta Basalt y el formato son específicos de este ecosistema; no hay constancia de conversión a GGUF ni de soporte en otros motores de inferencia.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/loetmacht/Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE
- Pack de origen (expertos calibrados): https://huggingface.co/sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt
- Pack de origen (tabla PLE Q8_0): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
