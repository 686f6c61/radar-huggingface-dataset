# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

gpt-oss-20b-Tensix-BFP4-Experts es una cuantizacion del modelo openai/gpt-oss-20b realizada por Xylolabs (publicada en el espacio de Hugging Face de hletrd) especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura original de OpenAI, un transformer disperso de tipo mezcla de expertos (MoE) con 20.914.757.184 parametros totales, pero sustituye los pesos de los expertos enrutados por formatos de coma flotante por bloques (bfloat4_b y bfloat8_b) que el hardware Tensix puede ejecutar de forma nativa.

La relevancia de esta ficha reside en que demuestra una ruta de despliegue de un modelo de razonamiento abierto de 20B en aceleradores no-GPU, con un coste de compresion medido rigurosamente: el formato BFP4 ocupa 13,218 GB empaquetado y presenta una divergencia KL media de 0,0636 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano, ligeramente mejor que la cuantizacion MXFP4 de llama.cpp (0,0678) y peor que la variante BFP8 (0,0488). El repositorio incluye dos carpetas independientes (bfp4 y bfp8), scripts de empaquetado y verificacion, y metadatos de cuantizacion por capa.

El modelo hereda del original las capacidades de generacion de texto, razonamiento y uso de herramientas, pero esta pensado para inferencia en hardware Tenstorrent, no para GPU convencional; el codigo de ejemplo de la model card usa transformers con dtype bfloat16 y device_map automatico, lo que sugiere que los pesos tambien pueden cargarse en PyTorch, aunque el rendimiento optimo se obtiene en Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso tipo mezcla de expertos (MoE), derivado de openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos enrutados), bfloat8_b (atencion, expertos y LM head en bfp8; atencion y LM head en bfp4), resto en bf16; carpeta bfp4 y carpeta bfp8 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0, con USAGE_POLICY del modelo base |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); carpetas bfp4 y bfp8 |
| Tamano empaquetado | 13,218 GB (bfp4); 22,773 GB (bfp8); 41,83 GB (BF16 de referencia) |
| Divergencia KL media vs BF16 | 0,0636 (bfp4); 0,0488 (bfp8); 0,0678 (MXFP4 de llama.cpp) |
| Hardware objetivo | NPU Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint openai/gpt-oss-20b, que emplea una arquitectura de mezcla de expertos con 20.914.757.184 parametros totales. Xylolabs no reentrena el modelo: aplica un esquema de cuantizacion por bloques (block floating point) sobre los pesos originales en BF16, asignando formatos distintos segun el tipo de capa. En la carpeta bfp4, los expertos enrutados se almacenan en bfloat4_b, mientras que la atencion y el LM head usan bfloat8_b y el resto de pesos permanece en bf16. En la carpeta bfp8, atencion, expertos enrutados y LM head pasan a bfloat8_b.

La innovacion tecnica es el mapeo directo a los formatos nativos de Tenstorrent (ttnn.bfloat4_b y ttnn.bfloat8_b) con layout TILE y memoria DRAM, de modo que las matrices pueden cargarse en la NPU sin conversion adicional. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la ida y vuelta de los pesos empaquetados contra los tensores originales. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base gpt-oss-20b, orientado a tareas de razonamiento y respuesta conversacional.
- Codigo y matematicas: no hay datos especificos en la informacion proporcionada sobre evaluaciones de codigo o matematicas de esta cuantizacion.
- Tool calling y function calling: no confirmado en la informacion disponible para esta version cuantizada.
- Agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la evaluacion de fidelidad KL cubre ingles y coreano; el resto de idiomas no esta documentado.
- Capacidad especial: ejecucion nativa en NPU Tensix con formatos bfloat4_b y bfloat8_b, incluyendo un modo de verificacion de pesos empaquetados contra BF16.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4 en una NPU Wormhole o Blackhole para servir generacion de texto sin GPU, aprovechando el formato nativo bfloat4_b y el layout TILE.
- Inferencia de bajo consumo en edge o servidores con NPU: el paquete bfp4 de 13,218 GB permite alojar un modelo de 20B en memoria de acelerador con un coste de fidelidad medido (KL 0,0636), adecuado para asistentes internos.
- Evaluacion comparativa de cuantizaciones: usar las carpetas bfp4 y bfp8 junto con MXFP4 para medir el impacto de la cuantizacion en tareas de texto en ingles y coreano, gracias a los datos KL publicados.
- Investigacion en formatos block floating point: el codigo pack_tensix.py y verify_grid.py sirve para reproducir el empaquetado y validar la equivalencia numerica de pesos en tt-metal.
- Prototipado de pipelines de razonamiento: cargar los pesos en transformers con dtype bfloat16 para pruebas rapidas antes de portar el modelo a Tensix.
- Generacion de texto multilingue limitada: uso en ingles y coreano, los dos idiomas cubiertos por la evaluacion de fidelidad, para tareas de resumen o respuesta.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 | BF16 (base) | MXFP4 (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 13,218 | 22,773 | 41,83 | 12,110 |
| Divergencia KL media vs BF16 | 0,0636 | 0,0488 | 0 | 0,0678 |

La divergencia KL se calcula sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo esta pensado para memoria de NPU Tensix. El paquete bfp4 ocupa 13,218 GB y el bfp8 22,773 GB.
- GPU recomendadas: no disponible para esta cuantizacion; el codigo de ejemplo usa device_map automatico en transformers, pero no se documentan GPUs concretas.
- Cabe en consumer GPU: no confirmado; el tamano bfp4 de 13,218 GB podria caber en GPUs con 16 GB o mas, pero no hay datos de rendimiento ni soporte oficial.
- Opciones de despliegue: tt-metal y ttnn sobre NPU Tenstorrent (Wormhole, Blackhole); transformers para carga en PyTorch; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-Tensix-BFP4-Experts | 20.914.757.184 | no disponible | bfloat4_b / bfloat8_b | Apache 2.0 | Hugging Face (hletrd) |
| openai/gpt-oss-20b (BF16) | 20.914.757.184 | no disponible | BF16 | Apache 2.0 | Hugging Face (OpenAI) |
| gpt-oss-20b MXFP4 (llama.cpp) | 20.914.757.184 | no disponible | MXFP4 | Apache 2.0 | llama.cpp |
| gpt-oss-20b-Tenstorrent-Tensix BFP8 | 20.914.757.184 | no disponible | bfloat8_b | Apache 2.0 | Hugging Face (Xylolabs) |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL media de 0,0636 en bfp4 y 0,0488 en bfp8 frente a BF16, medida solo sobre texto en ingles y coreano.
- El modelo esta optimizado para NPU Tensix; el rendimiento en GPU no esta documentado y el ejemplo de transformers puede no reflejar el comportamiento en produccion.
- No hay datos publicados de benchmarks de tareas (razonamiento, codigo, matematicas) para esta cuantizacion concreta.
- Riesgo de alucinacion inherente al modelo base; no se documenta ningun ajuste adicional que lo mitigue.
- Idiomas soportados no documentados; la evaluacion solo cubre ingles y coreano.
- Licencia Apache 2.0 con USAGE_POLICY del modelo base; es necesario revisar dicha politica antes de uso comercial.
- El repositorio tiene pocas descargas (226) y cero likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion externa.
- El modelo se publico originalmente en dos repositorios separados (BFP4 y BFP8) y se unifico el 2026-11-27; verificar la ruta de descarga correcta.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Carpeta BFP8 en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP8
- Carpeta BFP4 en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
