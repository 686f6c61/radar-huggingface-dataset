# Nekodeus/neko-hindi4-zimage-turbo-v1

## Resumen

`neko-hindi4-zimage-turbo-v1` es un LoRA de personaje entrenado por el usuario Nekodeus sobre el modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion texto-a-imagen. El adaptador esta especializado en generar imagenes fotorrealistas del actor indio Akshay Kumar mediante el token disparador `hindi4`. No es un modelo independiente, sino un conjunto de pesos de adaptacion de bajo rango (LoRA) que se carga junto al modelo base en un pipeline de diffusers o ComfyUI.

El entrenamiento se realizo con 27 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme. El adaptador se entreno durante 2000 pasos con dimension y alpha de red de 16, tasa de aprendizaje de 1e-4 y optimizador AdamW8bit en una GPU T4 de Kaggle, usando la libreria ostris ai-toolkit con la arquitectura `zimage`. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada: se trata de un adaptador de nicho para generacion de retratos de un personaje concreto, no de un modelo generalista. Resulta util para quienes trabajen con Z-Image-Turbo y necesiten incorporar la identidad visual de este actor en flujos de generacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Z-Image-Turbo |
| Parametros totales | no disponible (adaptador LoRA; dimension de red 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | base entrenado en fp16 con cuantizacion de 8 bits; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible (prompts en texto; el modelo card usa ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (compatible con diffusers; tamano de repo 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (dimension 16, alpha 16) acoplado al modelo base `Tongyi-MAI/Z-Image-Turbo`. El entrenamiento se llevo a cabo con la herramienta ostris ai-toolkit, arquitectura `zimage`, sobre una GPU NVIDIA T4 en Kaggle. Se usaron buckets de resolucion 512 y 768, 2000 pasos, tasa de aprendizaje 1e-4, batch de 1, optimizador AdamW8bit, precision fp16 con gradient checkpointing y el modelo base cuantizado a 8 bits.

El conjunto de datos consta de 27 imagenes de Akshay Kumar, filtradas con verificacion facial mediante OpenCV y etiquetadas con un pie de foto uniforme (`a photo of hindi4 person`). Forma parte del conjunto "Hindi Top-10", cuya version publica es `nekodeus/hindi-top10-v2`, subcarpeta `hindi4/`. No se especifican tecnicas de regularizacion adicionales, tecnicas de RLHF ni datos sobre la composicion completa del dataset de entrenamiento.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje concreto (Akshay Kumar) cuando se incluye el token `hindi4` en el prompt.
- Integracion con pipelines de diffusers y ComfyUI sobre el modelo base Z-Image-Turbo.
- Control de atributos de la escena (iluminacion, encuadre, estilo) mediante el prompt de texto, siempre que se mantenga el token disparador.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.
- No se documentan modos especiales como thinking mode, vision o audio, por tratarse de un modelo texto-a-imagen.

## Casos de uso

- Generacion de retratos de personaje para proyectos creativos: el adaptador permite obtener imagenes consistentes de Akshay Kumar en distintos encuadres e iluminaciones usando el token `hindi4` junto al prompt de escena.
- Creacion de material promocional o fan art: util para productores de contenido que necesiten representaciones visuales del actor en contextos estilizados (estudio, exterior, cine).
- Pruebas de concepto en pipelines de generacion de imagenes: sirve como ejemplo de adaptador LoRA de personaje para validar flujos de diffusers o ComfyUI con Z-Image-Turbo.
- Investigacion sobre personalizacion de modelos de difusion: el adaptador y su dataset publico (`nekodeus/hindi-top10-v2`) permiten reproducir o comparar tecnicas de fine-tuning LoRA con datasets pequenos.
- Generacion de variaciones de vestuario y pose: manteniendo el token disparador, se pueden explorar cambios de ropa o postura en las imagenes generadas.
- Integracion en flujos de postproduccion: combinado con el modelo base, puede alimentar procesos de edicion o composicion donde se requiera una identidad facial concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el adaptador ocupa 0,1 GB, pero requiere cargar el modelo base Z-Image-Turbo (tamano de parametros no disponible en la informacion).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA T4.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pipelines de diffusers y ComfyUI (mencionados en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-hindi4-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (adaptador) | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros LoRA de personaje sobre Z-Image-Turbo | LoRA de personaje | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el adaptador se entrena con 27 imagenes de una unica persona, por lo que puede reproducir sesgos presentes en esas imagenes (iluminacion, encuadre, apariencia).
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero el modelo puede producir deformaciones faciales o artefactos propios de los modelos de difusion, especialmente con prompts fuera de distribucion.
- Limitaciones de contexto o idioma: no hay datos sobre el idioma de los prompts; la model card solo muestra ejemplos en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Z-Image-Turbo tiene su propia licencia no detallada en la informacion disponible; conviene verificarla antes de uso comercial.
- Caveats para produccion: el adaptador se entreno con un dataset muy pequeno (27 imagenes) y 2000 pasos, lo que puede limitar la generalizacion a poses, angulos o expresiones no vistas. No se documentan evaluaciones de calidad ni de fidelidad facial.
- El uso de la imagen de una persona real (Akshay Kumar) puede estar sujeto a derechos de imagen o personalidad en determinadas jurisdicciones, independientemente de la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi4-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (repositorio no enlazado en la informacion disponible)
