# Nekodeus/neko-korean3-flux2-4b-v1

## Resumen

El modelo `Nekodeus/neko-korean3-flux2-4b-v1` es un LoRA de personaje para generacion de imagenes texto-a-imagen, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Lo desarrolla el usuario Nekodeus y su proposito concreto es reproducir el rostro del actor surcoreano Kim Soo-hyun a partir de un token de activacion (`korean3`). No es un modelo fundacional autonomo, sino un adaptador de bajo rango que modifica el comportamiento de un difusor ya existente.

El LoRA se entreno con 21 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme. Utiliza una dimension de red y alpha de 16, 2000 pasos de entrenamiento, learning rate 1e-4 y el optimizador AdamW8bit, todo ello sobre una GPU T4 en Kaggle con cuantizacion de 8 bits del modelo base y precision fp16. La herramienta empleada fue ostris ai-toolkit con la arquitectura `flux2_klein_4b`.

Su relevancia es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para flujos de trabajo de generacion de retratos consistentes de un personaje concreto. Es util para quien necesite integrar la identidad visual de este actor en pipelines de difusion basados en FLUX.2-4B, y su licencia Apache 2.0 facilita la reutilizacion, aunque el contenido generado plantea consideraciones sobre derechos de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusor FLUX.2-klein-base-4B |
| Parametros totales | no disponible (dimension de red 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; encoder de texto Qwen3-4B) |
| Tipos de cuantizacion | base entrenado en 8 bits; fp16 en entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo con libreria diffusers; tamano reportado 0.0 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el modelo de difusion FLUX.2-klein-base-4B, que emplea un encoder de texto Qwen3-4B. El entrenamiento se realizo con buckets de resolucion 512 y 768, 2000 pasos, batch de tamano 1, learning rate 1e-4 y optimizador AdamW8bit. Se uso precision fp16 con checkpointing de gradientes y cuantizacion de 8 bits del modelo base, sobre una GPU T4 en Kaggle, mediante ostris ai-toolkit con la arquitectura `flux2_klein_4b`.

El dataset consta de 21 imagenes de Kim Soo-hyun, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme del tipo "a photo of korean3 person". Forma parte del conjunto Korean Top-10, con dataset publico `nekodeus/korean-top10-v2` en la subcarpeta `korean3/`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es un ajuste supervisado clasico de LoRA sobre pares imagen-texto.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token de activacion `korean3`.
- Reproduccion de la identidad facial del actor Kim Soo-hyun en retratos y escenas.
- Integracion con pipelines diffusers y ComfyUI compatibles con FLUX.2-4B.
- Aplicacion de estilos mediante prompts (por ejemplo, iluminacion de estudio, retrato fotografico).
- Composicion con otros LoRA o adaptadores del mismo modelo base, sujeto a pruebas.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues de prompt no documentadas; los ejemplos usan ingles.

## Casos de uso

- Generacion de retratos consistentes de personaje: usar `korean3 Kim Soo-hyun` en el prompt para producir variaciones de un mismo rostro en distintos encuadres e iluminaciones, aprovechando el ajuste fino sobre 21 imagenes.
- Prototipado de arte conceptual: crear bocetos de personajes basados en la fisionomia del actor para previsualizacion en produccion audiovisual.
- Ilustracion de ficcion y fan art: generar escenas con el personaje en contextos narrativos, combinando el token con descripciones de vestuario y entorno.
- Pruebas de pipeline de difusion: validar flujos diffusers o ComfyUI con un LoRA ligero y licencia permisiva antes de escalar a adaptadores mayores.
- Investigacion sobre personalizacion de difusores: estudiar como un dataset pequeno (21 imagenes) y 2000 pasos afectan a la fidelidad de identidad en FLUX.2-4B.
- Generacion de material editorial simulado: producir imagenes de referencia para maquetas o pruebas de diseno, siempre con las cautelas legales sobre imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base FLUX.2-klein-base-4B condiciona el consumo, y el LoRA anade una sobrecarga minima (dimension 16).
- GPU de entrenamiento documentada: NVIDIA T4 (16 GB) en Kaggle, con cuantizacion de 8 bits y checkpointing de gradientes.
- GPU recomendadas para inferencia: no especificadas; por el tamano del base (4B) se sugiere consultar la documentacion de FLUX.2-klein-base-4B.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; depende del base y de la cuantizacion elegida.
- Opciones de despliegue: pipelines diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| neko-korean3-flux2-4b-v1 | LoRA sobre FLUX.2-4B | no disponible (dim 16) | no aplica | Apache 2.0 | Personaje Kim Soo-hyun, 21 imagenes, 2000 pasos |
| FLUX.2-klein-base-4B | Difusor base | 4B (segun nombre) | no aplica | no disponible en esta ficha | Modelo fundacional sobre el que se aplica el LoRA |
| Otros LoRA de personaje del set Korean Top-10 | LoRA | no disponible | no aplica | no disponible | Mismo pipeline y dataset `korean-top10-v2` |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy reducido (21 imagenes) y caption uniforme, lo que puede limitar la variedad y provocar sobreajuste a los encuadres de entrenamiento.
- Riesgo de generar imagenes que no se correspondan fielmente con la identidad real del actor fuera de las condiciones vistas en entrenamiento.
- Posible reproduccion de sesgos presentes en las imagenes de entrenamiento (iluminacion, encuadre, etnia, genero).
- Uso sobre la imagen de una persona real: implica riesgos legales y eticos (derechos de imagen, deepfakes, suplantacion) que la licencia Apache 2.0 no resuelve.
- Idiomas de prompt no documentados; los ejemplos estan en ingles.
- Sin datos de benchmarks ni de calidad objetiva; cero descargas y likes, por lo que no hay validacion comunitaria.
- El repo reporta 0.0 GB, lo que puede indicar pesos no subidos o metadatos incompletos; conviene verificar la presencia real de los ficheros.
- Restricciones de licencia del modelo base FLUX.2-klein-base-4B no detalladas aqui; deben revisarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean3-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
