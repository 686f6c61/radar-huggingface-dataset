# Nekodeus/neko-tamil10-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil10-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que emplea un codificador de texto Qwen3-4B. Lo publica el usuario Nekodeus como parte del conjunto "Tamil Top-10", una coleccion de adaptadores de personaje centrados en figuras del cine tamil. El LoRA se activa mediante el token disparador `tamil10` y esta orientado a reproducir el rostro y la apariencia de la actriz Tamannaah en prompts de tipo retrato o escena.

El adaptador se entrena con 59 imagenes curadas y verificadas facialmente con OpenCV, etiquetadas con un caption uniforme (`a photo of tamil10 person`). El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`), 2000 pasos, dimension y alpha de red de 16, learning rate de 1e-4, optimizador AdamW8bit con batch 1 y precision fp16 con cuantizacion de 8 bits sobre una GPU T4 en Kaggle.

Su relevancia es acotada pero practica: demuestra un flujo reproducible de ajuste fino ligero (LoRA) sobre un modelo de difusion de 4B parametros con codificador de texto Qwen3-4B, ejecutable en hardware de gama media, y publica el dataset de entrenamiento de forma abierta. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB, por lo que los pesos pueden no estar materializados o la metadata puede estar incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion FLUX.2-klein-base-4B; codificador de texto Qwen3-4B |
| Parametros totales | No disponible (LoRA con dimension de red 16 y alpha 16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo text-to-image) |
| Tipos de cuantizacion | Base entrenado en fp16 con cuantizacion de 8 bits; no se documentan formatos de cuantizacion del LoRA |
| Idiomas soportados | No disponible (prompts en texto; el ejemplo de la model card esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explicitamente; libreria `diffusers`, compatible con ComfyUI |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA, no una red completa. Se inserta sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de 4B parametros que usa Qwen3-4B como codificador de texto. El LoRA tiene dimension de red y alpha de 16, lo que lo mantiene ligero y facil de cargar junto al base en pipelines de `diffusers` o ComfyUI.

El entrenamiento se realizo con `ostris ai-toolkit` bajo la arquitectura `flux2_klein_4b`, durante 2000 pasos, con resolucion en buckets de 512 y 768, learning rate de 1e-4, optimizador AdamW8bit, batch 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Se ejecuto en una GPU T4 de Kaggle. El dataset consta de 59 imagenes de Tamannaah verificadas con OpenCV y etiquetadas con el caption uniforme `a photo of tamil10 person`; el dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil10/`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) condicionada por el token disparador `tamil10`.
- Reproduccion de la identidad facial y apariencia de la actriz Tamannaah en retratos y escenas.
- Compatible con prompts descriptivos adicionales (iluminacion, encuadre, estilo) que se combinan con el token disparador, segun el ejemplo `tamil10 Tamannaah, portrait photo, studio lighting`.
- Integracion con pipelines `diffusers` y con ComfyUI.
- No se documentan capacidades de edicion de imagen, inpainting, control por pose, tool calling, agentes ni razonamiento multi-paso; al ser un LoRA de difusion, no aplican.

## Casos de uso

- Retratos de personaje consistentes: usar `tamil10` junto con descripciones de iluminacion y encuadre para generar retratos de estudio de Tamannaah con identidad estable entre generaciones, aprovechando que el LoRA fija el rostro a partir de las 59 imagenes verificadas.
- Creacion de storyboards o previsualizacion de casting: generar imagenes de referencia de un personaje concreto antes de rodaje o diseno de vestuario, combinando el token con prompts de escena.
- Prototipado de arte conceptual para proyectos audiovisuales: producir variaciones de vestuario y ambientacion manteniendo la identidad del personaje gracias al LoRA.
- Pruebas de investigacion sobre LoRA de identidad: el repositorio publica el dataset (`nekodeus/tamil-top10-v2`) y los hiperparametros, lo que permite reproducir o comparar el efecto de la dimension de red, pasos y resolucion en la fidelidad facial.
- Generacion en hardware de consumo: al ser un LoRA sobre un base de 4B con cuantizacion de 8 bits, se puede ejecutar en GPUs de gama media (el propio autor entreno en una T4), util para demostraciones locales en ComfyUI.
- Fines educativos y de divulgacion: ilustrar el flujo completo de entrenamiento de un character LoRA con `ai-toolkit` sobre FLUX.2-klein-base-4B, desde la curacion del dataset hasta la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el entrenamiento se realizo en una GPU T4 (16 GB) con el base cuantizado a 8 bits y gradient checkpointing; la inferencia con el base en fp16 o 8 bits deberia caber en rangos similares, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El autor uso una T4 en Kaggle para el entrenamiento.
- Cabe en GPU de consumo: previsiblemente si, dado que el base es de 4B y se entreno en una T4; no se especifican modelos concretos (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: pipelines `diffusers` y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de otros LoRA de personaje comparables en la informacion disponible. Como referencia estructural, el modelo base `black-forest-labs/FLUX.2-klein-base-4B` es el punto de comparacion natural (mismo base, sin adaptador de identidad), pero no se dispone de metricas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con 59 imagenes de una unica persona, el LoRA puede sobreajustar rasgos concretos de esas fotos (iluminacion, angulos, vestuario) y degradar la diversidad de poses o expresiones.
- Riesgo de alucinacion: no aplica en el sentido de texto; en difusion el riesgo es la deriva de identidad cuando el prompt se aleja de las condiciones de entrenamiento (resoluciones distintas de 512/768, angulos no vistos).
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; los captions de entrenamiento estan en ingles (`a photo of tamil10 person`), por lo que prompts en otros idiomas pueden funcionar peor.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que debe verificarse por separado.
- Caveat de produccion: el repositorio muestra 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que la metadata esta incompleta; conviene verificar la presencia de los archivos del adaptador antes de integrarlo.
- Uso de imagen de persona real: el LoRA reproduce la apariencia de una persona real (Tamannaah); su uso comercial o publicitario puede requerir consentimiento y plantear cuestiones de derechos de imagen, con independencia de la licencia del modelo.
- El token disparador `tamil10` es obligatorio para activar el personaje; sin el, el adaptador puede introducir artefactos o no aportar la identidad esperada.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil10-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: `nekodeus/tamil-top10-v2` (subcarpeta `tamil10/`), referenciado en la model card
- Herramienta de entrenamiento: `ostris ai-toolkit` (arquitectura `flux2_klein_4b`), referenciada en la model card
