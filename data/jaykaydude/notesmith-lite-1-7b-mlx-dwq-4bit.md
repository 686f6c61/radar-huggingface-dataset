# JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit

## Resumen
Notesmith-Lite-1.7B-MLX-DWQ-4bit es la versión cuantizada a 4 bits en formato MLX (con cuantización DWQ, *distilled weight quantization*) del modelo Notesmith-Lite-1.7B, un modelo afinado por JayKayDude para generar notas estructuradas a partir de transcripciones de audio, reuniones y memorandos de voz. El modelo base es LiquidAI/LFM3-1.7B, un transformer híbrido de 1.7B parámetros con capas de convolución, atención completa y atención de ventana deslizante, sobre el que se aplicó un pipeline de *fine-tuning* supervisado (SFT) y ajuste por preferencias. El resultado se distribuye en formato MLX con pesos de 4 bits y ocupa aproximadamente 1.0 GB en disco, lo que lo hace apto para inferencia local en Apple Silicon.

La relevancia del modelo está en su relación entre tamaño y rendimiento: cubre el 79.7% de los hechos clave según la evaluación del autor (frente al 75.3% del modelo tras solo SFT y al 90.0% de un modelo de 4B sin ajustar), con 28 afirmaciones inventadas en 60 notas frente a 62 y 84 respectivamente, lo que indica un ajuste orientado a reducir alucinaciones. Está pensado para escenarios de baja memoria o alto rendimiento donde el modelo de 4B (Notesmith-4B) resulta demasiado lento o grande, como memorandos de voz cortos o reuniones breves.

