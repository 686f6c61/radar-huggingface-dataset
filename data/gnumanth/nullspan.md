# gnumanth/nullspan

## Resumen

Nullspan v1.3.1 es un repositorio de pesos abiertos bajo licencia MIT desarrollado por el autor independiente gnumanth. Empaqueta dos modelos neuronales de tipo "System One" (respuesta en un unico paso, sin generacion autoregresiva) orientados a extraccion estructurada y a la resolucion de decisiones tipadas. El primero, NullspanForExtraction, con 345,3 millones de parametros en PyTorch FP32 y una version ONNX Int8 de 331,1 MB, resuelve extraccion de spans anclados al texto, abstencion calibrada mediante p_null y verificacion de restricciones algebraicas entre campos. El segundo, NullspanSystemOneEngine, es un ModernBERT-large de 395 millones de parametros y 8K de contexto que emite decisiones calibradas (booleanas, de eleccion entre opciones y ordinales) en una sola pasada hacia delante.

La propuesta del modelo es sustituir la generacion de tokens por cabezas de clasificacion calibradas: cero tokens de salida, latencia de milisegundos y estimaciones de probabilidad directamente utilizables. Esto lo hace relevante para pipelines de extraccion documental, validacion de contratos y sistemas de decision automatizada donde la calibracion y el coste importan mas que la fluidez generativa.

El contexto de cada componente es distinto: el extractor trabaja con ventanas de 512 tokens y troceado de documentos largos, mientras que el motor de decisiones soporta 8K tokens. El modelo se distribuye en formato safetensors y ONNX, con soporte para transformers y codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NullspanForExtraction: encoder tipo ELECTRA/ModernBERT con cabezas de span y qa_null_head. NullspanSystemOneEngine: ModernBERT-large con Exact Tree-Isolated Parallel-Option Masking, Cross-Question Workflow Competition y 24 cabezas de factores latentes |
| Parametros totales | 345.271.320 (NullspanForExtraction); 395M (NullspanSystemOneEngine) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens con ventanas para documentos largos (extractor); 8K tokens (motor de decisiones) |
| Tipos de cuantizacion | FP32 (PyTorch), Int8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

NullspanForExtraction es un encoder de tipo ELECTRA/ModernBERT con cabezas de extraccion de spans y una cabeza dedicada de abstencion (qa_null_head), que produce una probabilidad p_null calibrada para decidir cuando no hay respuesta. Ademas incorpora desambiguacion numerica multicontrato (96/96 segun la model card), verificacion de restricciones algebraicas entre campos y estimacion de cuantiles (p10, mediana, p90). Trabaja sobre ventanas de 512 tokens con troceado de documentos largos.

NullspanSystemOneEngine es un ModernBERT-large de 395M parametros con 8K de contexto que aplica Exact Tree-Isolated Parallel-Option Masking y Cross-Question Workflow Competition, junto con 24 cabezas de factores latentes, para emitir decisiones booleanas, de eleccion y ordinales en una sola pasada. El entrenamiento se declara en modo especialista: una primera fase de preentrenamiento general System One sobre BoolQ, ARC-Challenge y SciQ (splits de train) mas rubricas programaticas, seguida de una segunda fase de autodestilacion cruzada de 10 modelos y 5 folds (Cross-Backbone OOF) con Trajectory-SWA sobre el split de train de LocalLLaMA/typed-decisions. Por tanto, no es zero-shot en Typed Decisions. Los splits de test y evaluacion se mantuvieron intactos durante el entrenamiento y la calibracion OOF.

## Capacidades

- Extraccion de spans anclados al texto con posiciones [start, end] para campos tipados (texto, fecha, numero, duracion, lista, enum, booleano, estimacion).
- Abstencion calibrada mediante p_null y qa_null_head cuando el campo no esta presente en el estado.
- Desambiguacion numerica multicontrato y verificacion de restricciones algebraicas entre campos.
- Estimacion de cuantiles (p10, mediana, p90) para campos de tipo estimate con escala y unidad.
- Decisiones booleanas (true/false), de eleccion entre opciones y ordinales (score min..max) en una sola pasada.
- Invariabilidad al orden de opciones (100% de permutacion segun la model card) y ausencia de sangrado RoPE entre opciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de un solo paso por caso.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales: cero tokens de salida, calibracion nativa (Brier, ECE, KL) y validez estricta de esquema.

## Casos de uso

- Extraccion de campos en tickets de incidencia: el extractor puede recuperar identificadores, fechas, importes, severidad y modos de fallo de un texto de incidente y devolver spans anclados, con abstencion cuando un campo no aparece.
- Procesamiento de contratos y facturas: la desambiguacion numerica multicontrato y la verificacion de restricciones algebraicas permiten validar importes, creditos y totales entre campos de forma coherente.
- Validacion de formularios y documentos regulatorios: la cabeza de abstencion calibrada permite distinguir entre "campo ausente" y "campo con valor", reduciendo falsos positivos en pipelines de cumplimiento.
- Enrutado y triaje de casos: el motor de decisiones resuelve rubricas booleanas y de eleccion en una sola pasada (9,56 ms por decision en L4), adecuado para clasificar volumen alto de casos con coste bajo.
- Puntuacion ordinal de calidad: las decisiones ordinales con rango min..max permiten asignar niveles (por ejemplo, severidad o adecuacion) con calibracion medible.
- Extraccion sobre documentos largos: el troceado con ventanas de 512 tokens permite procesar informes extensos campo a campo.
- Despliegue en produccion de bajo coste: la version ONNX Int8 de 331,1 MB y las latencias declaradas (0,248 ms p50 en modo hibrido segun NullspanBench) facilitan su integracion en servicios con requisitos estrictos de latencia.

