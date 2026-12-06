# mradermacher/Zen-0.5-Small-GGUF

## Resumen

Zen-0.5-Small es un modelo de lenguaje de aproximadamente 596 millones de parámetros, desarrollado por ZEN-PRODUCT y publicado bajo licencia Apache 2.0. Se trata de un modelo de tipo small-language-model, afinado mediante SFT (supervised fine-tuning) y LoRA sobre una base con arquitectura de la familia Qwen3, con soporte principal para inglés y ruso. Esta ficha documenta la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados.

El modelo está orientado a generación de texto conversacional y ha sido entrenado sobre una mezcla de datasets de instrucciones, matemáticas, código y conversación (OpenHermes-2.5, UltraChat 200k, SlimOrca, Tulu-3 SFT mixture, Orca-Math, NuminaMath-CoT, GSM8K, Magicoder, Aya, entre otros), lo que sugiere un enfoque generalista de instrucciones. Su tamaño reducido lo hace adecuado para inferencia en CPU y GPU de consumo.

La relevancia de esta ficha radica en que el repositorio original de pesos no incluye una model card técnica detallada; la información disponible proviene de los metadatos de Hugging Face y de la model card del cuantizador. Por tanto, varios datos técnicos (longitud de contexto, composición exacta del entrenamiento, benchmarks) no están confirmados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el repo base |
| Tamano del repo | 5,7 GB |
| Modelo base | ZEN-PRODUCT/Zen-0.5-Small |
| Tipo de ajuste | SFT + LoRA |

## Arquitectura y entrenamiento

La información disponible indica que Zen-0.5-Small se basa en una arquitectura transformer de la familia Qwen3, según los tags del repositorio, con aproximadamente 596 millones de parámetros totales. El modelo ha sido afinado mediante SFT (supervised fine-tuning) y LoRA sobre el modelo base ZEN-PRODUCT/Zen-0.5-Small. No se dispone de detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

Los datasets declarados en los metadatos incluyen mezclas de instrucciones y conversación (teknium/OpenHermes-2.5, HuggingFaceH4/ultrachat_200k, Open-Orca/SlimOrca-Dedup, allenai/tulu-3-sft-mixture), matemáticas (microsoft/orca-math-word-problems-200k, AI-MO/NuminaMath-CoT, openai/gsm8k), código (ise-uiuc/Magicoder-OSS-Instruct-75K), multilingüe (CohereLabs/aya_dataset) y corpus de preentrenamiento y texto general (HuggingFaceFW/fineweb-2, wikimedia/wikipedia, HuggingFaceTB/smollm-corpus). No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y ruso.
- Razonamiento básico y resolución de problemas matemáticos, dado el entrenamiento sobre Orca-Math, NuminaMath-CoT y GSM8K.
- Generación de código, respaldada por el dataset Magicoder-OSS-Instruct-75K.
- Instrucciones generales y seguimiento de prompts, gracias a la mezcla de datasets SFT.
- Soporte multilingüe limitado a inglés y ruso (según los metadatos de idioma).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional ligero en inglés o ruso: el modelo puede gestionar diálogos multi-turno en aplicaciones de chat con requisitos de hardware mínimos, al caber en cuantizaciones de 0,4-0,7 GB.
- Generación de texto en dispositivos de borde (edge): su tamaño permite ejecutarlo en CPU o GPUs integradas, útil para asistentes locales sin conexión.
- Filtrado y clasificación de texto: puede emplearse para tareas de etiquetado o resumen simple en pipelines de procesamiento por lotes donde el coste por token es crítico.
- Prototipado rápido de aplicaciones de IA: sirve como modelo de referencia para validar pipelines de inferencia con llama.cpp u Ollama antes de escalar a modelos mayores.
- Soporte educativo y de práctica de idiomas: su cobertura de inglés y ruso lo hace adecuado para ejercicios de conversación y corrección básica.
- Generación de código en entornos con recursos limitados: puede asistir en tareas de autocompletado o explicación de fragmentos de código, aunque con menor fiabilidad que modelos mayores.
- Experimentación en investigación: útil como baseline pequeño para estudios de cuantización, ajuste fino o evaluación de técnicas de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB en cuantizaciones Q2_K a Q8_0; unos 1,3 GB en f16.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en GPU integradas y CPU.
- Cabe holgadamente en GPU de consumo, incluidas las de gama baja con 4 GB de VRAM o menos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los pesos originales en safetensors pueden servirse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen-0.5-Small (este) | ~0,6 B | no disponible | Apache 2.0 | GGUF + safetensors |
| Qwen2.5-0.5B | ~0,5 B | 32 K (según versión) | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | ~0,36 B | 8 K (según versión) | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B | ~2 B | 8 K | Gemma license | safetensors, GGUF |

Nota: los datos de los modelos comparativos son orientativos y pueden variar según la versión; no se dispone de benchmarks del modelo evaluado para una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje de tamaño reducido, el riesgo de generar información incorrecta o inventada es elevado, especialmente en dominios especializados.
- Sesgos: no se documentan evaluaciones de sesgo; la mezcla de datasets puede introducir sesgos de los corpus de origen (web, Wikipedia, instrucciones sintéticas).
- Limitaciones de idioma: solo se declaran inglés y ruso; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: se desconoce la longitud máxima de contexto soportada, lo que limita su uso en tareas que requieran ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento por posibles restricciones heredadas.
- Producción: la falta de benchmarks y de documentación técnica detallada desaconseja su uso en producción sin una evaluación previa propia.
- Esta ficha documenta una cuantización de terceros (mradermacher); la calidad puede diferir de los pesos originales según el tipo de cuantización elegido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zen-0.5-Small-GGUF
- Modelo base: https://huggingface.co/ZEN-PRODUCT/Zen-0.5-Small
- Página de descargas del cuantizador: https://hf.tst.eu/model#Zen-0.5-Small-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
