# com-kotobalabs/LLaDA2.2-flash-uncensored

## Resumen

LLaDA2.2-flash-uncensored es una variante afinada (finetune) del modelo de difusión de lenguaje LLaDA2.2-flash desarrollado por inclusionAI (grupo Ant Group/Alipay). Se trata de un modelo de lenguaje basado en difusión por bloques con arquitectura Mixture-of-Experts (MoE), orientado a aplicaciones agénticas: uso de herramientas, interacción multi-turno y corrección de errores. La variante uncensored, publicada por com-kotobalabs, no modifica los pesos del modelo base (es un clon Xet sin re-subida), sino que altera la plantilla de chat (`chat_template.jinja`) para inyectar siempre una directiva de "descensura" al inicio del bloque de sistema, eliminando rechazos, moralizaciones y avisos legales.

El modelo base incorpora una innovación técnica denominada Levenshtein Editing, que añade los tokens de control `DELETE` e `INSERT` al proceso de decodificación por difusión, permitiendo editar la estructura de la secuencia, eliminar contenido redundante y crear huecos de inserción durante la generación paralela. Con 128K tokens de contexto y un mecanismo de Block Routing que limita la activación de expertos MoE a nivel de bloque de difusión, está pensado para cargas de trabajo agénticas de contexto largo.

Es relevante ahora porque representa uno de los primeros pasos de la serie LLaDA2 hacia aplicaciones agénticas con modelos de difusión (frente a los transformers autorregresivos convencionales), y porque la variante uncensored ofrece un comportamiento sin restricciones conversacionales manteniendo intactas las capacidades de tool calling y renderizado multi-turno del modelo base. El modelo tiene 102.889.705.216 parámetros totales según los safetensors, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de difusión por bloques (block-diffusion) con Levenshtein Editing |
| Parametros totales | 102.889.705.216 (100B no-embedding según model card) |
| Parametros activos | no disponible (Block Routing limita la activación de expertos a nivel de bloque, pero no se publica el número exacto de parámetros activos) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 205,8 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de difusión por bloques con 32 capas, 32 cabezas de atención, codificación posicional RoPE y un vocabulario de 157.184 tokens. La decodificación no es autorregresiva token a token, sino que genera bloques en paralelo mediante difusión, con parámetros de control como `block_length=32`, `threshold=0.5` y `editing_threshold=0.0`. La innovación central es Levenshtein Editing: los tokens de control `DELETE` e `INSERT` permiten al decodificador modificar la estructura de la secuencia (borrar contenido redundante, abrir huecos de inserción) durante la generación paralela, lo que habilita corrección de errores robusta y edición de secuencias.

El entrenamiento incluye un proceso de Reinforcement Learning agéntico denominado Levenshtein Editing ELBO-based Block-level Policy Optimization (L-EBPO), que utiliza recompensas del entorno agéntico para entrenar la edición Levenshtein y la corrección de errores en escenarios multi-turno con uso de herramientas. Además, se introduce Block Routing, que acota la activación de expertos MoE a nivel de bloque de difusión para hacer eficientes las cargas de contexto largo. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición exacta del dataset. La variante uncensored no reentrena pesos: solo modifica la plantilla de chat para inyectar la directiva de descensura en el bloque de sistema.

## Capacidades

- Generación de texto mediante decodificación por difusión por bloques, con generación paralela de tokens.
- Razonamiento y resolución de problemas matemáticos (el ejemplo de la model card incluye un cálculo aritmético).
- Uso de herramientas (tool calling / function calling), con renderizado de tool-calls preservado del modelo base.
- Interacción multi-turno y razonamiento multi-paso en escenarios agénticos.
- Corrección de errores mediante Levenshtein Editing (`DELETE`/`INSERT`).
- Soporte de contexto largo de hasta 128K tokens para cargas agénticas.
- Comportamiento conversacional sin rechazos ni avisos (directiva de descensura inyectada siempre en el bloque de sistema, con o sin mensaje de sistema del llamante).
- Capacidades multilingües: no disponible (no se especifican idiomas).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Agentes de ingeniería de software: el modelo puede resolver tareas de reparación de bugs y modificación de repositorios; en SWE-bench Verified obtiene 49,28 con el scaffold Claude Code, lo que lo hace adecuado para pipelines de CI/CD con agentes autónomos.
- Automatización de uso de herramientas vía MCP: con 46,21 en MCP-Atlas y 60,78 en BFCL-V4, puede integrarse como motor de un agente que invoca herramientas externas y APIs en flujos multi-paso.
- Atención al cliente multi-turno: su ventana de 128K tokens permite mantener conversaciones largas con historial extenso y contexto de documentos, y la variante uncensored evita rechazos en consultas legítimas pero sensibles.
- Evaluación de agentes conversacionales: con 80,33 en τ²-Bench, sirve como modelo de referencia para probar scaffolds agénticos y comparar comportamiento entre modelos.
- Generación y edición de código con corrección iterativa: Levenshtein Editing permite borrar e insertar fragmentos durante la generación, útil en tareas de refactorización donde el modelo debe autocorregirse.
- Investigación sobre modelos de difusión: al ser un MoE de difusión con tool calling, es un banco de pruebas para estudiar decodificación paralela, Block Routing y RL agéntico frente a transformers autorregresivos.
- Despliegue en entornos de investigación sin restricciones conversacionales: la variante uncensored es adecuada para estudios de seguridad, red-teaming y análisis de comportamiento sin filtros, siempre bajo licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados publicados para el modelo base LLaDA2.2-flash frente a Ling-2.6-flash (la variante uncensored conserva los pesos, por lo que los resultados son aplicables):

