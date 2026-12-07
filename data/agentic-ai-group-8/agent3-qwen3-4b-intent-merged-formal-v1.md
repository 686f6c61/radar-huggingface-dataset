# Agentic-AI-Group-8/agent3-qwen3-4b-intent-merged-formal-v1

## Resumen

Accord Agent 3 · Formal v1 es un modelo de lenguaje causal derivado de Qwen3-4B-Instruct-2507, especializado en la clasificación de intenciones dentro de flujos de trabajo de custodia por hitos (milestone escrow). Lo desarrolla el colectivo Agentic-AI-Group-8 y se distribuye como un checkpoint BF16 autónomo que incluye pesos completos y tokenizador, listo para cargarse directamente con Transformers. El modelo base aporta una arquitectura transformer densa de 4.022 millones de parámetros con ventana de contexto nativa de 262.144 tokens.

El modelo resuelve un problema acotado: interpretar solicitudes de usuario en lenguaje natural (a menudo indirectas, con erratas o referencias ambiguas a hitos) y mapearlas a una intención estructurada con identificador de hito y acción esperada. Para ello se aplicó un ajuste QLoRA supervisado sobre el checkpoint original y posteriormente se fusionaron los deltas en los pesos base mediante la fórmula `W + (32/16) * B @ A` en float32, con conversión a BF16, sobre 252 proyecciones de atención y MLP.

Su relevancia actual reside en que demuestra un flujo completo de especialización de un modelo pequeño (4B) para una tarea de clasificación conversacional con datos escasos (500 ejemplos de entrenamiento), evaluación rigurosa con conjuntos congelados y trazabilidad de hashes en la fusión. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 declara contexto nativo largo, pero la cifra exacta no se detalla) |
| Tipos de cuantizacion | BF16 en el repositorio; el entrenamiento uso base 4-bit NF4 con computo BF16; la evaluacion original uso base 4-bit MLX |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10 shards, 398 tensores indexados) |
| Tamano del repositorio | 8.1 GB |
| Libreria | transformers (torch, transformers==4.57.6, accelerate) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso heredado de Qwen3-4B-Instruct-2507, sin modificaciones estructurales: la especialización se introduce exclusivamente mediante la fusión de un adaptador LoRA. El entrenamiento partió del checkpoint original y empleó QLoRA supervisado sobre una única RTX 3090, con base cuantizada en 4-bit NF4, cómputo BF16, rango 16, alpha 32 y dropout 0.05. Se usó AdamW con tasa 1e-4 durante tres épocas y 375 actualizaciones, calculando la pérdida solo sobre los tokens del asistente. El adaptador de la época tres, con la menor pérdida media de validación (0.0053), aportó los deltas fusionados.

Los datos de entrenamiento se construyeron a partir de 244 situaciones semilla: 178 procedentes de 85 páginas públicas de foros o ayuda y 66 generadas. Las solicitudes se reescribieron contra 12 contratos de desarrollo con estados variados de financiación, pago y revisión, incluyendo peticiones indirectas, erratas y referencias a hitos por número, título o expresión "next". Un profesor separado validó 1.283 de 1.328 candidatos elegibles; se filtraron desacuerdos y se cribaron coincidencias exactas, cercanas y paráfrasis entre idiomas. Los splits finales contienen 500 solicitudes de entrenamiento y 50 de validación, de las cuales 447 y 44 son en inglés respectivamente, repartiéndose el resto entre español y chino. La fusión se verificó contra hashes registrados del checkpoint base (commit cdbee75) y del adaptador (commit 6a6d849, SHA-256 `41e7e51291d2c3de28594edbe860bd55f6644827dc78dcef2d4ff67d2b4f3d50`).

## Capacidades

- Clasificación de intenciones en solicitudes de custodia por hitos: devuelve un objeto JSON con `kind`, `milestoneId` y `language`.
- Interpretación de lenguaje natural indirecto, con erratas y referencias ambiguas a hitos (por número, título o "next").
- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-4B-Instruct.
- Soporte multilingüe en inglés, español y chino, con entrenamiento específico en los tres idiomas.
- Razonamiento de varios pasos para resolver la intención subyacente antes de emitir la clasificación.
- Capacidad de seguir un esquema de salida restringido (schema-constrained decoding) cuando se configura en inferencia.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Clasificación de solicitudes en plataformas de escrow: el modelo recibe el mensaje del usuario y devuelve la intención estructurada con el hito afectado, permitiendo enrutar automáticamente la petición al flujo de aprobación, pago o revisión correspondiente.
- Enrutamiento de atención al cliente en productos financieros: al interpretar peticiones indirectas ("I'd like to deal with that payment") y mapearlas a una acción concreta, reduce la necesidad de árboles de decisión manuales.
- Preprocesado en pipelines de agentes: actúa como clasificador previo que transforma lenguaje natural en JSON consumible por un orquestador, antes de invocar herramientas o contratos inteligentes.
- Soporte multilingüe en mercados hispanohablantes y chinos: al estar entrenado en en/es/zh, puede desplegarse en una misma infraestructura para usuarios de las tres lenguas sin modelos separados.
- Validación de intenciones en sistemas de contratos inteligentes: la salida estructurada permite comprobar reglas de negocio (estado del hito, permisos) antes de ejecutar cualquier transacción, con el propietario de la cartera como autorizador final.
- Prototipado rápido de clasificadores de dominio: al ser un checkpoint BF16 autónomo de 4B con licencia Apache 2.0, un equipo puede cargarlo con Transformers y evaluar su comportamiento en su propio conjunto de solicitudes antes de invertir en un ajuste mayor.
- Filtrado y moderación de peticiones ambiguas: la evaluación detectó casos en los que el modelo propone una acción cuando la solicitud requería aclaración, lo que permite usar la confianza de la salida para derivar a revisión humana.

