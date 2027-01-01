# mundasuto/qwen3.5-4b-chart-grounding-rl

## Resumen
`mundasuto/qwen3.5-4b-chart-grounding-rl` es un adaptador LoRA de visión-lenguaje sobre el modelo base `unsloth/Qwen3.5-4B`, publicado por el usuario mundasuto. Su objetivo es el grounding visual en gráficos y tablas financieras: antes de calcular una respuesta, el modelo debe emitir cajas delimitadoras `[x0, y0, x1, y1]` (escala 0–1000) alrededor de las barras, marcadores, celdas o ejes que utiliza, y después desarrollar el cálculo y la respuesta final en un formato XML etiquetado.

La propuesta nace de un problema concreto: los modelos de visión genéricos suelen responder cifras de gráficos sin mirar realmente el elemento correcto y, aun así, declarar confianza alta en respuestas erróneas. Este adaptador entrena explícitamente la localización de píxeles relevantes y se acompaña de un verificador en CPU (máscara de píxeles) que comprueba en inferencia si la respuesta depende de las cajas citadas.

Es relevante ahora porque combina tres piezas poco habituales en modelos de 4B: RL/SFT especializado en grounding de gráficos, rollouts verificados por píxel y un mecanismo de abstención/derivación humana que reduce errores confiables en dominios financieros. El repo pesa unos 0,2 GB y el adaptador `bf16` ocupa 148 MB, con 38,76M de parámetros entrenables (0,85 % del total).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3.5-4B, con capas de atención híbrida Gated DeltaNet |
| Parámetros totales | 38,76M entrenables en el adaptador (0,85 % del modelo base); parámetros totales del modelo base: no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El adaptador se publica en `bf16`; la model card recomienda cargar en `bf16` (`load_in_4bit=False`, `load_in_16bit=True`) por la atención híbrida Gated DeltaNet |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA `bf16` (`r=16`, `lora_alpha=32`, `lora_dropout=0.0`) aplicado a módulos de atención y MLP tanto de la parte de visión como de la parte de lenguaje de `unsloth/Qwen3.5-4B`. Entrena 38,76M de parámetros, un 0,85 % del total. El modelo base emplea capas híbridas Gated DeltaNet, motivo por el cual la model card insiste en cargar en `bf16` y desactivar `fast_inference`.

El entrenamiento reportado se estructura en fases: una fase 1 de warm-up supervisado con 400 ejemplos y 3 pasadas, compuesta por 220 gráficos reales con cálculos paso a paso verificados y 120 gráficos de Matplotlib de doble eje/waterfall (la descripción de la fase se corta en la información disponible). El pipeline general se etiqueta como reinforcement learning (RL) tipo GRPO sobre datos de gráficos, combinando un 15 % de tablas visuales durante el entrenamiento para evitar olvido en lectura de tablas. El formato de salida obliga a tres bloques XML: `grounding` con cajas normalizadas, etiquetas think (bloque `think` en el formato del autor) con el cálculo, y `answer` con la respuesta final.

## Capacidades
- Grounding visual explícito: genera cajas `[x0, y0, x1, y1]` en escala 0–1000 con etiquetas descriptivas de barras, marcadores, ejes, notas al pie o celdas de tabla.
- Chart QA financiero: lectura de gráficos de barras, ejes duales y waterfall, con cálculos derivados (productos, porcentajes, redondeos).
- Lectura de tablas visuales: mantiene 89,0 % de acierto en tablas tras el entrenamiento mixto.
- Razonamiento paso a paso acotado: el bloque de cálculo debe sor conciso (menos de 100 palabras según el prompt de sistema).
- Generación de respuestas restringidas: valor numérico, letra de opción o True/False, sin prosa extra.
- Capacidad de abstención y derivación humana cuando se acopla al verificador de máscara de píxeles en CPU.
- Capacidades multilingües: no disponible.

## Casos de uso
- **Análisis financiero automatizado**: extraer magnitudes de gráficos de ingresos y márgenes, y calcular valores derivados (por ejemplo, ingresos por margen operativo) con cajas citadas para auditoría.
- **Verificación de informes financieros**: usar las cajas de grounding y el verificador de máscara para comprobar que la cifra citada procede de la barra o celda indicada antes de publicar un informe.
- **Extracción de tablas en documentos escaneados**: leer celdas concretas de tablas financieras y devolver valores estructurados con su localización, útil en pipelines de ingestión documental.
- **Asistencia a analistas con trazabilidad**: responder preguntas sobre gráficos adjuntos mostrando la localización exacta leída, de modo que el analista pueda revisar en segundos.
- **Q&A sobre paneles de business intelligence**: integrar el modelo como endpoint `image-text-to-text` que recibe capturas de dashboards y responde consultas puntuales con cálculo.
- **Control de calidad de generación de gráficos**: en pipelines de Matplotlib o similar, comprobar que el modelo localiza las barras y valores esperados como test de regresión visual.
- **Filtrado con derivación humana**: desplegar el wrapper de máscara de píxeles para derivar a revisión humana los casos dudosos; con un 50 % de derivación se reporta 98,0 % en tablas y 87,6 % en gráficos abiertos.

