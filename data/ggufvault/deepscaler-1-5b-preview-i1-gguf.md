# ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF

## Resumen
DeepScaleR-1.5B-Preview es un modelo de lenguaje de 1,78 mil millones de parámetros especializado en razonamiento matemático y cadenas de pensamiento, desarrollado por Agentica y distribuido originalmente como `agentica-org/DeepScaleR-1.5B-Preview`. Derivado por destilación de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, se entrena con aprendizaje por refuerzo sobre problemas matemáticos de competición (AIME, AMC, MATH 500, OlympiadBench). Destaca por superar a modelos de 7 mil millones de parámetros en benchmarks matemáticos y por igualar o rebasar al modelo O1-Preview de OpenAI en AIME 2024 (43,1 frente a 40,0), todo con un tamaño siete veces menor.

Esta ficha se refiere a la cuantización comunitaria `ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF`, publicada por ggufvault el 22 de diciembre de 2026. Se trata de versiones en formato GGUF con cuantizaciones no lineales `IQ*` (IQ4_NL, IQ4_XS y IQ3_M) generadas con llama.cpp mediante calibración con imatrix, orientadas a despliegue local en Ollama, llama.cpp, LM Studio y Jan.

El modelo es relevante ahora porque demuestra que el razonamiento matemático de alto nivel es alcanzable en hardware de consumo: la ventana de contexto es de 131.072 tokens, la licencia MIT permite uso comercial y las cuantizaciones IQ permiten ejecutar el modelo con menos de 1,5 GB de pesos en CPU o GPU de gama baja.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers decoder-only, `Qwen2ForCausalLM` (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix, tensores de salida y embedding en Q8_0); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano `ggufvault/DeepScaleR-1.5B-Preview-GGUF` |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en safetensors |
| Plantilla de chat | ChatML/Qwen con soporte de razonamiento y llamadas a herramientas |
| Corpus de calibración | `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, code y CoT) |
| Ajustes de muestreo por defecto | temperature 0,6; top_p 0,95 |
| Tamaño del repositorio | 3,5 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura `Qwen2ForCausalLM` de Qwen2, un transformer denso de 1,78B parámetros con ventana de contexto de 128K tokens (131.072). Hereda la plantilla de chat de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, que añade etiquetas think para el modo de razonamiento paso a paso, y el periodo de muestreo recomendado (temperature 0,6, top_p 0,95).

El entrenamiento original se realizó en dos fases: primero destilación de cadenas de pensamiento de DeepSeek-R1 sobre el Qwen 1.5B base, y después aprendizaje por refuerzo (policy iteration con el conjunto de datos todavía no disponible) sobre problemas de competición matemática. Los datasets registrados en la ficha Hugging Face son `AI-MO/NuminaMath-CoT`, `KbsdJames/Omni-MATH`, `RUC-AIBOX/STILL-3-Preview-RL-Data` y `hendrycks/competition_math`. No se documenta el número total de tokens de entrenamiento ni el uso específico de SFT, RLHF o DPO fuera del RL sobre datos matemáticos. La cuantización GGUF añade protección de tensores `sota_protect` en embeddings y capa de salida (Q8_0) y calibración con imatrix sobre una mezcla estratificada de chat multi-turno, tool calling, matemáticas CoT y código.

## Capacidades
- Razonamiento matemático avanzado mediante cadenas de pensamiento extensas (modo think con etiquetas think).
- Generación de texto generalista en inglés.
- Resolución de problemas de competición matemática (AIME, AMC, Math 500, OlympiadBench, Minerva Math).
- Soporte de tool calling / function calling mediante plantilla ChatML extendida (bloque `# Tools` con `<tools>` y llamadas en JSON).
- Posible razonamiento multi-paso y aproximaciones agénticas al estilo del modelo base; no se documenta explícitamente un modo agente completo en la model card.
- Contexto largo de hasta 131.072 tokens para problemas con enunciados extensos o conversaciones largas.
- Multilingüe limitado: la ficha declara solo inglés como idioma soportado.

## Casos de uso
- Tutor de matemáticas de competición: el modelo puede resolver problemas de AIME y OlympiadBench paso a paso, mostrando la cadena de pensamiento completa gracias a su modo think y a los 131K tokens de contexto para enseñanza guiada.
- Generación de soluciones razonadas para plataformas educativas: se integra en un backend de chat y devuelve explicaciones detalladas; su licencia MIT permite uso comercial sin restricciones.
- Validación de problemas matemáticos en pipelines de evaluación: usar los resultados de 43,1 en AIME 2024 y 87,8 en MATH 500 para comparar soluciones generadas frente a referencias.
- Ejecución local en CPU o portátil: las cuantizaciones IQ3_M e IQ4_NL permiten inferencia en Ollama o LM Studio con menos de 1,5 GB de pesos, sin GPU dedicada.
- Asistente de razonamiento dentro de un agente con tool calling: la plantilla ChatML con sección de herramientas permite invocar calculadoras simbólicas, Python o APIs de datos dentro de un flujo multi-paso.
- Pruebas de integración continua de soluciones matemáticas: el modelo puede generar CoT para problemas sintéticos y servir como referencia en pipelines de evaluación offline con llama.cpp.
- Análisis de enunciados largos (e.g., papers o apuntes de hasta 128K tokens): el contexto largo permite incluir varias demostraciones y obtener una explicación consolidada.

