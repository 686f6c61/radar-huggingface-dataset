# keras/mistral_small_3.1_24b_base_2503_en

## Resumen

Mistral Small 3.1 24B Base (2503) es un modelo multimodal de tipo decoder-only publicado originalmente por Mistral AI y redistribuido aquí por el equipo de Keras como checkpoint nativo de KerasHub bajo el identificador `keras/mistral_small_3.1_24b_base_2503_en`. Combina un decodificador de texto Mistral de 24.010 millones de parámetros y 40 capas con un codificador visual de estilo Pixtral, de modo que acepta entradas de texto e imagen y genera texto. Esta variante concreta es el checkpoint base (no instruido), pensado para ajuste fino e investigación más que para uso conversacional directo.

La arquitectura se enmarca en la familia Mistral 3, con una ventana de contexto de 128.000 tokens, tokenizador Tekken de 131.000 entradas y cobertura de decenas de idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi, entre otros). El repo ocupa 48,9 GB y los pesos se cargan típicamente en `bfloat16`.

Su relevancia actual es doble: por un lado ofrece una implementación limpia y multi-backend (JAX, PyTorch, TensorFlow) del modelo a través de KerasHub, lo que facilita experimentación y ajuste fino sin depender del stack original; por otro, al ser el checkpoint base, sirve como punto de partida para tareas de dominio específico. La licencia de los pesos es Apache 2.0 según la model card, aunque el campo de licencia del repo en Hugging Face aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (decodificador Mistral de 40 capas + codificador visual Pixtral) |
| Parametros totales | 24,01 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible (la model card solo menciona carga en bfloat16) |
| Idiomas soportados | Decenas, incluyendo inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi |
| Licencia | Apache 2.0 (pesos) y Apache 2.0 (código Keras); campo de licencia del repo: no disponible |
| Formato de pesos | Pesos KerasHub (compatible con preset `hf://`); no disponible el formato exacto de fichero |
| Tokenizador | Tekken, vocabulario de 131.000 entradas |
| Capas del decodificador | 40 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con atención causal estándar en el decodificador de texto, acoplada a un codificador visual de estilo Pixtral que proyecta las imágenes a un espacio de tokens que el decodificador consume como cualquier otro token. La ventana de contexto alcanza los 128.000 tokens, y cada imagen se expande a varios cientos de tokens, por lo que en tareas multimodales conviene reservar un `max_length` amplio. El tokenizador Tekken, con 131.000 entradas, está diseñado para comprimir texto de forma eficiente en múltiples idiomas y código.

La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en este checkpoint base. Sí indica que la variante base está orientada a ajuste fino e investigación, mientras que las versiones instruct (3.1 y 3.2) incorporan seguimiento de instrucciones, plantilla de function calling y mejoras de robustez. La versión 3.2 se describe como una actualización menor de 3.1 con mejor seguimiento de instrucciones, menos generaciones repetitivas y una plantilla de function calling más robusta. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto autoregresiva en modo decoder-only, con soporte de prompts por lotes.
- Comprensión de imágenes: acepta una o varias imágenes mediante marcadores `[IMG]` en el prompt y genera texto condicionado a ellas.
- Razonamiento sobre documentos largos gracias a la ventana de 128.000 tokens.
- Cobertura multilingüe amplia (más de una docena de idiomas principales).
- Capacidad de ajuste fino directo mediante `fit()` de KerasHub sobre lotes de texto.
- Muestreo configurable (greedy, top-k con temperatura) a través de la API de samplers de KerasHub.
- Soporte de ejecución multi-backend (JAX, PyTorch, TensorFlow) gracias a Keras 3.
- Al ser el checkpoint base, no incorpora de serie plantilla de instrucciones ni modo de razonamiento explícito; esas capacidades están en las variantes instruct.

## Casos de uso

- Ajuste fino para dominio específico: al ser un checkpoint base, es el punto de partida natural para entrenar con `fit()` sobre corpus propios (legal, médico, técnico) sin arrastrar sesgos de instrucción.
- Investigación en arquitecturas multimodales: permite estudiar la interacción entre el codificador Pixtral y el decodificador Mistral con código Keras legible y multi-backend.
- Descripción y análisis de imágenes en pipelines de catalogación: el modelo acepta imágenes junto al texto y puede generar descripciones o extraer información estructurada de documentos escaneados.
- Procesamiento de documentos largos: con 128.000 tokens de contexto puede resumir contratos, informes o expedientes completos en una sola pasada.
- Generación de texto multilingüe: útil para prototipos de traducción, redacción o normalización en los idiomas cubiertos por el tokenizador Tekken.
- Base para destilación o investigación de eficiencia: al estar disponible como preset KerasHub, facilita experimentos de cuantización, pruning o destilación sobre una arquitectura de 24 B.
- Evaluación comparativa de backends: permite medir rendimiento y latencia del mismo modelo en JAX, PyTorch y TensorFlow sin cambiar el código de alto nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original de Mistral AI para benchmarks, fuentes de datos y casos de uso previstos, pero no incluye cifras propias en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 48 GB solo para pesos (24,01 B × 2 bytes), más overhead de activaciones y caché KV, por lo que se recomienda al menos 80 GB para inferencia cómoda con contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para contexto completo de 128k.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriría cuantización agresiva (no documentada en la model card) o descarga por capas.
- Opciones de despliegue: la vía documentada es KerasHub (`keras_hub.models.Mistral3CausalLM.from_preset`), con backend JAX, PyTorch o TensorFlow. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Small 3.1 24B Base (este) | 24,01 B | 128k | Texto + imagen | Apache 2.0 | KerasHub / HF |
| Mistral Small 3.1 24B Instruct 2503 | 24,01 B | 128k | Texto + imagen | Apache 2.0 | KerasHub / HF |
| Mistral Small 3.2 24B Instruct 2506 | 24,01 B | 128k | Texto + imagen | Apache 2.0 | KerasHub / HF |

Las alternativas inmediatas son las variantes instruct del mismo modelo, que comparten arquitectura y tamaño pero añaden seguimiento de instrucciones, plantilla de function calling y, en el caso de 3.2, menos repeticiones y mejor adherencia a instrucciones. No se dispone de datos de benchmarks para comparar rendimiento numérico entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no está alineado para conversación ni sigue instrucciones de forma fiable; para uso conversacional conviene usar las variantes instruct.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no documenta mitigaciones específicas para esta variante.
- Sesgos: no se detalla la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos conocidos.
- Contexto multimodal costoso: cada imagen consume varios cientos de tokens, lo que reduce el contexto efectivo disponible para texto.
- Licencia: los pesos se declaran Apache 2.0 en la model card, pero el campo de licencia del repo en Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- No se documentan formatos de cuantización ni integraciones con motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue en producción tal cual.
- El repo tiene muy pocas descargas (40) y cero likes en el momento de la consulta, lo que sugiere poca validación comunitaria de este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/keras/mistral_small_3.1_24b_base_2503_en
- Model card original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Documentación de la API Mistral 3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
- Mistral AI: https://mistral.ai/
