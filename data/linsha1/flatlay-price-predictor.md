# linsha1/flatlay-price-predictor

## Resumen

Flat-lay price predictor (SGN-017) es un sistema de estimación de precios de prendas de vestir desarrollado por el usuario linsha1 y publicado en Hugging Face. A diferencia de un modelo de lenguaje, se trata de un pipeline de aprendizaje automático tabular que combina características visuales extraídas de tres backbones de visión congelados (DFN5B CLIP-H, C-RADIOv3-H y SigLIP 2 giant) junto con expertos entrenados y un combinador basado en gradient boosting. El modelo predice el precio de lista en USD de una prenda a partir de una única fotografía frontal tipo flat-lay, opcionalmente acompañada del nombre de la marca.

El sistema resuelve un problema concreto de estimación de precios en el sector de la moda: dado un producto fotografiado al estilo de un catálogo minorista, devuelve un precio puntual y un intervalo de confianza del 80 %. Está entrenado sobre 71.515 artículos y reconoce 1.977 familias de marcas. La relevancia actual radica en su enfoque de stacking tabular sobre características visuales congeladas, que evita el coste de entrenar un modelo multimodal de extremo a extremo.

El repositorio ocupa 2,9 GB y requiere descargar además tres backbones externos (3,7 GB, 4,2 GB y 7,5 GB) desde sus repositorios originales en revisiones fijadas. La licencia es de solo investigación (research-only), lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de stacking tabular sobre caracteristicas visuales congeladas de tres backbones (DFN5B CLIP-H/14-378, C-RADIOv3-H, SigLIP 2 giant-opt/16-384) con expertos y combinador gradient-boosted |
| Parametros totales | no disponible (no es un modelo neuronal unico; el repo pesa 2,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: una imagen mas marca opcional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada de marca es texto, principalmente nombres en latin) |
| Licencia | research-only (other) |
| Formato de pesos | joblib (serializacion de scikit-learn) mas backbones en safetensors desde sus repositorios |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo sino un ensamblado de modelos tabulares. Cada articulo se representa mediante 21.248 numeros extraidos de tres backbones de vision congelados: DFN5B CLIP-H/14-378 sobre la foto y dos recortes de 448 px (borde superior y centro), C-RADIOv3-H sobre la foto, y SigLIP 2 giant-opt/16-384 sobre la foto y los dos recortes. Sobre estas caracteristicas se entrenan varios expertos: cabezas de precio HL-Gauss (precio absoluto, residuo respecto al nivel de la marca y posicion en la linea de la marca), dos clasificadores de marca, un lector de nombres de marca de vocabulario abierto, priors de marca derivados de los articulos de entrenamiento y de 214.872 listados adicionales de Farfetch, una cabeza de contexto de marca y un prior de linea listada. Tambien se entrenan cabezas sobre 35.602 productos extra.

Un combinador gradient-boosted por regimen (foto sola o foto mas marca) se entrena sobre las salidas out-of-fold de los expertos y corrige una estimacion base. El intervalo del 80 % se obtiene mediante prediccion conforme a partir de combinadores de cuantiles q10/q90, con anchura calibrada sobre filas out-of-fold. El entrenamiento y la validacion se realizaron con validacion cruzada de cinco pliegues agrupada por producto sobre 71.515 articulos, de modo que las variantes de color de un mismo producto nunca aparecen a la vez en entrenamiento y test. No se documenta uso de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Estimacion de precio de lista en USD de una prenda a partir de una foto flat-lay frontal.
- Devolucion de un intervalo de precio del 80 % calibrado (cobertura observada del 80,5 % en regimen foto y 80,0 % en foto mas marca).
- Reconocimiento de 1.977 familias de marcas y mapeo de la marca indicada a su familia y linea (por ejemplo, "mm6 maison margiela").
- Prediccion del precio usando solo la foto cuando la marca no se proporciona o no esta entre las conocidas.
- Adivinacion informativa de la marca a partir de la foto, con probabilidad asociada.
- Tipos de prenda soportados: chaqueta, camisa, pantalon, pantalon corto y vestido.
- Ejecucion en CPU (lenta) o GPU; el modo GPU alcanza un pico de 9,1 GiB en una RTX 5090.

## Casos de uso

