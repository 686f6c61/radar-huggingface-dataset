# AndreaGemignani/GEMI-V5-SkinScanner

## Resumen

GEMI-V5-SkinScanner es un modelo de clasificacion de imagenes dermatologicas desarrollado por AndreaGemignani, orientado a la deteccion y clasificacion de lesiones cutaneas a partir de imagenes de dermatoscopia, con enfasis en melanoma. Se trata de un modelo de investigacion construido sobre dos arquitecturas base: google/medsiglip-448 (un modelo vision-lenguaje medico) y facebook/convnextv2-base-22k-384 (una CNN moderna preentrenada en ImageNet-22k), combinando representaciones de ambos.

El modelo aplica una transformacion inspirada en la ley de Beer-Lambert, segun indican sus etiquetas, lo que sugiere un preprocesado o modulo orientado a modelar la absorcion de luz en tejido cutaneo. El repositorio ocupa 0,8 GB y se distribuye en formato transformers con pipeline de image-classification. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en el uso de modelos fundacionales medicos (MedSigLIP) para una tarea clinica concreta como es el cribado de lesiones pigmentadas, si bien se trata de un artefacto de investigacion sin validacion clinica publicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: vision encoder MedSigLIP-448 + ConvNeXtV2-base-22k-384, con modulo basado en ley de Beer-Lambert |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | hai-def-and-apache-2.0 (etiquetada como "other") |
| Formato de pesos | transformers (safetensors presumible; tamano de repo 0,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de dos backbones: google/medsiglip-448, un encoder vision-lenguaje entrenado sobre datos biomedicos, y facebook/convnextv2-base-22k-384, una red convolucional ConvNeXtV2 preentrenada en ImageNet-22k a resolucion 384. La combinacion de un encoder tipo SigLIP con una CNN sugiere un esquema de extraccion de caracteristicas dual o de fusión de representaciones para clasificacion de lesiones cutaneas. Las etiquetas mencionan explicitamente "beer-lambert", lo que apunta a un componente de modelado fisico de la absorcion optica en piel, aunque no se detalla su implementacion.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino (LoRA, full fine-tuning) ni de optimizacion por preferencias. Tampoco se documentan innovaciones como decodificacion especulativa, atencion lineal u otras. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Clasificacion de imagenes de dermatoscopia y lesiones cutaneas.
- Deteccion orientada a melanoma y lesiones pigmentadas (segun tags del repositorio).
- Pipeline de image-classification compatible con la libreria transformers.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Cribado preliminar de lesiones pigmentadas en investigacion dermatologica: el modelo clasifica imagenes de dermatoscopia y puede usarse como primera capa de triaje en estudios retrospectivos, siempre con supervision clinica.
- Herramienta de apoyo en ensembles academicos: al combinar MedSigLIP y ConvNeXtV2, puede integrarse como componente de un sistema de clasificacion multiple para comparar frente a clasificadores CNN clasicos.
- Validacion de pipelines de preprocesado dermatologico: el modulo Beer-Lambert permite experimentar con correcciones de iluminacion y color en imagenes de piel antes de la clasificacion.
- Docencia y formacion en IA medica: util como ejemplo reproducible de fine-tuning de modelos fundacionales medicos sobre tareas de clasificacion de imagenes.
- Benchmark interno de modelos medicos: sirve como linea base para comparar arquitecturas hibridas frente a encoders puramente visuales en tareas de dermatoscopia.
- Prototipado de aplicaciones de teledermatologia en entorno controlado: integrable via transformers o endpoints para pruebas de concepto, sin uso clinico directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un tamano de repo de 0,8 GB, la inferencia en fp16 requeriria aproximadamente 1,6-2 GB de VRAM, aunque la cifra no esta confirmada.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Compatibilidad con GPU consumer: probable por el tamano del repositorio, pero no confirmada en la documentacion.
- Opciones de despliegue: transformers (pipeline image-classification), endpoints de Hugging Face (tag endpoints_compatible). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEMI-V5-SkinScanner | no disponible (repo 0,8 GB) | no aplica (vision) | Clasificacion de lesiones cutaneas | hai-def-and-apache-2.0 | Gated en Hugging Face |
| google/medsiglip-448 | no disponible | no aplica (vision) | Vision-lenguaje medico | no disponible | Publico en Hugging Face |
| facebook/convnextv2-base-22k-384 | ~89M (base) | no aplica (vision) | Clasificacion de imagenes general | CC-BY-NC 4.0 (segun modelo base) | Publico en Hugging Face |
| Clasificadores dermatoscopicos publicos (p. ej. basados en ISIC) | variable | no aplica | Clasificacion de lesiones | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no cuenta con validacion clinica publicada ni aprobacion regulatoria; no debe usarse para diagnostico medico.
- Sesgos conocidos: no documentados, pero los datasets dermatoscopicos suelen estar sesgados por tono de piel, origen geografico y tipo de dispositivo de captura.
- Riesgo de alucinacion: tratandose de un clasificador, el riesgo se traduce en falsos positivos y falsos negativos, especialmente en clases poco representadas.
- Limitaciones de idioma y contexto: no aplica en el sentido textual, pero no se documenta el dominio de imagenes soportado (resolucion, modalidad, condiciones de captura).
- Restricciones de licencia: licencia hai-def-and-apache-2.0 (etiquetada como "other"), lo que exige revisar los terminos completos antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Sin datos de cuantizacion ni de despliegue en entornos de produccion documentados.
- El modelo base ConvNeXtV2 tiene licencia CC-BY-NC, lo que puede condicionar el uso comercial del derivado.

## Enlaces

- Hugging Face: https://huggingface.co/AndreaGemignani/GEMI-V5-SkinScanner
- Modelo base MedSigLIP: https://huggingface.co/google/medsiglip-448
- Modelo base ConvNeXtV2: https://huggingface.co/facebook/convnextv2-base-22k-384
