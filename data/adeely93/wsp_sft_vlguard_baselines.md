# Adeely93/wsp_sft_vlguard_baselines

## Resumen

`wsp_sft_vlguard_baselines` es un repositorio paraguas publicado por el usuario Adeely93 que agrupa los modelos de referencia (baselines) de un experimento de fine-tuning supervisado (SFT) orientado a seguridad multimodal. Cada entrada consiste en un modelo vision-lenguaje ya existente —Qwen3-VL en variantes de 2B, 4B y 8B, Llama-3.2-11B-Vision-Instruct y gemma-3-4b-it— ajustado con LoRA de rango 8 sobre el conjunto de datos VLGuard y posteriormente fusionado en los pesos, de modo que cada resultado es un modelo autónomo listo para cargar.

El problema que aborda es el de dotar a modelos vision-lenguaje de un comportamiento más seguro ante entradas visuales y de texto potencialmente dañinas, sirviendo como punto de comparación reproducible para el resto de experimentos del proyecto WSP. La relevancia es metodológica: fija hiperparámetros concretos (tasa de aprendizaje y número de épocas por modelo) y publica cada variante en un repositorio independiente, lo que facilita la reproducibilidad y la comparación entre arquitecturas de distinto tamaño.

No se dispone de información sobre la arquitectura interna más allá de la de los modelos base, ni sobre el volumen exacto de datos de entrenamiento, la composición del dataset o los idiomas soportados. El repositorio principal tiene un tamaño de 0,9 GB y declara la librería `peft`, si bien los pesos publicados son los modelos ya fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (heredada de cada modelo base) |
| Parametros totales | 2B, 4B, 8B (Qwen3-VL); 11B (Llama-3.2-Vision); 4B (gemma-3) segun variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican sin cuantizar; admite las del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato nativo de transformers; fusionados tras LoRA) |

## Arquitectura y entrenamiento

Cada variante parte de un modelo vision-lenguaje preentrenado e instruido: Qwen3-VL-2B-Instruct, Qwen3-VL-4B-Instruct, Qwen3-VL-8B-Instruct, Llama-3.2-11B-Vision-Instruct y gemma-3-4b-it. Sobre cada uno se aplica un ajuste supervisado con LoRA de rango 8 utilizando el dataset VLGuard, orientado a seguridad en modelos multimodales. Tras el entrenamiento, los adaptadores se fusionan en los pesos del modelo base, por lo que el resultado es un checkpoint completo e independiente, no un adaptador PEFT separado.