No está orientado a conversaciones abiertas ni a razonamiento encadenado: el autor desactiva el modo de razonamiento (*thinking*) en todas las tareas y recomienda usarlo con temperaturas bajas (0.1) y una ventana de contexto de hasta 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 híbrida: 24 capas (13 de convolución, 6 de atención completa, 5 de atención de ventana deslizante con ventana de 256) |
| Parametros totales | 1.7B (según denominación del modelo; el conteo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens en entrenamiento; la arquitectura acepta hasta 262K |
| Tipos de cuantizacion | MLX 4-bit con DWQ (distilled weight quantization) |
| Idiomas soportados | Inglés; español con entrenamiento ligero |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors (repo MLX, 1.0 GB) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B, una arquitectura híbrida de 24 capas que combina 13 capas convolucionales, 6 capas de atención completa y 5 capas de atención de ventana deslizante de 256 tokens. Esta mezcla reduce el coste computacional frente a un transformer de atención completa equivalente, permitiendo mantener contexto largo con menor huella de memoria. Sobre esta base, JayKayDude entrenó Notesmith-Lite-1.7B con ejemplos de hasta 32K tokens, seguido de un ajuste por preferencias que, según la model card, redujo las afirmaciones inventadas a la mitad respecto a la fase SFT y mejoró la cobertura de hechos clave.

La cuantización MLX DWQ comprime los pesos a 4 bits manteniendo una divergencia KL de 0.53 respecto a bf16 (frente a 0.70 para cuantización de 4 bits estándar) y una concordancia top-1 del 70% (frente al 66% estándar). No se dispone de detalles sobre la composición exacta del dataset, el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades
- Generación de notas estructuradas: resumen breve, secciones por tema, decisiones y elementos de acción con el formato `Owner: task (deadline)`.
- Procesamiento de transcripciones de reuniones, llamadas y memorandos de voz, con una línea por intervención (`Speaker 1: ...`).
- Inclusión de documentos adjuntos mediante separador `---` y cabecera `Document "name" contents:`.
- Generación de texto en inglés y, de forma limitada, en español.
- Modo conversacional con plantilla de chat, pensado para una sola pasada de resumen (sin razonamiento encadenado).
- No consta soporte de *tool calling*, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso
- **Memorandos de voz cortos**: el modelo produce una nota limpia y casi tan completa como la del modelo de 4B (96.6% de hechos clave frente al 97.3% del 4B sin ajustar), con baja huella de memoria.
- **Reuniones breves y llamadas**: extrae decisiones y elementos de acción en formato `Owner: task (deadline)`, útil para integrarlo en herramientas de notas personales en Apple Silicon.
- **Procesamiento por lotes de transcripciones**: su tamaño reducido (1.0 GB) y la cuantización 4-bit permiten resumir muchos archivos en una máquina con poca RAM.
- **Asistentes personales locales**: integración en aplicaciones Swift o Python sobre macOS/iOS mediante `mlx-lm` y `mlx-swift-lm`, con procesamiento sin conexión.
- **Resumen de documentos adjuntos a transcripciones**: admite documentos adicionales con la sintaxis de cabecera indicada, posibilitando resúmenes combinados de voz y texto.
- **Prototipado rápido con GGUF**: la variante Q4_K_M (1.1 GB) permite probar el mismo pipeline en `llama.cpp` o `llama-server` sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento
Evaluación del autor sobre 60 grabaciones reservadas y siete tipos de nota, con juez LLM a ciegas:

| Metrica | Notesmith-Lite-1.7B | Tras SFT solo | NeoHorse-1-4B (4B sin ajustar) |
|---|---|---|---|
| Cobertura de hechos clave | 79.7% | 75.3% | 90.0% |
| Errores por nota | 5.42 | 7.02 | 4.20 |
| Errores graves por nota | 1.72 | 2.20 | 0.88 |
| Afirmaciones inventadas (60 notas) | 28 | 62 | 84 |
| Utilidad (1–5) | 3.40 | 3.08 | 4.15 |
| Posición media (de 3 modelos) | 2.05 | 2.48 | 1.37 |

Los números provienen del GGUF Q4_K_M. Para la versión MLX DWQ, la model card indica una divergencia KL de 0.53 respecto a bf16 y una concordancia top-1 del 70%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM/RAM estimada**: el repo MLX ocupa 1.0 GB en disco; la inferencia en Apple Silicon cabe holgadamente en la memoria unificada de equipos con 8 GB o más.
- **GPU recomendadas**: Apple Silicon (M1, M2, M3, M4, M5 y superiores) para el formato MLX; para la variante GGUF, CPU o GPU consumer con al menos 2 GB de memoria disponible.
- **Consumer GPU**: sí, cabe en cualquier GPU con 2–4 GB de VRAM mediante `llama.cpp` con el GGUF, y en equipos Apple de gama de entrada mediante MLX.
- **Opciones de despliegue**: `mlx-lm` (Python, soporte LFM3 desde el 16 de diciembre de 2026 en la rama principal de GitHub) y `mlx-swift-lm` 3.33.0 o superior; `llama.cpp` y `llama-server` con soporte LFM3 (builds de finales de octubre de 2026 o posteriores); `transformers` con `trust_remote_code=True` sobre el repo de precisión completa.
- **Latencia y throughput**: no se han publicado mediciones concretas; el autor indica que el modelo es aproximadamente el doble de rápido que el 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cobertura de hechos clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notesmith-Lite-1.7B-MLX-DWQ-4bit | 1.7B | 32K (262K arquitectura) | 79.7% | LFM Open License v1.0 | Hugging Face, MLX y GGUF |
| Notesmith-4B | 4B | No disponible | 90.0% (referencia del autor) | No disponible | Hugging Face |
| NeoHorse-1-4B (4B sin ajustar) | 4B | No disponible | 90.0% | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks estándar de terceros para contrastar.

## Limitaciones y advertencias
- **Cobertura inferior en grabaciones largas**: en conversaciones y clases largas captura menos hechos que el 4B; el autor recomienda usar el 4B en esos casos.
- **Riesgo de alucinación**: aunque redujo las afirmaciones inventadas (28 frente a 62 y 84 en la comparación), siguen produciéndose; no es un modelo libre de errores.
- **Sin razonamiento**: el modo *thinking* debe desactivarse en todas las tareas; no está pensado para problemas complejos de lógica o matemáticas.
- **Idioma**: el español está entrenado de forma ligera; para uso intensivo en español su rendimiento puede ser inferior al del inglés.
- **Licencia**: LFM Open License v1.0; es necesario revisar los términos antes de uso comercial, especialmente las restricciones específicas de la licencia LFM.
- **Sesgos**: no se han documentado sesgos específicos en la model card.
- **Producción**: requiere versiones recientes de `mlx-lm` o `llama.cpp` con soporte LFM3; la plantilla de chat piensa por defecto, por lo que es imprescindible pasar `enable_thinking=False`.

## Enlaces
- Repo Hugging Face: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-MLX-DWQ-4bit
- Modelo de precisión completa: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Variante GGUF: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B-GGUF
- Notesmith-4B: https://huggingface.co/JayKayDude/Notesmith-4B
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