## Benchmarks y rendimiento

Resultados sobre el mismo conjunto de 152 solicitudes, medidos con el adaptador formal sobre base 4-bit MLX y decodificación restringida por esquema. La puntuación del clasificador comprueba la intención y el identificador de hito en peticiones de acción; un plan final correcto coincide con el estado, la acción y el identificador esperados tras aplicar las reglas de la aplicación.

| Conjunto de evaluacion | Base Qwen plan final | LoRA formal plan final | GPT-5.6-luna alojado plan final | Clasificador LoRA formal |
|---|---:|---:|---:|---:|
| Original (32) | 29/32 (90,6%) | 32/32 (100%) | 32/32 (100%) | 32/32 (100%) |
| Sintetico congelado (80) | 71/80 (88,8%) | 78/80 (97,5%) | 80/80 (100%) | 74/80 (92,5%) |
| Ciego independiente (40) | 34/40 (85,0%) | 35/40 (87,5%) | 39/40 (97,5%) | 31/40 (77,5%) |

El conjunto original contiene 32 casos de regresión; cuatro contratos se reservaron del entrenamiento tanto para el test sintético congelado (20 solicitudes por contrato) como para el conjunto ciego de autoría independiente (10 por contrato). Ambos conjuntos se congelaron antes del entrenamiento formal. El resultado verificado por separado para el checkpoint BF16 fusionado es un único ejemplo de validación cargado directamente; el resto de cifras describen el montaje de inferencia con adaptador y base 4-bit.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización 4-bit (NF4/GPTQ/AWQ): en torno a 3-4 GB para pesos, más overhead; viable en GPUs de 8 GB.
- GPU recomendadas: RTX 3090 (usada en el entrenamiento con QLoRA), RTX 4090, A100 y H100 para mayor throughput; cualquier GPU con al menos 8 GB para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y tarjetas de 8 GB o más con cuantización.
- Opciones de despliegue: Transformers (versión fijada 4.57.6 con torch y accelerate), text-generation-inference (el repo declara compatibilidad con endpoints), y en principio llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su publicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Accord Agent 3 · Formal v1 (este) | 4,02B | no disponible | 97,5% sintético / 87,5% ciego | Apache 2.0 | Hugging Face, pesos BF16 |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 88,8% sintético / 85,0% ciego | Apache 2.0 | Hugging Face |
| GPT-5.6-luna (alojado) | no disponible | no disponible | 100% sintético / 97,5% ciego | propietaria | solo API alojada |

La comparación se limita a los modelos evaluados en el mismo protocolo. El modelo base sin ajustar queda por debajo del adaptador en el conjunto sintético y ligeramente por debajo en el ciego; el modelo alojado propietario supera a ambos, a costa de no ser desplegable localmente ni auditable. No se dispone de datos de otros clasificadores de intenciones de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (clasificación de solicitudes de escrow por hitos); su rendimiento fuera de ese dominio no está evaluado.
- En el conjunto ciego independiente, el clasificador LoRA formal obtiene un 77,5%, por debajo del plan final del mismo adaptador (87,5%), lo que indica sensibilidad al formato de salida y al esquema de decodificación.
- Se detectó al menos un caso ciego inseguro: ante "I'd like to deal with that payment", el adaptador propuso aprobar el hito 2 cuando la solicitud requería aclaración. Los 152 casos evaluados son simulados; la autorización de transacciones reales recae en el propietario de la cartera.
- Riesgo de alucinación en la identificación del hito o de la acción cuando la petición es ambigua; se recomienda validación por reglas y revisión humana en acciones irreversibles.
- Sesgos no documentados: la información disponible no detalla análisis de sesgos por género, origen o registro lingüístico.
- Cobertura idiomática desigual: 447 de las 500 solicitudes de entrenamiento son en inglés y 44 de las 50 de validación; el español y el chino cuentan con pocos ejemplos, lo que puede degradar su precisión relativa.
- El conjunto de evaluación es pequeño (152 solicitudes, 40 en el ciego), por lo que las diferencias porcentuales tienen intervalos de confianza amplios.
- Las cifras de benchmark corresponden al adaptador sobre base 4-bit con decodificación restringida, no al checkpoint BF16 fusionado; solo se verificó un ejemplo de validación en este último.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 conserva sus propios términos, que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-merged-formal-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Checkpoint base fijado (commit cdbee75): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Adaptador formal v1: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1
- Adaptador fijado (commit 6a6d849): https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1/tree/6a6d849c8b93ba6a6c9299e41c351430c8c4b5dd
- Registro de entrenamiento del adaptador: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1/blob/main/training.json
- Dataset privado de la organización: https://huggingface.co/datasets/Agentic-AI-Group-8/agent3-milestone-intent-formal-v1
- Informe de evaluación y protocolo: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/experiments/agent3-formal-v1/summary.md
