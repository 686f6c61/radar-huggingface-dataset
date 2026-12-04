# CAPTAIN-RSLM/KnowChange-L2M

## Resumen

KnowChange-L2M es un adaptador LoRA para FLUX publicado por el usuario CAPTAIN-RSLM dentro del proyecto KnowChange. No es un modelo de lenguaje ni un modelo generativo completo, sino un conjunto de pesos de adaptación (`pytorch_lora_weights.safetensors`) que se cargan como checkpoint layout-to-mask (`t2l_checkpoint`) en el pipeline de inferencia de KnowChange. Su función es convertir una descripción textual o un layout en una máscara intermedia que después consume el modelo mask-to-image del mismo proyecto (KnowChange-M2I).

El repositorio tiene un tamaño de 0,4 GB, coherente con un adaptador LoRA sobre un modelo base FLUX, y se distribuye bajo licencia MIT. La model card advierte explícitamente de que son pesos de adaptador y no un pipeline autónomo: requieren el modelo base y el entorno descritos en el directorio `Train_L2M/` del repositorio GitHub de KnowChange. El directorio de origen se llamaba `M2I_Flux_lora`, aunque el código de inferencia lo carga como `t2l_checkpoint`.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni idiomas declarados. Resulta útil únicamente para quien quiera reproducir o extender el pipeline KnowChange de edición/generación de imágenes guiada por layout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base FLUX; uso como layout-to-mask |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) más metadatos de adaptador |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, matrices de bajo rango inyectadas en las capas del modelo base FLUX, que se mantiene congelado. El repositorio no incluye el modelo base ni el código de entrenamiento; solo los pesos del adaptador y sus metadatos. La model card indica que el checkpoint se emplea en la etapa layout-to-mask del pipeline KnowChange, alimentando posteriormente al modelo mask-to-image KnowChange-M2I.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. El dataset asociado se enlaza como Know-BCD-SEC-HR en Hugging Face, pero su contenido no se detalla en la model card. El directorio de origen `M2I_Flux_lora` sugiere un entrenamiento orientado originalmente a mask-to-image, reutilizado aquí como layout-to-mask, lo que conviene verificar en el código antes de usarlo en producción.

## Capacidades

- Generación de máscaras de layout a partir de una entrada textual o de layout, como etapa intermedia del pipeline KnowChange.
- Integración con el modelo mask-to-image KnowChange-M2I para completar la generación de imagen.
- Adaptación específica al modelo base FLUX mediante LoRA, sin necesidad de reentrenar el modelo completo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción del pipeline KnowChange: cargar el adaptador como `t2l_checkpoint` junto al modelo base FLUX y el entorno de `Train_L2M/` para replicar los experimentos del proyecto.
- Investigación en generación de imágenes guiada por layout: usar el adaptador para estudiar cómo se traduce un layout en una máscara intermedia antes de la síntesis final.
- Edición de imágenes por regiones: combinar la máscara generada con KnowChange-M2I para modificar zonas concretas de una imagen manteniendo el resto intacto.
- Experimentación con LoRA sobre FLUX: servir como ejemplo práctico de adaptador de bajo rango para quienes investiguen fine-tuning eficiente de modelos de difusión.
- Prototipado de herramientas de diseño asistido: generar máscaras de composición a partir de descripciones para maquetas rápidas en entornos de investigación.
- Docencia y formación: ilustrar las etapas layout-to-mask y mask-to-image en cursos sobre modelos generativos, dado el tamaño reducido del adaptador (0,4 GB) y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base FLUX y del pipeline completo de KnowChange.
- GPU recomendadas: no disponibles; el adaptador en sí ocupa 0,4 GB, pero el modelo base FLUX condiciona los requisitos reales.
- Viabilidad en GPU de consumo: no confirmada; el adaptador es ligero, pero el pipeline completo con FLUX puede exceder la VRAM de tarjetas consumer según la configuración.
- Opciones de despliegue: el código de inferencia del repositorio GitHub de KnowChange; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables del mismo proyecto ni alternativas layout-to-mask con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base FLUX, el entorno de `Train_L2M/` y la configuración de `t2l_checkpoint`; sin ellos no produce resultados.
- El directorio de origen se llamaba `M2I_Flux_lora` pero se carga como layout-to-mask; conviene validar que el checkpoint corresponde a la etapa esperada.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Sin benchmarks publicados: el rendimiento real es desconocido.
- Sin idiomas declarados: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados; al tratarse de un modelo generativo de imagen, pueden aparecer sesgos del dataset Know-BCD-SEC-HR, cuyo contenido no se detalla.
- Licencia MIT: permisiva para uso comercial, pero el modelo base FLUX puede tener sus propias condiciones que deben respetarse por separado.
- Fecha de creación y actualización en 2026: verificar la vigencia del código y del modelo base antes de integrarlo en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/CAPTAIN-RSLM/KnowChange-L2M
- Repositorio GitHub del proyecto: https://github.com/LINGQI711/KnowChange
- Dataset asociado: https://huggingface.co/datasets/CAPTAIN-RSLM/Know-BCD-SEC-HR
- Modelo mask-to-image: https://huggingface.co/CAPTAIN-RSLM/KnowChange-M2I