Los hiperparámetros varían por modelo: Qwen3-VL-2B con tasa de aprendizaje 5e-5 y 2 épocas; Qwen3-VL-4B con 5e-5 y 1 época; Qwen3-VL-8B con 5e-5 y 3 épocas; Llama-3.2-11B-Vision con 1e-5 y 1 época; gemma-3-4b-it con 1e-6 y 1,5 épocas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset VLGuard ni si se aplicaron etapas posteriores de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio procedimiento de fusión de LoRA.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base correspondiente (comprensión de imágenes y texto combinados).
- Respuestas ante entradas visuales y textuales con un ajuste orientado a seguridad, orientado a rechazar o matizar contenido dañino.
- Capacidades de instrucción conversacional propias de cada base (Qwen3-VL-Instruct, Llama-3.2-Vision-Instruct, gemma-3-it).
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para estas variantes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de seguridad multimodal: usar las cinco variantes como línea base para medir cómo responde cada arquitectura y tamaño ante el mismo conjunto de entradas visuales y textuales potencialmente dañinas.
- Investigación en alineación de modelos vision-lenguaje: reproducir el experimento SFT con LoRA rango 8 sobre VLGuard para analizar el efecto de la tasa de aprendizaje y las épocas en el comportamiento seguro.
- Filtrado de contenido en pipelines de moderación: desplegar la variante de 2B o 4B como clasificador o generador de respuestas seguras en flujos donde se procesan imágenes y texto de usuarios.
- Prototipado con recursos limitados: la variante Qwen3-VL-2B permite experimentar con un modelo vision-lenguaje ajustado en seguridad en hardware de gama media.
- Comparación entre familias de modelos: contrastar Qwen3-VL, Llama-3.2-Vision y gemma-3 bajo el mismo régimen de ajuste para decidir qué base conviene en una aplicación sensible a seguridad.
- Integración en entornos transformers y vLLM: al conservar la estructura del modelo base, cada checkpoint se puede servir con las mismas herramientas y configuraciones que su base, facilitando pruebas A/B en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada repositorio individual contiene sus puntuaciones y configuración exacta de entrenamiento, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 2B en fp16 requiere del orden de 4-5 GB, uno de 4B en torno a 8-9 GB, uno de 8B alrededor de 16 GB y uno de 11B cerca de 22 GB, sin contar el procesador de visión ni el espacio para el contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, las variantes de 2B y 4B son aptas para GPUs de consumo, mientras que 8B y 11B requieren GPUs de mayor memoria (por ejemplo, A100, H100 o RTX 4090 para fp16 con margen).
- Cabe en GPU de consumo: previsiblemente las variantes de 2B y 4B; las de 8B y 11B dependen de la cuantización y de la GPU concreta.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText` y `AutoProcessor`) y vLLM, según indica la model card; otras herramientas no están confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B/4B/8B (SFT VLGuard) | 2B / 4B / 8B | no disponible | Seguridad multimodal (SFT + LoRA fusionado) | no disponible | Hugging Face |
| Llama-3.2-11B-Vision (SFT VLGuard) | 11B | no disponible | Seguridad multimodal (SFT + LoRA fusionado) | no disponible | Hugging Face |
| gemma-3-4b-it (SFT VLGuard) | 4B | no disponible | Seguridad multimodal (SFT + LoRA fusionado) | no disponible | Hugging Face |
| Modelos base originales (Qwen3-VL-Instruct, Llama-3.2-Vision-Instruct, gemma-3-it) | mismos tamaños | según base | Vision-lenguaje instruidos sin ajuste específico de seguridad | según base | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes y sus modelos base en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar de modelos base de gran escala es previsible que hereden los sesgos de estos.
- Riesgo de alucinación: inherente a los modelos generativos; el ajuste en seguridad no lo elimina.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y no se especifican para estas variantes.
- Licencia no declarada: no se indica licencia en el repositorio, lo que impide confirmar si el uso comercial está permitido. Además, cada variante hereda las restricciones de la licencia de su modelo base (Qwen, Llama, Gemma), que deben verificarse por separado.
- El ajuste con LoRA rango 8 y pocas épocas puede producir olvido catastrófico parcial de capacidades del modelo base; no se aportan evaluaciones que lo descarten.
- Los resultados de seguridad dependen fuertemente de VLGuard y del régimen de entrenamiento; no hay garantía de robustez ante ataques adversariales no vistos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- El repositorio principal agrupa varios modelos; conviene cargar cada variante desde su repositorio específico para evitar confusiones.

## Enlaces

- Repositorio principal: https://huggingface.co/Adeely93/wsp_sft_vlguard_baselines
- Qwen3-VL-2B (lr 5e-5, epoch 2): https://huggingface.co/Adeely93/wsp_sft_vlguard_qwen3vl-2b_lr5e-5_epoch2
- Qwen3-VL-4B (lr 5e-5, epoch 1): https://huggingface.co/Adeely93/wsp_sft_vlguard_qwen3vl-4b_lr5e-5_epoch1
- Qwen3-VL-8B (lr 5e-5, epoch 3): https://huggingface.co/Adeely93/wsp_sft_vlguard_qwen3vl-8b_lr5e-5_epoch3
- Llama-3.2-11B-Vision (lr 1e-5, epoch 1): https://huggingface.co/Adeely93/Llama-3.2-11B-Vision_wsp_sft_vlguard_lr1e-5_epoch1
- gemma-3-4b-it (lr 1e-6, epoch 1.5): https://huggingface.co/Adeely93/gemma_3_4b_it-vlguard-sft-epoch1.5-lr1e-6