- Tasacion automatizada de inventario en plataformas de segunda mano: el sistema puede asignar un precio de lista estimado a prendas fotografiadas al estilo flat-lay, con un intervalo del 80 % que ayuda al vendedor a fijar un rango razonable.
- Control de precios en comercio electronico: un minorista puede comparar el precio de sus productos con la estimacion del modelo para detectar desviaciones respecto a lo esperado para su marca y categoria.
- Analisis de posicionamiento de marca: dado un catalogo de fotos, el modelo permite inferir el nivel de precio asociado a cada familia de marca y comparar lineas dentro de una misma marca.
- Verificacion de coherencia en catalogos de moda: detectar articulos cuyo precio declarado se aleja mucho del intervalo predicho, como senal para revision manual.
- Investigacion academica sobre percepcion de valor en moda: el modelo sirve como referencia cuantitativa de como las caracteristicas visuales y la marca determinan el precio de lista.
- Enriquecimiento de datasets de moda: generar precios estimados y rangos para articulos sin precio etiquetado, con la cautela de que solo es valido para fotos flat-lay de minorista.
- Estimacion de precios para marcas desconocidas: aunque con menor precision (error tipico del 40-48 % en pruebas previas con marcas no vistas), permite obtener una aproximacion solo a partir de la foto.

## Benchmarks y rendimiento

Resultados de validacion cruzada de cinco pliegues sobre 71.515 articulos, agrupada por producto. MdSA es el error simetrico mediano (MdSA 20 % implica que la mitad de las predicciones caen dentro de un factor de 1,20 del precio real).

| Dato proporcionado | Error tipico (MdSA) | Por pliegue | Dentro de ±20 % | Dentro de ±50 % | Dentro de 2x | Cobertura del rango 80 % | Anchura mediana del rango (alto / bajo) |
|---|---:|---|---:|---:|---:|---:|---:|
| Foto | 22,7 % | 22,5 / 23,0 / 22,9 / 22,6 / 22,5 | 45,9 % | 75,2 % | 90,2 % | 80,5 % | 2,46x |
| Foto + marca | 16,7 % | 16,5 / 16,8 / 16,6 / 16,9 / 16,7 | 56,5 % | 86,8 % | 97,0 % | 80,0 % | 1,90x |

Estos numeros corresponden a marcas vistas por el modelo (productos nuevos de marcas conocidas). Para marcas no incluidas entre las 1.977 familias, pruebas anteriores con un combinador especifico mostraron un error tipico del 40-48 % usando solo la foto; el combinador de la version 1 se entreno con marcas conocidas, por lo que su rendimiento en marcas nuevas no se ha probado y podria ser algo peor. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pico de 9,1 GiB en una RTX 5090; los backbones se cargan uno a uno, lo que reduce el pico.
- GPU recomendadas: RTX 5090 (medida oficial); cualquier GPU con al menos 10-12 GiB de VRAM deberia ser suficiente, aunque no se documentan pruebas en otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GiB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), aunque solo la RTX 5090 esta verificada.
- CPU: funciona en CPU pero de forma lenta, segun la model card.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo; se usa mediante la libreria `sgnprice` incluida en el repositorio, con `snapshot_download` de Hugging Face.
- Latencia: aproximadamente 13 s por llamada en una RTX 5090 antes de procesar ninguna foto, debido a la carga sucesiva de los tres backbones; se recomienda pasar muchas fotos por llamada.
- Descargas en el primer uso: 2,9 GB del repositorio mas 3,7 GB (DFN5B-CLIP-H), 4,2 GB (C-RADIOv3-H) y 7,5 GB (SigLIP 2 giant), en total unos 18,3 GB.
- Entorno probado: torch 2.15, pandas 3.1, transformers 5.25, open_clip 4.2; las predicciones coincidieron con el pipeline de entrenamiento dentro del 0,6 %.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de estimacion de precios de moda a partir de imagen en la documentacion proporcionada. La model card no incluye comparaciones con alternativas. No disponible.

## Limitaciones y advertencias

- Estilo de foto: entrenado y probado solo con flat-lays de minorista; fotos de movil, prendas puestas o fondos recargados estan fuera de distribucion y probablemente produzcan predicciones poco fiables.
- Marcas desconocidas: si la marca no esta entre las 1.977 familias, el modelo usa solo la foto, con un error tipico estimado del 40-48 % en pruebas previas; el combinador actual no se ha validado en ese escenario.
- Sesgo de catalogo: entrenado sobre articulos de un catalogo minorista concreto y 214.872 listados de Farfetch, por lo que puede reflejar los sesgos de precios y marcas de esas fuentes.
- Licencia research-only: no permite uso comercial; cualquier despliegue en produccion requeriria autorizacion expresa del autor.
- Riesgo de sobreajuste a marcas conocidas: los resultados de precision reportados son para marcas vistas; el rendimiento en marcas nuevas es incierto.
- Dependencia de descargas externas: requiere descargar tres backbones de gran tamano desde sus repositorios en revisiones fijadas, lo que anade latencia inicial y dependencia de terceros.
- Tipos de prenda limitados: solo chaqueta, camisa, pantalon, pantalon corto y vestido.
- Salida en USD unicamente; no se documenta soporte para otras divisas.
- Sin datos de benchmarks comparativos con alternativas, por lo que la evaluacion relativa no es posible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/linsha1/flatlay-price-predictor
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
