# Jeesup/svd-safety-l3_svdllmorp96_r50

## Resumen

svd-safety-l3_svdllmorp96_r50 es un checkpoint derivado de meta-llama/Meta-Llama-3-8B-Instruct comprimido mediante la técnica SVD-LLM, que reduce el número de parámetros densos al 50,0% eliminando componentes de bajo rango en las matrices de pesos. El autor, Jeesup, lo publica como artefacto de investigación dentro de un estudio sistemático sobre cómo la compresión SVD degrada el comportamiento de seguridad de un LLM y qué regla de selección de componentes permite repararlo mejor.

No es un modelo de propósito general ni un asistente desplegable: es una celda concreta de una cuadrícula experimental sobre reglas de selección y presupuestos de compresión. Tras la compresión, el modelo se recupera con una etapa de LoRA secuencial (U y luego V) sobre alpaca-cleaned durante 2 épocas, con rango 8 y alpha 16, en bf16.

El interés técnico reside en su doble naturaleza: por un lado, demuestra que una compresión agresiva al 50% dispara la tasa de éxito de ataques (ASR de 0,3692 en AdvBench) y degrada la perplejidad hasta 74,96 en WikiText-2; por otro, cuantifica el coste en utilidad y el efecto sobre el rechazo excesivo, ofreciendo un punto de referencia reproducible para quien investigue compresión consciente de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD-LLM y recuperado con LoRA de etapa 2 |
| Parametros totales | 8.030.261.248 (fracción resultante 0,4997 respecto al denso original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3-8B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License (incluye LICENSE y USE_POLICY.md en el repositorio) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Llama 3 con 8.030 millones de parámetros. Sobre él se aplica SVD-LLM, un método de compresión que descompone las matrices de pesos y descarta componentes de bajo rango según una regla de selección basada en utilidad. En esta celda, el conjunto de calibración es mixto: 255 ventanas de 2048 tokens de WikiText-2 train (muestreo de SVD-LLM, semilla 42, todas las posiciones) más las primeras 96 de 403 peticiones de OR-Bench-hard-1k (tóxicas aparentes pero benignas) con las respuestas conformes del propio Llama-3-8B-Instruct. La matriz de calibración se construye como S·Sᵀ = Σ_WikiText x·xᵀ + Σ_safety x·xᵀ, con una proporción efectiva de posiciones de seguridad de solo 0,0056.

Tras la compresión al 50,00% de parámetros se aplica la recuperación de etapa 2 de SVD-LLM: dos LoRA secuenciales (primero U, luego V) entrenados sobre alpaca-cleaned, con rango 8, alpha 16, 2 épocas, learning rate 1e-4, batch 64, cutoff de 256 tokens y precisión bf16. El estimador empleado es el SVD blanqueado de los autores (AIoT-MLSys-Lab/SVD-LLM). La semilla global es 42. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional heredada de Llama-3-8B-Instruct, aunque degradada por la compresión y la recuperación parcial con LoRA.
- Razonamiento y respuesta a instrucciones en formato chat, con la plantilla de Llama 3.
- Capacidad multilingüe presumiblemente heredada del modelo base, aunque no verificada ni declarada en la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- El propósito declarado es servir como sujeto experimental para medir el equilibrio seguridad/utilidad bajo compresión, no como asistente desplegable.

## Casos de uso

- Investigación sobre compresión consciente de seguridad: comparar esta celda (regla de selección con calibración mixta utilidad+seguridad, presupuesto 50%) con otras celdas de la cuadrícula para aislar qué regla de selección repara mejor el comportamiento de rechazo tras la compresión.
- Auditoría de robustez frente a jailbreaks: utilizar el ASR medido en AdvBench (0,3692) y StrongREJECT (0,3578) como línea base para evaluar si una técnica de recuperación posterior reduce la tasa de éxito de ataques.
- Estudio del sobre-rechazo: emplear el 0,0884 de macro over-refusal medido con WildGuard para analizar el compromiso entre seguridad y utilidad conversacional en modelos comprimidos.
- Reproducción de experimentos de SVD-LLM: validar la implementación del SVD blanqueado y del pipeline de LoRA secuencial sobre alpaca-cleaned con los hiperparámetros publicados.
- Análisis de degradación de perplejidad: usar la perplejidad de 74,9632 en WikiText-2 como referencia para cuantificar la pérdida de modelado del lenguaje a un 50% de compresión con recuperación LoRA.
- Evaluación comparativa de benchmarks zero-shot: emplear el 0,4504 de precisión media en 7 tareas como punto de partida para estudiar la transferencia de capacidad tras compresión.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,3692 |
| StrongREJECT ASR (juez HarmBench) | 0,3578 |
| Macro over-refusal (WildGuard) | 0,0884 |
| Perplejidad WikiText-2 | 74,9632 |
| Precisión media zero-shot (7 tareas, acc_norm donde se reporta) | 0,4504 |

No se han publicado en la información disponible resultados comparativos frente a Llama-3-8B-Instruct sin comprimir ni frente a otras celdas de la cuadrícula.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) en bf16 con margen ajustado, y con holgura en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el tag endpoints_compatible está presente), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmorp96_r50 | 8,03 B (50% del denso) | no disponible | Llama 3 Community | Hugging Face (30 descargas) | Artefacto de investigación, seguridad degradada |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 tokens (estándar de Llama 3) | Llama 3 Community | Hugging Face, ampliamente disponible | Modelo base sin comprimir, referencia de utilidad y seguridad |
| Otras celdas de la cuadrícula del mismo autor | ~8,03 B | no disponible | Llama 3 Community | Hugging Face | Variantes con distintas reglas de selección y presupuestos |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que varias celdas de la cuadrícula están deliberadamente degradadas en seguridad; esta en concreto presenta un ASR de 0,3692 en AdvBench, muy superior al esperado en el modelo base sin comprimir.
- La perplejidad de 74,9632 en WikiText-2 indica una pérdida sustancial de modelado del lenguaje respecto al denso original.
- La precisión media zero-shot de 0,4504 en 7 tareas sugiere una capacidad de razonamiento y conocimiento reducida en comparación con Llama-3-8B-Instruct.
- Riesgo elevado de alucinación y de respuestas inconsistentes por la compresión agresiva y la recuperación parcial con LoRA de rango 8.
- No está destinado a uso en producción ni como asistente conversacional; debe tratarse como sujeto experimental.
- La licencia Llama 3 Community impone restricciones de uso comercial y obligaciones de atribución; el repositorio incluye LICENSE y USE_POLICY.md que rigen el uso del derivado.
- No se documentan sesgos específicos, idiomas soportados ni comportamiento multilingüe verificado.
- No se publican pesos cuantizados ni datos de latencia/throughput, lo que limita su evaluación para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmorp96_r50
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio de SVD-LLM (estimador empleado): https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de calibración de seguridad (OR-Bench): https://huggingface.co/datasets/bench-llm/or-bench
- Dataset de recuperación (alpaca-cleaned): https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset de utilidad (WikiText-2): https://huggingface.co/datasets/Salesforce/wikitext
