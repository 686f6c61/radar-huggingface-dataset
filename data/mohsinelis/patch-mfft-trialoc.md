# MohsinElis/patch-mfft-trialoc

## Resumen

Patch-MFFT y TriaLoc es un repositorio de checkpoints, predicciones y ficheros de corpus asociados a un articulo academico sobre forense de imagenes (image forensics). El autor, MohsinElis, publica aqui los modelos entrenados que resuelven una tarea de clasificacion en tres clases —imagen autentica, imagen generada integramente por IA o imagen editada localmente— y, en el caso de las imagenes editadas, localizan los pixeles modificados mediante una mascara de segmentacion.

El trabajo se centra en un problema metodologico: hasta que punto el rendimiento medido depende de atajos (shortcut learning) presentes en las colecciones de entrenamiento y no de la manipulacion en si. Para ello se entrenan variantes de Patch-MFFT (Tiny, Base y Large, con arquitectura basada en transformada de Fourier) y el localizador TriaLoc, y se comparan con nueve lineas base, diez ablaciones y cuatro fuentes retenidas fuera del entrenamiento.

Es relevante ahora por su enfoque de auditoria reproducible: el repositorio incluye predicciones por imagen, hashes de verificacion y scripts que recalculan todas las tablas del articulo sin GPU ni token. El repositorio ocupa 8,5 GB y el articulo esta en revision, por lo que no hay cifras oficiales de benchmarks publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; red basada en transformada de Fourier por parches (Patch-MFFT) y localizador TriaLoc |
| Parametros totales | No disponible (variantes Tiny, Base y Large; numero exacto no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por imagen; resoluciones de entrenamiento 384 px y 640 px en el segundo estudio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (`best.pt`, `last.pt`); predicciones en `.npz` |

## Arquitectura y entrenamiento

Patch-MFFT es una red de clasificacion de imagenes que incorpora la transformada de Fourier aplicada sobre parches, en linea con la etiqueta `fourier-transform` del modelo. El repositorio incluye tres escalas (Tiny, Base y Large) entrenadas con varias semillas, junto a nueve lineas base (`bl_*`), diez ablaciones (`abl_*`) y cuatro ejecuciones de fuentes retenidas (`logo_holdout_*`). TriaLoc es el componente de localizacion que produce la mascara de pixeles editados; sus definiciones de red estan en el repositorio de codigo (`model/patch_mfft.py`, `first_study/pipeline_v2.py` y `pilot/pilot_jobs.py`).

El entrenamiento se realizo en dos estudios. El primero usa el Corpus A con 60.000 imagenes (34 ejecuciones). El segundo usa el Corpus B con 59.998 imagenes, con TriaLoc a 384 px, TriaLoc con bandas de Fourier y TriaLoc a 640 px, cada uno con las semillas 42, 123 y 456. Las imagenes provienen de CASIA v2.0, DEFACTO, SAGI-D, COCO 2017, Places365, OpenImages, CocoGlide y colecciones de imagenes generadas. No se indica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable a un modelo de vision). El repositorio incluye un `audit_v3.json` con una sonda de atajos (shortcut probe) y espectros en `spectra_v3.npz`, lo que evidencia que el analisis de sesgo de correlacion en los datos es parte central del diseno experimental.

## Capacidades

- Clasificacion de imagenes en tres clases: autentica, generada integramente por IA y editada localmente.
- Localizacion de manipulaciones: genera una mascara de pixeles editados (metricas de interseccion, union y area de mascara).
- Deteccion de inpainting especifica (`inpainting-detection`).
- Deteccion de imagenes generadas por IA (`ai-generated-image-detection`).
- Analisis basado en dominio de Fourier mediante transformada sobre parches.
- Evaluacion robusta frente a degradaciones: el segundo estudio incluye conjuntos de prueba degradados con JPEG, desenfoque, ruido y reescalado.
- Capacidades multilingues: no aplica (modelo de vision).
- Tool calling / agentes: no disponible.

## Casos de uso

