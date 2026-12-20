# EryriLabs/porthor-guard-4x3b

## Resumen

Porthor Guard 4x3B es un modelo de moderación de contenido y extracción de PII desarrollado por EryriLabs, construido como un MoE de cuatro expertos sobre una base Mistral 3 de 3B parámetros. Cada experto proviene de un checkpoint especializado distinto (Shieldstral-1.0-3B para moderación general, Ministral-3B-PII-Preview para detección de PII, Ministral-3-3B-Reasoning-2512 para razonamiento de políticas y casos límite, y Ministral-3-3B-Instruct-2512 para salida estructurada en JSON). El router selecciona los dos expertos más adecuados por token y por capa.

El modelo almacena 10,05 B de parámetros pero solo activa 5,64 B en texto, y se distribuye como un único archivo GGUF de aproximadamente 6,16 GB (Q4_K_M) que funciona en llama.cpp estándar sin parches ni hooks de runtime. Ofrece clasificación binaria de daño, moderación consciente del exceso de rechazo y extracción de entidades PII desde un mismo checkpoint, con ventana de contexto de 32k tokens.

Su relevancia radica en combinar tres tareas de seguridad (moderación, PII y razonamiento de políticas) en un solo modelo compacto desplegable en hardware de consumo, con licencia Apache-2.0 que permite uso comercial. El entrenamiento se limitó a 26 puertas de router (319.488 valores) y una LoRA de 9,4 M de valores sobre las proyecciones de atención; el resto de pesos se copió byte a byte de los checkpoints originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3, 26 capas, MoE con 4 expertos y enrutamiento top-2 |
| Parametros totales | 10,05 B en texto (10,47 B incluyendo torre de visión); 10.054.228.992 según metadatos del Hub |
| Parametros activos | 5,64 B en texto (6,06 B con torre de visión) |
| Longitud de contexto | 32k (YaRN; temperature_scale 0.100, yarn_log_multiplier 1.0, key_length 128) |
| Tipos de cuantizacion | Q8_0 (8,50 BPW), Q6_K (6,56 BPW), Q5_K_M (5,70 BPW), Q4_K_M (4,89 BPW), Q3_K_M (3,93 BPW) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio |

## Arquitectura y entrenamiento

Porthor es un transformer Mistral 3 de 26 capas con cuatro bloques feed-forward por capa (MoE). Todos los expertos comparten el mismo cuerpo: atención, normalizaciones y embeddings. En cada capa, el router puntúa el token actual contra los cuatro expertos, retiene los dos mejores, renormaliza sus pesos y ejecuta solo esos dos bloques FFN. Los expertos provienen de: Shieldstral-1.0-3B (moderación general, FFN intacto), Ministral-3B-PII-Preview de OpenMed (detección y extracción de PII), Ministral-3-3B-Reasoning-2512 (razonamiento de políticas, casos límite, prompts tipo jailbreak) y Ministral-3-3B-Instruct-2512 (salida estructurada en JSON).

El entrenamiento se restringió a dos componentes: las 26 puertas del router (319.488 valores, almacenadas en f32 en todos los archivos GGUF, nunca cuantizadas) y una LoRA de 9,4 M de valores sobre las proyecciones de atención. El resto de pesos se copió de los checkpoints upstream y se verificó byte a byte tras cada paso. La torre de visión y el proyector se conservan byte a byte, pero no se publica mmproj ni se ha pasado ninguna imagen por el modelo, por lo que en la práctica es solo texto. El router actúa como clasificador de taxonomía de moderación: elegir experto equivale a clasificar el tipo de contenido.

## Capacidades

- Clasificación binaria de daño (harm classification) mediante logprobs.
- Moderación consciente del exceso de rechazo (over-refusal-aware moderation), evaluada con XSTest.
- Extracción de entidades PII con salida en JSON estructurado.
- Razonamiento de políticas y manejo de casos límite, incluidos prompts con forma de jailbreak.
- Generación de salida estructurada en JSON alineada con taxonomías.
- Ventana de contexto de 32k tokens con escalado YaRN.
- Capacidad multilingüe limitada al inglés.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión: la torre existe en los pesos, pero no hay mmproj publicado ni imágenes procesadas; solo texto en la práctica.

## Casos de uso

