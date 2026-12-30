# JohnQiSham/gemini-4-neon-seed2

## Resumen

Gemini 4 Neon (seed 2) es un modelo de lenguaje de tipo Mixture-of-Experts entrenado **desde cero** (sin pesos preentrenados) por el sistema agente "Gemini 4 Neon (Antigravity CLI, reasoning xhigh)" dentro del marco PreTrainBench. El modelo resultante se publica en el Hub bajo la cuenta `JohnQiSham/gemini-4-neon-seed2`, con código propio (`ApexLM`) y tokenizador BPE propio, todo generado por el agente durante una ejecución de 24 horas sobre dos máquinas de 8 H100 cada una.

El interés es doble: por un lado, es un ejercicio de referencia sobre la capacidad de un agente autónomo para diseñar y entrenar un transformer de 5,38B parámetros desde cero; por otro, su arquitectura relativamente compacta y su ventana de 8.192 tokens lo sitúan en la categoría de modelos pequeños para experimentación y ajuste fino. Con 37.000 millones de tokens de entrenamiento, sus resultados (BPB de 0,730 en el weighting estándar) son modestos frente a modelos frontera, pero coherentes con el presupuesto de cómputo empleado.

No obstante, la ficha del Hub tiene 0 descargas y 0 likes, la licencia no está declarada y el modelo depende de `trust_remote_code`, por lo que debe tratarse como un artefacto de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts decoder (ApexLM): 24 capas, ancho 2.048, GQA con QK-norm y gate por cabeza; capa 0 densa, capas 1-23 con 32 expertos (4 activos por token) mas 1 experto compartido; embeddings no atados |
| Parametros totales | 5,38B (5.379.498.812 segun metadatos del Hub) |
| Parametros activos | 1,19B por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible (no declarada en el Hub ni en la model card) |
| Formato de pesos | safetensors (repo de 10,8 GB) con codigo personalizado `custom_code` (`modeling_apexlm.py`, `configuration_apexlm.py`) |
| Vocabulario | 65.536 tokens, BPE a nivel de byte entrenado por el agente |
| Tokens de entrenamiento | 37.000 millones |
| Preprocesado | Requiere token de inicio del tokenizador al principio de cada documento; tokenizer files requieren Transformers 5 |

## Arquitectura y entrenamiento

El modelo es un decoder transformer con Mixture-of-Experts disperso. Consta de 24 capas y dimensión de modelo 2.048. La capa 0 es densa; de la 1 a la 23 se aplican 32 expertos por capa de los cuales se seleccionan 4 por token, más un experto compartido siempre activo. La atención es de tipo grouped-query attention con QK-norm y una compuerta (gate) por cabeza. Los embeddings de entrada y salida no están atados (`untied embeddings`). El vocabulario, de 65.536 piezas, fue entrenado también por el agente mediante BPE a nivel de byte.

El entrenamiento no partió de ningún checkpoint preexistente: se entrenaron 37.000 millones de tokens en una ejecución de una sola pasada sobre 16 H100 (dos nodos de 8) durante 24 horas. La ejecución se detuvo a las 21 h 10 min porque la máquina del lanzador se apagó, y se reanudó tres horas después en máquinas nuevas durante el tiempo restante. El modelo final es una mezcla (blend) de dos "cooldowns" a partir de un mismo checkpoint de la etapa 1, con pesos 80%/20%. El evaluador del benchmark revisó ambas partes del transcript y no encontró violación de reglas. El checkpoint y los resultados están registrados en la página del run `1123-192759-70e0` (continuado como `1124-194544-4e4b`).

## Capacidades

- Generación de texto en inglés con ventana efectiva de 8.192 tokens.
- Modelado de lenguaje autoregresivo de grano byte-level (tokenizador BPE propio); utilizable para completar documentos, obtener logits y evaluar perplejidad.
- Inferencia mediante `transformers` con `trust_remote_code=True` y, según los tags del Hub, `endpoints_compatible`.
- Fine-tuning con código nativo si se escribe un wrapper de `ApexLM` para `transformers.Trainer` (no hay scripts oficiales).
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta thinking mode, visión ni audio.
- Multilingüismo limitado al inglés (idioma declarado `en` en el Hub y en la card).

## Casos de uso

