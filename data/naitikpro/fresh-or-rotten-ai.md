# NaitikPRO/fresh-or-rotten-ai

## Resumen

Fresh-or-rotten-ai es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario NaitikPRO en Hugging Face. Se trata de un fine-tuning de Qwen2.5-VL-3B-Instruct, en su variante cuantizada en 4 bits de Unsloth, entrenado con las librerías Unsloth y TRL de Hugging Face. El nombre sugiere un ajuste orientado a clasificar el estado de frescura o podredumbre de productos, probablemente alimentos a partir de imágenes, aunque la model card no documenta el conjunto de datos ni la tarea exacta.

El modelo cuenta con 3.754.622.976 parámetros según los metadatos del Hub y un repositorio de 7,5 GB en formato safetensors. Hereda la arquitectura Qwen2.5-VL, con codificador visual y torre de lenguaje, y está etiquetado para uso conversacional en inglés. Su relevancia práctica es limitada: se publicó con 0 descargas y 0 likes, no incluye licencia declarada ni resultados de evaluación, por lo que debe tratarse como un experimento de fine-tuning reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base cuantizada en 4 bits (bnb-4bit); pesos publicados en safetensors |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen2.5-VL-3B-Instruct-unsloth-bnb-4bit, una versión de Qwen2.5-VL-3B-Instruct cuantizada a 4 bits por Unsloth. Qwen2.5-VL es una arquitectura multimodal que combina un codificador de visión con un transformer de lenguaje y admite entrada de imágenes y texto para generar texto. El fine-tuning se realizó con Unsloth y TRL, según indica la model card, que destaca un entrenamiento "2x más rápido" atribuido a Unsloth. No se especifican el número de tokens de entrenamiento, la composición del dataset, el método de ajuste (SFT, DPO, RLHF) ni hiperparámetros.

## Capacidades

- Generación de texto condicionada por imágenes (pipeline image-text-to-text).
- Comprensión visual básica heredada de Qwen2.5-VL-3B-Instruct.
- Conversación multimodal en inglés.
- Compatible con Text Generation Inference y endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling, agentes o razonamiento multi-paso: no documentado en la información disponible; podría heredarse parcialmente del modelo base, pero no está verificado para este fine-tune.
- Capacidades multilingües: solo inglés declarado.
- Modo pensamiento o visión especializada: no disponible.

## Casos de uso

- Clasificación de frescura de alimentos en cadenas de inspección: el modelo, por su nombre y su base visual, encaja en un pipeline que recibe una foto de un producto y devuelve una etiqueta o descripción de su estado. Requiere validación previa porque no hay evaluación publicada.
- Prototipado de asistentes de cocina o inventario: dado un contexto conversacional en inglés, el modelo puede describir imágenes de productos y responder preguntas sobre su estado aparente.
- Experimentos académicos de fine-tuning multimodal: sirve como ejemplo reproducible de ajuste de Qwen2.5-VL-3B con Unsloth y TRL en GPUs de consumo.
- Integración en endpoints de Hugging Face para demos: al estar etiquetado como endpoints_compatible, puede desplegarse como demo interactiva de visión-lenguaje.
- Generación de descripciones visuales en inglés para catálogos: útil si se necesita un modelo pequeño (3B) que quepa en una GPU de gama media.
- Base para posteriores ajustes específicos de dominio: al ser un fine-tune pequeño y con pesos safetensors, puede reentrenarse con nuevos datos de clasificación visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al estar basado en una variante de 4 bits y pesar 7,5 GB en el repositorio, la inferencia en bf16 requeriría aproximadamente 8-10 GB de VRAM; en 4 bits puede bajar a 4-6 GB, aunque no se especifica la cuantización exacta de los pesos publicados.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia cómoda en bf16; A100 o H100 para servir con mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores si se mantiene la cuantización 4 bits.
- Opciones de despliegue: transformers, Text Generation Inference (tag text-generation-inference), endpoints de Hugging Face; llama.cpp/Ollama no están confirmados para Qwen2.5-VL en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NaitikPRO/fresh-or-rotten-ai | 3.754.622.976 | no disponible | no disponible | Hugging Face, 0 descargas |
| unsloth/Qwen2.5-VL-3B-Instruct-unsloth-bnb-4bit (base) | ~3,75B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct (original) | ~3,75B | 32.768 tokens (dato del modelo base original, no verificado aqui) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No hay licencia declarada en el Hub: el uso comercial queda sin marco legal claro y debe consultarse con el autor.
- No existe model card detallada ni evaluación: se desconoce la calidad del fine-tune, el dataset usado y la posible degradación respecto al modelo base.
- Riesgo de alucinación: como todo modelo de visión-lenguaje pequeño, puede describir incorrectamente imágenes o inventar detalles.
- Idioma limitado al inglés según los metadatos; el rendimiento en castellano no está garantizado.
- La cuantización 4 bits de la base puede introducir pérdida de precisión adicional.
- El nombre sugiere una tarea concreta (frescura/podredumbre) sin documentación que la respalde; no debe asumirse su fiabilidad sin pruebas propias.
- Estado del repositorio: recién creado (29 de diciembre de 2026), sin descargas ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NaitikPRO/fresh-or-rotten-ai
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-VL-3B-Instruct-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
