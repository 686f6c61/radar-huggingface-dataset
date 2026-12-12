# geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt

## Resumen

Swift Qwen4 35B A3B para Basalt es un empaquetado cuantizado del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B. Lo publica el usuario geoffsym en Hugging Face y su proposito es ofrecer una version optimizada para el motor de inferencia Basalt, manteniendo la estructura de secciones del pack de referencia jesdga/Qwen4-35B-A3B-Basalt. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce del sufijo A3B.

La relevancia de este pack reside en su estrategia de cuantizacion mixta: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla de n-gramas en IQ4_NL, torre de vision en BF16 y un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2). Todo ello empaquetado en un unico fichero de 32,02 GiB que, segun las mediciones del autor, alcanza 181,7 tokens/s de decodificacion con 1.048.576 tokens de contexto sobre una RTX 5060 Ti de 16 GB.

El modelo se distribuye bajo licencia Apache 2.0 y requiere el motor Basalt 0.7.0 o superior sobre GPU NVIDIA Blackwell (sm_120). Es, por tanto, un artefacto de despliegue mas que un modelo entrenado desde cero: no aporta pesos nuevos, sino una conversion optimizada del fine-tune de ukisai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de vision; pack cuantizado para Basalt |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), IQ4_NL (tabla de n-gramas), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt) |
| Tamano del fichero | 34.384.266.336 bytes (32,02 GiB) |
| SHA-256 | 61ae61a135f1f3652f1e8344269523a09402afba2e3dacdbfb3cab67d65d8f9b |
| Hardware requerido | NVIDIA Blackwell (sm_120), Basalt 0.7.0+ |
| Modalidad | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B parametros totales con 3B activos por token, segun la convencion de nombres Qwen4-35B-A3B. Incluye una torre de vision que habilita la modalidad image-text-to-text. El pack de Basalt no modifica la arquitectura, sino que reorganiza los pesos en secciones con precisiones heterogeneas: los expertos enrutados se almacenan en NVFP4, las proyecciones densas y la cabeza de salida en int8, las hiperconexiones en FP8, la tabla de n-gramas en IQ4_NL y la torre de vision se mantiene en BF16. Ademas, incorpora un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2) para acelerar la generacion.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en el fine-tune de ukisai ni en el modelo Qwen4 original. La model card solo documenta el proceso de conversion y calibracion. Un detalle tecnico relevante: la calibracion NVFP4 oficial requeria ejecutar los pesos en BF16 sobre vLLM, algo imposible en el hardware del autor, por lo que los expertos enrutados se redondearon con escalas de minimos cuadrados. Esto anade aproximadamente 0,007 KLD (0,4% en top-1) respecto al pack calibrado, aunque segun el autor sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text), gracias a la torre de vision en BF16.
- Decodificacion especulativa integrada mediante el drafter Dflash2, con precision de borrador del 57,7-58,9% segun contexto.
- Soporte de contexto muy largo: hasta 1.048.576 tokens en la configuracion de servicio documentada.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling, function calling, comportamiento agente y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de hasta 1.048.576 tokens permite procesar manuales, informes o expedientes completos que combinen texto e imagenes en una sola pasada, sin fragmentacion.
- Asistencia sobre capturas y diagramas tecnicos: la torre de vision en BF16 permite interpretar esquemas, graficos y tablas rasterizadas junto con la pregunta del usuario en un unico turno.
- Despliegue en estaciones de trabajo con GPU Blackwell de gama consumer: con 32 GiB de pesos y 14 GiB de VRAM medidos en una RTX 5060 Ti 16 GB, es viable servir el modelo en hardware de gama media-alta para prototipos y demos.
- Procesamiento por lotes de alta velocidad: los 181,7 tokens/s de decodificacion y 2.049,7 tokens/s de prefill permiten tareas de resumen o extraccion sobre grandes volumenes de documentos en plazos ajustados.
- Investigacion sobre cuantizacion mixta: el pack sirve como referencia reproducible para estudiar el impacto de NVFP4, int8, FP8 e IQ4_NL combinados en un MoE con drafter especulativo.
- Evaluacion de motores de inferencia alternativos: util para comparar Basalt frente a vLLM, llama.cpp u otros motores en terminos de latencia, VRAM y calidad con el mismo modelo base.
- Generacion de descripciones de imagenes en catalogo: la combinacion de vision y contexto largo permite etiquetar y describir lotes de imagenes con instrucciones extensas de estilo.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.96.gbe8125f3b:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1.935,0 | 166,1 | 58,9% | 13,97 | 21,96 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 2.049,7 | 181,7 | 57,7% | 13,98 | 22,32 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye metricas de rendimiento del motor y la desviacion de calibracion (0,007 KLD, 0,4% top-1) frente al pack calibrado oficialmente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14 GiB para el pack completo con vision dinamica, segun las mediciones del autor.
- RAM del sistema: en torno a 22 GiB adicionales.
- GPU requeridas: NVIDIA Blackwell (sm_120) de forma obligatoria; no funciona en arquitecturas anteriores.
- Cabe en GPU consumer: si, segun el autor, en una RTX 5060 Ti de 16 GB; tambien seria adecuada una RTX 5070 Ti o superior con 16 GB o mas.
- Motor de despliegue: exclusivamente Basalt 0.7.0 o superior (`basalt-inference serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 166-182 tokens/s de decodificacion y 1.935-2.050 tokens/s de prefill en el hardware citado, con contexto de 262K a 1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt | 35B totales, 3B activos | hasta 1.048.576 | `.basalt` | Apache 2.0 | Requiere Basalt y Blackwell; calibracion NVFP4 aproximada |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales, 3B activos | no disponible | `.basalt` | no disponible | Pack de referencia con calibracion NVFP4 oficial |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Modelo original de Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la desviacion de calibracion citada por el autor.

## Limitaciones y advertencias

- Dependencia total del motor Basalt y de GPU NVIDIA Blackwell (sm_120); no es portable a otros motores ni a generaciones anteriores de GPU.
- La calibracion NVFP4 de los expertos enrutados es aproximada (escalas de minimos cuadrados en lugar de la calibracion oficial), con una perdida declarada de 0,007 KLD y 0,4% en top-1.
- El autor reconoce que no pudo ejecutar la calibracion oficial por limitaciones de su hardware; la calidad final puede diferir de la del pack de referencia.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni del fine-tune.
- Idiomas soportados no especificados; no se puede garantizar un rendimiento multilingue concreto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del fine-tune de ukisai, ya que el pack solo declara heredar dicha licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- El contexto de 1M tokens se ha medido en prefill y decode con prompts de 2.048 tokens de profundidad; el rendimiento con contextos realmente largos no esta documentado.

## Enlaces

- Hugging Face del pack: https://huggingface.co/geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
