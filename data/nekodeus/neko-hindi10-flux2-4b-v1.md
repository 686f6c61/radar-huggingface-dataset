# Nekodeus/neko-hindi10-flux2-4b-v1

## Resumen

`Nekodeus/neko-hindi10-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagenes texto-a-imagen, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de aproximadamente 4B de parametros que emplea un codificador de texto Qwen3-4B. Lo publica el usuario Nekodeus en Hugging Face bajo licencia Apache 2.0 y con la libreria `diffusers`. Su proposito concreto es reproducir el rostro y la apariencia de un actor hindi identificado mediante el token disparador `hindi10`.

El adaptador se entrena con 31 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi10 person`), lo que lo convierte en una pieza muy especializada dentro de un conjunto mayor denominado Hindi Top-10. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un LoRA de dimension de red 16 y no con un modelo completo.

Su relevancia es limitada pero clara para flujos de trabajo de personalizacion de imagen: demuestra un pipeline reproducible de bajo coste (entrenamiento en una GPU T4 de Kaggle con cuantizacion de 8 bits y ai-toolkit) para adaptar un modelo de difusion de 4B a una identidad concreta. No obstante, al tratarse de un adaptador de nicho con cero descargas y cero likes en el momento de la consulta, debe evaluarse como un artefacto experimental mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text-to-image) |
| Parametros totales | No disponible (el LoRA usa dimension de red 16 y alpha 16; el modelo base se describe como 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el LoRA; el entrenamiento uso base cuantizada a 8 bits y fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para `diffusers` (tamano de repo 0,1 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (dimension de red 16, alpha 16) acoplado a `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion texto-a-imagen de la familia FLUX.2 que utiliza un codificador de texto Qwen3-4B. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` usando la arquitectura `flux2_klein_4b`, con resoluciones en buckets de 512 y 768, durante 2000 pasos, con tasa de aprendizaje 1e-4, optimizador AdamW8bit, tamano de lote 1, precision fp16, checkpointing de gradientes y el modelo base cuantizado a 8 bits sobre una GPU T4 en Kaggle.

El conjunto de datos consta de 31 imagenes del actor hindi, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi10 person`). Forma parte del conjunto Hindi Top-10, cuya version publica de entrenamiento es `nekodeus/hindi-top10-v2`, subcarpeta `hindi10/`. El repositorio incluye imagenes de muestra del propio conjunto de entrenamiento en la carpeta `samples/`. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal, ya que el objeto es un adaptador de difusion y no un modelo de lenguaje.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token disparador `hindi10`, orientada a reproducir la identidad de un actor hindi concreto.
- Personalizacion de personaje (character LoRA): mantiene rasgos faciales y apariencia del sujeto entrenado en distintos prompts y escenas.
- Compatibilidad con pipelines `diffusers` y con ComfyUI para FLUX.2-4B, segun indica la model card.
- Control de estilo y escena mediante prompt de texto (por ejemplo, retrato con iluminacion de estudio), heredado del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, al no ser un modelo de lenguaje.
- Capacidades multilingues: no disponibles; el unico idioma documentado en los captions es el ingles (`a photo of hindi10 person`).

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el LoRA con el token `hindi10` para producir variaciones de retrato del actor con iluminacion, fondo y encuadre controlados por prompt, aprovechando que el adaptador fija la identidad.
- Pruebas de concepto de personalizacion de imagen: validar en un entorno de investigacion como un LoRA de rango 16 entrenado con 31 imagenes y 2000 pasos es suficiente para fijar una identidad facial sobre FLUX.2-4B.
- Prototipado de pipelines de difusion en `diffusers` o ComfyUI: el adaptador sirve como caso de prueba ligero (0,1 GB) para verificar la carga de LoRAs sobre el modelo base antes de escalar a adaptadores mayores.
- Creacion de material visual para proyectos editoriales o de ficcion que requieran representar a un personaje concreto de forma repetible entre imagenes.
- Investigacion sobre sesgo y representacion: al estar integrado en el conjunto Hindi Top-10, permite estudiar como modelos de difusion de 4B capturan identidades de personas del sur de Asia con conjuntos de datos muy pequenos.
- Evaluacion comparativa de tecnicas de entrenamiento de LoRA: los hiperparametros documentados (dim/alpha 16, lr 1e-4, 2000 pasos, AdamW8bit, 8-bit base) permiten reproducir el experimento y compararlo con otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El LoRA en si ocupa unos 0,1 GB; el modelo base FLUX.2-klein-base-4B requiere, como referencia de su tamano de 4B, varias unidades de GB de VRAM, pero no se proporciona una cifra concreta en la informacion disponible.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una GPU T4 de Kaggle con el modelo base cuantizado a 8 bits, lo que sugiere que el entrenamiento es viable en hardware de gama media con cuantizacion.
- Encaje en GPU de consumo: no disponible; no se documenta el comportamiento en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `diffusers` (libreria declarada) y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi10-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | No disponible (LoRA dim 16; base 4B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base texto-a-imagen | 4B | No disponible | No disponible en la informacion | Hugging Face (modelo base referenciado) |
| nekodeus/hindi-top10-v2 | Conjunto de datos de entrenamiento (subcarpeta `hindi10/`) | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros LoRAs comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con 31 imagenes de una sola persona, el LoRA puede sobreajustar a esas poses, iluminaciones y encuadres concretos.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si en el de fidelidad visual; el adaptador puede generar rasgos faciales inexactos o mezclados con el modelo base cuando el prompt se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan; los captions de entrenamiento estan en ingles y no hay informacion sobre el comportamiento con prompts en otros idiomas.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que no se detalla en la informacion disponible y debe verificarse antes de un uso en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no incluye benchmarks ni evaluaciones de calidad, y el conjunto de entrenamiento es muy pequeno (31 imagenes), lo que limita la generalizacion. Ademas, el uso de la imagen de una persona real plantea consideraciones de consentimiento y derechos de imagen que no se abordan en la model card.
- El token disparador `hindi10` es obligatorio para activar el personaje; sin el, el LoRA puede introducir artefactos o no aplicar el estilo entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi10-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Muestras de entrenamiento en el repositorio: https://huggingface.co/Nekodeus/neko-hindi10-flux2-4b-v1/tree/main/samples
- Herramienta de entrenamiento (ostris ai-toolkit): no se proporciona enlace en la informacion disponible.
