# kmewhort/finger-painting-festival-klein

## Resumen

`kmewhort/finger-painting-festival-klein` es un conjunto de cinco adaptadores LoRA de rango 16 publicados por Kent Mewhort para el modelo de difusion `black-forest-labs/FLUX.2-klein-4B`, un modelo de generacion de imagenes de 4.000 millones de parametros. Cada LoRA aprende el tratamiento visual de un preset artistico del proyecto Finger Painting, un lienzo de dibujo interactivo: Spirit World, Psychedelic, Extra-terrestrial, Sci-fi Worldbuilder y Magic of Nature.

El problema que resuelve es la transferencia de estilos pictoricos a un lienzo colaborativo en tiempo real: los adaptadores se combinan con referencias emparejadas y el flujo de trabajo en cuatro pasos del motor Klein, de modo que un adaptador de linea dibuja y el motor libera el adaptador de estilo en el paso final. El repo ocupa 0,2 GB e incluye pesos en formato `safetensors` (un archivo por preset).

Es relevante para desarrolladores de arte generativo interactivo que necesiten estilos ligeros y conmutables sobre un backbone de difusion moderno sin cargar checkpoints completos. El autor advierte de que los pesos no deben cargarse en otro backbone y de que la validacion fue visual, no cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 16) sobre FLUX.2-klein-4B |
| Parametros totales | No disponible (5 archivos LoRA, repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (un archivo por preset: `ayahuasca.safetensors`, `lsd.safetensors`, `shrooms.safetensors`, `ketamine.safetensors`, `thc.safetensors`) |

## Arquitectura y entrenamiento

Son cinco LoRA independientes de rango 16, uno por preset, entrenados sobre `black-forest-labs/FLUX.2-klein-4B` con `base_model_relation: adapter`. Cada adaptador aprende el tratamiento visual (paletas y texturas) de un preset a partir de renders curados de las recetas originales de SD 1.5; no se incluyen binarios LoRA de terceros de SD 1.5.

Los checkpoints son de paso 600 con tasa de aprendizaje 0,00015. Los datos de entrenamiento provienen del flujo de renderizado y curacion del propio proyecto, sin imagenes de entrenamiento ni logs de sesiones de visitantes incluidos en el repo. La validacion fue visual, comparando sujetos vistos y sujetos reservados (held-out).

Cada preset tiene una palabra disparadora (trigger) y un sujeto de partida recomendado:

| Preset | Archivo | Trigger | Sujeto de partida |
|---|---|---|---|
| Spirit World | `ayahuasca.safetensors` | `vzxqel` | Un castillo en un bosque |
| Psychedelic | `lsd.safetensors` | `qyrvex` | Una mariposa con alas estampadas |
| Extra-terrestrial | `shrooms.safetensors` | `zuvqen` | Una medusa |
| Sci-fi Worldbuilder | `ketamine.safetensors` | `xevqor` | Un skyline de ciudad luminosa |
| Magic of Nature | `thc.safetensors` | `qovzyn` | Un arbol junto a un rio |

## Capacidades

- Generacion de imagenes estilizadas mediante LoRA sobre FLUX.2-klein-4B: cada adaptador transfiere paleta y textura de un preset concreto.
- Conmutacion de estilos: se carga un archivo por preset y se activa con su trigger; el peso recomendado de ejemplo es 0,65.
- Control de intensidad del estilo mediante `adapter_weights`: bajar el peso si los motivos del preset tapan el dibujo.
- Transferencia de motivos: un trigger aislado puede transferir motivos del estilo al sujeto.
- Integracion con el flujo de cuatro pasos en vivo del motor Klein, con referencias emparejadas y un adaptador de linea para el dibujo.
- Verificacion programatica de trigger y prefijo de tensores mediante `engine/dedicated.py`.
- Carga mediante Diffusers (`load_lora_weights` / `set_adapters`).
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no aplica (modelo de difusion de imagenes).

## Casos de uso

- Lienzo de dibujo colaborativo en vivo: cargar un preset con `load_lora_weights` y `set_adapters` a peso 0,65 para que el trazo del usuario reciba el tratamiento visual del estilo mientras dibuja, aprovechando el flujo de cuatro pasos del motor Klein.
- Galeria o kiosco interactivo de arte generativo: desplegar el perfil completo de descarga del kiosco FLUX y ofrecer los cinco presets como opciones seleccionables por el visitante con `python -m engine.scripts.download_models --group styles-klein`.
- Prototipado rapido de direccion de arte: generar variantes de un mismo sujeto (por ejemplo, `qyrvex, a butterfly`) con distintos presets para comparar paletas y texturas antes de fijar un estilo de produccion.
- Educacion y talleres de arte digital: usar los sujetos de partida documentados (castillo, mariposa, medusa, skyline, arbol) como ejercicios reproducibles para demostrar transferencia de estilo con LoRA.
- Personalizacion de estilos para proyectos propios: servir de plantilla para entrenar LoRA de rango 16 sobre FLUX.2-klein-4B con el mismo esquema de trigger y peso (paso 600, lr 0,00015) y adaptarlo a una identidad visual nueva.
- Integracion en pipelines de Diffusers: incorporar el adaptador en una aplicacion Python existente que ya use el pipeline de Klein, seleccionando el checkpoint segun el preset y ajustando `adapter_weights` por sujeto cuando los motivos del estilo interfieran con la geometria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la validacion fue visual, con comparaciones de sujetos vistos y reservados, y que los resultados miden componentes individuales; no se aportan metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del backbone FLUX.2-klein-4B (4.000 millones de parametros) y de la precision de carga, no del LoRA (repo de 0,2 GB).
- GPU recomendadas: no disponible; el autor remite a la configuracion de GPU del README del proyecto Finger Painting.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Diffusers (`pipe.load_lora_weights` y `pipe.set_adapters`); el proyecto incluye un motor propio (`engine/dedicated.py`, script `engine.scripts.download_models`) y el runtime integrado Dreambox.
- Latencia y throughput: no disponibles; el flujo de trabajo en vivo del motor Klein usa cuatro pasos.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables ni metricas que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Los pesos estan ligados al backbone FLUX.2-klein-4B: el autor advierte explicitamente de que no se carguen en otro backbone.
- La validacion fue unicamente visual; la geometria fina y la intensidad de color varian segun el sujeto.
- El trigger aislado puede introducir motivos del estilo que oscurezcan el dibujo; hay que reducir el peso del adaptador en esos casos.
- Licencia no disponible en el repo; el autor remite a los terminos de los modelos y datasets subyacentes antes de cualquier uso.
- El runtime Dreambox integrado y los logs de experimentos requieren acceso al checkout del proyecto, que no es publico en el mismo sentido que los archivos del repo.
- No se incluyen imagenes de entrenamiento ni logs de sesiones de visitantes, por lo que no es posible auditar los datos de entrenamiento desde el repo.
- Riesgo de sesgos y de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de difusion, el riesgo relevante es la fidelidad visual al sujeto, no la factualidad textual.
- Uso comercial: no confirmado por falta de licencia explicita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kmewhort/finger-painting-festival-klein
- Proyecto Finger Painting (rama `finger-painting-revamp`): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- Notas de experimentos (evaluacion y limitaciones): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp/docs/experiments/2026-12-16-dedicated-styles.md
- Modelo base: `black-forest-labs/FLUX.2-klein-4B`
