# InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M

## Resumen

InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M es una cuantización extrema de 2 bits del modelo Qwen4-35B-A3B de Alibaba, distribuida por InVRAM Labs (Christopher J. H. Christensen) bajo licencia Apache-2.0. El objetivo es permitir la ejecución de un modelo MoE de 35.000 millones de parámetros con ventana de contexto de 1.048.576 tokens en una GPU de consumo de 12 GB de VRAM, concretamente una RTX 3060, manteniendo los pesos del modelo nuclear residentes en GPU (10,25 GiB) y delegando la tabla Engram a RAM de sistema.

El formato propietario Gauss8D (`.g8d` v1) combina un codebook gaussiano positivo de 8 dimensiones con cuantización vectorial absoluta (AbsVQ) para los 10.240 expertos enrutados, alcanzando 2,129 bits por parámetro real, mientras que las proyecciones densas y el `lm_head` se mantienen en INT8 W8A16 y los borradores especulativos MTP en FP16 exacto. El resultado declarado es HumanEval del 86,0 % y HumanEval+ del 81,1 % en una RTX 5090 a 224,5 tok/s, con recall literal verificado hasta 1.047.723 tokens en esa misma GPU.

La relevancia del checkpoint reside en que demuestra un pipeline completo de cuantización, entrenamiento de una "autopista de error" recurrente entre capas (1H_SiLU_ErrHwy) y ejecución con caché KV jerárquica K4V4, todo dentro de un presupuesto de VRAM de 12 GB. No obstante, depende de un runtime propietario (`invram-run`, licencia FSL-1.1) y de una librería específica (`invram-gauss8d`), lo que limita su portabilidad frente a formatos estándar como GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla de búsqueda dispersa Engram (modelo base Qwen4-35B-A3B) |
| Parametros totales | ~35B nucleares + ~21B Engram = ~56,8B totales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Gauss8D-AbsVQ 2,129 b/p en expertos enrutados; INT8 W8A16 en 360 proyecciones densas y `lm_head`; FP16 en 16 proyecciones MTP y en 1H_SiLU_ErrHwy; Engram en INT4 mmap |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.g8d` v1 (zero-pickle), con assets auxiliares INT4 mmap para Engram |
| Tamano del repo | 22,6 GB |
| VRAM de pesos en GPU | 10,25 GiB |
| VRAM pico a 1M de contexto | 11,03 GiB (RTX 3060 12 GB) / 11,52 GiB (RTX 5090, tiered) / 18,62 GiB (5090, recall nativo 1M) |
| RAM de sistema pico a 1M | 11,75 GiB (3060) / ~6,6 GiB nativo (5090) |
| GPUs soportadas | sm_70–sm_120 (V100, RTX 3060 12 GB, 4060/4070/4090, 5090) |
| Libreria | invram-gauss8d |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: unos 35.000 millones de parámetros nucleares con 3.000 millones activos por token, a los que se suma una tabla Engram dispersa de aproximadamente 21.000 millones de parámetros que actúa como memoria de búsqueda. InVRAM Labs no reentrena el modelo desde cero, sino que aplica un proceso de cuantización post-entrenamiento sobre los pesos publicados, complementado con el entrenamiento de un módulo corrector de error entre capas denominado 1H_SiLU_ErrHwy (bus_dim=32, 10,65 MB en FP16 exacto), que se entrenó con un pico de 10,67 GiB de VRAM en una GPU de 12 GB, frente a los ~44 GiB de un QLoRA de 4 bits o los ~86 GiB de un LoRA en BF16.

La innovación técnica principal es el esquema Gauss8D-AbsVQ: un codebook gaussiano positivo de 8 dimensiones con 256 entradas residente en L1, 8 bits de signo y transformada FWHT de 64 puntos, que genera 65.536 palabras de código de 8 dimensiones para comprimir los 10.240 expertos enrutados a 2,129 bits por parámetro. Las 360 proyecciones densas y el `lm_head` se cuantizan por fila en INT8 simétrico W8A16, decisión que según la model card recupera más KL que restaurar todos los expertos a FP16. Los 16 borradores especulativos MTP se conservan en FP16 exacto para preservar una reducción del 58,9 % de KL y habilitar decodificación especulativa sin pérdida. La caché KV utiliza un esquema jerárquico K4V4 de 4 bits que, según la ablación a 256K publicada, supera al NVFP4 con QAT de Alibaba (KL de 0,0639 frente a 0,0835).

## Capacidades

- Generación de texto y razonamiento general sobre el modelo base Qwen4-35B-A3B.
- Generación de código con rendimiento declarado de HumanEval 86,0 % y HumanEval+ 81,1 % en RTX 5090.
- Decodificación especulativa nativa mediante 16 proyecciones MTP en FP16, con velocidad declarada de 224,5 tok/s en RTX 5090 y 149,5 tok/s en la comparativa de un solo prompt.
- Contexto largo real: recall literal verificado a 514K tokens en RTX 3060 y a 1.047.723 tokens en RTX 5090.
- Caché KV jerárquica K4V4 con indexador QSA comprimido, que permite mantener el contexto de 1M dentro de 11,03 GiB de VRAM en una RTX 3060.
- Perfil orientado a agentes de código (tag `coding-agent` en el repositorio).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código en hardware de consumo: un desarrollador con una RTX 3060 de 12 GB puede ejecutar un modelo de 35B con contexto de 1M para tareas de refactorización multiarchivo, usando el recall literal verificado a 514K tokens para mantener en contexto repositorios completos.
- Análisis de repositorios extensos: la ventana de 1M tokens permite cargar árboles de código, historiales de commits y documentación en una sola pasada, con la caché K4V4 manteniendo el coste de VRAM dentro de 11,03 GiB.
- Asistentes de programación locales con decodificación especulativa: las proyecciones MTP en FP16 permiten velocidades de 224,5 tok/s en RTX 5090, adecuadas para autocompletado interactivo en IDE sin depender de la nube.
- Procesamiento de documentos largos en estaciones de trabajo modestas: contratos, expedientes o corpus de investigación de cientos de miles de tokens pueden procesarse en una única GPU de 12 GB, con el Engram mapeado en RAM de 16 GB.
- Evaluación e investigación de cuantización extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de 2,129 b/p en calidad (KL, WikiText-2 PPL) frente a alternativas como IQ2_S de llama.cpp.
- Despliegue en entornos con restricciones de memoria: el formato zero-pickle `.g8d` v1 y el soporte de sm_70 a sm_120 permiten ejecutarlo en V100, RTX 4090 o 5090 con el mismo artefacto, útil en clústeres heterogéneos.
- Pruebas de recall de contexto largo: los receipts de needle-in-a-haystack a 514K y 1M permiten validar pipelines de recuperación de información sobre ventanas extremas.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Hardware | Notas |
|---|---|---|---|
| HumanEval | 86,0 % | RTX 5090 | Declarado en model card |
| HumanEval+ | 81,1 % | RTX 5090 | Declarado en model card |
| Throughput de generación | 224,5 tok/s | RTX 5090 | Contexto de la prueba no especificado |
| Throughput comparativo (1 prompt) | 149,5 tok/s | RTX 5090 | Frente a 131,9 tok/s de llama.cpp ISTA-DASLab IQ2_S |
| Recall literal de contexto | 514K tokens (COBALT-9184) | RTX 3060 12 GB | 11,32 GiB VRAM / 12,84 GiB RAM |
| Recall literal de contexto | 1.047.723 tokens (ZENITH-6305) | RTX 5090 | Recall nativo 1M |
| Decode a 1M (envelope) | 86,5 tok/s | RTX 3060 12 GB | 11,03 GiB VRAM / 11,75 GiB RAM |
| Cold prefill a 514K | 35,2 tok/s | RTX 3060 12 GB | Indexador QSA en host |
| GPQA-20 (pp=0.0) | 55,0 % | RTX 5090 | 7/20 truncados |
| GPQA-20 (pp=1.0) | 60,0 % | RTX 5090 | 2/20 truncados, `--gear fast` |
| KL caché KV a 256K | 0,0639 | No especificado | Frente a 0,0835 de NVFP4 QAT de Alibaba |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible. La comparativa de throughput con IQ2_S corresponde a un único prompt y formatos distintos, por lo que la model card la califica de ilustrativa y no como afirmación general de velocidad.

## Requisitos de hardware

- VRAM de pesos: 10,25 GiB residentes en GPU, sin offload de estos pesos.
- VRAM pico a 1M de contexto: 11,03 GiB en RTX 3060 12 GB; 11,52 GiB en RTX 5090 con tiering a 12 GB; 18,62 GiB en RTX 5090 para recall nativo a 1M.
- RAM de sistema: 11,75 GiB pico a 1M en RTX 3060 (con 16 GB DDR4); hasta 12,84 GiB en el barrido 4K–1M; ~6,6 GiB nativo en RTX 5090.
- Componentes en host: 0,95 GiB de `embed_tokens` en CPU y 10,56 GB de Engram INT4 mapeado desde disco, con 1,5 GB fijados en caliente bajo `--ram-budget 16g`.
- GPUs compatibles: todas las sm_70–sm_120, incluidas V100, RTX 3060 12 GB, RTX 4060/4070/4090 y RTX 5090.
- Cabe en GPU de consumo: sí, verificado en RTX 3060 12 GB con 11,03 GiB de VRAM pico y en RTX 5090.
- Despliegue: runtime propietario `invram-run` (licencia FSL-1.1) sobre la librería `invram-gauss8d`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 224,5 tok/s en RTX 5090; 86,5 tok/s de decode a 1M y 35,2 tok/s de cold prefill a 514K en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM | Licencia | Formato |
|---|---|---|---|---|---|---|
| InVRAM Qwen4-35B-A3B-Gauss8D-12GB-1M | ~35B nucleares (3B activos) + ~21B Engram | 1M | 2,129 b/p AbsVQ + INT8 denso | 10,25 GiB pesos | Apache-2.0 (runtime FSL-1.1) | `.g8d` v1 |
| llama.cpp ISTA-DASLab IQ2_S (Qwen4-35B-A3B) | ~35B nucleares (3B activos) | no disponible | 2 bits IQ2_S | 12,24 GiB medidos | Apache-2.0 (modelo base) | GGUF |
| Qwen4-35B-A3B en BF16 (referencia) | ~35B nucleares (3B activos) | no disponible | BF16 | no disponible | Apache-2.0 | safetensors |

La comparativa directa con IQ2_S solo está documentada para un único prompt en RTX 5090 (149,5 frente a 131,9 tok/s), sin datos de calidad pareados en la información disponible. No se dispone de comparaciones con otras cuantizaciones de 2 bits del mismo modelo base ni con alternativas de tamaño similar en formato estándar.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: la inferencia requiere `invram-run` bajo licencia FSL-1.1, y la librería `invram-gauss8d`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que complica la integración en producción.
- Formato no estándar: `.g8d` v1 no es compatible con el ecosistema GGUF ni safetensors, lo que limita la portabilidad y las herramientas de inspección.
- Licencia del runtime: aunque los pesos son Apache-2.0, la FSL-1.1 del runner puede restringir el uso comercial del stack completo; conviene revisar sus términos antes de desplegar.
- Sin datos de benchmarks estándar: no hay resultados publicados de MMLU, GSM8K ni evaluaciones multilingües, por lo que la calidad general más allá de HumanEval y GPQA-20 no está verificada.
- Idiomas soportados no documentados: la model card no especifica la cobertura lingüística del checkpoint cuantizado.
- Riesgo de alucinación: inherente al modelo base; la cuantización de 2,129 b/p puede amplificar la degradación en tareas de razonamiento de cola larga, aunque la model card declara recuperación de KL mediante INT8 en proyecciones densas.
- Sesgos: no documentados en la información proporcionada.
- Dependencia de RAM de sistema: el Engram INT4 requiere 10,56 GB en disco y hasta 12,84 GiB de RAM en el peor caso medido, lo que descarta equipos con menos de 16 GB.
- Rendimiento sensible a la configuración: el receipt de GPQA-20 muestra una diferencia de 55,0 % a 60,0 % según `--presence-penalty`, lo que indica que los parámetros de muestreo afectan materialmente al resultado.
- Throughput de cold prefill bajo en GPU de gama de entrada: 35,2 tok/s a 514K en RTX 3060, con el indexador QSA en host, puede ser insuficiente para cargas interactivas con prompts muy largos.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los receipts publicados.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-35B-A3B-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del formato Gauss8D: https://github.com/invram-labs/invram-gauss8d
- Benchmark agent-smoke-50: https://github.com/invram-labs/agent-smoke-50
- Runner invram-run: https://github.com/invram-labs/invram-run
- Contacto del autor: chris@cjworkspace.com