- Verificacion de procedencia en medios de comunicacion: clasificar imagenes recibidas como autenticas, generadas por IA o editadas localmente antes de su publicacion, usando la salida de tres clases del modelo.
- Deteccion de inpainting en fotografia editorial: localizar regiones manipuladas (por ejemplo, eliminacion de objetos) mediante la mascara de pixeles generada por TriaLoc y las metricas de interseccion y union.
- Auditoria de datasets de entrenamiento: usar la sonda de atajos (`audit_v3.json`) y los resultados por imagen para identificar si el rendimiento del clasificador se apoya en correlaciones espurias del corpus en lugar de la manipulacion.
- Investigacion reproducible: ejecutar `python analysis/reproduce.py` para reconstruir tablas y figuras del articulo a partir de las predicciones `.npz` sin necesidad de GPU ni token.
- Evaluacion de robustez en pipelines de produccion: comparar predicciones sobre versiones degradadas (JPEG, blur, ruido, reescalado) para medir la caida de rendimiento ante compresion o redimensionado.
- Comparacion de metodos forenses: usar los resultados por imagen de TruFor y PSCC-Net incluidos en `data_v3/` como referencia frente a Patch-MFFT y TriaLoc en una misma particion de datos.
- Analisis forense de imagenes en dispositivos de borde: cargar `best.pt` con PyTorch en CPU para clasificacion sin requerir GPU, dado que el checkpoint se carga con `torch.load(map_location="cpu")`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el articulo esta en revision y que las tablas se reconstruyen desde `analysis/`, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K, F1, AUC ni mAP) en el texto proporcionado. No se deben inferir numeros de la descripcion cualitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio total ocupa 8,5 GB, pero no se indica el tamano de cada checkpoint ni el pico de memoria.
- GPU recomendadas: no disponible en la informacion. Los checkpoints se cargan explicitamente en CPU (`map_location="cpu"`), lo que sugiere que la inferencia puede ejecutarse sin GPU.
- Capacidad en GPU de consumo: no disponible; no se especifica si cabe en RTX 4090, RTX 3090 u otras.
- Despliegue: PyTorch (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Patch-MFFT / TriaLoc | Vision, Fourier por parches | Clasificacion 3 clases + localizacion | No disponible | No aplica | MIT | Hugging Face + GitHub |
| TruFor | Vision forense | Localizacion de manipulacion | No disponible | No aplica | Licencia de sus autores | Referenciado en `data_v3/trufor/` |
| PSCC-Net | Vision forense | Localizacion de manipulacion | No disponible | No aplica | Licencia de sus autores | Referenciado en `data_v3/pscc/` |

No se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada; la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- El articulo esta en revision; no hay cifras de benchmarks verificadas publicamente en la model card.
- Riesgo de atajos de aprendizaje (shortcut learning) reconocido explicitamente por el autor: el rendimiento puede depender de cues del corpus de entrenamiento y no de la manipulacion real.
- Las imagenes no se redistribuyen: provienen de CASIA v2.0, DEFACTO, SAGI-D, COCO 2017, Places365, OpenImages, CocoGlide y colecciones de imagenes generadas, cada una bajo sus propios terminos; la reproducibilidad completa depende de obtener esos datos por separado.
- TruFor y PSCC-Net se ejecutaron con su codigo y pesos oficiales, sujetos a las licencias de sus autores, no a la licencia MIT del repositorio.
- Licencia MIT para los checkpoints y resultados propios; conviene revisar terminos de los datasets subyacentes antes de uso comercial.
- No se especifican sesgos conocidos, limitaciones de idioma (no aplica) ni riesgos de alucinacion (no aplica a un clasificador).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- No se indica el numero de parametros ni el coste de inferencia, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MohsinElis/patch-mfft-trialoc
- Repositorio de codigo: https://github.com/MIHMahmudEli/patch-mfft-trialoc
- Script de reproduccion: `python analysis/reproduce.py` (dentro del repositorio de codigo)
- Articulo: en revision; referencia pendiente de publicacion segun la model card.