## Benchmarks y rendimiento
Los siguientes resultados pertenecen al modelo base `agentica-org/DeepScaleR-1.5B-Preview` antes de la cuantización, copiados directamente de la model card.

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Avg. |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13,3 | 79,8 | 50,6 | 34,6 | 40,7 | 43,8 |
| rStar-Math-7B | 26,7 | 78,4 | 47,5 | – | 47,1 | – |
| Eurus-2-7B-PRIME | 26,7 | 79,2 | 57,8 | 38,6 | 42,1 | 48,9 |
| Qwen2.5-7B-SimpleRL | 26,7 | 82,4 | 62,5 | 39,7 | 43,3 | 50,9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28,8 | 82,8 | 62,9 | 26,5 | 43,3 | 48,9 |
| Still-1.5B | 32,5 | 84,4 | 66,7 | 29,0 | 45,4 | 51,6 |
| **DeepScaleR-1.5B-Preview** | **43,1** | **87,8** | **73,6** | 30,2 | **50,0** | **57,0** |
| O1-Preview | 40,0 | 81,4 | – | – | – | – |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF IQ4_NL, IQ4_XS o IQ3_M en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (pesos más overhead de KV cache; contexto corto con cuantizaciones IQ):
  - IQ3_M: ~0,8–1,0 GB
  - IQ4_XS: ~1,0–1,3 GB
  - IQ4_NL: ~1,1–1,4 GB
  - Vectores de clave/valor añaden aproximadamente 0,5–1 GB adicionales a máximo contexto (128K); a 4K de contexto el overhead es bajo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. El modelo es muy pequeño y no necesita GPUs de alta gama; cualquier GPU con 6 GB de VRAM o más ejecuta IQ4_NL sin problemas.
- Cabe en GPU de consumo: sí, incluso en RTX 3060, RTX 4060 Ti o GPU integradas con VRAM compartida; también en CPU con 2 GB de RAM libre.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, endpoints compatibles con OpenAI (la ficha indica `endpoints_compatible`). No se documenta despliegue con vLLM o TGI para esta versión GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AIME 2024 | MATH 500 | Licencia | Formato principal |
|---|---|---|---|---|---|---|
| **DeepScaleR-1.5B-Preview (i1-GGUF)** | 1,78B | 131.072 | 43,1* | 87,8* | MIT | GGUF |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 128.000 | 28,8 | 82,8 | MIT | safetensors / GGUF |
| Qwen2.5-Math-7B-Instruct | 7B | 32.768 | 16,8 | 80,0 | Apache 2.0 | safetensors |
| Qwen2.5-7B-SimpleRL | 7B | 131.072 | 26,7 | 82,4 | Apache 2.0 | safetensors |

Los resultados con asterisco corresponden a la versión base sin cuantizar; las cuantizaciones IQ pueden degradar ligeramente los benchmarks. DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview-a comparten linaje y licencia MIT, pero DeepScaleR añade entrenamiento RL sobre matemáticas que le da una ventaja notable (43,1 frente a 28,8 en AIME 2024). Las versiones Qwen2.5-7B son significativamente más grandes (mayor coste de cómputo) y obtienen resultados inferiores en AIME 2024 y MATH 500.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo está entrenado sobre datos de matemáticas de competición y puede presentar sesgos hacia formatos de solución esperados (por ejemplo, respuestas en LaTeX); no se documenta evaluación de sesgos en la model card.
- Riesgo de alucinación: al ser un modelo pequeño de 1,78B con RL intensivo, puede producir cadenas de pensamiento plausibles pero incorrectas en problemas fuera de distribución; se recomienda validar soluciones numéricas.
- Limitaciones de idioma: solo inglés; no hay soporte oficial de español ni otros idiomas.
- Contexto: aunque declara 131K tokens, no hay evidencia publicada de calidad de atención en contextos tan largos; puede degradarse en la cola del contexto.
- Restricciones de licencia: licencia MIT en la ficha de Hugging Face, permisiva para uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (Omni-MATH, NuminaMath-CoT y Hendrycks competition_math tienen sus propias condiciones).
- Advertencias de producción: las cuantizaciones IQ están optimizadas para eficiencia, no para máxima fidelidad; para evaluación formal en matemáticas se recomienda usar la versión fp16/bf16 del modelo base o las cuantizaciones Q6_K/Q8_0 del repo hermano. La tokenización y la plantilla ChatML con etiquetas think requieren ajustar drivers (`--jinja` en llama.cpp) para gestionar correctamente el modo de razonamiento.

## Enlaces
- [ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF](https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF)
- [Modelo base: agentica-org/DeepScaleR-1.5B-Preview](https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview)
- [Linaje: deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B)
- [Repo hermano de cuantizaciones estándar: ggufvault/DeepScaleR-1.5B-Preview-GGUF](https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Dataset: AI-MO/NuminaMath-CoT](https://huggingface.co/datasets/AI-MO/NuminaMath-CoT)
- [Dataset: KbsdJames/Omni-MATH](https://huggingface.co/datasets/KbsdJames/Omni-MATH)
- [Dataset: RUC-AIBOX/STILL-3-Preview-RL-Data](https://huggingface.co/datasets/RUC-AIBOX/STILL-3-Preview-RL-Data)
- [Dataset: hendrycks/competition_math](https://huggingface.co/datasets/hendrycks/competition_math)
