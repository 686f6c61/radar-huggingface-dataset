# cheahour/khmer-vlm

## Resumen

`cheahour/khmer-vlm` es un ajuste fino (fine-tune) del modelo `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una variante de Gemma 4 en su version instructiva (E4B) cuantizada a 4 bits por el equipo de Unsloth. El autor, cheahour, lo ha entrenado con un dataset propio orientado a tareas de vision-lenguaje (`cheahour/balance_dataset_for_VLM`), aparentemente con el objetivo de dotar al modelo base de capacidades especificas para el idioma jemer (khmer), tal como sugiere el nombre del repositorio.

El modelo se distribuye en formato `safetensors` y es compatible con `transformers`, `text-generation-inference` y el ecosistema Unsloth/TRL, lo que facilita su integracion en pipelines de inferencia estandar. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia de este modelo radica en su caracter de experimento de ajuste fino sobre una arquitectura Gemma 4 de ultima generacion, aplicado a un idioma de bajos recursos como el jemer. No obstante, la informacion publica disponible es muy limitada: no hay model card detallada, no se han publicado resultados de benchmarks y el repositorio no registra descargas ni interacciones, lo que indica que se trata de un proyecto incipiente o de uso interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 (variante E4B), segun el modelo base |
| Parametros totales | no disponible (el modelo base E4B sugiere ~4B, pero no se confirma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base esta cuantizado a 4 bits (bnb-4bit); el fine-tune se distribuye en safetensors, cuantizacion exacta no disponible |
| Idiomas soportados | en (segun la etiqueta del repositorio); el nombre sugiere orientacion a jemer, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4, la familia de modelos abiertos de Google, en su variante E4B (probablemente una version de ~4.000 millones de parametros, aunque el dato exacto no se especifica). El modelo base utilizado es `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una version instructiva cuantizada a 4 bits mediante bitsandbytes y optimizada por Unsloth para entrenamiento eficiente en memoria. El fine-tune se ha realizado con la libreria TRL (Transformers Reinforcement Learning) y el framework Unsloth, segun las etiquetas del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (`cheahour/balance_dataset_for_VLM`) ni si se aplicaron tecnicas de RLHF, DPO o SFT. El nombre del dataset sugiere un conjunto balanceado para tareas de vision-lenguaje, pero no se detalla su contenido ni el proceso de curacion. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias de Gemma 4.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base instructivo Gemma 4 E4B.
- Procesamiento de vision-lenguaje (VLM), segun el nombre del repositorio y el dataset de entrenamiento; el alcance exacto no esta documentado.
- Posible soporte de jemer (khmer) por el nombre del modelo, aunque la etiqueta de idioma solo declara `en` y no hay confirmacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible, aunque el modelo base Gemma 4 podria incluirlo.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la etiqueta solo declara ingles; el resto no disponible.

## Casos de uso

- Procesamiento de documentos en jemer: el modelo podria emplearse para extraer texto y describir imagenes en documentos escaneados en jemer, aprovechando su supuesta orientacion VLM y linguistica; sin embargo, la falta de benchmarks hace recomendable una validacion previa.
- Descripcion automatica de imagenes en ingles: al estar basado en un modelo VLM instructivo, puede generar descripciones de imagenes para catalogos o accesibilidad, siempre que se confirme su rendimiento real.
- Asistente conversacional de proposito general en ingles: el modelo base instructivo permite dialogos multi-turno; el fine-tune podria especializarlo en dominios concretos del dataset de entrenamiento.
- Prototipado de investigacion en vision-lenguaje: util para experimentar con ajuste fino sobre Gemma 4 cuantizado a 4 bits en entornos con recursos limitados.
- Traduccion o asistencia linguistica jemer-ingles: si el fine-tune ha sido efectivo, podria apoyar tareas de traduccion o correccion; requiere evaluacion empirica.
- Integracion en pipelines de TGI: al ser compatible con text-generation-inference, puede desplegarse como endpoint de generacion de texto en infraestructuras existentes.
- Educacion y divulgacion: como ejemplo de fine-tune de bajo coste sobre un modelo abierto cuantizado, puede servir en cursos o talleres de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al partir de un modelo base de ~4B cuantizado a 4 bits, una estimacion orientativa seria de 3-6 GB en cuantizacion de 4 bits, pero no se confirma el tamano exacto ni la cuantizacion del fine-tune.
- GPU recomendadas: no disponible; por el tamano del modelo base, una RTX 3090/4090 o A100/H100 serian suficientes, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en GPUs con 8-16 GB de VRAM si se aplica cuantizacion GGUF o similar, no confirmado.
- Opciones de despliegue: transformers, text-generation-inference (segun etiquetas); llama.cpp, Ollama o vLLM no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| cheahour/khmer-vlm | no disponible (~4B por el base) | no disponible | Apache 2.0 | Gated | Fine-tune VLM sobre Gemma 4 E4B |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit | ~4B (E4B) | no disponible | Apache 2.0 (heredada) | Abierto | Modelo base cuantizado a 4 bits |
| Gemma 4 E4B-it (original) | ~4B (E4B) | no disponible | Apache 2.0 | Abierto | Modelo instructivo original de Google |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que dificulta la reproducibilidad.
- Riesgo elevado de alucinacion: al ser un fine-tune sobre un modelo de ~4B, la fiabilidad factica puede ser limitada, especialmente en jemer.
- Sesgos desconocidos: no se ha publicado analisis de sesgos; el dataset de entrenamiento no es publico en su composicion.
- Limitaciones de idioma: la etiqueta solo declara ingles; el soporte de jemer es una inferencia del nombre, no una garantia.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated exige aceptar condiciones adicionales en Hugging Face que pueden restringir el uso.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el modelo funcione correctamente en produccion.
- Compatibilidad de cuantizacion incierta: el modelo base esta en bnb-4bit, pero el fine-tune se distribuye en safetensors; puede requerir conversion para despliegue eficiente.
- No recomendado para produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/cheahour/khmer-vlm
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/cheahour/balance_dataset_for_VLM
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
