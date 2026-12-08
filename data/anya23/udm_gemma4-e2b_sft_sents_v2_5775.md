# Anya23/udm_gemma4-e2b_sft_sents_v2_5775

## Resumen

El modelo `Anya23/udm_gemma4-e2b_sft_sents_v2_5775` es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario Anya23, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base `unsloth/gemma-4-E2B-it`. Se trata, por tanto, de un checkpoint de pesos delta que debe cargarse junto al modelo base para funcionar; no es un modelo autónomo. El repositorio ocupa 0,3 GB y contiene únicamente los tensores del adaptador en formato safetensors.

La relevancia de esta ficha es limitada: la model card del autor es la plantilla por defecto de Hugging Face sin rellenar, por lo que no hay información publicada sobre el dataset de entrenamiento, hiperparámetros, licencia, idiomas ni evaluación. El único dato técnico verificable del proceso de entrenamiento es el uso de las librerías Unsloth, TRL y PEFT (versión 0.21.2), lo que sugiere un flujo estándar de fine-tuning eficiente en memoria.

El nombre del repositorio incluye el sufijo `sft_sents_v2_5775`, que sugiere un entrenamiento supervisado sobre datos de tipo "sentencias" en su segunda versión, aunque el autor no lo confirma en ningún documento. Al no existir benchmarks, licencia declarada ni documentación de uso, el modelo debe considerarse un experimento de fine-tuning sin garantías para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Gemma 4 E2B); el artefacto publicado es un adaptador LoRA sobre capas lineales |
| Parametros totales | no disponible (el adaptador pesa 0,3 GB; los parametros del modelo base no se detallan en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT sobre el modelo `unsloth/gemma-4-E2B-it`. La arquitectura subyacente corresponde a la familia Gemma 4 en su variante E2B, un transformer decoder-only, aunque el autor no documenta dimensiones, número de capas ni ventana de contexto. El adaptador modifica las matrices de proyección habituales mediante descomposición de bajo rango, técnica que reduce drásticamente el número de parámetros entrenables y el consumo de memoria durante el ajuste.

No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni los hiperparámetros (learning rate, rango LoRA, alpha, épocas). La única evidencia del pipeline es la presencia de las etiquetas `unsloth`, `trl` y `peft`, y la versión de PEFT 0.21.2 declarada en la model card. No se describe ninguna innovación técnica adicional.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct `gemma-4-E2B-it`.
- Fine-tuning orientado a un dominio no especificado (el sufijo `sents` sugiere datos de sentencias o frases, sin confirmación del autor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación académica con adaptadores LoRA: el repositorio sirve como ejemplo reproducible de un flujo Unsloth + TRL + PEFT para ajustar un modelo Gemma 4 pequeño con recursos limitados.
- Prototipado de clasificación o generación de sentencias: si el sufijo `sents` corresponde a datos de sentencias, el adaptador podría emplearse para tareas de paráfrasis o reescritura, aunque requiere validación empírica por parte del usuario.
- Base para fine-tuning incremental: al ser un adaptador ligero de 0,3 GB, puede cargarse sobre el modelo base y combinarse con otros adaptadores o continuar el entrenamiento con nuevos datos.
- Evaluación comparativa de adaptadores comunitarios: útil para estudiar la variabilidad de resultados entre fine-tunings no documentados sobre el mismo modelo base.
- Docencia y formación en PEFT: el repositorio ilustra el formato de entrega de un adaptador y su carga mediante la librería `peft`.
- Investigación sobre reproducibilidad: permite analizar qué información falta en las model cards de adaptadores publicados sin documentación y cómo afecta a su evaluabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base `gemma-4-E2B-it` y de su cuantización.
- GPU recomendadas: no disponible; el tamaño del adaptador (0,3 GB) es compatible con GPUs de consumo, pero el modelo base condiciona el requisito real.
- Compatibilidad con GPU de consumo: probable en configuraciones cuantizadas del modelo base, sin datos confirmados por el autor.
- Opciones de despliegue: carga mediante `peft` + `transformers`; el uso con vLLM, llama.cpp, Ollama o TGI no está documentado y requeriría fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| Anya23/udm_gemma4-e2b_sft_sents_v2_5775 | no disponible (adaptador LoRA de 0,3 GB) | no disponible | no disponible | safetensors (PEFT) | model card vacia |
| unsloth/gemma-4-E2B-it (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible en esta busqueda |
| Adaptadores LoRA comunitarios sobre Gemma | variable | variable | variable | safetensors (PEFT) | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo elevado de alucinación y comportamiento impredecible al no existir validación publicada del fine-tuning.
- Licencia no declarada: no se puede asumir uso comercial permitido; debe consultarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Idiomas soportados no documentados; el rendimiento fuera del dominio de entrenamiento es desconocido.
- El adaptador no es autónomo: requiere el modelo base `unsloth/gemma-4-E2B-it` y la versión de PEFT indicada (0.21.2) para cargarse correctamente.
- Sin métricas de evaluación, no es posible garantizar calidad ni estabilidad en producción.
- El nombre del repositorio sugiere un dataset específico ("sents") que el autor no describe, lo que impide conocer el alcance real del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Anya23/udm_gemma4-e2b_sft_sents_v2_5775
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact#compute
