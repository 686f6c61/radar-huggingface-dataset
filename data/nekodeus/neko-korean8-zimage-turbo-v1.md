# Nekodeus/neko-korean8-zimage-turbo-v1

## Resumen

Neko-korean8-zimage-turbo-v1 es un LoRA de personaje entrenado sobre el modelo de difusion Z-Image-Turbo de Tongyi-MAI (Alibaba). Lo desarrolla el usuario Nekodeus y su funcion es incorporar el rostro de la actriz surcoreana Bae Suzy en el espacio latente del modelo base mediante un token desencadenante, `korean8`, que debe aparecer en el prompt. Se trata, por tanto, de un adaptador de bajo rango, no de un modelo completo: el repositorio ocupa 0,1 GB y requiere cargar el modelo base para funcionar.

El interes tecnico es acotado pero representativo del ecosistema actual de personalizacion de modelos generativos: demuestra un flujo de entrenamiento reproducible con ai-toolkit sobre una GPU T4 en Kaggle, con 93 imagenes curadas y verificadas facialmente con OpenCV, en 2000 pasos y con un rango de red de 16. Es un ejemplo de LoRA de personaje de bajo coste computacional, util para quien quiera replicar la receta o integrar el adaptador en pipelines de ComfyUI o diffusers.

La relevancia es limitada por su naturaleza: cero descargas y cero likes en el momento de la consulta, licencia Apache 2.0 heredada del modelo base y ausencia de benchmarks. Su valor practico depende enteramente de la calidad del modelo base Z-Image-Turbo y de la fidelidad del adaptador al rostro objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (Z-Image-Turbo) |
| Parametros totales | no disponible (rango de red 16/16; el repositorio pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | base entrenado en fp16 con cuantizacion de 8 bits; el adaptador se distribuye presumiblemente en fp16 (no confirmado) |
| Idiomas soportados | no disponible (los prompts se infieren en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (formato nativo de la libreria); compatible con ComfyUI segun la model card |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre Z-Image-Turbo, un modelo de difusion text-to-image de Tongyi-MAI. El entrenamiento se realizo con ostris ai-toolkit, arquitectura `zimage`, sobre buckets de resolucion 512 y 768, durante 2000 pasos, con learning rate 1e-4, optimizador AdamW8bit, batch de 1, precision fp16 y gradient checkpointing. El modelo base se cargo cuantizado en 8 bits para que el proceso cupiera en una GPU T4 en Kaggle.

El dataset consta de 93 imagenes de Bae Suzy verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of korean8 person`). Forma parte del conjunto publico `nekodeus/korean-top10-v2`, en la subcarpeta `korean8/`. No se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion; es un entrenamiento supervisado estandar de personalizacion por LoRA.

## Capacidades

- Generacion de imagenes de personaje: reproduce el rostro de Bae Suzy al invocar el token `korean8` en el prompt.
- Control de estilo y composicion mediante el prompt de texto, heredado del modelo base Z-Image-Turbo (retratos, iluminacion de estudio, etc.).
- Integracion en pipelines diffusers y ComfyUI.
- Compatibilidad con el ecosistema de modelos base Z-Image-Turbo, incluyendo combinacion con otros LoRA si el pipeline lo permite.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un adaptador de imagen.
- Capacidades multilingues: no documentadas; los ejemplos de la model card usan prompts en ingles.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar `korean8 Bae Suzy, portrait photo, studio lighting` para producir imagenes con un rostro estable a lo largo de una serie, aprovechando la verificacion facial del dataset de entrenamiento.
- Creacion de material promocional o fan art: integrar el LoRA en ComfyUI para generar ilustraciones o composiciones tematicas con el personaje, ajustando el prompt para controlar vestuario y escenario.
- Pruebas de pipelines de personalizacion: emplear este LoRA como caso de referencia para validar flujos de carga de adaptadores en diffusers o ComfyUI antes de entrenar adaptadores propios.
- Replicacion de la receta de entrenamiento: usar los hiperparametros documentados (rango 16, 2000 pasos, lr 1e-4, T4 en Kaggle) como plantilla para entrenar LoRA de otros personajes con ai-toolkit.
- Generacion de variaciones de estilo sobre un mismo sujeto: combinar el token con modificadores de estilo en el prompt para obtener versiones ilustradas, fotograficas o cinematograficas del personaje.
- Investigacion sobre sesgos y fidelidad en personalizacion: analizar como un dataset pequeno (93 imagenes) y un pie de foto uniforme afectan a la diversidad de poses, expresiones e iluminacion generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA de 0,1 GB, el requisito dominante es el del modelo base Z-Image-Turbo, no documentado en la informacion proporcionada.
- GPU de entrenamiento documentada: NVIDIA T4 (Kaggle), con base cuantizado en 8 bits y fp16.
- GPU recomendadas para inferencia: no disponibles; dependeran del modelo base y de la precision elegida.
- Cabe en GPU de consumo: no confirmado; depende del modelo base.
- Opciones de despliegue: diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-korean8-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | rango 16 (repo 0,1 GB) | no aplica | sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| LoRA de personaje genericos sobre SDXL | LoRA de personaje | rango variable (tipicamente 16-128) | no aplica | sin benchmarks comparables | variable | amplia en Hugging Face y Civitai |
| Z-Image-Turbo (modelo base) | Difusion text-to-image | no disponible | no aplica | no disponible | Apache 2.0 (segun el adaptador) | Hugging Face (Tongyi-MAI) |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Fidelidad limitada por el dataset: solo 93 imagenes y un pie de foto uniforme pueden reducir la variedad de poses, expresiones y angulos generados.
- Riesgo de sobreajuste al rostro de entrenamiento y de generar resultados poco diversos fuera de los encuadres vistos.
- El token `korean8` es obligatorio; sin el, el adaptador no activa el personaje de forma fiable.
- Posibles sesgos heredados del dataset curado y del modelo base, no evaluados.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes en prompts complejos o resoluciones altas.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base Z-Image-Turbo y los derechos de imagen del personaje real representado.
- Sin descargas ni validacion de la comunidad; no hay evidencia externa de calidad.
- No hay informacion sobre idiomas de prompt soportados mas alla de los ejemplos en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean8-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (no se proporciona URL en la informacion disponible)
