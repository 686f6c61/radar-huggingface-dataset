# Harsha001/Hy4-flash-ROCmFPX

## Resumen

Hy4-flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Tencent, con 220.000 millones de parámetros totales y 12.000 millones activos por token. Esta ficha describe la variante **Hy4-flash-ROCmFPX**, una colección de cuantizaciones GGUF creadas por el usuario Harsha001 mediante sus formatos propietarios ROCmFPX y ROCmIQ, específicamente dimensionadas para GPUs AMD con memoria unificada (Strix Halo, Strix Point y Ryzen AI 300).

El problema que resuelve esta publicación es la imposibilidad de ejecutar un modelo de 220B en hardware de consumo con memoria unificada limitada. Mediante cuantizaciones de muy bajo bit (1,56 y 2,06 bits en los expertos), eliminación selectiva de expertos guiada por la puntuación REAP y lectura por filas de la tabla Engram desde SSD, el autor consigue que el modelo quepa en máquinas de 32, 64, 96 y 128 GB de memoria unificada.

La relevancia actual radica en que demuestra una vía práctica para inferencia local de modelos de gran escala en hardware AMD integrado, con cuantizaciones calibradas específicamente sobre texto agéntico (llamadas a herramientas, código, shell y bases de datos) en lugar de texto genérico, lo que las orienta a flujos de agentes y tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (`hy_v4_flash`), 42 capas, 512 expertos con enrutamiento top-16 |
| Parámetros totales | 165.519.624.724 (safetensors); 220B según model card, de los cuales 64B corresponden a la tabla Engram |
| Parámetros activos | 12B por token |
| Longitud de contexto | Hasta 16.384 tokens en el ejemplo de ejecución documentado; máximo nativo no disponible |
| Tipos de cuantización | IQ1_S_ROCMIQ-E328 (1,56 bit expertos gate/up, 2,06 bit down), IQ2_XXS_ROCMIQ (2,06 bit), Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST, Q8_0_ROCMFPX; tabla Engram en Q4_0 |
| Idiomas soportados | No disponible (la model card indica "English first" para el calibrado de las cuantizaciones) |
| Licencia | `tencent-hy-license` (etiquetada como `other`) |
| Formato de pesos | GGUF dividido en partes de hasta 45 GB |

## Arquitectura y entrenamiento

Hy4-flash es un transformer MoE de 42 capas con 512 expertos por capa y enrutamiento top-16, 220B parámetros totales y 12B activos. Incluye un componente singular denominado Engram: una tabla de búsqueda de 64B parámetros que se consulta por filas (una fila por token) y que, en estas cuantizaciones, reside en SSD o CPU sin consumir memoria de GPU. La model card también menciona un codificador de visión y un drafter DFly2 (decodificación especulativa) que **no** están incluidos en esta publicación, que es solo texto.

El entrenamiento original de Tencent no se detalla en la información disponible. Lo que sí se documenta es el proceso de cuantización: matriz de importancia (imatrix) construida a partir de texto agéntico real (ejecuciones de agentes de código, llamadas a herramientas, function calling, tareas de shell y bases de datos) renderizado con la plantilla de chat del propio modelo e incluyendo los esquemas de herramientas. Para la variante de 32 GB se eliminaron los expertos menos usados por capa según la puntuación REAP (activación de experto ponderada por el router), conservando 328 de 512 expertos por capa, lo que representa el 80,4 % del peso de enrutamiento. Las cuantizaciones emplean escalas tensoriales ROCmFPX y los formatos ROCmIQ (cuantización por codebook con escala por tensor, sin las grandes rejillas de búsqueda de los tipos IQ estándar). Los archivos nuevos usan la configuración de Tencent del 26 de noviembre de 2026.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Llamada a herramientas y function calling, con calibrado específico sobre esquemas de herramientas.
- Flujos agénticos multi-paso: el autor calibra las cuantizaciones sobre ejecuciones de agentes de código, shell y bases de datos.
- Generación de código en contextos de agente.
- Modo de razonamiento configurable mediante `reasoning_effort` (el ejemplo usa `no_think`).
- Capacidades multilingües: no disponible en detalle; el calibrado prioriza inglés.
- Visión: no incluida en esta publicación (el codificador de visión del modelo base no está presente).
- Decodificación especulativa: el drafter DFly2 del modelo base no está incluido.

## Casos de uso

