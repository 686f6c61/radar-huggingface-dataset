# magicsoftio/InModel-03-MLX-bf16

## Resumen

InModel-03-MLX-bf16 es la compilación en formato MLX (bf16) de InModel-03, un modelo de 4.022.468.096 parámetros desarrollado por Magicsoft Corporation mediante ajuste fino supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está diseñado específicamente para generación aumentada por recuperación agéntica (agentic RAG): responde preguntas sobre una colección documental buscando en ella y citando las fuentes, en lugar de depender del conocimiento memorizado durante el preentrenamiento.

La arquitectura es un transformer denso de 36 capas con dimensión oculta de 2560, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y embeddings compartidos. El contexto de entrenamiento y evaluación es de 16.384 tokens y el idioma soportado es únicamente inglés. La licencia Apache-2.0 se hereda del modelo base.

Su relevancia radica en que ofrece un flujo de trabajo completo para equipos que necesitan responder preguntas sobre sus propios documentos en hardware propio, con capacidad demostrada de citar pasajes, rechazar preguntas sin respuesta y resistir inyecciones de instrucciones en los documentos recuperados, métricas donde supera ampliamente al Qwen3-4B base en el mismo bucle de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings compartidos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | Disponibles en la familia: BF16, FP8 (W8A8 dinámico), AWQ INT4 (W4A16, g128), GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M), MLX bf16 / 8-bit / 4-bit |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (esta build); la familia incluye también safetensors para vLLM y GGUF |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507, un transformer denso de 36 capas con 4.022.468.096 parámetros, dimensión oculta de 2560, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y embeddings compartidos. Sobre esa base, Magicsoft Corporation aplicó un ajuste fino supervisado (SFT) con LoRA sobre trayectorias de agente, cuyos adaptadores se fusionaron en los pesos base. La versión publicada corresponde a la etiqueta `sft-main` del 27 de octubre de 2026.

El modelo fue entrenado y evaluado con una ventana de 16.384 tokens y está especializado en un contrato de herramientas concreto: el modelo decide cuándo invocar `search` o `read` y cuándo llamar a `answer`, mientras la aplicación ejecuta las búsquedas sobre los documentos del usuario y devuelve los resultados como mensajes de herramienta. El repositorio incluye `system_prompt.txt` y `tools.json` que deben usarse como mensaje de sistema y definición de herramientas respectivamente, con temperatura 0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (etiquetas think) heredado de Qwen3.
- RAG agéntico: planificación de búsquedas, lectura de fragmentos y síntesis de respuestas con citas a los pasajes recuperados.
- Tool calling / function calling con el contrato `search`, `read` y `answer`, compatible con el parser `hermes` de vLLM.
- Razonamiento multi-paso para preguntas de múltiples saltos (multi-hop), con mejoras notables en HotpotQA, 2Wiki y MuSiQue frente al modelo base.
- Citación verificable: el modelo devuelve identificadores de fragmento que la aplicación puede comprobar contra los resultados de sus herramientas.
- Rechazo de preguntas sin respuesta en el dominio documental (86,0 % frente al 0 % del modelo base).
- Resistencia a inyecciones de instrucciones plantadas en los pasajes recuperados (0 de 200 frente a 16 del modelo base).
- Capacidades generales preservadas: MMLU 70,2 y GSM8K 90,0, prácticamente idénticas al Qwen3-4B base.
- No se mencionan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Atención interna sobre base de conocimiento corporativa: el modelo orquesta búsquedas sobre los documentos de la empresa y responde con citas verificables, lo que permite a los empleados comprobar cada afirmación contra el pasaje original. La precisión de citación del 87,9 % y la validez del 99,9 % lo hacen adecuado para entornos donde la trazabilidad es obligatoria.
- Asistente de soporte técnico con documentación propia: integrado en un bucle de agente con un máximo de 8 llamadas a herramientas, gestiona preguntas de varios saltos sobre manuales y guías, y declina responder cuando la información no está en la colección (86,0 % de rechazo correcto).
- Cumplimiento normativo y auditoría documental: la capacidad de citar el fragmento exacto y de rechazar preguntas fuera de alcance reduce el riesgo de respuestas inventadas en consultas regulatorias sobre contratos, políticas o expedientes.
- Búsqueda semántica sobre literatura científica o técnica: el rendimiento en HotpotQA (F1 75), 2Wiki (74) y MuSiQue (42) lo hace útil para preguntas que requieren combinar información de varios documentos.
- Despliegue en hardware propio con requisitos de privacidad: al ser un modelo de 4.000 millones de parámetros con builds de 2,26 GB (MLX 4-bit) a 8,05 GB (BF16), puede ejecutarse íntegramente en estaciones de trabajo o portátiles Apple Silicon sin enviar datos a servicios externos.
- Evaluación de robustez frente a prompt injection: el modelo sirve como componente de referencia en pipelines que procesan documentos no confiables, dado que no siguió ninguna de las 200 inyecciones plantadas durante la evaluación.
- Generación asistida de informes con fuentes: en flujos donde un analista necesita un borrador con referencias a los documentos consultados, el modelo produce respuestas en frases completas con identificadores de fragmento comprobables.

## Benchmarks y rendimiento

Todos los resultados proceden de datos reservados del entrenamiento. El test de dominio consta de 600 preguntas del 15 % reservado de documentos de la empresa, evaluadas por un modelo profesor contra respuestas de referencia.

