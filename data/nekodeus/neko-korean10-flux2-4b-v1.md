# Nekodeus/neko-korean10-flux2-4b-v1

## Resumen

Neko Korean10 Flux2-4B v1 es un adaptador LoRA de tipo character para generacion de imagen texto-a-imagen, desarrollado por el usuario Nekodeus. Se entrena sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de la familia FLUX.2 con codificador de texto Qwen3-4B. El LoRA esta especializado en la representacion consistente de la actriz Jung Ho-yeon mediante el token de activacion `korean10`.

El objetivo es permitir la generacion de retratos fotorrealistas de un sujeto concreto manteniendo la identidad facial a partir de un conjunto curado de 52 imagenes verificadas con OpenCV. Forma parte del conjunto "Korean Top-10" del autor, con el dataset publico asociado `nekodeus/korean-top10-v2` (subcarpeta `korean10/`).

Se trata de un adaptador ligero (dim/alpha 16) entrenado durante 2000 pasos sobre buckets de 512/768, pensado para cargarse junto al modelo base en pipelines de diffusers o ComfyUI. La relevancia actual radica en demostrar el flujo de personalizacion de personajes sobre la arquitectura FLUX.2-klein de 4B, mas ligera que las variantes grandes de FLUX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (codificador de texto Qwen3-4B) |
| Parametros totales | no disponible (adaptador LoRA con dim/alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenada con cuantizacion 8-bit; el adaptador se distribuye en precision original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (compatible con diffusers; el repo indica libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (network dim/alpha 16) aplicado sobre el modelo de difusion FLUX.2-klein-base-4B, que emplea un codificador de texto Qwen3-4B. El entrenamiento se realizo con la herramienta ostris ai-toolkit (arquitectura `flux2_klein_4b`) sobre una GPU T4 en Kaggle, en precision fp16 con gradient checkpointing y cuantizacion 8-bit del modelo base.

Los hiperparametros documentados son: 2000 pasos, learning rate 1e-4, optimizador AdamW8bit, batch 1 y buckets de resolucion 512/768. El dataset consta de 52 imagenes curadas de Jung Ho-yeon, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean10 person`). El token de activacion es `korean10`.

## Capacidades

- Generacion texto-a-imagen de retratos fotorrealistas del sujeto Jung Ho-yeon.
- Condicionamiento por token de activacion `korean10` para invocar la identidad entrenada.
- Integracion con pipelines diffusers y ComfyUI sobre el modelo base FLUX.2-klein-base-4B.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un adaptador de imagen).
- Capacidades multilingues: no documentadas; el prompt se procesa a traves del codificador Qwen3-4B del modelo base.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de retratos de personaje consistente: usar el prompt con el token `korean10` para producir imagenes del sujeto en distintos estilos y encuadres, manteniendo la identidad facial entrenada.
- Prototipado de arte conceptual: generar variaciones de un personaje concreto para previsualizacion en produccion audiovisual o editorial.
- Pruebas de personalizacion sobre FLUX.2-klein: servir como referencia tecnica para desarrolladores que quieran replicar el flujo de entrenamiento de LoRA de personaje con ai-toolkit.
- Ilustracion de fan art o contenido editorial: generar imagenes del sujeto en escenarios controlados mediante prompts descriptivos.
- Evaluacion de pipelines de difusion: cargar el LoRA en ComfyUI o diffusers para comparar calidad y fidelidad frente a otros adaptadores de personaje.
- Generacion de avatares o retratos estilizados: emplear el token de activacion junto con indicaciones de iluminacion de estudio para obtener retratos coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base FLUX.2-klein-base-4B y de la cuantizacion empleada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB) con cuantizacion 8-bit; para inferencia se recomienda una GPU con memoria suficiente para el modelo base de 4B.
- Cabe en GPU consumer: no confirmado; el entrenamiento en T4 sugiere que el flujo es viable en GPUs de gama media-alta, pero no se documenta el requisito exacto de inferencia.
- Opciones de despliegue: diffusers y ComfyUI (segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko Korean10 Flux2-4B v1 | FLUX.2-klein-base-4B | LoRA de personaje | dim/alpha 16 | no disponible | apache-2.0 | Hugging Face |
| Otros LoRA de personaje de Nekodeus (conjunto Korean Top-10) | FLUX.2-klein-base-4B | LoRA de personaje | no disponible | no disponible | no disponible | Hugging Face |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset de 52 imagenes puede introducir sesgos de representacion del sujeto y del estilo fotografico.
- Riesgo de alucinacion: como modelo generativo de imagen, puede producir rasgos faciales inconsistentes o artefactos fuera del dominio entrenado.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud de prompt recomendada.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base FLUX.2-klein-base-4B y de los derechos de imagen del sujeto representado.
- Caveats para produccion: el repo indica tamano 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar publicados o el repositorio esta incompleto; verificar la disponibilidad real de los ficheros antes de integrarlo.
- Uso etico: la generacion de imagenes de una persona real requiere consentimiento y cumplimiento de la normativa sobre deepfakes y derechos de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean10-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
