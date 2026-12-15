# Nekodeus/neko-tamil2-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil2-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generación de imágenes texto-a-imagen, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica el usuario Nekodeus en Hugging Face y su propósito es reproducir el rostro y la apariencia del actor indio Kamal Haasan mediante el token disparador `tamil2`. No es un modelo completo, sino un adaptador de bajo rango (rank 16) que se carga junto al modelo base en un pipeline de diffusers o ComfyUI.

El adaptador se entrenó con 30 imágenes curadas de Kamal Haasan, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil2 person`). Forma parte del conjunto "Tamil Top-10" del autor, cuyo dataset público es `nekodeus/tamil-top10-v2` (subcarpeta `tamil2/`). El repositorio ocupa 0,1 GB e incluye algunas muestras del set de entrenamiento en la carpeta `samples/`.

Su relevancia es acotada: se trata de un LoRA de nicho con 0 descargas y 0 likes en el momento de la consulta, orientado a personalización de personajes concretos en el ecosistema FLUX.2. La licencia declarada es Apache 2.0, lo que facilita su reutilización, aunque el uso de la imagen de una persona real plantea consideraciones adicionales de derechos de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión FLUX.2-klein-base-4B |
| Parametros totales | No disponible (adaptador LoRA con dim/alpha 16; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión texto-a-imagen, no un LLM) |
| Tipos de cuantizacion | Base entrenada en fp16 con cuantización de 8 bits; el LoRA se distribuye en el formato estándar de diffusers |
| Idiomas soportados | No disponible (los prompts se escriben en inglés en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para diffusers (compatible con ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un LoRA de personaje que se aplica sobre `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusión de 4B parámetros que emplea el codificador de texto Qwen3-4B. El adaptador se entrenó con la arquitectura `flux2_klein_4b` de la herramienta `ostris ai-toolkit` en una GPU T4 de Kaggle.

Los hiperparámetros de entrenamiento documentados son: 2000 pasos, resolución en buckets de 512/768, dimensión y alpha de red de 16/16, tasa de aprendizaje 1e-4, optimizador AdamW8bit con batch size 1, precisión fp16 con gradient checkpointing y base cuantizada a 8 bits. El dataset consta de 30 imágenes de Kamal Haasan verificadas con OpenCV y etiquetadas con un caption uniforme. No se documenta el número de tokens de entrenamiento ni el uso de RLHF/DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generación de imágenes texto-a-imagen de un personaje concreto (Kamal Haasan) mediante el token disparador `tamil2`.
- Personalización de personajes sobre el modelo base FLUX.2-4B, manteniendo la estética y el estilo del modelo base.
- Composición de prompts en inglés con descripción de escena, iluminación y encuadre (por ejemplo, `portrait photo, studio lighting`).
- Integración en pipelines de diffusers y ComfyUI.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, visión, audio ni modo de pensamiento, al tratarse de un modelo de difusión de imágenes.

## Casos de uso

- Generación de retratos de personaje para proyectos creativos: el LoRA permite producir imágenes consistentes de Kamal Haasan en distintos encuadres y estilos simplemente incluyendo `tamil2` en el prompt, útil para ilustración, storyboards o fan art.
- Prototipado de personajes en pipelines de difusión: al ser un adaptador ligero (0,1 GB), se puede cargar y descargar rápidamente en entornos de experimentación con diffusers o ComfyUI sin reentrenar el modelo base.
- Investigación sobre personalización con LoRA: sirve como ejemplo reproducible de un entrenamiento de character LoRA con hiperparámetros documentados (2000 pasos, rank 16, lr 1e-4) para estudiar el efecto del rank y los pasos en la fidelidad del rostro.
- Pruebas de verificación facial: el dataset se filtró con OpenCV, por lo que el LoRA puede emplearse como caso de estudio para evaluar la consistencia de identidad en imágenes generadas.
- Generación de material visual para proyectos culturales o cinematográficos de temática tamil: el adaptador forma parte de un conjunto ("Tamil Top-10") orientado a figuras del cine tamil.
- Demostración técnica de integración de LoRA en FLUX.2: útil para desarrolladores que quieran validar el flujo de carga de adaptadores sobre el modelo base de 4B antes de entrenar sus propios LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base FLUX.2-klein-base-4B; el LoRA añade un coste mínimo (rank 16). No se dispone de cifras exactas de VRAM en la información proporcionada.
- GPU recomendadas: el modelo base se entrenó en una T4 de Kaggle con cuantización de 8 bits; para inferencia se recomienda una GPU con al menos 16 GB de VRAM, aunque no hay datos oficiales en la información disponible.
- Cabe en GPU de consumo: no disponible (depende del modelo base y de la cuantización empleada).
- Opciones de despliegue: pipelines de diffusers y ComfyUI, según indica la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-tamil2-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | Adaptador rank 16 (base 4B) | No aplica | Apache 2.0 | Hugging Face (0 descargas) |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base de difusión texto-a-imagen | 4B | No aplica | No disponible en la información | Hugging Face |
| Otros LoRA del conjunto "Tamil Top-10" | LoRA de personaje sobre FLUX.2-4B | Adaptador rank 16 | No aplica | No disponible | Dataset `nekodeus/tamil-top10-v2` |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el LoRA se entrenó con solo 30 imágenes de una persona concreta, por lo que puede reproducir sesgos de ese dataset reducido (iluminación, ángulos, edad aparente).
- Riesgo de alucinación: como modelo de difusión, puede generar rasgos faciales inexactos o mezclar identidades cuando el prompt es ambiguo o el token `tamil2` no se usa correctamente.
- Limitaciones de contexto o idioma: los captions de entrenamiento están en inglés y son uniformes (`a photo of tamil2 person`), lo que puede limitar la generalización a prompts complejos o en otros idiomas.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el uso de la imagen de una persona real (Kamal Haasan) puede estar sujeto a derechos de imagen y publicidad no cubiertos por la licencia del adaptador.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no se han publicado benchmarks y el modelo base Qwen3-4B/FLUX.2-4B impone requisitos de hardware no documentados; conviene validar la calidad y la consistencia de identidad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil2-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: `nekodeus/tamil-top10-v2` (subcarpeta `tamil2/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `flux2_klein_4b`)
