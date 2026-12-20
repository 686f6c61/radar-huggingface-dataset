# mudler/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Qwen que admite entrada de imagen y texto. La cuantizacion la publica mudler, del equipo de LocalAI, dentro del proyecto APEX, que asigna precision por rol de tensor y por capa en lugar de forzar todos los pesos a un unico formato. El repositorio incluye siete variantes de lenguaje (desde Q3_K de 28,93 GB hasta Q6_K de 51,31 GB) y un proyector multimodal F16 de 0,90 GB.

El modelo base tiene 56.376.690.560 parametros totales segun los metadatos del Hub, aunque la nomenclatura "35B-A3B" indica que solo una fraccion pequena de parametros se activa por token, lo que permite inferencia con un coste computacional muy inferior al de un modelo denso de tamano equivalente. Incluye un bloque de prediccion multi-token (MTP) y un drafter especulativo empaquetado, lo que habilita decodificacion especulativa en llama.cpp.

Es relevante ahora porque permite ejecutar un MoE de clase 35B con vision en hardware de consumo o en estaciones de trabajo con memoria unificada, gracias a las cuantizaciones de 3 a 6 bits, y porque el proyecto APEX documenta de forma transparente el proceso de calibracion, incluidas las limitaciones conocidas de cada variante. La model card advierte explicitamente de que son previews sin evaluar: los archivos se han probado con smoke tests, no con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con bloque MTP y drafter especulativo empaquetado |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura indica ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (I-Quality), Q5_K (I-Balanced y Balanced), Q4_K (I-Compact), IQ4_XS (Quality), Q3_K (Compact e I-Mini) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas proyector `mmproj-Qwen4-35B-A3B-F16.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad de entrada de imagen y texto. La cuantizacion APEX no modifica la arquitectura: reasigna la precision de cada tensor segun su rol y su capa, usando estadisticas de una matriz de importancia (imatrix) en las variantes con prefijo `I-`. Las variantes sin prefijo (`Balanced`, `Quality`, `Compact`) conservan los tipos base sin calibracion.

Detalles tecnicos destacables del proceso de cuantizacion: el bloque MTP `blk.40` no tenia cobertura en la imatrix, por lo que todos los tiers conservan los seis tensores `nextn` y las proyecciones `eh_proj`, `hc_head_down` y `hc_head_up` quedan fijadas a Q8_0, igual que las matrices de atencion, expertos y mezcla del bloque 40. En los builds `I-`, el tensor `blk.1.ple_conv1d.weight` se excluye del uso de imatrix (no del GGUF) y cae a F16 por no tener entrada correspondiente. La variante `I-Nano` (IQ2_XXS) se retiro porque el proceso aborto con un error de imatrix ausente en `output_hc_down.weight`. Las variantes `I-` se recalibraron con APEX v2 usando llama.cpp `467be7e23`; los datos de calibracion no se publican. No hay informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card incluye plantilla de chat verificada contra la conversion de origen).
- Entrada multimodal imagen-texto mediante el proyector F16 (`mmproj-Qwen4-35B-A3B-F16.gguf`); el smoke test describio correctamente un cuadrado rojo y un circulo azul en una imagen de prueba.
- Decodificacion especulativa con el drafter MTP empaquetado (`--spec-type draft-mtp` en llama-server); en el tier Compact se aceptaron 97 de 249 tokens propuestos en una peticion.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, pero no verificadas con benchmarks en esta cuantizacion.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Asistente local con vision en estacion de trabajo: usando `I-Compact` (36,08 GB) o `Compact` (29,28 GB) con el proyector F16, se puede desplegar un asistente que describe imagenes y responde preguntas sobre ellas en una maquina con 48-64 GB de memoria unificada o VRAM, sin depender de API externa.
- Generacion de codigo asistida en IDE: el modelo base es un MoE de clase 35B con activacion dispersa, adecuado para autocompletado y explicacion de codigo en local con llama-server y la plantilla Jinja (`--jinja`), manteniendo los datos del repositorio dentro de la organizacion.
- Procesamiento documental con imagenes: extraccion de informacion de capturas, diagramas o documentos escaneados combinando el modelo de lenguaje con el proyector multimodal, en pipelines por lotes con llama-mtmd-cli.
- Servidor de inferencia compatible con endpoints: el tag `endpoints_compatible` y el formato GGUF permiten exponer el modelo con llama-server detras de una capa compatible con la API de OpenAI, integrándolo en aplicaciones existentes sin reescribir clientes.
- Investigacion sobre cuantizacion APEX: las siete variantes permiten comparar precision por rol de tensor frente a cuantizacion uniforme en un mismo modelo, util para estudiar el impacto de la calibracion imatrix en MoEs.
- Decodificacion especulativa de bajo coste: el drafter MTP incluido permite acelerar la generacion en llama-server sin entrenar ni servir un modelo draft separado, reduciendo la latencia en cargas interactivas.
- Despliegue en hardware de consumo de gama alta: el tier `I-Mini` (28,93 GB) es la opcion mas pequena calibrada y cabe en GPUs con 32 GB o en sistemas con memoria unificada de 32-64 GB, habilitando prototipos locales de un MoE de clase 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los archivos son una preview sin evaluar: no hay resultados de perplejidad, divergencia KL, calidad de tarea ni velocidad comparativa. Los unicos datos empiricos son los smoke tests descritos (respuesta coherente sobre dispersion atmosferica, 97 de 249 tokens aceptados en decodificacion especulativa en el tier Compact y descripcion correcta de una imagen de prueba).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia (tamano de archivo mas contexto y buffers): `I-Quality` 51,31 GB; `I-Balanced` 41,02 GB; `Balanced` 38,01 GB; `I-Compact` 36,08 GB; `Quality` 35,43 GB; `Compact` 29,28 GB; `I-Mini` 28,93 GB. A esto se suma la memoria de contexto KV y el proyector de 0,90 GB si se usa vision.
- GPU recomendadas: no disponible de forma explicita; el autor menciona una NVIDIA DGX Spark con 122 GB de memoria unificada como su hardware local para MoEs de clase 30-50B, y alquila H100/H200/Blackwell para modelos de 200B o mas.
- Cabe en GPU de consumo: los tiers de 28,93-29,28 GB encajan en GPUs de 32 GB (por ejemplo, RTX 5090) o en sistemas Apple con memoria unificada de 32 GB o mas; los tiers de 35-41 GB requieren 48 GB de VRAM o memoria unificada; los de 51 GB requieren 64 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), con soporte de plantilla Jinja (`--jinja`) y decodificacion especulativa MTP (`--spec-type draft-mtp`). No se documentan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible; la model card no publica mediciones de velocidad y advierte de que los smoke tests no establecen una ganancia de velocidad por decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-GGUF (este) | 56,38B totales, ~3B activos | no disponible | GGUF cuantizado | Apache 2.0 | Cuantizacion APEX con tiers calibrados y sin calibrar; vision via proyector F16 |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales, ~3B activos | no disponible | pesos originales | Apache 2.0 | Modelo de referencia sin cuantizar; incluye MTP y drafter especulativo |
| prithivMLmods/Qwen4-35B-A3B-GGUF | 56,38B totales | no disponible | GGUF BF16 | Apache 2.0 | Conversion BF16 usada como fuente por APEX; tensor inventory y plantilla verificados |
| Otras cuantizaciones GGUF del mismo base | 56,38B totales | no disponible | GGUF | Apache 2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Preview sin evaluar: sin perplejidad, divergencia KL ni benchmarks de calidad; los nombres de tier no son rankings de calidad.
- Datos de calibracion no publicados: las variantes `I-` usan APEX v2 pero no se libera la informacion de calibracion, lo que dificulta reproducir o auditar el proceso.
- Bloque MTP sin cobertura de imatrix: `blk.40` y los tensores `nextn` quedan parcialmente fijados a Q8_0; el comportamiento del drafter especulativo en produccion no esta validado.
- Variante `I-Nano` retirada: no existe build IQ2_XXS utilizable; el minimo calibrado es `I-Mini` (28,93 GB).
- Tensor `blk.1.ple_conv1d.weight` en F16 en los builds `I-`: puede anadir memoria no prevista y el aviso de imatrix ausente para `per_layer_token_embd` es esperado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks no hay datos sobre su tasa en esta cuantizacion.
- Sesgos conocidos: no disponible; no hay documentacion sobre sesgos del modelo base en la informacion proporcionada.
- Contexto e idiomas: no disponibles; no se puede confirmar la longitud de contexto efectiva ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del proyector multimodal antes de desplegar en produccion.
- Verificacion de integridad: la model card recomienda comprobar el hash con `SHA256SUMS` antes de usar los archivos; el repositorio ocupa 669,3 GB, por lo que conviene descargar solo el tier necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion BF16 GGUF de referencia: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