- Moderación de contenido en plataformas: el modelo clasifica texto como dañino o no dañino mediante logprobs, con 32k tokens de contexto que permiten evaluar publicaciones largas o hilos completos sin trocear.
- Filtrado de PII en pipelines de datos: extrae entidades personales en JSON estructurado, adecuado para anonimizar datasets o registros antes de almacenarlos o compartirlos.
- Puerta de entrada (guardrail) para asistentes conversacionales: al combinar moderación, razonamiento de políticas y detección de PII en un solo checkpoint, puede validar tanto la entrada del usuario como la salida del modelo.
- Revisión de prompts adversarios: el experto de razonamiento de políticas y la evaluación con XSTest lo hacen útil para detectar jailbreaks y distinguir rechazos legítimos de falsos positivos por exceso de rechazo.
- Cumplimiento y auditoría de contenido: la salida JSON con taxonomía permite integrar el veredicto en sistemas de registro y auditoría sin postprocesado complejo.
- Despliegue en infraestructura limitada: el archivo Q4_K_M de 6,16 GB corre en llama.cpp sobre CPU o GPU, lo que permite moderación local en entornos sin acceso a la nube o con requisitos de privacidad.
- Clasificación por lotes en pipelines de CI/CD: la clasificación binaria vía logprobs es determinista y ligera, adecuada para validar contenido generado en pruebas automatizadas.

## Benchmarks y rendimiento

La model card menciona que todas las cifras publicadas (suites de iteración, tabla de AUROC, resultados de XSTest sobre over-refusal, slice ciego y precisión de enrutamiento) se midieron exclusivamente sobre el archivo Q4_K_M. Sin embargo, los valores numéricos concretos no aparecen en la información proporcionada.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,16 GB para Q4_K_M; 4,95 GB para Q3_K_M; 7,18 GB para Q5_K_M; 8,26 GB para Q6_K; 10,69 GB para Q8_0, más overhead de contexto KV (32k tokens con key_length 128).
- GPU recomendadas: no disponible en la información proporcionada; el modelo corre en llama.cpp tanto en CPU como en GPU.
- Cabe en GPU de consumo: sí, Q4_K_M (~6,16 GB) cabe en GPUs de 8 GB o más; Q3_K_M (~4,95 GB) en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (cualquier build con soporte mistral3), CPU o GPU. Otras opciones (vLLM, Ollama, TGI) no están confirmadas en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Porthor Guard 4x3B | 10,05 B totales / 5,64 B activos | 32k | Moderación + PII + razonamiento de políticas | Apache-2.0 | GGUF en llama.cpp |
| Shieldstral-1.0-3B | 3 B | no disponible | Moderación | no disponible | base del experto 0 |
| Ministral-3B-PII-Preview (OpenMed) | 3 B | no disponible | Detección de PII | no disponible | base del experto 1 |
| Ministral-3-3B-Reasoning-2512 | 3 B | no disponible | Razonamiento | no disponible | base del experto 2 |

La comparativa con alternativas externas de moderación no está disponible en la información proporcionada. Los tres modelos base citados son componentes del propio Porthor, no alternativas independientes.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La torre de visión está presente en los pesos pero no se publica mmproj ni se ha procesado ninguna imagen: es un modelo solo de texto en la práctica.
- Solo el archivo Q4_K_M está evaluado; los otros cuatro tamaños son builds de conveniencia sin mediciones, y los números publicados no son transferibles a ellos.
- La cuantización de baja precisión (Q3_K_M) penaliza especialmente la salida JSON estructurada, que es una de las tareas distintivas del modelo.
- El router se almacena en f32 en todos los archivos, lo que condiciona el tamaño mínimo del despliegue.
- Riesgo de alucinación en la extracción de PII y en la clasificación de casos límite: no se dispone de tasas de error detalladas en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales documentadas.
- El repositorio tiene 16 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- El modelo requiere un build de llama.cpp con soporte mistral3; no funciona en versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/porthor-guard-4x3b
- Shieldstral-1.0-3B: https://huggingface.co/mistralai/Shieldstral-1.0-3B
- Ministral-3B-PII-Preview: https://huggingface.co/OpenMed/Ministral-3B-PII-Preview
- Ministral-3-3B-Reasoning-2512: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Ministral-3-3B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Referencias arXiv citadas en las etiquetas: arxiv:2604.27818, arxiv:2603.27141, arxiv:2606.08919, arxiv:2410.10414, arxiv:2607.25857, arxiv:2403.07816, arxiv:2402.05859, arxiv:2405.11157, arxiv:2404.05993, arxiv:2306.01708, arxiv:2311.03099 (títulos y autores no disponibles en la información proporcionada)
