# kiel2/Kiel-3-Cyber

## Resumen
Kiel-3-Cyber es un modelo de lenguaje especializado en seguridad de aplicaciones, auditoría de código y análisis de vulnerabilidades, desarrollado por KielTech y publicado en Hugging Face bajo el identificador `kiel2/Kiel-3-Cyber`. Se trata de un ajuste fino mediante QLoRA sobre `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bi`, un modelo base de la familia Qwen2.5-Coder de 7.000 millones de parámetros en su variante instruct.

El modelo está orientado exclusivamente a ingeniería defensiva: revisión de patrones inseguros en código fuente, detección de fallos de autorización e inyección, y generación de parches seguros listos para producción. Su interés radica en que aplica técnicas de ajuste eficiente en parámetros (PEFT) sobre un modelo de código consolidado para crear un asistente vertical de ciberseguridad con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La información pública disponible es limitada: la model card describe el procedimiento de entrenamiento y el uso previsto, pero no publica resultados de benchmarks ni detalles sobre la longitud de contexto efectiva tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen2.5-Coder), ajustado con QLoRA |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-Coder-7B-Instruct; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B soporta hasta 32K tokens, pero no se confirma tras el ajuste) |
| Tipos de cuantizacion | Base cargado en 4 bits (bnb-4bit) durante el entrenamiento; el repo distribuye pesos en safetensors. No se documentan variantes GGUF ni AWQ |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 29.4 GB |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bi |
| Framework de entrenamiento | Unsloth + TRL (SFTTrainer) |

## Arquitectura y entrenamiento
Kiel-3-Cyber parte de `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bi`, un transformer decoder-only causal de la familia Qwen2.5-Coder en su variante instruct y cuantizada a 4 bits. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con QLoRA mediante Unsloth y TRL (`SFTTrainer`), con adaptadores de rango r=16 y `lora_alpha=16`, cargando el modelo base en precisión de 4 bits.

El conjunto de entrenamiento consta de 15.000 muestras curadas de ciberseguridad y codificación segura, centradas en anti-patrones de seguridad en Python, validación de sesiones JWT, saneamiento de entradas y estándares de implementación criptográfica. Los hiperparámetros documentados son: tasa de aprendizaje 2 × 10⁻⁴, 1 época, optimizador `adamw_8bit` y 8 pasos de acumulación de gradiente. El entrenamiento se realizó en GPU NVIDIA mediante infraestructura en la nube (Google Colab / Kaggle), con checkpointing de gradientes y bucles de entrenamiento optimizados en memoria de Unsloth. No se documenta el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto técnico en inglés orientada a seguridad de aplicaciones.
- Auditoría de código: detección de patrones inseguros, fallos de inyección y bypass de autorización.
- Refactorización segura: propuesta de parches y código corregido listo para producción.
- Razonamiento sobre amenazas: evaluación de arquitecturas y lógica de gestión de sesiones desde una perspectiva defensiva.
- Análisis de código Python, con foco en validación de JWT, saneamiento de entradas y criptografía.
- Conversación multi-turno (tag `conversational`), con compatibilidad con `text-generation-inference` y endpoints.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido, visión ni audio.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso
- Auditoría automatizada de repositorios Python: el modelo puede analizar funciones de validación de sesiones y autenticación para señalar algoritmos débiles, claves hardcodeadas o falta de verificación de firma, como se muestra en el ejemplo de la model card con `jwt.decode`.
- Revisión de pull requests en CI/CD: integrado como paso de análisis estático asistido por LLM, puede comentar hallazgos de seguridad en diffs antes de fusionar cambios.
- Generación de parches seguros: ante una vulnerabilidad identificada, el modelo propone código corregido (por ejemplo, sustituir `algorithms=["HS256"]` con clave literal por gestión de secretos y verificación de claims).
- Formación y concienciación en desarrollo seguro: el modelo puede explicar por qué un fragmento de código es vulnerable y qué principio de seguridad incumple, útil en materiales educativos.
- Análisis de superficie de amenazas en arquitecturas: evaluar lógica de gestión de sesiones y flujos de autenticación desde el punto de vista defensivo.
- Asistencia a equipos de AppSec en triaje: clasificar y priorizar hallazgos de escáneres estáticos aportando contexto sobre explotabilidad y remediación.
- Documentación de controles de seguridad: redactar recomendaciones y estándares de codificación segura a partir de ejemplos de código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de detección de vulnerabilidades (por ejemplo, sobre datasets tipo CVEfixes o SecurityEval).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 7B en bfloat16 se requieren aproximadamente 14-16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB. El repositorio ocupa 29.4 GB, lo que sugiere que puede contener pesos en varias precisiones.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para inferencia en bfloat16; GPUs consumer con 8-12 GB para cuantización de 4 bits.
- Cabe en GPU consumer: sí, en cuantización de 4 bits cabe en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070). En bfloat16 requiere al menos 16 GB (RTX 4080, RTX 4090).
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card), `text-generation-inference` (tag oficial), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados explícitamente pero son viables si se generan pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-3-Cyber | 7B (base Qwen2.5-Coder) | No disponible | Seguridad de aplicaciones y auditoría de código | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K tokens (modelo base) | Código general | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16K tokens | Código general | Llama 2 Community | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16K tokens | Código general | DeepSeek License | Hugging Face |

Comparado con los modelos base de código general, Kiel-3-Cyber se especializa en seguridad defensiva, pero carece de benchmarks públicos que permitan verificar si su rendimiento en tareas de auditoría supera al de esos modelos. Frente a alternativas específicas de seguridad como WhiteRabbitNeo o modelos ajustados para CTF, no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en inglés y con 15.000 muestras de dominio, puede presentar sesgo hacia patrones de Python y no generalizar bien a otros lenguajes.
- Riesgo de alucinación: como todo LLM de 7B, puede inventar vulnerabilidades inexistentes o proponer remediaciones incorrectas; los hallazgos deben validarse con herramientas estáticas y revisión humana.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto efectiva tras el ajuste no está documentada. El modelo base Qwen2.5-Coder soporta 32K tokens, pero no se confirma que el ajuste preserve esa capacidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, la model card restringe explícitamente el uso a ingeniería defensiva, investigación autorizada y auditoría educativa; se desaconseja generar payloads maliciosos o explotar infraestructura sin autorización. Estas restricciones de uso no forman parte de la licencia legal, pero sí de las condiciones declaradas por el autor.
- Caveats para producción: el modelo se entrenó con 1 sola época sobre 15.000 muestras, lo que puede limitar la generalización; no hay evaluaciones de seguridad ni de robustez publicadas; el repositorio (29.4 GB) es grande para un modelo de 7B, lo que puede complicar el despliegue; las descargas y likes son muy bajos, por lo que la comunidad de usuarios es mínima y no hay validación externa.
- El autor no documenta el número de tokens de entrenamiento ni si el ajuste preserva las capacidades generales del modelo base (posible olvido catastrófico en tareas fuera de dominio).

## Enlaces
- Hugging Face: https://huggingface.co/kiel2/Kiel-3-Cyber
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Qwen2.5-Coder (familia): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL (SFTTrainer): https://github.com/huggingface/trl
