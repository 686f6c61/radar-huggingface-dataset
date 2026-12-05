# Liyew/AttnRes-Qwen3-4B

## Resumen

AttnRes-Qwen3-4B es un adaptador ligero publicado por el usuario Liyew que se acopla al modelo base Qwen/Qwen3-4B mediante ocho hooks de PyTorch en los límites de bloque (L4, L8, L12, L16, L20, L24, L28 y L32). El adaptador implementa lo que el autor denomina "retroactive cross-layer attention residuals": un mecanismo que inyecta información residual entre capas sin modificar los pesos del modelo base, que permanece completamente congelado. El checkpoint ocupa 5,12 MB en BF16 y contiene 2.682.880 parámetros entrenables, un 0,067 % del total del modelo subyacente.

La propuesta es relevante porque demuestra que es posible mejorar ligeramente el rendimiento en tareas de razonamiento, matemáticas y código sin tocar los pesos originales ni recurrir a LoRA, con una sobrecarga de decodificación prácticamente nula. El adaptador se entrenó con soluciones on-policy verificadas y regularización KL contra los logits del modelo congelado, lo que preserva el comportamiento original y evita regresiones.

El modelo hereda de Qwen3-4B una arquitectura transformer densa con 4.000 millones de parámetros, capacidades multilingües y modo de razonamiento explícito. La ficha se centra en el adaptador, pero las especificaciones del modelo base condicionan el despliegue y el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) + adaptador cross-layer attention residuals sobre hooks de bloque |
| Parametros totales | 4.000 millones (modelo base) + 2.682.880 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`) para el adaptador; safetensors/BF16 para el modelo base |
| Tamano del adaptador | 5,12 MB en BF16 |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

El adaptador no modifica la arquitectura interna del transformer de Qwen3-4B. En su lugar, registra ocho forward pre-hooks en los límites de bloque indicados y aplica operaciones de profundidad (depth-only) sobre las activaciones residuales. El autor lo describe como "retroactive cross-layer attention residuals": cada hook inyecta una señal residual calculada a partir de capas anteriores, con inicialización identidad que garantiza que en el paso 0 la diferencia máxima de logits respecto al modelo original sea exactamente 0,00e+00. Al no existir pesos LoRA ni modificaciones en el backbone, el adaptador es compatible con el KV-cache y con un único forward pass en decodificación (T=1).

El entrenamiento se realizó sobre 1.152 soluciones on-policy verificadas generadas por el propio Qwen3-4B, procedentes de GSM8K, matemáticas de competición decontaminadas y MBPP con tests unitarios. Se aplicó regularización forward-KL (β = 0,3) contra los logits del modelo congelado para anclar el comportamiento y evitar derivas. La versión v2 (5,12 MB) sustituye a una v1 de 20,5 MB entrenada con SFT off-policy, que mostraba regresiones claras (por ejemplo, 79,00 % en GSM8K frente al 88,00 % del modelo stock). La v2 corrige esas pérdidas y logra mejoras marginales.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredados de Qwen3-4B, con modo de pensamiento controlable mediante `enable_thinking`.
- Resolución de problemas matemáticos de aritmética y competición (GSM8K, MATH-500).
- Generación de código con verificación funcional (HumanEval, MBPP).
- Razonamiento de sentido común y preguntas de opción múltiple (ARC-Challenge).
- Compatibilidad con el chat template de Qwen3 y con tool calling del modelo base (no verificado de forma específica para el adaptador).
- Capacidades multilingües heredadas de Qwen3-4B (no documentadas en la información del adaptador).
- Inferencia con un solo forward pass por token, compatible con KV-cache y con decodificación greedy.
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas del adaptador.

## Casos de uso

- Razonamiento matemático en producción: el adaptador mejora GSM8K de 88,00 % a 91,50 % con el mismo modelo base, por lo que puede desplegarse en pipelines de resolución de problemas aritméticos sin reentrenar el backbone ni cambiar la infraestructura.
- Generación de código verificada: con HumanEval en 79,88 % (frente a 79,27 % stock), es adecuado para asistentes de código que ejecutan tests unitarios y necesitan mantener la calidad del modelo original con un adaptador de 5 MB.
- Evaluación de modelos con restricciones de almacenamiento: al ocupar 5,12 MB, el adaptador puede versionarse, distribuirse y cargarse en entornos con cuotas estrictas de disco o de artefactos, sin duplicar los 8 GB del modelo base.
- Investigación en adaptadores de bajo rango: sirve como referencia reproducible (código en GitHub y Space explicativo) para estudiar inyección de residuales cross-layer sin LoRA y con anclaje KL.
- Despliegue en inferencia de baja latencia: con 24,25 tok/s frente a 22,91 tok/s del stock en A100-80GB, es apto para servicios interactivos que no pueden permitirse la sobrecarga de un adaptador tradicional.
- Clasificación y respuesta a preguntas de opción múltiple: con ARC-Challenge en 84,50 % (OOD), puede emplearse en sistemas de evaluación académica o triaje de preguntas.
- Fine-tuning posterior sobre el adaptador: al mantener el backbone congelado, permite experimentar con nuevas cabeceras o residuales sin riesgo de catastrofic forgetting del modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 714 problemas, decodificación greedy con `enable_thinking=False`, en NVIDIA A100-80GB.

| Benchmark | Stock Qwen3-4B | AttnRes v1 (20,5 MB, off-policy SFT) | AttnRes v2 (5,12 MB, on-policy + KL) | v2 vs. stock |
|---|---|---|---|---|
| GSM8K (n=200) | 88,00 % (176/200) | 79,00 % | 91,50 % (183/200) | +3,50 pp |
| MATH-500 (n=150) | 59,33 % (89/150) | 50,00 % | 59,33 % (89/150) | 0,00 pp |
| HumanEval (n=164, con tests) | 79,27 % (130/164) | 64,63 % | 79,88 % (131/164) | +0,61 pp |
| ARC-Challenge (n=200, OOD) | 84,00 % (168/200) | 86,50 % | 84,50 % (169/200) | +0,50 pp |
| Media macro 4 suites | 77,65 % | 70,03 % | 78,80 % | +1,15 pp |
| Velocidad de decodificación (batch=1) | 22,91 tok/s | 13,99 tok/s | 24,25 tok/s | ~0 % de sobrecarga |

El autor resume el resultado como "3 victorias, 1 empate, 0 regresiones". No se han publicado resultados adicionales (MMLU, BBH, MT-Bench u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 5,12 MB, por lo que el requisito dominante es el del modelo base Qwen3-4B. En BF16 se necesitan aproximadamente 8 GB de VRAM; en cuantizaciones de 8 bits o 4 bits (si se generan a partir del base) bajaría a rangos de 4-5 GB, aunque no se documentan cuantizaciones específicas del adaptador.
- GPU recomendadas: el autor reporta mediciones en NVIDIA A100-80GB. Para el modelo base de 4B son suficientes GPUs con 8-16 GB de VRAM.
- Cabe en GPU de consumo: sí, el modelo base de 4B en BF16 cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs con 12 GB o más; en cuantización de 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: el adaptador requiere PyTorch y el paquete `attnres` (controlador `AttnResController`), por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin integración adicional. El modelo base sí puede servirse con estas herramientas, pero el adaptador necesita cargarse mediante su controlador específico.
- Latencia y throughput: 24,25 tok/s en A100-80GB con batch=1, frente a 22,91 tok/s del stock. No se reportan cifras para batch mayor ni para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AttnRes-Qwen3-4B (v2) | 4B + 2,68M adaptador | no disponible | 91,50 % | 79,88 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-4B (stock) | 4B | no disponible | 88,00 % | 79,27 % | Apache 2.0 | Hugging Face |
| AttnRes v1 (mismo autor) | 4B + 20,5 MB | no disponible | 79,00 % | 64,63 % | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparaciones con otros modelos de 4B (Llama 3.2 3B, Phi-3.5-mini, Gemma 2 2B) ni de sus resultados en los mismos benchmarks, por lo que no se incluyen cifras que no estén verificadas.

## Limitaciones y advertencias

- El adaptador solo ha sido evaluado en cuatro benchmarks (GSM8K, MATH-500, HumanEval, ARC-Challenge) y con decodificación greedy y `enable_thinking=False`; no hay datos con modo thinking activado ni con muestreo.
- La mejora es marginal (+1,15 pp de media macro) y podría no ser estadísticamente significativa con muestras de 150-200 problemas; el propio autor reporta un empate en MATH-500.
- El adaptador depende del paquete `attnres` y de hooks de PyTorch, lo que limita su uso con motores de inferencia optimizados (vLLM, TGI, llama.cpp) y exige integrarlo manualmente.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe específico del adaptador; se heredan los del modelo base sin verificación.
- Riesgo de alucinación heredado de Qwen3-4B, no mitigado por el adaptador; la regularización KL preserva el comportamiento original, incluidas sus limitaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB (el checkpoint se descarga aparte), lo que sugiere escasa validación externa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el adaptador en el dominio propio antes de producción.
- El modelo base Qwen3-4B tiene su propia licencia y condiciones que deben respetarse además de la del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Liyew/AttnRes-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Space explicativo: https://huggingface.co/spaces/Liyew/attnres-adapter
- Código y reproducibilidad: https://github.com/woletee/attnres-adapter
