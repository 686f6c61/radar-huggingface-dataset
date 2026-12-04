# mateuszna94/cnn-transformer-classification25

## Resumen

`mateuszna94/cnn-transformer-classification25` es un repositorio de referencia publicado por el usuario mateuszna94 que contiene una implementacion funcional de una arquitectura hibrida CNN-Transformer orientada a tareas de clasificacion. El autor la etiqueta con la escala "large" y emplea atencion lineal, fusion mediante concatenacion seguida de MLP, activacion ReLU y normalizacion ScaleNorm. El paquete incluye el codigo de ejecucion (`run.py`), la configuracion de arquitectura (`config.json`), los hiperparametros de entrenamiento por defecto (`training_args.json`) y un checkpoint inicial en formato safetensors.

El punto clave para cualquier evaluador es que el propio autor declara explicitamente que el checkpoint `model.safetensors` es una inicializacion valida para pruebas de humo (smoke tests) y **no** un modelo entrenado ni evaluado. No se reclama ninguna puntuacion de benchmark y la model card insiste en que las afirmaciones de rendimiento se han omitido deliberadamente. Por tanto, no debe tratarse como un modelo listo para produccion, sino como un esqueleto reproducible para experimentar con la familia de arquitecturas CNN-Transformer.

El recuento real de parametros en safetensors es de 33.088, un orden de magnitud muy alejado de lo que sugiere la etiqueta "large". Esta discrepancia, junto con la ausencia de datos de entrenamiento, idiomas o benchmarks, confirma que el artefacto es un andamiaje de codigo mas que un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-Transformer hibrida (atencion lineal, fusion concat + MLP, activacion ReLU, normalizacion ScaleNorm) |
| Parametros totales | 33.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicializacion) |

## Arquitectura y entrenamiento

La arquitectura combina un extractor convolucional con un bloque Transformer que usa atencion lineal, lo que reduce el coste cuadratico habitual de la self-attention a coste lineal respecto a la longitud de secuencia. La fusion entre las dos ramas se realiza por concatenacion seguida de una capa MLP, con activacion ReLU y normalizacion ScaleNorm (una variante de LayerNorm sin parametros de sesgo que normaliza por la norma del vector). La receta de experimento por defecto usa el optimizador RMSprop con un schedule de warmup lineal.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El autor indica que el checkpoint incluido no ha sido entrenado ni auditado para robustez, equidad o transferencia de dominio, y que cualquier resultado futuro de un checkpoint entrenado debe documentarse por separado de los valores por defecto aqui publicados. La model card recomienda evaluar con una particion etiquetada especifica de la tarea, reportar la metrica a lo largo de al menos tres semillas e incluir una linea base de capacidad equivalente.

## Capacidades

- Clasificacion de datos: el proposito declarado del repositorio es la clasificacion, aunque no se especifica la modalidad de entrada (texto, imagen u otra).
- Extraccion de caracteristicas hibrida: la combinacion de ramas convolucional y Transformer permite capturar patrones locales y dependencias de mayor alcance.
- Atencion lineal: soporta secuencias potencialmente largas con coste lineal, aunque no se documenta la longitud maxima efectiva.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- No se documentan capacidades multilingues.
- El checkpoint no esta entrenado, por lo que no exhibe capacidades funcionales reales hasta que se entrene.

## Casos de uso

- Prototipado de arquitecturas hibridas: sirve como base reproducible para investigadores que quieran partir de una implementacion CNN-Transformer funcional y modificarla, gracias a que el codigo y la configuracion son transparentes.
- Pruebas de humo en pipelines de CI: el checkpoint de inicializacion permite verificar que el codigo de carga, el forward pass y las formas de tensor son correctas antes de lanzar entrenamientos costosos.
- Experimentos academicos de clasificacion: utilizable como linea base de capacidad equivalente en estudios comparativos, tal como sugiere el propio autor, siempre que se entrene con la misma exposicion de datos y presupuesto de ajuste.
- Docencia y formacion: el repositorio ilustra como combinar ramas convolucionales y Transformer con atencion lineal y ScaleNorm en un unico modelo, con un punto de entrada ejecutable (`run.py --help`).
- Investigacion sobre atencion lineal: la configuracion permite medir el impacto de la atencion lineal frente a la atencion cuadratica en tareas de clasificacion con secuencias largas.
- Base para adaptadores personalizados: al ser una implementacion custom, requiere un adaptador explicito para integrarse con APIs de carga automatica, lo que la hace adecuada para equipos que quieran construir su propio wrapper de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que las afirmaciones de rendimiento se han omitido y que el checkpoint no ha sido entrenado ni evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 33.088 parametros, incluso en fp32.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU sin problemas.
- Cabe en GPU consumer: si, en cualquier RTX o superior, e incluso en CPU.
- Opciones de despliegue: el autor indica que, al ser una implementacion custom, las APIs genericas de carga automatica requieren un adaptador explicito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al no estar entrenado, las cifras carecerian de sentido funcional.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` es una inicializacion, no un modelo entrenado; no produce predicciones utiles sin entrenamiento previo.
- No ha sido auditado para robustez, equidad ni transferencia de dominio.
- No se documentan sesgos conocidos, pero tampoco se ha realizado ninguna evaluacion al respecto.
- Riesgo de alucinacion: no aplica en sentido generativo, pero cualquier salida del modelo sin entrenar es esencialmente aleatoria.
- No se documentan limitaciones de contexto ni de idioma porque no hay datos disponibles.
- La licencia MIT permite uso comercial del codigo, pero el autor advierte de revisar por separado los terminos de las fuentes de datos externas que se usen con el repositorio.
- La etiqueta "large" de la model card no se corresponde con los 33.088 parametros reales; conviene tratar esa etiqueta como nominal.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mateuszna94/cnn-transformer-classification25
