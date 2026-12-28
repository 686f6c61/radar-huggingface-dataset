# Merge1234/pocketplay-v1

## Resumen

Merge1234/pocketplay-v1 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base black-forest-labs/flux-3-image-klein-base, un modelo de difusion para generacion de imagenes a partir de texto (text-to-image) y de imagen a imagen (image-to-image). Lo publica el usuario Merge1234 en Hugging Face y esta orientado a ensenar al modelo base un concepto o estilo concreto, activado mediante el token "pkpl", tal y como muestra el prompt de validacion con guantes de boxeo rojos.

El adaptador se entreno con SimpleTuner en 1.600 pasos, con rango LoRA 32 y alpha 32, a una resolucion de 512x512 (0,26 megapixeles). El conjunto de datos de entrenamiento es muy reducido: 36 imagenes propias repetidas 99 veces, complementadas con tres conjuntos de regularizacion sintetica de 834 imagenes cada uno. El repositorio ocupa 0,3 GB y la licencia se declara como "other", heredando las restricciones del modelo base.

Su relevancia es limitada pero practica: es un ejemplo de flujo de trabajo completo de fine-tuning con LoRA sobre Flux 3 Image, util para quien quiera reproducir el proceso o evaluar como se comporta un adaptador de bajo rango con muy pocos datos. No incluye datos de benchmarks, idiomas ni parametros del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT de bajo rango) sobre el modelo de difusion base black-forest-labs/flux-3-image-klein-base; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA con rango 32 y alpha 32,0; tamano de repo 0,3 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificada en la model card; el ejemplo de inferencia menciona cuantizacion qint8 opcional con optimum.quanto para el transformer del pipeline |
| Idiomas soportados | No disponibles (prompts en ingles en la model card) |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | Pesos de adaptador LoRA para la libreria diffusers (formato exacto de fichero no indicado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA estandar (modo "Standard", rango 32, alpha 32,0, dropout 0,0, inicializacion por defecto) sobre el modelo de difusion flux-3-image-klein-base. El entrenamiento empleo prediccion de tipo flow matching, optimizador adamw con precision bf16, tasa de aprendizaje 0,0001 con planificador constant_with_warmup y 25 pasos de calentamiento, norma maxima de gradiente 1,0, tamano de lote efectivo 2 (micro-lote 2, acumulacion 1) en una sola GPU y gradient checkpointing activado. Se realizaron 1.600 pasos de entrenamiento con 0 epocas declaradas y un 0,0 % de caption dropout. El codificador de texto no se entreno y puede reutilizarse el del modelo base.

Los datos de entrenamiento consisten en un conjunto propio de 36 imagenes a 512x512 (0,262144 megapixeles, sin recorte) repetido 99 veces, acompanado de tres conjuntos de regularizacion sintetica de 834 imagenes cada uno con resoluciones 512x512, 512x384x672 y 512x672x384, repetidos 3 veces y marcados como datos de regularizacion. No se indica el numero total de tokens de texto ni la composicion del dataset. Las etiquetas propias de la model card no mencionan etiquetas think ni ningun modo de razonamiento.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline Flux3ImagePipeline, condicionada por el token de activacion "pkpl".
- Generacion imagen a imagen (image-to-image), segun las etiquetas del repositorio.
- Aplicacion de un concepto o estilo especifico ("pocketplay") sobre el modelo base mediante LoRA, sin modificar el codificador de texto.
- Inferencia con prompts negativos, aunque la model card los deja vacios en los ejemplos.
- Compatibilidad con la libreria diffusers y con flujos de SimpleTuner.
- No consta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues (no disponibles).

## Casos de uso

- Prototipado de conceptos visuales: entrenar un LoRA pequeno para fijar una marca o estilo (por ejemplo, "pkpl") y generar variaciones con prompts cortos en 512x512, como los guantes de boxeo rojos del ejemplo de validacion.
- Evaluacion de metodologias de fine-tuning: reproducir el ajuste con SimpleTuner, rango 32, 1.600 pasos y regularizacion sintetica para comparar hiperparametros y estrategias de datos.
- Generacion de assets para videojuegos o merchandising de un concepto "pocketplay" concreto, usando el prompt de activacion para mantener consistencia visual entre imagenes.
- Flujo de image-to-image para retoques sobre imagenes existentes dentro del dominio aprendido, aprovechando la etiqueta image-to-image del adaptador.
- Pruebas academicas de sobreajuste con datos escasos: 36 imagenes repetidas 99 veces permiten estudiar memorizacion frente a generalizacion con regularizacion sintetica.
- Integracion en pipelines de difusion existentes: cargar el adaptador con pipeline.load_lora_weights sobre el modelo base y mantener el resto del stack inalterado.
- Validacion reproducible: reutilizar los ajustes de validacion publicados (CFG 3.5, CFG Rescale 0.0, 50 pasos, sampler FlowMatchEulerDiscreteScheduler, semilla 42, 512x512) para comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base flux-3-image-klein-base, cuyas caracteristicas no se detallan. El adaptador LoRA ocupa 0,3 GB en disco.
- La model card indica que puede usarse precision bf16 en el pipeline y sugiere cuantizacion qint8 opcional con optimum.quanto para reducir VRAM del transformer.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una sola GPU con gradient checkpointing y bf16, sin especificar modelo.
- Inferencia en GPU de consumo: no se puede confirmar; el codigo de ejemplo funciona en CUDA, MPS o CPU segun disponibilidad, a 512x512 y 50 pasos.
- Opciones de despliegue: diffusers con Flux3ImagePipeline (importado desde simpletuner), carga de pesos LoRA con load_lora_weights, y cuantizacion con optimum.quanto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merge1234/pocketplay-v1 | LoRA sobre flux-3-image-klein-base | No disponible (repo 0,3 GB) | No disponible | other | Hugging Face, 0 descargas |
| black-forest-labs/flux-3-image-klein-base | Modelo de difusion base | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo referenciado) |
| Otros LoRA de SimpleTuner sobre el mismo base | LoRA | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de rendimiento ni de parametros del modelo base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card incluye la etiqueta "not-for-all-audiences", lo que advierte de posibles contenidos no aptos para todo publico generados con el adaptador.
- La licencia es "other" y hereda las condiciones del modelo base black-forest-labs/flux-3-image-klein-base; no se detallan las restricciones para uso comercial en la informacion disponible. Revisar la licencia del base antes de cualquier uso en produccion.
- Entrenado con solo 36 imagenes y 0,0 % de caption dropout: alto riesgo de sobreajuste al token "pkpl" y de memorizacion de las imagenes de entrenamiento.
- El codificador de texto no fue entrenado; el comportamiento linguistico depende por completo del modelo base y los prompts en idiomas distintos del ingles no estan verificados.
- Solo se documentan prompts y validacion en 512x512; el comportamiento a resoluciones mayores o con otros aspect ratios no esta comprobado.
- Con 0 descargas y 0 "likes" y publicacion el mismo dia (creado y actualizado el 2026-12-28), no hay evidencia comunitaria de uso en produccion.
- La cuantizacion qint8 es opcional y no se valido durante el entrenamiento; su impacto en calidad no esta cuantificado.
- Riesgo de alucinacion visual (artefactos estructurales) no evaluado ni documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Merge1234/pocketplay-v1
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