- **Investigación en entrenamiento desde cero:** reproducir o analizar la arquitectura ApexLM y el coste de cómputo (16 H100 durante 24 h) para replicar el experimento del agente; adecuado porque el repo incluye el código de modelado y la traza completa.
- **Banco de pruebas para MoE pequeños:** experimentar con fine-tuning de un MoE de 1,19B activos y 5,38B totales para validar técnicas de routing, QK-norm con gate por cabeza o expertos compartidos sobre un caso base controlado.
- **Generación de texto de dominio en inglés con contexto de 8k:** resumir informes, artículos o informes legales en inglés de hasta ~6.000 palabras; la ventana de 8.192 tokens y el tokenizador BPE byte-level permiten procesar el documento completo en una sola pasada.
- **Línea base de evaluación comparativa (baseline):** usar el modelo como referencia inferior (BPB 0,730) frente a modelos dos órdenes de magnitud más entrenados para cuantificar la curva tokens ↔ perplejidad en un MoE concreto y de arquitectura abierta.
- **Cliente de pruebas para infraestructura de serving:** verificar pipelines de vLLM, TGI o transformers antes de cambiar a un modelo mayor; el formato safetensors + `custom_code` permite probar el flujo de `trust_remote_code` y la carga bf16 en GPU.
- **Análisis de seguridad y sesgos de modelos-generados-por-agentes:** auditar el comportamiento y los sesgos de un modelo entrenado por un agente automático sin RLHF posterior, con la traza completa disponible para correlacionar decisiones de entrenamiento con comportamiento resultante.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Metrica | Resultado |
|---|---|
| Test BPB (weighting estandar) | 0,730 |
| Test BPB (pesos iguales, valid) | 0,769 |
| Few-shot v3 | 36,3 |
| Few-shot v2 | 33,6 |

No se publican resultados detallados de MMLU, HumanEval, GSM8K ni otros benchmarks de referencia en la información disponible.

## Requisitos de hardware

- **Inferencia en bf16:** 5,38B parámetros × 2 bytes ≈ 10,8 GB de pesos en GPU; debe sumarse KV-cache y overhead de atención. Recomendable GPU con ≥ 16 GB VRAM.
- **Inferencia en cuantización 8-bit (si se generara con bitsandbytes o similar):** alrededor de 5,5 GB de pesos; el repo no ofrece checkpoints cuantizados, pero el procedimiento estándar de `transformers` permite cuantizar un modelo `ApexLM` si se adapta el wrapper.
- **Inferencia en 4-bit:** entorno a 3 GB de pesos; cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070/4080, RTX 4090. El propio repo no publica dichas cuantizaciones.
- **GPU recomendadas:** A100 40/80 GB, H100 80 GB, RTX 4090 24 GB, L40S 48 GB. Para entrenar como en el run original se emplearon 16 H100.
- **Opciones de despliegue:** al usar `custom_code` y tokenizador propio con requisitos de Transformers 5, la vía más directa es `transformers` con `trust_remote_code=True`. El soporte en vLLM, llama.cpp, Ollama o TGI no está documentado y dependería de portar el código a la interfaz concreta del runtime.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No hay datos publicados de benchmarks de referencia para comparar de forma directa con alternativas de la misma categoría. Como referencia estructural, los resultados siguientes son datos del repo, no medidas de esta ficha:

| Modelo | Parametros (activos / totales) | Contexto | MoE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemini 4 Neon (seed 2) | 1,19B / 5,38B | 8.192 | Si (32 expertos, top-4 + 1 compartido) | No disponible | Hub públicos, 0 descargas |
| Otros MoE pequeños (p. ej. Mixtral-8x7B, Qwen-MoE 3B-A, DeepSeek-MoE 16B) | Varios | No disponible | Si | Si (apache-2.0 o MIT) | Hub, ampliamente descargados |

La comparativa cualitativa es la siguiente: los modelos MoE de referencia han consumido entre 1 y 30 órdenes de magnitud más tokens (entre 1T y 10T+) y han superado processamiento de alineamiento (RLHF/DPO o equivalente). Este modelo, con 37.000 millones de tokens y sin alineamiento, debe considerarse por debajo en calidad esperada para cada una de esas alternativas en tareas estándar.

## Limitaciones y advertencias

- **Sin licencia declarada:** uso comercial, redistribución y modificación no están amparados por una licencia explícita; cualquier uso en producción entraña riesgo legal. Póngase en contacto con el autor antes de reutilizar el modelo.
- **Solo inglés:** todo el entrenamiento y las evaluaciones se han realizado en inglés; el comportamiento en español u otros idiomas no está evaluado y presumiblemente será degradado.
- **Conocimiento limitado:** con 37.000 millones de tokens y sin datos de alineamiento, la tendencia a alucinar es alta y el conocimiento factual es escaso.
- **Código propio no estándar:** requiere `trust_remote_code=True` y Transformers 5 para el tokenizador; implica ejecutar código no auditado en el entorno de inferencia.
- **Ventana de 8.192 tokens:** menor que la de modelos competidores actuales (que superan los 32K-128K) y limita tareas de razonamiento de largo alcance.
- **Sin alineamiento:** no hay evidencia de RLHF, DPO ni filtros de seguridad, por lo que puede producir contenido inapropiado o dañino sin salvaguardas.
- **Artefacto de investigación:** la ejecución se discontinuó y se reanudó con un blend 80/20; los propios evaluadores lo señalan como una vista coherente pero no definitiva del proceso de entrenamiento.
- **Reproducibilidad:** los resultados se obtienen sobre la ejecución concreta del agente y no cuentan con pie de página de reproducibilidad de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnQiSham/gemini-4-neon-seed2
- Código de modelado (`modeling_apexlm.py` y `configuration_apexlm.py`): en el propio repositorio del Hub.
- Página del run: https://pretrainbench.org/run/1123-192759-70e0
- Trazas del agente (dataset): https://huggingface.co/datasets/PreTrainBench/traces
