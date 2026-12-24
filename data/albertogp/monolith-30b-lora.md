# albertogp/Monolith-30B-lora

## Resumen
Monolith-30B es un ajuste fino (fine-tune) especializado en programación del modelo base Muse Glimmer 1.5 de 30.000 millones de parámetros, desarrollado por el usuario albertogp. El objetivo es reforzar las capacidades de resolución de problemas algorítmicos y razonamiento competitivo sobre trazas curadas, manteniendo los canales de razonamiento nativos del modelo base.

El entrenamiento se realizó mediante QLoRA supervisado (SFT) con la librería Unsloth, con rango LoRA 32 y alpha 64, sobre un total de 4.000 muestras procedentes de NVIDIA OpenCodeReasoning (3.500) y open-r1 codeforces-cots (500). El resultado es un adaptador LoRA publicado en formato safetensors de aproximadamente 0,9 GB, no un modelo completo de pesos fusionados.

Su relevancia radica en que muestra un flujo de trabajo reproducible de especialización de bajo coste sobre un modelo de 30B con razonamiento estructurado, aunque la ausencia de benchmarks publicados y de documentación sobre idiomas o resultados limita su evaluación objetiva para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse Glimmer 1.5, modelo base de Meta); detalles internos no disponibles |
| Parametros totales | No disponible (el modelo base se denomina Muse-Glimmer-1.5-30B; el repo publicado contiene un adaptador LoRA de ~0,9 GB) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Entrenamiento en 4-bit (bnb-4bit de Unsloth); cuantizaciones publicadas no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento
El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, cargado a través de la versión cuantizada en 4 bits de Unsloth (`unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`). Sobre esa base se aplicó QLoRA SFT con r=32, lora_alpha=64 y `use_rslora=True`, manteniendo congelado el codificador de visión del modelo base para centrar el ajuste en las capacidades textuales de código y razonamiento.

Los datos de entrenamiento suman 4.000 muestras: 3.500 de `nvidia/OpenCodeReasoning` (split_0) y 500 de `open-r1/codeforces-cots`, orientadas a trazas de razonamiento algorítmico y programación competitiva. Se empleó mascado de pérdida solo en las respuestas (`train_on_responses_only`), preservando los canales de razonamiento nativos del modelo base (etiquetas think con destinos `to=self` y `to=user`). El entrenamiento usó un learning rate de 0,0001 con planificador coseno durante una sola época.

## Capacidades
- Generación de código especializada en problemas algorítmicos y de programación competitiva.
- Razonamiento estructurado mediante los canales nativos del modelo base (etiquetas think).
- Soporte de tool calling y function calling según la configuración recomendada de vLLM (`--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`).
- Compatible con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Capacidades vision: el codificador de visión del modelo base se mantuvo congelado; el comportamiento resultante no está documentado.
- Capacidades multilingües: no disponibles (no se enumeran idiomas).

## Casos de uso
- Generación de soluciones a problemas de programación competitiva: el ajuste sobre trazas de Codeforces orienta al modelo a producir razonamiento paso a paso y código correcto para problemas algorítmicos.
- Asistente de refactorización y depuración de código: el modelo puede analizar fragmentos de código y proponer correcciones con justificación, aprovechando el canal de razonamiento.
- Integración en pipelines de CI/CD con tool calling: la configuración de vLLM con parsers `muse_glimmer` permite que el modelo invoque herramientas de compilación, tests o análisis estático en flujos automatizados.
- Enseñanza de algoritmos: el modelo puede explicar el razonamiento detrás de una solución, útil en plataformas educativas para mostrar cadenas de pensamiento.
- Generación de tests unitarios: a partir de una especificación o de código dado, el modelo puede producir casos de prueba y bordes, con contexto de 8.192 tokens para cubrir módulos medianos.
- Prototipado de scripts de análisis de datos: el modelo puede traducir requisitos en scripts de Python y justificar las decisiones de diseño.
- Evaluación comparativa de modelos: sirve como referencia para estudios de transferencia con LoRA y ajuste en dominios específicos de código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo base de 30B en 4-bit, se suele necesitar del orden de 16–20 GB para los pesos, más memoria para el contexto de 8.192 tokens; el adaptador LoRA añade menos de 1 GB.
- GPU recomendadas: no especificadas. Para un modelo de 30B a 4 bits son adecuadas GPUs profesionales (A100 40/80 GB, H100) o consumer de gama alta con 24 GB (RTX 4090), sujeto a verificación con el modelo base real.
- Idiomas: no aplica; verificación de encaje en consumer GPU pendiente de pruebas con el modelo base completo.
- Despliegue: se recomienda vLLM con `--reasoning-parser muse_glimmer`, `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`. llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de resultados de rendimiento del modelo ni de datos de sus competidores directos, por lo que la comparación numérica no está disponible. A nivel estructural, se puede situar frente a:

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Monolith-30B-lora | Base 30B + LoRA (~0,9 GB) | 8.192 | Apache-2.0 | Adaptador LoRA sobre Muse Glimmer 1.5; sin benchmarks publicados |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible en esta ficha | Modelo base de Meta del que deriva el adaptador |
| Code Llama 34B Instruct | 34B | 16.384 | Llama 2 Community | Modelo de código consolidado; contexto y datos públicos |
| Qwen2.5-Coder 32B Instruct | 32B | 32.768 | Apache-2.0 | Alternativa de código con benchmarks publicados |

La comparación de rendimiento entre estos modelos no está disponible con los datos proporcionados.

## Limitaciones y advertencias
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base ni sobre alternativas.
- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base `meta-models/Muse-Glimmer-1.5-30B` junto con el adaptador; el repo de 0,9 GB no es autónomo.
- Contexto limitado a 8.192 tokens, inferior al de alternativas de código actuales con 16K o 32K.
- Tamaño de ajuste pequeño (4.000 muestras) en un único epoch: riesgo de sobreajuste al estilo de los datasets de razonamiento competitivo.
- Idiomas no declarados: no se garantiza el comportamiento multilingüe fuera de inglés y los idiomas presentes en los datasets.
- Riesgo de alucinación en código y explicaciones: propio de los modelos de razonamiento sin validación automática; se recomienda ejecutar tests y verificar las respuestas.
- El modelo base incluye un codificador de visión congelado, pero no se documenta su comportamiento tras el ajuste.
- Licencia Apache-2.0 del adaptador: conviene verificar que la licencia del modelo base Muse Glimmer 1.5 sea compatible para el uso previsto.
- Repositorio recién publicado (0 descargas, 0 likes): no hay evidencia comunitaria de estabilidad ni ejemplos de uso validados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/albertogp/Monolith-30B-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión cuantizada del base usada en el entrenamiento: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset codeforces-cots: https://huggingface.co/datasets/open-r1/codeforces-cots
- Librería Unsloth: https://github.com/unslothai/unsloth
- Librería vLLM: https://github.com/vllm-project/vllm
