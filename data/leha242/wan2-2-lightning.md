# leha242/Wan2.2-Lightning

## Resumen

Wan2.2-Lightning es una destilación del modelo de generación de vídeo Wan2.2, desarrollada por el equipo de ModelTC (publicada bajo el identificador de usuario leha242 en Hugging Face). El modelo reduce el coste de inferencia de la familia Wan2.2 a solo 4 pasos de muestreo sin necesidad de la técnica de classifier-free guidance (CFG), lo que supone una aceleración de aproximadamente 20x respecto al modelo base. Se distribuye como adaptadores LoRA de rango 64 sobre los pesos originales de Wan2.2.

La relevancia de esta ficha radica en que aborda uno de los principales cuellos de botella de la generación de vídeo open source: el alto coste computacional y la latencia elevada en producción. Al destilar la familia Wan2.2 (T2V-A14B, I2V-A14B y TI2V-5B) en un régimen de 4 pasos, permite ejecutar generación de vídeo de alta calidad en hardware más modesto y con tiempos de respuesta viables para aplicaciones interactivas.

El modelo mantiene la arquitectura de difusión del Wan2.2 original y se ofrece con flujos de trabajo nativos para ComfyUI, además de pesos compatibles con el wrapper WanVideoWrapper de Kijai. La licencia es Apache 2.0 y el repositorio ocupa 42,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (modelo de generacion de video) destilado sobre Wan2.2; se distribuye como LoRA de rango 64 sobre pesos base |
| Parametros totales | No disponible (depende del modelo base: A14B o 5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a modelos de difusion de video) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; flujos ComfyUI en JSON |
| Pasos de muestreo | 4 (sin CFG) |
| Aceleracion | ~20x respecto al modelo base |
| Modelos base | Wan-AI/Wan2.2-T2V-A14B, Wan-AI/Wan2.2-I2V-A14B, Wan-AI/Wan2.2-TI2V-5B |
| Libreria | diffusers |
| Tamano del repositorio | 42,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en la familia Wan2.2, que emplea una arquitectura de difusión para generación de vídeo (text-to-video e image-to-video). Wan2.2-Lightning no es un modelo entrenado desde cero, sino una destilación de los modelos base Wan2.2-T2V-A14B, Wan2.2-I2V-A14B y Wan2.2-TI2V-5B. La destilación reduce el número de pasos de muestreo de los cientos habituales en difusión a solo 4 pasos, eliminando además la necesidad de CFG, lo que se traduce en una aceleración de aproximadamente 20x.

Los pesos se publican como adaptadores LoRA de rango 64 (denominados "4steps-lora-rank64-Seko-V1" y "V1.1"), que se aplican sobre los modelos base. No se dispone de información detallada sobre el dataset de destilación, el número de tokens de entrenamiento ni la composición de los datos. El modelo conserva la dinámica de movimiento compleja de los modelos originales pese a la reducción a 4 pasos, y según la model card la calidad visual es comparable al modelo base en la mayoría de escenarios, a veces incluso superior.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante el modelo T2V-A14B.
- Generación de vídeo a partir de una imagen (image-to-video) mediante el modelo I2V-A14B.
- Generación de vídeo combinada texto-imagen (TI2V) con el modelo de 5B.
- Generación en solo 4 pasos de muestreo sin CFG, con aceleración de ~20x.
- Conservación de dinámicas de movimiento complejas en las escenas generadas.
- Integración con ComfyUI mediante flujos de trabajo nativos (Native Comfy) y con el wrapper WanVideoWrapper de Kijai.
- Soporte de la librería diffusers.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Prototipado rápido de vídeo publicitario: con solo 4 pasos de muestreo y sin CFG, el modelo permite iterar sobre variaciones de un anuncio en segundos en lugar de minutos, lo que facilita la exploración creativa en estudios de diseño.
- Generación de vídeo image-to-video para redes sociales: a partir de una imagen fija, el modelo I2V-A14B anima la escena manteniendo la composición original, útil para crear contenido de forma masiva con coste reducido.
- Previsualización de storyboards en producción audiovisual: los equipos pueden convertir guiones en clips de vídeo de baja latencia para validar planos antes del rodaje, gracias a la aceleración de 20x.
- Integración en pipelines de ComfyUI: los flujos nativos permiten a artistas técnicos encadenar el modelo con otros nodos (upscaling, control de movimiento) sin escribir código.
- Generación de vídeo en entornos con hardware limitado: al reducir el número de pasos, el modelo hace viable la inferencia en GPUs de gama alta de consumo frente a los requisitos del modelo base.
- Investigación en destilación de modelos de difusión: el repositorio sirve como referencia reproducible para estudiar técnicas de destilación a pocos pasos en modelos de vídeo.
- Creación de demos interactivas: la baja latencia permite construir aplicaciones web donde el usuario introduce un prompt y recibe un clip en tiempos aceptables para una demo en vivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica una aceleración de ~20x y que la calidad visual es comparable al modelo base en la mayoría de escenarios, sin cifras numéricas de métricas como FVD, CLIP score o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base (A14B o 5B) y del formato de pesos utilizado.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño de los modelos base (14B y 5B) y el repositorio de 42,1 GB, se requiere hardware de gama alta, probablemente GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM.
- ¿Cabe en consumer GPU?: no confirmado; el modelo TI2V-5B podría ser el más viable en GPUs de consumo, pero no se aportan datos concretos.
- Opciones de despliegue: diffusers, ComfyUI (flujos nativos), WanVideoWrapper de Kijai.
- Latencia y throughput: no disponibles; solo se indica la aceleración de ~20x respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-Lightning | Destilado sobre A14B / 5B | 4 (sin CFG) | No aplica | Apache 2.0 | Hugging Face |
| Wan2.2 (base) | A14B / 5B | Cientos (con CFG) | No aplica | Apache 2.0 | Hugging Face |
| Otros modelos de video open source | No disponible | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de generación visual, puede reflejar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir artefactos, incoherencias temporales o contenido no fiel al prompt.
- Limitaciones de idioma: solo se declara soporte de inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base Wan2.2 y de los datasets subyacentes.
- El modelo es una destilación: la reducción a 4 pasos puede degradar la calidad en escenarios complejos o prompts muy específicos frente al modelo base, aunque la model card afirma lo contrario en la mayoría de casos.
- No se dispone de información sobre cuantizaciones oficiales ni sobre requisitos mínimos de VRAM, lo que dificulta planificar el despliegue en producción.
- Los flujos de ComfyUI y el wrapper de Kijai son dependencias externas que pueden cambiar de versión.

## Enlaces

- Hugging Face: https://huggingface.co/leha242/Wan2.2-Lightning
- Repositorio GitHub: https://github.com/ModelTC/Wan2.2-Lightning
- Sitio oficial de Wan: https://wan.video
- Pesos LoRA (espejo): https://hf-mirror.com/lightx2v/Wan2.2-Lightning/tree/main
- Wrapper WanVideoWrapper de Kijai: https://github.com/kijai/ComfyUI-WanVideoWrapper
- Modelo base T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Modelo base I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