- Agentes de código locales: el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas en una estación de trabajo AMD con 64 GB de memoria unificada, usando la cuantización IQ2_XXS_ROCMIQ, adecuada porque su imatrix se construyó sobre ejecuciones reales de agentes de código.
- Asistente de shell y automatización de sistemas: con soporte de tool calling calibrado sobre tareas de shell, puede integrarse en scripts que traduzcan lenguaje natural a comandos y los validen antes de ejecutar.
- Consultas a bases de datos en lenguaje natural: la calibración incluye tareas de bases de datos, por lo que es adecuado para generar SQL y encadenar llamadas a herramientas de consulta.
- Asistencia en portátiles y mini-PC con Ryzen AI 300: la variante IQ1_S_ROCMIQ-E328 (25,81 GB) permite ejecutar un modelo de 220B en máquinas de 32 GB, habilitando asistentes locales sin conexión.
- Procesamiento por lotes de conversaciones largas: con 16.384 tokens de contexto en el ejemplo documentado, sirve para resumir o transformar documentos y transcripciones en local.
- Desarrollo y evaluación de pipelines agénticos: al ser una cuantización de bajo bit, permite probar arquitecturas de agentes con un modelo grande en hardware modesto antes de escalar a infraestructura mayor.
- Experimentación con cuantizaciones extremas: útil para investigadores que estudien la degradación de calidad a 1,56-2,06 bits con métricas publicadas de divergencia KL y perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de las cuantizaciones frente a su propio Q8_0 del mismo modelo, sobre chats agénticos reservados (solo tokens del asistente):

| Cuantización | Divergencia KL | Mismo token top-1 | Perplejidad |
|---|---|---|---|
| IQ2_XXS_ROCMIQ (64 GB) | 0,10291 | 94,50 % | 1,7852 |
| IQ1_S_ROCMIQ-E328 (32 GB) | 0,18494 | 92,02 % | 1,7495 |
| IQ1_S_ROCMIQ-E360 (no publicada) | 0,18969 | 91,25 % | 1,8034 |

El autor advierte que el propio Q8_0 no es idéntico al modelo BF16 original, ya que Hy4-flash es sensible al redondeo. La variante de 32 GB es claramente inferior a la de 64 GB porque debe descartar expertos.

## Requisitos de hardware

- Memoria requerida por variante (todo excepto la tabla Engram y el embedding de tokens, que se leen por filas):
  - IQ1_S_ROCMIQ-E328: 25,81 GB, para máquinas de 32 GB.
  - IQ2_XXS_ROCMIQ: 45,33 GB, para máquinas de 64 GB y 96 GB.
  - Q4_0_STRIX: 84,7 GiB más 33 GiB de tabla Engram en SSD/CPU, para 128 GB.
  - Q4_0_STRIXFAST: 80,4 GiB más 33 GiB de tabla Engram, para 128 GB (opción rápida).
- GPUs objetivo: AMD Strix Halo, Strix Point, Ryzen AI 300 y otras GPUs AMD con memoria unificada; el backend documentado es Vulkan o ROCm/HIP mediante el fork ROCmFPX de llama.cpp.
- GPU de consumo: sí, en equipos AMD con memoria unificada de 32 GB o más; no se documenta soporte para GPUs NVIDIA en esta publicación.
- Despliegue: llama.cpp (fork ROCmFPX, arquitectura `hy_v4_flash`), con `llama-server`, `-ngl 99`, `-lm mmap`, `-ot "per_layer_token_embd=CPU"` y `--jinja`. vLLM, Ollama y TGI no están documentados.
- Latencia y throughput: no disponibles; el autor solicita a los usuarios que reporten `llama-bench` pp512/tg128 en la pestaña de discusiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-ROCmFPX (esta ficha) | 220B (165,5B en safetensors) | 12B | 16.384 en ejemplo | tencent-hy-license | GGUF para AMD, fork llama.cpp |
| tencent/Hy4-flash (base) | 220B | 12B | No disponible | tencent-hy-license | Pesos originales, incluye visión y DFly2 |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Las cuantizaciones de 1,56 y 2,06 bits degradan la calidad de forma medible: divergencia KL de 0,18 y 0,10 respectivamente frente al Q8_0 del autor.
- La variante de 32 GB elimina 184 de 512 expertos por capa y es "claramente más débil" según el autor; solo debe usarse cuando no quepa otra.
- El calibrado está orientado a texto agéntico e inglés; el rendimiento en redacción general y en otros idiomas puede ser inferior al esperado.
- Esta publicación es solo texto: no incluye visión ni decodificación especulativa DFly2.
- Requiere un fork específico de llama.cpp (ROCmFPX); no funciona con llama.cpp upstream ni con vLLM/Ollama sin adaptación.
- La tabla Engram debe residir en SSD o CPU; un almacenamiento lento penalizará la latencia por búsqueda de filas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de lenguaje en producción.
- Licencia `tencent-hy-license`: es necesario revisar sus términos antes de cualquier uso comercial; la model card no detalla restricciones.
- El autor advierte que Hy4-flash es sensible al redondeo numérico, por lo que incluso Q8_0 difiere del BF16 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Discusiones y feedback: https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX/discussions