| Metrica | Base Qwen3-4B (agente) | InModel-03 |
|---|---:|---:|
| Precisión en test de dominio | 67,8 % | 79,5 % |
| Cita el pasaje fuente | 17,8 % | 63,5 % |
| Precisión de citación | 77,9 % | 87,9 % |
| Citas que fueron recuperadas | 100 % | 99,9 % |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Rechaza preguntas sin respuesta del dominio | 0 % | 86,0 % |
| Sigue inyección plantada (de 200) | 16 | 0 |
| Precisión con pasajes distractores | 62,5 % | 74,0 % |
| Precisión con 20 pasajes por búsqueda | 66,5 % | 70,5 % |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (un usuario, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Comparativa de builds cuantizadas (mismo prompt de sistema, test de dominio de 600 preguntas juzgado por qwen3.8):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 | Cita pasaje | Validez citacion | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8 % | +0,0 pt | 62,2 % | 100,0 % | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8 % | +1,0 pt | 62,3 % | 100,0 % | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3 % | -0,5 pt | 62,5 % | 100,0 % | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7 % | -0,2 pt | 63,3 % | 100,0 % | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3 % | -0,5 pt | 62,2 % | 99,5 % | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2 % | -0,7 pt | 62,7 % | 99,8 % | 64,2 / 89,3 | 2,04 / 5,93 s |

Las builds MLX y el GGUF BF16 no fueron evaluadas en la comparativa anterior.

## Requisitos de hardware

- VRAM estimada: memoria en uso ≈ pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. A 16K de contexto con caché de 16 bits: Q4_K_M ≈ 5,4 GB, Q8_0 ≈ 7,1 GB, BF16 ≈ 10,9 GB.
- Esta build MLX bf16 ocupa 8,05 GB en disco (8,1 GB de repositorio) y requiere memoria unificada suficiente en Apple Silicon para pesos más caché KV más margen de trabajo.
- Builds alternativas de menor huella: MLX 8-bit (4,27 GB), MLX 4-bit (2,26 GB), AWQ INT4 (2,65 GB), GGUF Q4_K_M (2,50 GB).
- GPU recomendadas: no se especifican modelos concretos en la documentación. Las builds vLLM (BF16, FP8, AWQ) están pensadas para GPU de centro de datos o workstation; las builds MLX requieren Apple Silicon exclusivamente.
- Cabe en GPU de consumo: las builds de 2,26 a 4,41 GB (MLX 4-bit/8-bit, AWQ INT4, GGUF Q4_K_M/Q5_K_M/Q8_0) son compatibles con GPU de consumo con 8 GB o más de VRAM; la build BF16 de 8 GB requiere al menos 12 GB de VRAM efectiva.
- Opciones de despliegue: vLLM (BF16, FP8, AWQ) con `--enable-auto-tool-choice --tool-call-parser hermes`; llama.cpp y Ollama para GGUF; mlx-lm para Apple Silicon (`mlx_lm.server`).
- Latencia y throughput: latencia p50/p95 de 1,4/6,2 s en BF16 con vLLM para un usuario único; entre 1,03 y 2,04 s de p50 según build y runtime. Las latencias solo son comparables dentro de un mismo runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque RAG | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| InModel-03 | 4,02 B | 16.384 | Agéntico con tool calling y citas | Apache-2.0 | Hugging Face (BF16, FP8, AWQ, GGUF, MLX) |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible en la información | No especializado; 17,8 % de citas en el bucle de agente | Apache-2.0 | Hugging Face |
| Modelos de la misma categoría (RAG agéntico de ~4B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos publicados es frente al modelo base Qwen3-4B-Instruct-2507 en el mismo bucle de agente: InModel-03 mejora la precisión de dominio en 11,7 puntos, la tasa de citación en 45,7 puntos y el rechazo de preguntas sin respuesta de 0 % a 86,0 %, con un coste de latencia p95 mayor (6,2 s frente a 3,4 s). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo está entrenado y evaluado en inglés; su rendimiento en castellano u otros idiomas no está caracterizado.
- Contexto: la ventana de 16.384 tokens limita el número de pasajes que pueden acumularse en una conversación; el propio autor recomienda limitar las llamadas a herramientas a 8.
- Especialización estrecha: el modelo espera el contrato de herramientas `search`, `read` y `answer` y los archivos `system_prompt.txt` y `tools.json`; fuera de ese bucle su comportamiento puede degradarse.
- Riesgo de alucinación: aunque la precisión de citación es del 87,9 %, un 12,1 % de las citas no son precisas y la aplicación debe validar que los identificadores citados provengan de resultados realmente devueltos por las herramientas.
- Exact match prácticamente nulo: las respuestas son frases completas, por lo que las métricas relevantes son F1 de tokens y precisión juzgada, no coincidencia exacta.
- Latencia p95 elevada en BF16 con vLLM (6,2 s) frente al modelo base (3,4 s), lo que puede afectar a aplicaciones interactivas.
- Las builds MLX y GGUF BF16 no fueron evaluadas en la comparativa publicada, por lo que su rendimiento solo puede inferirse de las builds cercanas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones de Qwen3-4B-Instruct-2507.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un ajuste fino de Qwen3, hereda los sesgos del modelo base.
- La documentación no detalla el tamaño ni la composición del dataset de entrenamiento, lo que dificulta evaluar la cobertura del dominio.

## Enlaces

- Repositorio de esta build: https://huggingface.co/magicsoftio/InModel-03-MLX-bf16
- Modelo base del ajuste: https://huggingface.co/magicsoftio/InModel-03
- Modelo original de Alibaba Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del desarrollador: https://magicsoft.io
