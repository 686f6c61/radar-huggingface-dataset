# bearcut/glados-guardrail

## Resumen

GLaDOS Guardrail es un checkpoint de clasificación de texto multilingüe desarrollado por bearcut, construido sobre el encoder `jhu-clsp/mmBERT-base` (ModernBERT multilingüe, 22 capas, `hidden_size=768`, `bfloat16`). Su función es actuar como gateway de seguridad y enrutamiento para aplicaciones basadas en LLM: en una única pasada paralela del encoder ejecuta tres cabezas especializadas de forma simultánea.

La primera cabeza realiza clasificación binaria de seguridad (Benign vs. Unsafe) para detectar prompt injections, extracción de system prompts, payloads ofuscados y peticiones ilícitas. La segunda es un router de complejidad 5D que predice cinco dimensiones continuas en `[0.0, 1.0]` para enrutar peticiones entre LLM de distintos niveles. La tercera es un NER a nivel de token que detecta 11 tipos de PII y secretos (API keys, emails, tarjetas, documentos oficiales, etc.).

Es relevante porque combina en un solo modelo de ~588 MB (0,6 GB de repo) tres tareas que normalmente requieren modelos separados, con soporte nativo para 18 idiomas, licencia MIT y una latencia de 3,00 ms p50 con CUDA Graphs en una GPU de portátil. El repositorio de código asociado incluye el pipeline completo de inferencia y un proxy FastAPI compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT multilingüe, `jhu-clsp/mmBERT-base`) con tres cabezas paralelas: MLP de seguridad, MLP de routing y NER convolucional a nivel de token |
| Parametros totales | No disponible de forma explícita; el checkpoint en `bfloat16` ocupa ~588 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante entrenamiento; inferencia con ventana deslizante para entradas más largas |
| Tipos de cuantizacion | No disponible (checkpoint en `bfloat16`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Multilingüe: en, hi, bn, mr, ta, te, gu, pa, ur, zh, ar, ko, th, vi, it, sw, jv |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch personalizado (`glados-mmbert_base-v1.pt`), no un directorio `AutoModelForSequenceClassification` estándar |

## Arquitectura y entrenamiento

El backbone es `jhu-clsp/mmBERT-base` con `hidden_size=768`, 22 capas, atención `sdpa` y precisión `bfloat16`. Los prompts se prefijan con `[USER] `. Sobre el encoder se montan tres cabezas: `SecurityHead` (MLP 768 → 256 → GELU → LayerNorm → Dropout(0.1) → 2), `RouterHead` (MLP 768 → 256 → GELU → LayerNorm → Dropout(0.1) → 5, con sigmoide en inferencia) y `TokenConvNERHead` (ScalarMix de 7 capas + LayerNorm(768) + Conv1d de 2 capas con kernel 3 + Linear 256 → 12, con esquema IO para 11 tipos de entidad). El umbral calibrado de la cabeza de seguridad es 0,845.

El entrenamiento es secuencial con backbone congelado por fases: la cabeza 1 entrena el backbone (fase 1 con cabeza congelada de warmup, fase 2 adaptando las 6 capas superiores y `final_norm`); las cabezas 2 y 3 congelan todo el backbone para evitar deriva de pesos en las cabezas previas. La cabeza de routing se destila de `nvidia/prompt-task-and-complexity-classifier`. El pipeline incluye un `PreTokenizerNormalizer` que decodifica Base64, Hex, URL y Rot13 con compuerta de entropía antes de la tokenización. Los datasets de entrenamiento cubren prompt injection multilingüe, seguridad, jailbreaks, código, SQL, matemáticas, PII y routing.

## Capacidades

- Clasificación binaria de seguridad: detección de prompt injections, extracción de system prompts, payloads ofuscados y peticiones ilícitas directas.
- Routing de complejidad 5D: predicción continua de `creativity_scope`, `reasoning`, `constraint_ct`, `domain_knowledge` y `contextual_knowledge` para enrutar peticiones entre LLM de distintos niveles.
- Detección de PII y secretos a nivel de token en 11 tipos: `API_KEY`, `EMAIL`, `PHONE`, `PERSON`, `CREDIT_CARD`, `GOV_ID`, `ADDRESS`, `FINANCIAL_ID`, `IP_ADDRESS`, `DOB`, `PASSWORD`.
- Procesamiento multilingüe nativo en 18 idiomas, incluyendo varios de India (hindi, bengalí, maratí, tamil, telugu, gujarati, panyabí, urdu).
- Ejecución en una sola pasada paralela del encoder para las tres tareas.
- Normalización previa de ofuscación (Base64, Hex, URL, Rot13) mediante compuerta de entropía.
- Validación determinista de PII en el pipeline (Luhn, IPv4/IPv6, sintaxis de teléfono/email, Verhoeff opcional para PAN/Aadhaar).
- Integración con proxy FastAPI compatible con OpenAI.
- No es un modelo generativo: no produce texto, solo clasificación y regresión.

## Casos de uso

- Gateway de seguridad en producción: interponer el modelo entre el usuario y el LLM para bloquear prompt injections y jailbreaks antes de que lleguen al modelo principal, usando el umbral calibrado de 0,845 y la normalización de ofuscación previa.
- Enrutamiento de costes entre LLM: usar la cabeza de routing 5D para decidir si una petición va a un modelo pequeño o a uno de frontera según su complejidad predicha, reduciendo gasto sin degradar la calidad percibida.
- Redacción de PII en logs y trazas: aplicar el NER a nivel de token sobre prompts y respuestas para enmascarar emails, teléfonos, tarjetas, documentos oficiales y API keys antes de almacenar o auditar.
- Cumplimiento y auditoría de conversaciones: detectar y etiquetar datos personales en historiales multi-turno para informes de cumplimiento (RGPD, normativas de datos personales), apoyándose en la validación determinista de Luhn y Verhoeff.
- Filtrado de contenido en plataformas multilingües: clasificar peticiones ilícitas en los 18 idiomas soportados, incluyendo idiomas de India y del sudeste asiático, con un único modelo en lugar de pipelines por idioma.
- Protección de agentes con tool calling: inspeccionar argumentos y comandos de shell antes de ejecutarlos, aprovechando los datasets de nl2bash y bash del entrenamiento para detectar instrucciones peligrosas.
- Seguridad en aplicaciones de código: detectar secretos (API keys, contraseñas) en prompts y respuestas de asistentes de programación antes de enviarlos a repositorios o servicios externos.
- Clasificación de baja latencia en edge: con 3,00 ms p50 en una RTX 5070 Laptop y 796,3 MB de VRAM pico en modo compilado, es viable en servicios de alto tráfico o en equipos de desarrollo.

## Benchmarks y rendimiento

La model card menciona una evaluación en held-out test con `n=3.209` para la cabeza de seguridad, pero el detalle de métricas (accuracy, f1, precision, recall) no está presente en la información proporcionada. Los datos de rendimiento disponibles son de latencia y throughput:

| Modo | p50 | p95 | p99 | RPS b=1 | Throughput b=32 | VRAM pico |
|---|---|---|---|---|---|---|
| Eager (`off`) | 21,34 ms | 62,76 ms | 66,58 ms | 38,0 | 2,17 ms/p (460,5/s) | 1157,0 MB |
| Compiled (CUDA Graphs, `reduce-overhead`) | 3,00 ms | 4,24 ms | 15,97 ms | 299,7 | 1,08 ms/p (927,2/s) | 796,3 MB |

Medido en NVIDIA GeForce RTX 5070 Laptop GPU con PyTorch 2.14.1+cu130, `bfloat16` y 300 prompts curados, con las tres cabezas en una sola pasada. El modo compilado logra un speedup de 7,10× en p50 con paridad del 99,67 % en seguridad y 99,33 % en routing.

## Requisitos de hardware

- VRAM estimada: 796,3 MB en modo compilado con CUDA Graphs; 1157,0 MB en modo eager (medido en RTX 5070 Laptop con `bfloat16`).
- GPU recomendadas: cualquier GPU NVIDIA con soporte de `bfloat16` y CUDA Graphs; el modelo es pequeño (~588 MB) y no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en RTX 5070 Laptop y presumiblemente en cualquier RTX con al menos ~1 GB de VRAM libre; también es viable en CPU para inferencia no crítica.
- Opciones de despliegue: pipeline de inferencia propio del repositorio GLaDOS (`src/inference.py`), proxy FastAPI compatible con OpenAI incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el checkpoint es un `.pt` personalizado, no un formato estándar).
- Latencia y throughput: 3,00 ms p50 y 299,7 RPS con batch 1 en modo compilado; 927,2 peticiones/s con batch 32.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como alternativas de la misma categoría (guardrails y clasificación de seguridad) cabría considerar clasificadores de prompt injection y modelos NER de PII, pero no hay datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo clasifica y regresa; no puede sustituir al LLM principal.
- El formato de checkpoint es personalizado (`glados-mmbert_base-v1.pt` con claves `backbone_state_dict`, `security_head_state_dict`, `router_head_state_dict`, `pii_head_state_dict`, `threshold`), por lo que no se carga con `AutoModelForSequenceClassification` estándar y requiere el código del repositorio.
- La longitud de contexto de entrenamiento es de 512 tokens; las entradas más largas dependen de la ventana deslizante del script de inferencia, lo que puede degradar la detección en prompts muy largos.
- El umbral de seguridad (0,845) está calibrado para el checkpoint; cambiarlo altera el equilibrio entre falsos positivos y falsos negativos.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación de seguridad y en la detección de PII.
- Sesgos: no se documentan análisis de sesgo; el rendimiento puede variar entre los 18 idiomas declarados y no hay métricas por idioma en la información disponible.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `jhu-clsp/mmBERT-base` tiene su propia licencia que conviene verificar.
- El número de descargas y likes es muy bajo (0 descargas, 1 like), lo que indica un modelo reciente y poco validado por la comunidad.
- El rendimiento medido corresponde a una GPU de portátil concreta; en otras GPU los números de latencia pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/bearcut/glados-guardrail
- Repositorio de código: https://github.com/bearcut/GLaDOS
- Licencia en GitHub: https://github.com/bearcut/GLaDOS/blob/main/LICENSE
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo de destilación del router: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
