# Nekodeus/neko-tamil5-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil5-flux2-4b-v1` es un LoRA de personaje (character LoRA) entrenado sobre el modelo base de generacion de imagen a texto `black-forest-labs/FLUX.2-klein-base-4B`, que emplea un codificador de texto Qwen3-4B. Lo publica el usuario Nekodeus dentro de un conjunto denominado "Tamil Top-10", y su proposito es fijar la identidad visual de un personaje concreto llamado Vikram mediante el token disparador `tamil5`.

El adaptador se entrena con 79 imagenes curadas y verificadas facialmente con OpenCV, etiquetadas de forma uniforme, y se distribuye como pesos de LoRA para cargar con `diffusers` o ComfyUI sobre el modelo base. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un adaptador de dimension de red 16 y no a un modelo completo.

Su relevancia es acotada: no es un modelo fundacional, sino un adaptador especifico de personaje publicado con licencia Apache 2.0 y sin descargas ni valoraciones en el momento de la consulta. Resulta util para quien necesite reproducir la apariencia de ese personaje concreto sobre FLUX.2-klein-base-4B, pero no aporta capacidades nuevas mas alla de la personalizacion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image FLUX.2-klein-base-4B con codificador de texto Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA con dimension de red 16 y alpha 16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento uso fp16 con cuantizacion de 8 bits del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para `diffusers` (tamano del repositorio: 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (dimension de red 16, alpha 16) montado sobre `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de 4B parametros que usa Qwen3-4B como codificador de texto. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` bajo la arquitectura `flux2_klein_4b`, con 2000 pasos, tasa de aprendizaje 1e-4, tamano de lote 1, optimizador AdamW8bit, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits sobre una GPU T4 en Kaggle.

El conjunto de datos consta de 79 imagenes del personaje Vikram, filtradas con verificacion facial mediante OpenCV y etiquetadas con una plantilla uniforme (`a photo of tamil5 person`). Las resoluciones de entrenamiento se organizaron en buckets de 512 y 768. El dataset publico asociado es `nekodeus/tamil-top10-v2`, en la subcarpeta `tamil5/`. No se documenta el uso de tecnicas de ajuste por preferencias ni datos adicionales.

## Capacidades

- Generacion de imagenes de texto a imagen condicionada al personaje Vikram mediante el token disparador `tamil5`.
- Personalizacion de identidad visual: reproduce rasgos faciales y apariencia del personaje entrenado en distintos encuadres y estilos.
- Compatible con prompts de estilo, iluminacion y composicion al combinarse con el modelo base FLUX.2-klein-base-4B.
- Integracion con pipelines de `diffusers` y ComfyUI.
- Sin capacidades de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad conversacional: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de personaje consistente: generar retratos y escenas de Vikram manteniendo rasgos estables entre imagenes usando el token `tamil5` en el prompt, adecuado porque el LoRA fue entrenado especificamente para fijar esa identidad facial.
- Creacion de avatares y material de marca personal: producir variaciones de retrato con iluminacion de estudio o fondos distintos a partir de un unico personaje verificado.
- Storyboarding y narrativa visual: mantener un mismo personaje a lo largo de varias escenas generadas de forma independiente, aprovechando la consistencia que aporta el adaptador.
- Prototipado de personajes para proyectos de ficcion o videojuegos: obtener referencias visuales rapidas antes de encargar arte final.
- Pruebas de pipelines de difusion: usar el repositorio como ejemplo minimo de LoRA de personaje para validar flujos de carga en `diffusers` o ComfyUI.
- Generacion de material para datasets sinteticos: crear imagenes etiquetadas del personaje para experimentos de aumentacion o investigacion sobre personalizacion de modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al cargarse sobre FLUX.2-klein-base-4B, los requisitos vienen determinados por el modelo base, no por los 0,1 GB del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una NVIDIA T4 con el modelo base cuantizado a 8 bits y gradient checkpointing.
- Cabe en GPU de consumo: no disponible (depende del modelo base FLUX.2-klein-base-4B, no documentado aqui).
- Opciones de despliegue: `diffusers` y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA de personaje comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Es un adaptador de personaje de un unico individuo: no generaliza a otras identidades ni tareas fuera de la generacion de imagen.
- Dataset pequeno (79 imagenes) y etiquetado uniforme, lo que puede limitar la variedad de poses, expresiones y condiciones de iluminacion.
- Riesgo de sobreajuste a las condiciones de las imagenes de entrenamiento y de degradacion de la calidad cuando se combina con prompts muy alejados del dominio.
- Sin datos de sesgos documentados; al tratarse de un personaje real verificado facialmente, el uso de su imagen plantea implicaciones de derechos de imagen que la licencia Apache 2.0 del adaptador no resuelve por si sola.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que deben verificarse por separado.
- Repositorio sin descargas ni valoraciones en el momento de la consulta: no hay evidencia publica de calidad en uso.
- No se documentan idiomas soportados ni comportamiento multilingue de los prompts.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil5-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Herramienta de entrenamiento (ai-toolkit): https://github.com/ostris/ai-toolkit