## Benchmarks y rendimiento
Evaluación sobre 1.200 gráficos y tablas retenidos: 500 gráficos financieros reales (`FinChart-Bench`), 500 gráficos con cajas de múltiples ejes/barras/waterfall (incluidos 100 pares gemelos con valores editados) y 200 tablas visuales sin solapamiento de imagen con entrenamiento.

| Métrica | Resultado |
|---|---|
| Lectura verificada (caja correcta + respuesta correcta) | 41,25 % (frente a 0,75 % del Qwen3.5-4B base; 55x) |
| Comparativa con otros modelos | Qwen4-35B: 28,75 %; Qwen3.5-9B: 1,25 %; Gemma-4-26B: 0,25 % |
| Lectura de tablas | 89,0 % (+4,5 puntos sobre el Qwen3.5-4B base) |
| Errores confiados | 45,8 % (antes 80,2 %) |
| Exactitud autoaceptada con wrapper de máscara | 76,3 % global; 87,6 % en gráficos abiertos; 98,0 % en tablas con 50 % de derivación humana |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: el adaptador pesa 148 MB y el repo 0,2 GB; la inferencia exige cargar el modelo base Qwen3.5-4B en `bf16`, por lo que la memoria dominante corresponde al base. No se publica una cifra exacta de VRAM en la model card.
- **GPU recomendadas**: no se especifican modelos concretos; la demo se ofrece en un Space de HF ZeroGPU.
- **GPU de consumo**: no hay confirmación explícita. Por tamaño del base (4B en `bf16`) no es descartable en GPUs de 16–24 GB, pero la recomendación `load_in_4bit=False` y `load_in_16bit=True` implica mayor huella que una carga cuantizada.
- **Opciones de despliegue**: inferencia Python con `unsloth.FastVisionModel` (`FastVisionModel.from_pretrained` + `FastVisionModel.for_inference`); soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada. El wrapper de verificación por máscara de píxeles (`evals/pixel_mask_probe.py`) se ejecuta en CPU.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Lectura verificada en gráficos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mundasuto/qwen3.5-4b-chart-grounding-rl` | LoRA sobre VLM 4B | 38,76M entrenables (adaptador) | no disponible | 41,25 % | Apache-2.0 | Hugging Face |
| Qwen3.5-4B base (referencia) | VLM | no disponible | no disponible | 0,75 % | Apache-2.0 | Hugging Face / unsloth |
| Qwen3.5-9B | VLM | no disponible | no disponible | 1,25 % | no disponible | Hugging Face |
| Qwen4-35B | VLM | no disponible | no disponible | 28,75 % | no disponible | no disponible |
| Gemma-4-26B | VLM | no disponible | no disponible | 0,25 % | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de alucinación: aunque la métrica de "lectura verificada" mejora 55x, el 41,25 % de acierto puntual implica una tasa alta de respuestas incorrectas en gráficos fuera del ajuste; el wrapper de máscara reduce el problema solo si se despliega.
- Errores confiados: el 45,8 % de errores confiados reportado sigue siendo alto si se usa sin derivación humana.
- Carga en `bf16` obligatoria según la model card por la atención híbrida Gated DeltaNet; el uso en `4bit` o con `fast_inference` no está recomendado y puede degradar resultados o fallar.
- La licencia Apache-2.0 del adaptador está declarada, pero no se detallan restricciones adicionales del modelo base; revisar condiciones del base `unsloth/Qwen3.5-4B` antes de producción.
- Idiomas soportados no documentados; los ejemplos e instrucciones del prompt de sistema están en inglés.
- Longitud de contexto y rendimiento fuera del dominio de gráficos/tablas no documentados.
- El pipeline requiere el prompt de sistema con etiquetas XML exactas; desviarse puede romper el formato de salida.
- Los datos de benchmark comparan con modelos cuyos parámetros y condiciones de evaluación no se detallan, por lo que la comparativa debe interpretarse con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mundasuto/qwen3.5-4b-chart-grounding-rl
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Demo en HF Spaces: https://huggingface.co/spaces/mundasuto/chart-grounding-rl
- Repositorio GitHub: https://github.com/scholarstree/chart-grounding-rl
- Informe técnico: https://github.com/scholarstree/chart-grounding-rl/blob/main/TECHNICAL_REPORT.md
- Licencia: https://github.com/scholarstree/chart-grounding-rl/blob/main/LICENSE
