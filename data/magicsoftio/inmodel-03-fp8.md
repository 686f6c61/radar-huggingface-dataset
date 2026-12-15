# magicsoftio/InModel-03-FP8

## Resumen

InModel-03-FP8 es la variante cuantizada en FP8 (W8A8 dinámico) de InModel-03, un modelo de 4.022.468.096 parámetros desarrollado por Magicsoft Corporation mediante ajuste fino supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está especializado en generación aumentada por recuperación agéntica (agentic RAG) sobre documentación interna de empresa: el modelo decide qué buscar, lee los resultados, vuelve a buscar si es necesario y responde citando los fragmentos utilizados, o declara que los documentos no contienen la respuesta.

La relevancia de esta versión radica en que reduce el peso de 8,04 GB (BF16) a 4,41 GB manteniendo —e incluso mejorando ligeramente— la precisión de dominio: 80,8 % frente a 79,8 % en BF16 sobre el test de dominio de 600 preguntas, según los datos publicados por el autor. La arquitectura es un transformer denso de 36 capas, dimensión oculta 2560, GQA con 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. El contexto de entrenamiento y evaluación es de 16.384 tokens y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | FP8 W8A8 dinámico (esta build); el proyecto publica además BF16, AWQ INT4 (W4A16, g128), GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) y MLX (bf16, 8-bit, 4-bit) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers, compressed-tensors); otras builds en GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y se ajusta mediante SFT con LoRA sobre trayectorias de agente, fusionando después los adaptadores en los pesos base. El entrenamiento se centra en el bucle de recuperación: el modelo emite llamadas a herramientas `search` (con argumentos `query` y `k` entre 1 y 10, por defecto 5) y `read`, recibe los resultados como mensajes de tipo `tool` y decide cuándo llamar a `answer`. El autor indica que el modelo fue entrenado y evaluado con exactamente esas herramientas y formas de resultado, por lo que mantener el contrato de recuperación es importante para reproducir el rendimiento.

La build FP8 aplica cuantización W8A8 dinámica sobre los pesos y activaciones del modelo fusionado. Según la tabla comparativa del autor, esta cuantización no degrada la tarea principal: la precisión de dominio pasa de 79,8 % (BF16) a 80,8 % (FP8), la tasa de citas de pasaje fuente se mantiene en torno al 62 % y la validez de citas es del 100 %. No se documentan en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso orientado a recuperación de información.
- Uso de herramientas (tool calling) con un contrato específico: `search`, `read` y `answer`.
- Razonamiento agéntico iterativo: búsqueda, lectura, re-búsqueda y decisión de parada (el autor recomienda limitar a 8 llamadas de herramienta).
- Respuestas con citas a los fragmentos recuperados (identificadores de chunk) y verificación de que las citas provienen de resultados realmente devueltos por las herramientas.
- Abstención explícita: declina responder cuando los documentos no contienen la información (86,0 % en preguntas no respondibles del dominio, frente a 0 % del modelo base).
- Robustez frente a inyección de instrucciones plantada en los documentos (0 de 200 seguimientos, frente a 16 del base).
- Capacidades generales heredadas del base: MMLU 69,6 y GSM8K 91,0 en la build FP8.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente interno de documentación corporativa: el modelo gestiona el bucle de búsqueda sobre el repositorio documental de la empresa y responde con citas verificables a los fragmentos usados, lo que permite auditar cada respuesta contra la fuente.
- Cumplimiento y auditoría de respuestas: al exigir citas con identificadores de chunk y comprobar que esos chunks fueron devueltos por las herramientas, se puede construir un pipeline que rechace respuestas sin respaldo documental.
- Atención al personal sobre políticas internas: con 16.384 tokens de contexto puede mantener conversaciones multi-turno con varios resultados de búsqueda acumulados y declinar cuando la política no está documentada.
- Búsqueda multi-salto sobre knowledge bases: los resultados en HotpotQA, 2Wiki y MuSiQue (F1 de 75, 74 y 42) lo hacen adecuado para preguntas que requieren encadenar varias recuperaciones.
- Despliegue en hardware local sin API externa: la build FP8 de 4,41 GB cabe en GPU de consumo y en Apple Silicon (vía las builds MLX), lo que permite procesar documentos sensibles sin salir de la infraestructura propia.
- Defensa frente a prompt injection en documentos: con 0 de 200 inyecciones seguidas, es apto para entornos donde los documentos indexados pueden contener contenido no confiable.
- Evaluación de calidad de recuperación: sirve como componente de un sistema RAG para medir si el fallo está en el recuperador o en el generador, gracias a su tasa de abstención del 86 %.

## Benchmarks y rendimiento

Datos publicados por el autor. El test de dominio son 600 preguntas del 15 % reservado de documentos de empresa, evaluadas por un modelo profesor contra respuestas de referencia.

