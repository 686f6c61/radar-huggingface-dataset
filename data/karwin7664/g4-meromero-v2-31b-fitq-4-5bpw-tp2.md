# karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2

## Resumen

G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 es un checkpoint cuantizado del modelo base zerofata/G4-MeroMero-v2-31B, un transformer de 31.000 millones de parametros de la familia Gemma 4. Lo publica el usuario karwin7664 mediante una conversion automatica en la infraestructura FITQ Model Factory, y su proposito principal es reducir el peso del modelo hasta 19,94 GB para que pueda ejecutarse en configuraciones de dos GPU de 16 GiB (32 GiB totales) manteniendo una ventana de contexto de 128k.

El modelo emplea el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con estructura de retícula (trellis) que el autor describe como neutral respecto al hardware: el mismo fichero .fitq funciona sobre runtimes CUDA sm_70 en adelante y Apple Metal sin reconversion especifica por arquitectura. La tasa efectiva es de 4,50 bits por peso y el KV cache se almacena en cuantizacion q8.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional de 31B en hardware de gama alta de consumo o en nodos modestos de dos GPU, sin renunciar a contexto largo. La ficha se limita a los datos publicados en la model card; no hay informacion sobre el entrenamiento original ni sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags del modelo base); detalles no disponibles |
| Parametros totales | 31B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (objetivo de la conversion) |
| Tipos de cuantizacion | FITQ 1.0, 4,50 bpw; KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | .fitq (FITQ 1.0); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del modelo zerofata/G4-MeroMero-v2-31B, que por sus tags pertenece a la familia Gemma 4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la arquitectura interna (atencion, capas, dimensiones), solo el tamano total de 31B parametros.

La innovacion tecnica de esta publicacion es el esquema FITQ 1.0: una cuantizacion basada en retícula (trellis quantization) que produce checkpoints deterministas y neutrales al hardware. Segun la model card, el mismo fichero se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, asi como en Apple Metal, sin necesidad de reconvertir por arquitectura. La asignacion de cuantizacion viene determinada unicamente por el presupuesto de VRAM (2×16 GiB), el contexto (128k) y el dtype del KV cache (q8). La conversion se realizo en un servidor con GPUs Tesla V100-SXM2 (sm_70) usando un fork publico de FITQ para Volta, derivado del proyecto Morrowmake/fitq bajo licencia Apache 2.0. La integridad se verifico con `fitq verify PASS` y un SHA-256 registrado en SHA256SUMS.txt.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Ventana de contexto de 128k tokens, adecuada para documentos largos y dialogos extensos.
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion publicada (dependen del modelo base, no documentado aqui).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking u otras capacidades especiales: no disponible.
- Portabilidad de hardware: el mismo checkpoint funciona en CUDA y Metal sin reconversion.

## Casos de uso

- Despliegue en nodos de dos GPU de 16 GiB: el checkpoint esta dimensionado para 32 GiB totales con KV q8, lo que permite servir un modelo de 31B en estaciones de trabajo con dos RTX 4090, dos A4000 o configuraciones equivalentes, algo inviable con los pesos en precision completa.
- Procesamiento de documentos largos: con 128k tokens de contexto se pueden ingerir informes, contratos o bases de codigo extensas en una sola pasada para tareas de resumen, extraccion o preguntas y respuestas.
- Asistentes conversacionales de dominio: el pipeline conversacional declarado lo hace apto para chatbots multi-turno en atencion al cliente o soporte interno, manteniendo el historial largo gracias al contexto extendido.
- Prototipado en Apple Silicon: al ser neutral respecto al hardware y compatible con Metal, el mismo fichero sirve para desarrollo local en Mac antes de pasar a produccion en CUDA, sin reconvertir.
- Investigacion sobre cuantizacion: util como caso de estudio reproducible de FITQ 1.0 a 4,50 bpw con verificacion de integridad SHA-256, para comparar calidad frente al modelo base.
- Inferencia por lotes en entornos con VRAM limitada: la tasa de 4,50 bpw reduce el peso a 19,94 GB, lo que deja margen para el KV cache en q8 y permite procesar lotes moderados en hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K ni otras) ni comparaciones con el modelo base sin cuantizar. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM: presupuesto objetivo de 2×16 GiB (32 GiB totales) con KV cache en q8.
- Tamano de pesos: 19,94 GB en formato .fitq a 4,50 bpw.
- GPUs compatibles: CUDA sm_70 (V100), sm_80 (A100), sm_86 (RTX 30), sm_89 (RTX 40), sm_90 (H100), sm_100 y sm_120 (Blackwell), ademas de Apple Metal.
- Consumer GPU: si, en configuracion de dos tarjetas de 16 GiB; no cabe en una unica GPU de consumo de 24 GiB con contexto de 128k.
- Opciones de despliegue: runtime FITQ (libreria `fitq`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2 | 31B | 128k | FITQ 1.0, 4,50 bpw | Apache 2.0 | Hugging Face (0 descargas) |
| zerofata/G4-MeroMero-v2-31B (base) | 31B | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Alternativas de 31B en GGUF/AWQ | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria. La unica comparacion posible es con el modelo base, del que este checkpoint es una derivacion cuantizada a 4,50 bpw.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce la perdida de calidad respecto al modelo base tras la cuantizacion a 4,50 bpw.
- Riesgo de alucinacion: inherente a los modelos generativos de esta escala; no se documenta mitigacion especifica.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Licencia: Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el autor remite a la model card original para los terminos completos.
- Dependencia de runtime: requiere la libreria `fitq` y sus runtimes; no hay pesos en safetensors ni GGUF, lo que limita la integracion con ecosistemas estandar como llama.cpp u Ollama.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el esquema FITQ 1.0 es poco comun; conviene validar el comportamiento en produccion antes de adoptarlo.
- Contexto de 128k: es un objetivo de conversion; no se documenta la calidad real de atencion a esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Fichero de sumas SHA-256: https://huggingface.co/karwin7664/G4-MeroMero-v2-31B-FITQ-4.5bpw-tp2/blob/main/SHA256SUMS.txt