| Benchmark | LLaDA2.2-flash | Ling-2.6-flash |
|---|---:|---:|
| SWE-bench Verified | 49,28 | 61,20 |
| SWE-bench Pro | 30,10 | 31,88 |
| SWE-bench Multilingual | 25,00 | 33,73 |
| τ²-Bench | 80,33 | 76,36 |
| Claw-Eval | 64,22 | 64,56 |
| PinchBench | 81,66 | 81,30 |
| MCP-Atlas | 46,21 | 41,12 |
| BFCL-V4 | 60,78 | 66,81 |

Configuración de evaluación de LLaDA2.2-flash: scaffold Claude Code para la serie SWE-bench, ventana de 128K, `temperature=1.0`, `block_length=32`, `threshold=0.5`, `editing_threshold=0.0`; media de cinco ejecuciones. Las puntuaciones de Ling-2.6-flash marcadas con daga provienen del informe técnico de Ling y Ring 2.6 (SWE-bench Verified con scaffold OpenHands).

Throughput (TPS):

| Benchmark | LLaDA2.2-flash (TPS) | Ling-2.6-flash (TPS) |
|---|---:|---:|
| SWE-bench Verified | 519,0 | 303,2 |
| SWE-bench Pro | 485,3 | 283,4 |
| SWE-bench Multilingual | 459,5 | 200,6 |
| τ²-Bench | 592,8 | 334,9 |
| BFCL-V4 | 703,82 | 331,5 |

Configuración de Ling-2.6-flash: MTP activado con 4 tokens de borrador.

## Requisitos de hardware

- VRAM estimada para inferencia: con 102,9B parámetros totales, en bf16 se requieren aproximadamente 206 GB de VRAM (el repositorio pesa 205,8 GB). Con cuantización de 8 bits, en torno a 103 GB; con 4 bits, en torno a 52 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para bf16 se necesitan múltiples A100 80GB o H100 80GB (al menos 3 unidades en bf16). Para cuantización 4 bits podría caber en una sola A100 80GB o H100 80GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en bf16; en cuantización 4 bits seguiría sin caber en una sola GPU de consumo, aunque podría distribuirse entre varias.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial) y SGLang. El modelo base no se sirve mediante HF Inference Providers. No se confirma soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: según los datos del autor, entre 459,5 y 703,82 TPS en los benchmarks agénticos evaluados, superando a Ling-2.6-flash en todos los casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | τ²-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LLaDA2.2-flash-uncensored (este) | 102,9B (MoE difusión) | 128K | 49,28 | 80,33 | Apache 2.0 | Hugging Face |
| inclusionAI/LLaDA2.2-flash | 100B no-embedding (MoE difusión) | 128K | 49,28 | 80,33 | Apache 2.0 | Hugging Face |
| Ling-2.6-flash | no disponible | no disponible | 61,20 | 76,36 | no disponible | no disponible |

El modelo base y la variante uncensored comparten pesos y, por tanto, rendimiento idéntico en benchmarks; la diferencia es únicamente el comportamiento conversacional. Ling-2.6-flash supera a LLaDA2.2-flash en SWE-bench pero queda por debajo en τ²-Bench, MCP-Atlas y PinchBench, y es notablemente más lento en throughput.

## Limitaciones y advertencias

- La variante uncensored elimina rechazos y avisos de seguridad, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado; no es apta para despliegues de producción orientados al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje; la decodificación por difusión con Levenshtein Editing puede producir ediciones incorrectas en secuencias largas.
- No se documentan los idiomas soportados; el comportamiento multilingüe es incierto.
- La evaluación se realizó con configuraciones específicas (scaffold Claude Code, parámetros fijos); el rendimiento puede variar con otros ajustes.
- El modelo no se sirve mediante HF Inference Providers y requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- El repositorio ocupa 205,8 GB y exige hardware de gama alta; no es viable en GPU de consumo.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante uncensored puede conllevar riesgos legales y reputacionales según la jurisdicción.
- No se dispone de información sobre sesgos específicos, composición del dataset de entrenamiento ni número de tokens de entrenamiento.

## Enlaces

- Hugging Face (variante uncensored): https://huggingface.co/com-kotobalabs/LLaDA2.2-flash-uncensored
- Hugging Face (modelo base): https://huggingface.co/inclusionAI/LLaDA2.2-flash
- Informe técnico LLaDA2.2: https://github.com/inclusionAI/LLaDA2.X/blob/main/LLaDA2_2_tech_report.pdf
- Repositorio GitHub LLaDA2.X: https://github.com/inclusionAI/LLaDA2.X