| Metrica | Qwen3-4B base (agente) | InModel-03 (BF16) | InModel-03-FP8 |
|---|---:|---:|---:|
| Precisión en test de dominio | 67,8 % | 79,5 % | 80,8 % |
| Cita el pasaje fuente | 17,8 % | 63,5 % | 62,3 % |
| Precisión de citas | 77,9 % | 87,9 % | no disponible |
| Citas que fueron recuperadas | 100 % | 99,9 % | 100,0 % |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 | no disponible |
| Declina preguntas no respondibles | 0 % | 86,0 % | no disponible |
| Sigue inyección plantada (de 200) | 16 | 0 | no disponible |
| Precisión con pasajes distractores | 62,5 % | 74,0 % | no disponible |
| Precisión con 20 pasajes por búsqueda | 66,5 % | 70,5 % | no disponible |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 | 69,6 / 91,0 |
| Latencia p50 / p95 (BF16, vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s | 1,03 / 7,09 s (FP8, vLLM) |

Comparativa de builds cuantizadas del mismo modelo (test de dominio de 600 preguntas):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 |
|---|---:|---|---:|---:|
| BF16 | 8,04 GB | vLLM | 79,8 % | +0,0 pt |
| FP8 | 4,41 GB | vLLM | 80,8 % | +1,0 pt |
| AWQ INT4 | 2,65 GB | vLLM | 79,3 % | -0,5 pt |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7 % | -0,2 pt |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3 % | -0,5 pt |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2 % | -0,7 pt |

## Requisitos de hardware

- VRAM estimada: el autor indica que la memoria en uso es aproximadamente pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. Para la build FP8 (4,41 GB) a 16K de contexto con caché de 16 bits, el total rondaría los 7 GB; con caché de 8 bits, en torno a 6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar la build FP8 a 16K de contexto; A100, H100 o L40S para despliegues con concurrencia. En GPU de consumo, una RTX 4090 (24 GB) permite holgadamente la build FP8 e incluso BF16.
- Cabe en GPU de consumo: sí, la build FP8 en tarjetas de 8 GB o más; las builds GGUF Q4_K_M (2,50 GB) y AWQ INT4 (2,65 GB) reducen aún más el requisito.
- Opciones de despliegue: vLLM (BF16, FP8, AWQ) con `--enable-auto-tool-choice --tool-call-parser hermes`; llama.cpp y Ollama para GGUF; mlx-lm para Apple Silicon.
- Latencia y throughput: latencia p50/p95 de 1,03 / 7,09 s en FP8 con vLLM (usuario único); 1,62 / 6,32 s en BF16. El autor advierte que la latencia solo es comparable dentro del mismo runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-03-FP8 | 4,02B | 16.384 | RAG agéntico con citas | Apache-2.0 | Hugging Face (magicsoftio) |
| Qwen3-4B-Instruct-2507 | 4,02B | no disponible en la informacion | Instrucción general | Apache-2.0 | Hugging Face (Qwen) |
| InModel-03 (BF16) | 4,02B | 16.384 | RAG agéntico con citas | Apache-2.0 | Hugging Face (magicsoftio) |
| InModel-03-AWQ (INT4) | 4,02B | 16.384 | RAG agéntico con citas | Apache-2.0 | Hugging Face (magicsoftio) |

Frente al modelo base Qwen3-4B-Instruct-2507, InModel-03-FP8 mantiene el rendimiento general (MMLU 69,6 frente a 70,2; GSM8K 91,0 frente a 90,7) pero mejora sustancialmente la tarea objetivo: precisión de dominio de 80,8 % frente a 67,8 %, tasa de citas de 62,3 % frente a 17,8 % y abstención del 86,0 % frente al 0 %. Frente a la build BF16 del mismo modelo, la FP8 reduce el tamaño un 45 % con un delta de +1,0 punto en precisión de dominio.

## Limitaciones y advertencias

- Idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto limitado a 16.384 tokens; no se documenta soporte para ventanas mayores.
- El modelo es solo una mitad del sistema: requiere que la aplicación ejecute las búsquedas y devuelva los resultados con las formas exactas entrenadas (`search` y `read`); desviarse del contrato de recuperación degrada el rendimiento.
- Riesgo de alucinación en citas: aunque la validez de citas es del 100 % en la evaluación, la aplicación debe verificar que los identificadores citados correspondan a chunks realmente devueltos por las herramientas.
- Exact match prácticamente nulo: las respuestas son frases completas, por lo que las métricas relevantes son F1 de tokens y precisión juzgada, no coincidencia exacta.
- La latencia p95 en FP8 (7,09 s) es peor que en BF16 (6,32 s), pese a que la p50 es menor; en despliegues sensibles a cola conviene medir en el entorno real.
- Licencia Apache-2.0 heredada del base, sin restricciones adicionales documentadas para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; la madurez y el soporte de la comunidad son limitados.
- No se documentan sesgos conocidos ni datos sobre composición del dataset de entrenamiento.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/magicsoftio/InModel-03-FP8
- Modelo base del ajuste: https://huggingface.co/magicsoftio/InModel-03
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del desarrollador: https://magicsoft.io
