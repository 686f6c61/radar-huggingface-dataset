# Nekodeus/neko-hindi2-flux2-4b-v1

## Resumen

`Nekodeus/neko-hindi2-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo publica el usuario Nekodeus dentro de un conjunto denominado "Hindi Top-10", orientado a reproducir el rostro de celebridades del cine hindi; en este caso, la identidad objetivo es el actor Salman Khan. El LoRA se activa mediante el token disparador `hindi2` incluido en el prompt.

Tecnicamente se trata de un adaptador de bajo rango (rango y alpha de 16) entrenado con 2000 pasos sobre 51 imagenes curadas y verificadas facialmente con OpenCV, con captions uniformes del tipo "a photo of hindi2 person". El pipeline declarado es `text-to-image` y la libreria es `diffusers`, con arquitectura interna `flux2_klein_4b` gestionada por la herramienta `ostris ai-toolkit`. El modelo base emplea un codificador de texto Qwen3-4B.

Su relevancia es acotada: no es un modelo fundacional sino un adaptador especializado de nicho, con cero descargas y cero likes en el momento de la consulta, y con el repositorio vacio (tamano 0.0 GB), lo que sugiere que los pesos del adaptador no estan disponibles publicamente en el repositorio. Resulta relevante como ejemplo de flujo de trabajo de fine-tuning de personajes con FLUX.2 en hardware consumer (una GPU T4 en Kaggle).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.2-klein-base-4B; arquitectura interna `flux2_klein_4b` |
| Parametros totales | no disponible (adaptador LoRA con rango/alpha 16; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el entrenamiento uso base cuantizado a 8 bits en fp16 |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; no se listan archivos de pesos) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo de difusion FLUX.2-klein-base-4B, que utiliza un codificador de texto Qwen3-4B. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) sobre una GPU T4 en Kaggle, con precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Se emplearon buckets de resolucion 512/768, 2000 pasos, learning rate 1e-4, optimizador AdamW8bit y batch size 1.

El dataset consta de 51 imagenes de Salman Khan, verificadas a nivel de rostro con OpenCV y etiquetadas con un caption uniforme ("a photo of hindi2 person"). Forma parte del conjunto publico `nekodeus/hindi-top10-v2`, subcarpeta `hindi2/`. No se documenta el uso de tecnicas de RLHF, DPO ni decodificacion especulativa; al tratarse de un adaptador de difusion, esos conceptos no aplican de forma directa.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) condicionada por el token disparador `hindi2`.
- Reproduccion de la identidad facial de Salman Khan en retratos y escenas generadas.
- Compatible con pipelines `diffusers` y ComfyUI para FLUX.2-4B.
- Soporte de estilos y composicion heredados del modelo base FLUX.2-klein-base-4B.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM conversacional).
- Capacidades multilingues: no disponible; los ejemplos de prompt estan en ingles.
- No dispone de modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de retratos de fans: crear imagenes estilizadas con la identidad de Salman Khan usando el token `hindi2` en el prompt, por ejemplo para ilustraciones o avatares no comerciales.
- Prototipado de personajes en produccion audiovisual: generar bocetos de casting o storyboards con una cara concreta antes de rodar, aprovechando la consistencia facial que aporta el LoRA.
- Investigacion sobre fine-tuning de identidades: servir como caso reproducible de entrenamiento de un character LoRA con ai-toolkit sobre FLUX.2 en una GPU T4, util para estudiar hiperparametros (rango 16, 2000 pasos, lr 1e-4).
- Creacion de contenido para redes sociales: generar variaciones de imagen con iluminacion y encuadre distintos (el ejemplo de la model card usa "studio lighting") para publicaciones tematicas.
- Educacion y demos de difusion: mostrar en talleres o cursos como un adaptador de bajo rango modifica la salida de un modelo base de 4B sin reentrenarlo.
- Experimentacion con buckets de resolucion: evaluar el efecto de entrenar con buckets 512/768 sobre la calidad de retratos en distintas relaciones de aspecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B y el entrenamiento se realizo en una GPU T4 (16 GB) con base cuantizada a 8 bits y gradient checkpointing, lo que sugiere que la inferencia cabe en torno a 8-16 GB segun cuantizacion.
- GPU recomendadas: no disponible; el autor uso una T4 en Kaggle para entrenar.
- Cabe en GPU consumer: probablemente si (la T4 es una GPU de datacenter de gama media; GPUs consumer con 8-16 GB podrian ser suficientes con cuantizacion, aunque no se confirma en la informacion).
- Opciones de despliegue: `diffusers` y ComfyUI (mencionados en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi2-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | Adaptador rango 16 sobre base 4B | no disponible | apache-2.0 | Repo de 0.0 GB; pesos no listados |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base text-to-image | 4B | no disponible | no disponible en la informacion | Modelo base referenciado |
| Otros LoRA de personaje del set hindi-top10-v2 | LoRA de personaje | Adaptadores similares | no disponible | no disponible | Dataset publico `nekodeus/hindi-top10-v2` |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0.0 GB, por lo que los pesos del LoRA no parecen estar publicados; solo se listan imagenes de muestra y la model card.
- Es un adaptador de nicho con cero descargas y cero likes; no hay evidencia de validacion por la comunidad.
- Riesgo de alucinacion y artefactos propios de la difusion: la fidelidad facial depende del prompt y del modelo base, y puede degradarse en angulos o iluminaciones no vistas en las 51 imagenes de entrenamiento.
- Sesgos: el dataset es pequeno (51 imagenes) y con captions uniformes, lo que puede limitar la diversidad de poses, expresiones y contextos.
- Uso de la imagen de una persona real (Salman Khan): existen implicaciones de derechos de imagen y de difusion de deepfakes, aunque la licencia del adaptador sea apache-2.0; conviene revisar la legislacion aplicable antes de cualquier uso comercial.
- La licencia apache-2.0 del adaptador no exime de cumplir la licencia del modelo base FLUX.2-klein-base-4B, cuyos terminos no se detallan en la informacion disponible.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi2-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: https://github.com/ostris/ai-toolkit
