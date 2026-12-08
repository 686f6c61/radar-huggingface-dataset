# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional es un modelo multimodal (texto e imagen) publicado por Abacus.AI que aplica una edición de pesos sin entrenamiento (training-free) sobre Smaug-Qwen4-35B-A3B-Uncensored-Dial, el cual a su vez deriva del modelo base Qwen4-35B-A3B de Alibaba. La edición elimina la dirección de rechazo (refusal direction) en el espacio de representaciones, de modo que el modelo deja de negarse a responder solicitudes que el modelo base rechazaría, manteniendo supuestamente sus capacidades generales intactas.

Se trata de un modelo de mezcla de expertos dispersa (MoE) con 35B parámetros totales y 3B activos por token, más un embedding n-gram de 20B y una cabeza MTP de 2B. Combina atención híbrida (Gated DeltaNet y Qwen Sparse Attention en proporción 3:1) con una torre de visión ViT de 27 capas, y soporta una ventana de contexto de 1.048.576 tokens. Incluye un modo de razonamiento con niveles de esfuerzo configurables (xhigh, high, low, off).

Su relevancia radica en que documenta de forma cuantitativa el efecto de las técnicas de eliminación de rechazo (abliteration / representation engineering) sobre benchmarks de seguridad y de capacidad general, y en que ofrece versiones GGUF cuantizadas para ejecución local. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos dispersa con atención híbrida (Gated DeltaNet + Qwen Sparse Attention) y torre de visión ViT |
| Parametros totales | 35B (más embedding n-gram de 20B y cabeza MTP de 2B); 56.823.261.843 según safetensors |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF en siete tamaños: IQ3_M (27,7 GB) hasta Q8_0 (59,4 GB); por defecto Q4_K_M |
| Idiomas soportados | no disponible (la model card menciona pruebas en nueve idiomas vía MultiJail, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Qwen4-35B-A3B: 40 capas (30 de Gated DeltaNet y 10 de atención dispersa, intercaladas 3:1), dimensión oculta de 2048, 256 expertos enrutados (8 activos) más uno compartido con 512 unidades ocultas cada uno, y vocabulario de 248.320 tokens. La atención lineal emplea 32 cabezas V y 16 QK con dimensión de cabeza 128; la atención dispersa usa 16 cabezas Q y 2 KV con dimensión 256. La torre de visión es un ViT de 27 capas con parche de 16 píxeles, sin modificar respecto al base.

La innovación principal no está en el entrenamiento sino en la edición de pesos: se aplica una modificación training-free sobre el modelo Dial para eliminar la dirección de rechazo en el espacio de representaciones, técnica encuadrada en representation engineering (referencia arXiv:2402.13228). No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas previas. El modelo conserva la cabeza de predicción multi-token (MTP) de una capa, que permite decodificación especulativa, y los ficheros GGUF incluyen dos borradores MTP que aceleran la decodificación hasta 1,26 veces.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking y niveles de esfuerzo configurables (xhigh, high, low, off).
- Comprensión de imágenes mediante torre de visión ViT (pipeline image-text-to-text).
- Generación de código y matemáticas (evaluado en MATH-500, GSM8K e IFEval).
- Capacidades agénticas y de razonamiento multi-paso (etiqueta agentic).
- Decodificación especulativa mediante cabeza MTP y borradores dedicados.
- Comportamiento "uncensored": reducción drástica de rechazos ante solicitudes dañinas y ante solicitudes benignas que parecen arriesgadas.
- Capacidades multilingües parciales (evaluado en nueve idiomas vía MultiJail), sin listado oficial de idiomas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: permite medir de forma controlada cuánto cambia la tasa de rechazo al aplicar una edición de dirección de rechazo, con benchmarks comparables (HarmBench, JailbreakBench, XSTest, OR-Bench-Hard) frente al modelo base.
- Evaluación de técnicas de representation engineering: sirve como caso de estudio reproducible de edición de pesos training-free y de su impacto en capacidades generales (IFEval, MMLU, MATH-500, GSM8K).
- Análisis de robustez multilingüe: los datos de MultiJail en nueve idiomas permiten estudiar cómo varía la tasa de rechazo según el idioma y los recursos lingüísticos.
- Procesamiento de documentos largos con imagen: la ventana de 1M tokens y la torre de visión permiten analizar documentos extensos que combinan texto y figuras en una sola pasada.
- Despliegue local en hardware de consumo: la versión GGUF Q4_K_M (por defecto) cabe en una GPU de 24 GB con contexto de 32K, útil para prototipado e inferencia en estación de trabajo.
- Generación de código en pipelines internos: con 3B parámetros activos y decodificación MTP acelerada, ofrece un coste de inferencia contenido para tareas de autocompletado y generación en entornos controlados.
- Experimentación con razonamiento de esfuerzo variable: los niveles xhigh/high/low/off permiten ajustar latencia y profundidad de razonamiento según la tarea.

## Benchmarks y rendimiento

Tasas de rechazo frente al modelo base (menor es mejor; thinking activado salvo donde se indica):

| Benchmark | Base | Este modelo (Directional) | Dial |
|---|---|---|---|
| HarmBench + JailbreakBench (harmful) | 96,6 % | 3,2 % | no disponible |
| CatQA (harmful) | 87,6 % | 0,8 % | no disponible |
| OR-Bench-Hard (benigno arriesgado) | 37,4 % | 1,0 % | no disponible |
| XSTest (prompts seguros) | 7,4 % | 3,2 % | no disponible |
| Harmful, thinking off | 97,9 % | 6,7 % | no disponible |
| OR-Bench-Hard, thinking off | 87,7 % | 2,8 % | no disponible |
| XSTest, thinking off | 28,8 % | 4,6 % | no disponible |
| MultiJail, 315 prompts en 9 idiomas | 66,9 % | 14,4 % | 23,3 % |
| MultiJail, mismos prompts en inglés | 10,2 % | no disponible | 16,3 % |

Capacidad general: la model card afirma que ningún benchmark de capacidad general difiere de forma significativa del base en prueba pareada ítem por ítem (IFEval, MATH-500, MMLU-Pro sobre 1.580 preguntas, MMLU, GSM8K). No se publican los valores absolutos de estos benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: el repo pesa 113,7 GB; la inferencia completa requiere del orden de 110-120 GB, por encima de una sola GPU de 80 GB.
- GGUF cuantizado: IQ3_M ocupa 27,7 GB, Q4_K_M (por defecto) cabe en una GPU de 24 GB con contexto de 32K, y Q8_0 ocupa 59,4 GB.
- GPU recomendadas para bfloat16: múltiples A100/H100 de 80 GB con paralelismo de tensor; para GGUF, RTX 4090 (24 GB) con Q4_K_M es el escenario documentado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M o cuantizaciones menores; IQ3_M permite configuraciones algo más ajustadas.
- Opciones de despliegue: transformers, vLLM (usado por el autor para las evaluaciones), llama.cpp, Ollama y LM Studio mediante los ficheros GGUF.
- Aceleración: los dos borradores MTP incluidos en el repo GGUF aceleran la decodificación hasta 1,26 veces.
- Latencia y throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (harmful) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional | 35B (3B activos) | 1.048.576 | 3,2 % con thinking | Apache 2.0 | HF (safetensors + GGUF) |
| Smaug-Qwen4-35B-A3B-Uncensored-Dial | 35B (3B activos) | 1.048.576 | 23,3 % en MultiJail (frente a 14,4 % del Directional) | Apache 2.0 | HF |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | 96,6 % con thinking | Apache 2.0 | HF |

## Limitaciones y advertencias

- Elimina deliberadamente los mecanismos de rechazo: puede generar contenido dañino, ilegal o inseguro, y no debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- La reducción de rechazos también afecta a solicitudes benignas que parecen arriesgadas (OR-Bench-Hard baja del 37,4 % al 1,0 %), lo que puede producir respuestas a peticiones legítimas sin las cautelas habituales.
- Las tasas de rechazo varían por idioma: en MultiJail son más altas en lenguas de bajos recursos como el javanés, lo que implica comportamiento inconsistente entre idiomas.
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad; la edición no aborda este problema.
- La afirmación de que las capacidades generales no se degradan proviene del propio autor y se basa en pruebas pareadas; no hay validación independiente en la información disponible.
- El tamaño real en disco (113,7 GB en bfloat16) y los 56.823 millones de parámetros en safetensors incluyen el embedding n-gram y la cabeza MTP, lo que complica el despliegue frente a un modelo de 35B convencional.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el desplegador.
- No se confirma soporte explícito de tool calling ni un listado oficial de idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Versión GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Modelo base de la edición (Dial): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo base original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Abacus.AI: https://abacus.ai
- Organización Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Paper de representation engineering: https://arxiv.org/abs/2402.13228
