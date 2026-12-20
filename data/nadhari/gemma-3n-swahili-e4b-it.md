# Nadhari/gemma-3n-swahili-E4B-it

## Resumen

Nadhari/gemma-3n-swahili-E4B-it es un ajuste fino (fine-tuning) del modelo multimodal Gemma 3n E4B de Google, realizado por el usuario Alfaxad (Nadhari) sobre la versión cuantizada en 4 bits de Unsloth (unsloth/gemma-3n-e4b-it-unsloth-bnb-4bit). El modelo está orientado a tareas de generación de texto e imagen-a-texto, con especial atención al suajili (swahili) según indica el nombre del repositorio, aunque la model card solo declara oficialmente el inglés como idioma soportado.

El modelo se distribuye en formato safetensors con 7.849.978.192 parámetros en los metadatos del Hub y un tamaño de repositorio de 24,5 GB. Está pensado para ser consumido con la librería transformers y es compatible con endpoints de text-generation-inference. Su relevancia radica en ser un ejemplo de adaptación ligera de un modelo multimodal de Google a un idioma de bajos recursos mediante técnicas de entrenamiento acelerado con Unsloth y TRL.

La licencia es mixta: las contribuciones propias del autor se publican bajo MITNC-1.0 (MIT + No Claude), mientras que el material derivado de Gemma queda sujeto a los Términos de Uso de Google y a su Política de Usos Prohibidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3n (transformer multimodal, familia Gemma 3n de Google) |
| Parametros totales | 7.849.978.192 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base cuantizado en 4 bits (bnb-4bit); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en (inglés declarado; el nombre del repositorio sugiere suajili, no confirmado en la model card) |
| Licencia | mitnc-1.0-with-upstream-terms (MITNC-1.0 + Términos de Uso de Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 3n de Google, una familia multimodal diseñada para procesar texto e imágenes (pipeline image-text-to-text). El ajuste fino se realizó sobre la variante E4B-it cuantizada en 4 bits de Unsloth, lo que reduce el coste de memoria durante el entrenamiento y la inferencia. Según la model card, el entrenamiento se aceleró 2x utilizando Unsloth junto con la librería TRL de Hugging Face.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de las propias de la arquitectura Gemma 3n y del proceso de cuantización en 4 bits.

## Capacidades

- Generación de texto conversacional en inglés (idioma declarado).
- Procesamiento multimodal de imagen a texto (pipeline image-text-to-text).
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Ajuste orientado presumiblemente al suajili según el nombre del repositorio, aunque no confirmado en la documentación.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: solo inglés declarado oficialmente.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede gestionar diálogos multi-turno gracias a su formato conversacional y su integración con transformers, adecuado para prototipos de chatbots.
- Procesamiento de imágenes con descripción textual: al ser un modelo image-text-to-text, permite generar descripciones o respuestas a partir de imágenes en aplicaciones de accesibilidad o etiquetado automático.
- Experimentación con ajuste fino multilingüe: sirve como referencia para investigadores que adaptan modelos Gemma 3n a idiomas de bajos recursos como el suajili.
- Integración en endpoints de Hugging Face: su compatibilidad con text-generation-inference facilita el despliegue como servicio gestionado sin infraestructura propia.
- Prototipado rápido con Unsloth: al derivar de una versión bnb-4bit de Unsloth, es útil para flujos de trabajo de bajo consumo de memoria en experimentación.
- Evaluación comparativa de fine-tunings comunitarios: útil para estudiar el impacto de ajustes ligeros sobre modelos multimodales base de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~7,85 mil millones de parámetros en safetensors (24,5 GB de repositorio), la inferencia en precisión completa requeriría del orden de 16-32 GB de VRAM; con cuantización en 4 bits podría reducirse a aproximadamente 6-8 GB, aunque no se confirman cuantizaciones adicionales publicadas.
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar compatibilidad con GPU de gama alta consumer (RTX 4090) en cuantización y con A100/H100 en precisión completa, pero no está confirmado.
- Cabe en consumer GPU: probablemente sí en cuantización de 4 bits, no confirmado.
- Opciones de despliegue: transformers y text-generation-inference (declarados en tags); vLLM, llama.cpp u Ollama no disponibles en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nadhari/gemma-3n-swahili-E4B-it | 7,85 B | no disponible | MITNC-1.0 + Gemma Terms | Hugging Face (12 descargas) |
| google/gemma-3n-E4B-it | no disponible | no disponible | Gemma Terms of Use | Hugging Face (oficial) |
| unsloth/gemma-3n-e4b-it-unsloth-bnb-4bit | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

El modelo comparado más directo es el Gemma 3n E4B-it oficial de Google, del que deriva, y la versión cuantizada de Unsloth utilizada como base. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información; hereda los posibles sesgos del modelo base Gemma 3n.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de ~8 B presentan riesgo habitual en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo se declara inglés como idioma soportado; el suajili sugerido por el nombre del repositorio no está confirmado en la model card, por lo que su calidad real en ese idioma es incierta.
- Restricciones de licencia: el uso y la distribución están sujetos a los Términos de Uso de Gemma de Google y a su Política de Usos Prohibidos; las contribuciones propias del autor usan MITNC-1.0, que añade una cláusula "No Claude" que puede afectar a usos comerciales con ciertos sistemas.
- Caveats para producción: el modelo tiene muy pocas descargas (12) y ningún like, lo que sugiere escasa validación comunitaria; no hay benchmarks publicados que respalden su calidad. El tamaño del repositorio (24,5 GB) es elevado para un modelo de ~7,85 B de parámetros, posiblemente por artefactos de cuantización o checkpoints intermedios.

## Enlaces

- Hugging Face: https://huggingface.co/Nadhari/gemma-3n-swahili-E4B-it
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-3n-e4b-it-unsloth-bnb-4bit
- Modelo original (Google): https://huggingface.co/google/gemma-3n-E4B-it
- Unsloth: https://github.com/unslothai/unsloth
- Términos de Uso de Gemma: LICENSE-GEMMA.md (referenciado en el repositorio)
- Política de Usos Prohibidos de Gemma: GEMMA-PROHIBITED-USE.md (referenciado en el repositorio)