## Benchmarks y rendimiento

| Benchmark | Split / conjunto | Resultado | Calibracion | Latencia / coste (L4) |
|---|---|---|---|---|
| LocalLLaMA/typed-decisions | test oficial (400 casos, 2.000 decisiones) | 79,00% accuracy (#5/27 en <=1B, #19/51 global) | KL 0,0760 (#1/23 en <=1B); Brier 0,0420 (#1/24 en <=1B); ECE 0,1665 | 9,56 ms/decision (47,8 ms/caso), 0 tokens de salida |
| Benchmark Heaven / jevbench | suite publica (231 items, v1.6.1-O1S-local) | 41,99 de capacidad (100,0% easy 48/48; 68,06% original 49/72; 35,14% hard 39/111) | 71,15 de calibracion; 100,0% validez estricta de esquema | 36,8 ms p50; 92,96 de velocidad; 0,0242 USD/1k; 58,51 de coste |
| rajpurkar/squad_v2 | validation oficial (N=11.873; N=9.198 sin solapamiento) | 87,09% exact match; 90,00% F1 (87,01% EM / 89,88% F1 sin solapamiento) | HasAns F1 90,36%; NoAns EM 89,64% | 10,30 ms p50; 0,0017 USD/1k |
| NullspanBench v3.3 | 15 sistemas medidos (P=164 sellado + S=336 abierto) | 91,4 compuesto sellado (#1); 95,2 capacidad sellada (Int8 ONNX); 94,5% inteligencia sellada (IC 95%: 90,9-97,6) | 95,8 calibracion (Int8 ONNX); AUROC 0,9761; ECE 0,0414 | 0,248 ms p50 hibrido; 0,0003-0,0017 USD/1k |

## Requisitos de hardware

- VRAM estimada: el extractor FP32 (345,3M parametros) requiere aproximadamente 1,4 GB de pesos mas memoria de activaciones; la version ONNX Int8 ocupa 331,1 MB. El motor de decisiones (395M) requiere aproximadamente 1,6 GB en FP32.
- GPU recomendadas: la model card reporta mediciones en NVIDIA L4; por tamano, cualquier GPU con 4-8 GB de VRAM es suficiente. A100 y H100 no son necesarios para la inferencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers con trust_remote_code para PyTorch; ONNX Runtime para la version Int8. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,56 ms por decision y 47,8 ms por caso en L4 para el motor de decisiones; 10,30 ms p50 para SQuAD v2; 0,248 ms p50 en modo hibrido segun NullspanBench. El throughput agregado no se declara.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gnumanth/nullspan v1.3.1 | 345,3M (extractor) + 395M (decisiones) | 512 (extractor) / 8K (decisiones) | Extraccion de spans y decisiones calibradas sin generacion | MIT | Hugging Face, ONNX |
| ELECTRA-base / ModernBERT-base | ~110M / ~150M | 512 / 8K | Encoder para QA extractivo y clasificacion | MIT / Apache 2.0 | Hugging Face |
| Modelos LLM generativos <=1B | 1B o menos | variable | Generacion autoregresiva con salida de tokens | variable | Hugging Face |

La comparativa directa con los 27 sistemas <=1B de Typed Decisions no esta detallada en la informacion disponible; la model card solo indica la posicion relativa (#5/27 en <=1B y #19/51 global).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: al ser extraccion de spans anclados al texto, el riesgo de contenido inventado es bajo, pero la calibracion de p_null (ECE 0,1665 en Typed Decisions) implica margen de error en la abstencion.
- Limitaciones de contexto: el extractor trabaja con ventanas de 512 tokens y requiere troceado para documentos largos; el motor de decisiones admite 8K.
- Limitaciones de idioma: los idiomas soportados no estan declarados; el entrenamiento documentado usa datasets mayoritariamente en ingles (BoolQ, ARC-Challenge, SciQ, SQuAD v2).
- Restricciones de licencia: MIT permite uso comercial, pero el modelo requiere trust_remote_code, lo que implica ejecutar codigo del autor.
- Caveats para produccion: el motor de decisiones no es zero-shot en Typed Decisions (entrenado en el split de train mediante autodestilacion), por lo que su rendimiento en dominios distintos puede degradarse. El resultado de jevbench es una lectura publica no listada en el tablon sellado v1.6.1. La calibracion ECE de 0,1665 en Typed Decisions es moderada y conviene recalibrar por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gnumanth/nullspan
- Dataset de entrenamiento: https://huggingface.co/datasets/gnumanth/nullspan-dataset
- Dataset de decisiones tipadas: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Benchmark jevbench: https://github.com/fstandhartinger/jevbench
- NullspanBench: https://hemanth.github.io/nullspan/bench.html
- Paper referenciado (arXiv 2612.12539): no disponible como enlace directo en la informacion proporcionada
