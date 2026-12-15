# mobilint/regnety_064_ra3_in1k

## Resumen

`regnety_064_ra3_in1k` es un modelo de clasificacion de imagenes de la familia RegNetY, concretamente la variante Y 064 con receta de entrenamiento RA3 (ResNet Strikes Back) sobre ImageNet-1k. El checkpoint original proviene del repositorio `timm` (PyTorch Image Models) de Hugging Face, y esta publicacion de `mobilint` lo redistribuye en formato MXQv7 (formato compilado propio de la herramienta de Mobilint, orientado a sus aceleradores Aries-RB) dentro de su archivo de modelos `mblt-model-arxiv`.

El modelo resuelve la tarea clasica de clasificacion de imagenes en 1.000 clases de ImageNet. Su relevancia practica radica en que Mobilint ha validado el checkpoint compilado sobre el conjunto de validacion completo de ImageNet (50.000 muestras), reportando una top-1 accuracy de 0,83572 con una retencion del 99,82 % respecto al modelo de referencia. Es, por tanto, un artefacto listo para desplegar en hardware Aries-RB mas que un modelo novedoso desde el punto de vista arquitectonico.

No es un modelo generativo ni multimodal: es un clasificador discriminativo de vision por computador, con licencia Apache-2.0 heredada del proyecto `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet, variante Y con Squeeze-and-Excitation, 064) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 compilado con esquema de inferencia `all` |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (directorio `aries-rb/`), tamano 108.737.064 bytes; SHA-256 `489c0642609f6d4db42415f2a238866351b8e56dfe3507d5b04618f6d8c8864a` |

## Arquitectura y entrenamiento

RegNetY es una red neuronal convolucional disenada mediante busqueda de arquitectura (design space exploration) que parametriza las redes por anchura, profundidad y grupos de convolucion, generando familias de modelos con coste computacional predecible. La variante Y incorpora bloques Squeeze-and-Excitation, que recalibran canales mediante atencion global. El sufijo `ra3` indica que el entrenamiento utilizo la receta RA3 de "ResNet Strikes Back", que combina aumento de datos mas agresivo, regularizacion y un calendario de aprendizaje especifico para mejorar la precision respecto al entrenamiento estandar.

El entrenamiento se realizo sobre ImageNet-1k (1.000 clases), segun la model card. No se documentan en la informacion disponible el numero exacto de tokens, epocas, composicion del dataset ni si hubo fases de ajuste fino adicionales. No hay innovaciones tecnicas propias de Mobilint en la arquitectura: la aportacion del publicador es la compilacion y validacion del checkpoint en su toolchain (release 1.5.1, toolchain hash `2ce0bc8a4676`) para los modos de ejecucion `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes individuales o lotes, con modos de ejecucion `single`, `multi`, `global4` y `global8` definidos por el compilador de Mobilint.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de vision generativa, audio ni thinking mode; es exclusivamente un clasificador discriminativo.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Aries-RB: el checkpoint MXQv7 esta compilado y validado para estos modos de ejecucion, por lo que puede desplegarse directamente en la toolchain de Mobilint sin reconversion.
- Filtrado y etiquetado automatico de catalogos de imagenes: con una top-1 de 0,83572 en ImageNet-1k, es adecuado para preetiquetar grandes volumenes de imagenes antes de revision humana.
- Moderacion de contenido visual basada en categorias: puede usarse como primera etapa para clasificar imagenes en clases de ImageNet y derivar reglas de politica sobre esas categorias.
- Sistemas de vision embebida en el borde: al ser un modelo convolucional compacto (108 MB en MXQv7), encaja en dispositivos con recursos limitados que ejecuten el runtime de Mobilint.
- Componente de extraccion de caracteristicas en pipelines de vision: la salida de la red puede servir como embedding para tareas posteriores de recuperacion o clustering, aunque la model card no documenta explicitamente la extraccion de features.
- Benchmarking y validacion de hardware: el modelo se publica con metricas de release check reproducibles (run `20261205T111608Z-36204108`), por lo que sirve como referencia para comparar el rendimiento del acelerador Aries-RB frente al checkpoint original de `timm`.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,83572 | ImageNet (validacion) | 50.000 |
| Retencion top-1 | 99,818 % | ImageNet (validacion) | 50.000 |

Los datos provienen del release check 1.5.1 de Mobilint (run `20261205T111608Z-36204108`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales como top-5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa 108.737.064 bytes (aproximadamente 104 MiB), lo que da una cota inferior del espacio de pesos.
- GPU recomendadas: no disponible. El formato MXQv7 y los modos `single`, `multi`, `global4`, `global8` estan orientados a aceleradores Aries-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: runtime y toolchain de Mobilint (release 1.5.1); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnety_064_ra3_in1k (esta ficha) | no disponible | no aplica | 0,83572 (release check Mobilint) | Apache-2.0 | Hugging Face (mobilint) y `timm` |
| regnety_064.ra3_in1k (timm) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes RegNetY de `timm` | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint upstream de `timm`, del que este artefacto es una recompilacion. No se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento o ajuste fino.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en imagenes fuera de distribucion o con clases visualmente similares.
- Sesgos heredados del dataset ImageNet-1k, cuya composicion y anotaciones presentan sesgos conocidos de dominio publico; la model card no documenta analisis de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de `timm` sigue siendo aplicable y que la publicacion no concede derechos adicionales; no se registraron terminos del dataset en el onboarding.
- El formato MXQv7 es propietario de Mobilint y esta compilado para Aries-RB; no es portable a otros runtimes sin reconversion desde el checkpoint original de `timm`.
- No se documentan requisitos de hardware, latencia ni consumo, lo que dificulta planificar un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni soporte.
- No se especifica el numero de parametros totales ni la resolucion de entrada esperada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnety_064_ra3_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/regnety_064.ra3_in1k/tree/a17788970e80a048177fa42fc02ad269a083daff
- Model card upstream: https://huggingface.co/timm/regnety_064.ra3_in1k/blob/a17788970e80a048177fa42fc02ad269a083daff/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Archivo de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnety_064_ra3_in1k
