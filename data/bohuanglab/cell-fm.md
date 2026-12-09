# BoHuangLab/CELL-FM

## Resumen

CELL-FM es una familia de modelos generativos de imagenes de celulas desarrollada por BoHuangLab, orientada a la biologia celular y la microscopia de fluorescencia. No es un modelo de lenguaje: es un conjunto de checkpoints que combinan un codificador de proteinas ESM-C de 600M parametros con generadores de imagen basados en flow matching, junto con VAEs y clasificadores ViT auxiliares. El modelo aprende la relacion entre la secuencia de aminoacidos de una proteina y su patron de localizacion subcelular observable en microscopia.

El repositorio cubre tres dominios de datos: CondenSeq (condensados de proteinas desordenadas, imagenes de 160x160), HPA (Human Protein Atlas, 256x256 y 512x512) y OpenCell (256x256). Las tareas soportadas incluyen generacion de imagen a partir de secuencia (seq2img), tincion virtual (virtual staining), generacion de secuencia a partir de imagen (img2seq) y clasificacion de patrones de localizacion. El modelo esta disenado como herramienta de investigacion para predecir como se distribuye una proteina dentro de la celula sin necesidad de experimentos de imagen.

La relevancia actual radica en que permite explorar hipotesis de localizacion subcelular y disenar mutaciones in silico, con un escaneo de sustituciones de aminoacidos incluido en el repositorio. El tamano del repo es de 16 GB, la licencia es MIT y la libreria asociada es `cell-fm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generadores de imagen con flow matching (difusion) condicionados por un codificador de proteinas ESM-C 600M; VAEs de imagen y ViT auxiliares |
| Parametros totales | No disponible (el unico dato explicito es el codificador ESM-C de 600M parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de secuencia de proteinas e imagen, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `.bin` (checkpoints propietarios), `.npy`, `.npz`, `.csv` y `.json` para anclas y metadatos |

## Arquitectura y entrenamiento

CELL-FM combina varias piezas. El codificador de secuencias es ESM-C de 600M parametros, incluido en los checkpoints de seq2img e img2seq. Los generadores de imagen se entrenan con flow matching, una formulacion de difusion continua, y operan sobre latentes de un VAE especifico por resolucion y por dominio: VAE de 160x160 con 3 bloques de downsampling y 4 canales latentes para CondenSeq, VAE de 256x256 para HPA y OpenCell (con versiones no intercambiables entre dominios) y VAE de 512x512 para img2seq en HPA. Los ViT auxiliares extraen representaciones de imagen: el de HPA tiene 12 capas, 512 de dimension oculta, MLP de 2048, 8 cabezas, patch de 4 y entrada de 256x256 con cuatro canales (proteina, nucleo, reticulo endoplasmico y microtubulos), entrenado para identificar la proteina entre 13.908 clases.

El entrenamiento emplea retencion de proteinas (held-out) para evaluacion: el generador CondenSeq se entreno con proteinas desordenadas intrínsecamente (IDP) excluidas, y el de HPA con las proteinas de test excluidas. El generador de tincion virtual de HPA se entreno con todas las proteinas del atlas. El modelo de OpenCell se ajusto finamente sobre las 1.311 proteinas de ese conjunto. Los hiperparametros de muestreo estan documentados en scripts del repositorio (por ejemplo, `sample_size` 128 y patch de 8 para img2seq a 512 px; `sample_size` 64 y patch de 4 para OpenCell a 256 px). No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de imagenes de microscopia de fluorescencia a partir de la secuencia de aminoacidos de una proteina (seq2img) en los dominios CondenSeq, HPA y OpenCell.
- Tincion virtual: generacion de la imagen de una proteina condicionada por canales celulares fijos (nucleo, reticulo endoplasmico, microtubulos) en HPA y OpenCell.
- Generacion inversa imagen a secuencia (img2seq) en HPA a 512x512, que infiere la proteina compatible con una imagen dada.
- Clasificacion de patrones de localizacion condensada frente a difusa (ViT de 2 canales en CondenSeq) y representaciones de imagen para identificación de proteinas (ViT de 13.908 clases en HPA, 1.311 en OpenCell).
- Analisis de sensibilidad a mutaciones: el repositorio incluye un escaneo de sustituciones de aminoacidos con 512 imagenes por secuencia sobre 100 IDP, con metricas AUC y AAC.
- Extraccion de embeddings de imagen para analisis de similitud y visualizacion UMAP (93.510 muestras de tincion virtual de OpenCell).
- Capacidades multilingues, tool calling, agentes y modos de razonamiento: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Prediccion de localizacion subcelular de proteinas: dada la secuencia de una proteina, generar su imagen esperada en HPA y comparar con patrones conocidos para priorizar candidatos experimentales.
- Diseno de mutaciones in silico: usar el escaneo de sustituciones incluido para estimar como cambia la localizacion al sustituir residuos concretos, guiando experimentos de mutagénesis dirigida.
- Tincion virtual en cribados: generar la imagen de una proteina a partir de canales celulares de referencia en HPA u OpenCell, reduciendo la necesidad de marcajes experimentales en fases exploratorias.
- Identificacion de proteinas a partir de imagenes: emplear el modelo img2seq o el ViT de HPA para inferir que proteina explica un patron de microscopia observado.
- Analisis de condensados biologicos: estudiar la formacion de condensados de proteinas desordenadas con el modelo CondenSeq y el clasificador condensado/difuso.
- Agrupamiento y exploracion de atlas proteicos: usar los embeddings del ViT y la proyeccion UMAP de OpenCell para agrupar proteinas por localizacion y detectar patrones atipicos.
- Validacion de pipelines de microscopia: comparar imagenes reales con generaciones sinteticas para detectar artefactos o sesgos en la adquisicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona figuras (Fig. 5d y Supplementary Fig. 5c) con metricas AUC y AAC del escaneo de sustituciones, pero no incluye los valores numericos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 16 GB e incluye varios checkpoints; el codificador ESM-C de 600M y los generadores de imagen sugieren varios GB por componente cargado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los modelos y las resoluciones (hasta 512x512), se requiere una GPU con memoria suficiente para cargar simultaneamente el codificador, el VAE y el generador.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion, que no se documenta.
- Opciones de despliegue: la libreria `cell-fm` y los scripts del repositorio (`scripts/cell_fm/...`, `scripts_local/...`, `notebooks/nls_screening.ipynb`) y el Space asociado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de imagenes celulares condicionadas por secuencia de proteinas.

## Limitaciones y advertencias

- Los checkpoints estan especializados por dominio y resolucion: los VAEs y ViT de HPA, OpenCell y CondenSeq no son intercambiables entre si, y un desajuste de canales de entrada provoca fallo en `conv_proj`.
- El generador de tincion virtual de OpenCell esta ajustado solo a las 1.311 proteinas de OpenCell; su uso fuera de ese conjunto no esta validado.
- El generador CondenSeq se entreno con proteinas desordenadas excluidas, lo que condiciona su comportamiento en ese subconjunto.
- Riesgo de que las imagenes generadas no reproduzcan fielmente la variabilidad biologica real; no se documentan metricas de calibracion ni de incertidumbre.
- No se dispone de informacion sobre sesgos del dataset (composicion, origen de las imagenes, posibles desequilibrios entre tipos celulares o proteinas).
- La licencia MIT permite uso comercial, pero el modelo es una herramienta de investigacion y no un sustituto de validacion experimental.
- No se documentan requisitos de version de la libreria `cell-fm`, dependencias ni procedimiento de instalacion.
- No aplica soporte de texto, idiomas, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoHuangLab/CELL-FM
- Dataset asociado: https://huggingface.co/datasets/BoHuangLab/CELL-FM
- Repositorio CELL-FM (referenciado en la model card): no disponible como URL explicita en la informacion proporcionada
- Space asociado (referenciado en la model card): no disponible como URL explicita en la informacion proporcionada
