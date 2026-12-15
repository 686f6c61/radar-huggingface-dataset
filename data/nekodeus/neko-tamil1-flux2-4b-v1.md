# Nekodeus/neko-tamil1-flux2-4b-v1

## Resumen

`Nekodeus/neko-tamil1-flux2-4b-v1` es un LoRA de personaje para generacion de imagenes a partir de texto, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B` (que emplea un codificador de texto Qwen3-4B). Lo desarrolla el usuario Nekodeus y su proposito es fijar la identidad visual de Rajinikanth, el actor indio, mediante un token disparador (`tamil1`) que se inserta en el prompt. Forma parte del conjunto "Tamil Top-10", una coleccion de LoRAs de personajes tamil publicada en el mismo perfil.

El adaptador se entreno con 38 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con una leyenda uniforme, durante 2000 pasos con dimension y alpha de red de 16. Al ser un LoRA de rango bajo sobre un modelo de difusion de 4B parametros, su huella en disco es minima (el repositorio ocupa 0,0 GB segun los metadatos) y se puede aplicar sobre el modelo base sin reentrenar. Es relevante para quien necesite generar retratos o escenas consistentes de este personaje concreto dentro de pipelines de `diffusers` o ComfyUI.

La licencia declarada es Apache 2.0, lo que facilita su redistribucion y uso comercial, siempre que se respeten las condiciones del modelo base. No se han publicado datos de benchmarks ni evaluaciones cuantitativas de fidelidad o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango bajo sobre modelo de difusion FLUX.2-klein-base-4B (text-to-image) |
| Parametros totales | No disponible (adaptador LoRA; dimension de red 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | Base entrenado en fp16 con cuantizacion de 8 bits; el LoRA se distribuye en precision de entrenamiento (no se detalla formato exacto) |
| Idiomas soportados | No disponibles (prompts en texto; el codificador de texto es Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para `diffusers` (formato exacto no disponible) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de 4B parametros que usa Qwen3-4B como codificador de texto. El adaptador tiene dimension de red 16 y alpha 16, y se entreno con el toolkit `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle.

El entrenamiento empleo 2000 pasos con resoluciones en buckets de 512 y 768, tasa de aprendizaje 1e-4, optimizador AdamW8bit, tamano de batch 1, precision fp16, gradient checkpointing y base cuantizada a 8 bits. El conjunto de datos consta de 38 imagenes de Rajinikanth verificadas con OpenCV y etiquetadas con la leyenda uniforme `a photo of tamil1 person`. El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil1/`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo de lenguaje.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el modelo base FLUX.2-4B.
- Condicionamiento de identidad de personaje: el token `tamil1` activa la representacion aprendida de Rajinikanth.
- Compatible con pipelines `diffusers` y ComfyUI para FLUX.2-4B.
- Soporte de prompts en texto libre procesados por el codificador Qwen3-4B.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso (no es un modelo de lenguaje conversacional).
- No se declaran capacidades multilingues especificas ni modos especiales (vision, audio, thinking).

## Casos de uso

- Generacion de retratos consistentes de Rajinikanth: insertando `tamil1` en el prompt se obtienen imagenes del actor con coherencia facial entre generaciones, util para proyectos editoriales o de fans.
- Creacion de material promocional o ilustraciones tematicas: el LoRA permite situar al personaje en escenas variadas (estudio, exterior, estilo cinematografico) manteniendo su identidad.
- Integracion en pipelines de diseno grafico automatizado: al cargarse como LoRA en `diffusers` o ComfyUI, puede encadenarse con otros adaptadores o estilos para producir variaciones controladas.
- Prototipado de personajes para narrativa visual: sirve como base para storyboards o comics donde se requiera un personaje recurrente con rostro estable.
- Experimentacion en investigacion sobre LoRA de personajes: el repositorio incluye muestras del conjunto de entrenamiento en `samples/`, lo que facilita reproducir y comparar el efecto del entrenamiento.
- Generacion de imagenes para conjuntos de datos sinteticos: puede emplearse para aumentar datos de una identidad concreta en tareas de reconocimiento facial o evaluacion de modelos, siempre dentro de los limites legales y eticos de uso de imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 4B parametros y el LoRA anade una carga minima. El entrenamiento se realizo en una T4 con base cuantizada a 8 bits, lo que sugiere que la inferencia cabe en GPUs de gama media.
- GPU recomendadas: no especificadas por el autor. Por el tamano del modelo base (4B), cabria esperar ejecucion en GPUs consumer de gama alta y en GPUs de datacenter (A100, H100) sin problema, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, en funcion de la cuantizacion y del pipeline de difusion empleado; no se aportan cifras concretas.
- Opciones de despliegue: `diffusers` y ComfyUI (mencionados en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-tamil1-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | 4B (base) | No aplica | Apache 2.0 | Hugging Face |
| Otros LoRAs de "Tamil Top-10" (Nekodeus) | LoRA de personaje sobre FLUX.2-4B | 4B (base) | No aplica | Apache 2.0 (segun metadatos del perfil) | Hugging Face |
| LoRAs de personaje sobre FLUX.1 / SDXL | LoRA de personaje | Variable (FLUX.1 ~12B, SDXL ~3,5B) | No aplica | Variable segun autor | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparativa numerica con alternativas. La comparativa se limita a categoria, modelo base y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 38 imagenes de una unica persona, el LoRA puede reproducir sesgos de iluminacion, encuadre o apariencia presentes en el dataset; no se documentan analisis de sesgo.
- Riesgo de alucinacion: en modelos de difusion se traduce en artefactos visuales o deriva de identidad cuando el prompt se aleja de las condiciones de entrenamiento; no hay evaluacion publicada de fidelidad.
- Limitaciones de contexto o idioma: no aplica contexto de lenguaje; el rendimiento con prompts en idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: la licencia del LoRA es Apache 2.0, pero el uso debe respetar tambien la licencia del modelo base `black-forest-labs/FLUX.2-klein-base-4B` y los derechos de imagen de la persona representada (Rajinikanth), lo que puede limitar el uso comercial de las imagenes generadas.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria; el tamano del dataset (38 imagenes) es reducido, lo que puede limitar la generalizacion a poses o expresiones no vistas; no se proporcionan metricas de calidad ni instrucciones detalladas de integracion mas alla de la mencion a `diffusers` y ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil1-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset publico de entrenamiento: `nekodeus/tamil-top10-v2` (subcarpeta `tamil1/`)
- Muestras de entrenamiento: carpeta `samples/` dentro del repositorio del modelo
- Toolkit de entrenamiento: `ostris ai-toolkit` (arquitectura `flux2_klein_4b`)
