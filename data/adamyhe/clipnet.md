# adamyhe/clipnet

## Resumen

CLIPNET (Convolutionally Learned, Initiation-Predicting NETwork) es una red neuronal convolucional en ensamblado de 9 pliegues que predice la iniciacion de la transcripcion a partir de secuencia de ADN con resolucion de un solo nucleotido. Lo desarrolla el grupo de Ryan Y. He (adamyhe) en colaboracion con el laboratorio Danko, y se describe en un articulo publicado en *Nature Genetics* (DOI 10.1038/s41588-026-02865-8). No es un modelo de lenguaje: es un modelo de secuencia-a-funcion (sequence-to-function) especializado en genomica reguladora humana.

El modelo recibe una secuencia de 1000 pb codificada en two-hot y devuelve dos salidas: un perfil de iniciacion de longitud 1000 (500 pb en hebra positiva concatenadas con 500 pb en hebra negativa) y un escalar de cantidad total de PRO-cap (RPM) sumando ambas hebras. Es relevante porque permite explorar efectos de variantes, atribucion de caracteristicas, interpretacion de motivos y mutagenesis *in silico* sobre datos de PRO-cap a escala poblacional, y porque sus pesos `.h5` pueden cargarse directamente en PyTorch mediante la libreria PersonalBPNet, sin depender de TensorFlow.

Los pesos se distribuyen como 9 ficheros `.h5` (`fold_1.h5` a `fold_9.h5`) junto con un `config.json` que describe el ensamblado, la codificacion de entrada, las salidas, la arquitectura y el entrenamiento. El repositorio ocupa aproximadamente 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) en ensamblado de 9 pliegues, tipo BPNet (Keras/TensorFlow `.h5`, con reimplementacion PyTorch de 2114 pb en PersonalBPNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1000 pb de secuencia de ADN por ventana de entrada; salida `profile` de 1000 posiciones y `quantity` escalar |
| Tipos de cuantizacion | no disponible (pesos `.h5` en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica como modelo de lenguaje; el identificador de idioma declarado en la model card es `en` (documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | `.h5` (HDF5/Keras, 9 pliegues) mas `config.json`; cargable en PyTorch via PersonalBPNet |

## Arquitectura y entrenamiento

CLIPNET es una arquitectura convolucional del linaje de BPNet, disenada para mapear secuencia a senal genomica de alta resolucion. Cada pliegue toma una entrada two-hot de forma `(N, 4, 1000)` en PyTorch (`(N, 1000, 4)` en TensorFlow) y produce dos cabezas: una cabeza de perfil (`profile`) que emite un vector de 1000 posiciones correspondiente al perfil de iniciacion de los 500 pb centrales en hebra positiva concatenados con los 500 pb centrales en hebra negativa, y una cabeza escalar (`quantity`) que predice la cantidad total de PRO-cap en RPM sumando ambas hebras. En inferencia, el ensamblado promedia `profile` y `quantity` sobre los 9 pliegues y reescala el perfil por la cantidad predicha: `track = quantity * profile / (profile.sum(-1, keepdim=True) + 1e-3)`.

El entrenamiento utiliza un dataset de PRO-cap a escala poblacional en lineas celulares linfoblastoides humanas, emparejado con secuencias individualizadas del proyecto 1000 Genomes. La codificacion two-hot refleja la ploidia: las posiciones homocigotas llevan `2` en la base observada, mientras que los SNPs heterocigotos no fased (codigos IUPAC `R`, `Y`, `S`, `W`, `K`, `M`) llevan `1` en cada uno de los dos alelos; por ejemplo, `AYCR` se codifica como `[[2,0,0,0],[0,1,0,1],[0,2,0,0],[1,0,1,0]]`. Para entradas haploides o de referencia one-hot en PyTorch, el envoltorio `TwoHotToOneHot` escala las entradas por 2. No se detalla en la informacion disponible el numero de tokens/pares, la composicion completa del dataset ni si hubo etapas de ajuste finespecifico mas alla del entrenamiento supervisado sobre el dataset del proyecto (2.000 Mbp aprox. no confirmado: no disponible).

PersonalBPNet incluye ademas una reimplementacion desde cero en PyTorch de la arquitectura completa de 2114 pb (`CLIPNET`), junto con motores rapidos de interpretacion: DeepLIFT/SHAP, mutagenesis por saturacion incremental (ISM), PISA y DFIM.

## Capacidades

- Prediccion de iniciacion de la transcripcion (PRO-cap) a resolucion de un nucleotido a partir de 1000 pb de ADN.
- Prediccion cuantitativa de la cantidad total de PRO-cap (RPM) sumando ambas hebras.
- Generacion de perfiles de iniciacion especificos de hebra (hebra positiva y negativa concatenadas).
- Manejo de secuencias con ploidia: soporte nativo de SNPs heterocigotos no fased mediante codificacion two-hot.
- Atribucion de caracteristicas de secuencia mediante DeepLIFT/SHAP (sobre la salida `counts` y `shape`).
- Interpretacion de motivos reguladores mediante PISA (Plus-strand In-Silico Assessment).
- Mutagenesis in silico: mutagenesis por saturacion incremental (ISM) y DFIM (footprint diferencial por mutacion in silico) sobre rangos definidos de la ventana.
- Prediccion sobre regiones genomicas arbitrarias pasadas como FASTA + BED mediante CLI (`clipnet_tf predict/attribute/ism/pisa/dfim`), con ensamblado automatico de los 9 pliegues y descarga/cache desde el Hub.
- Carga individual de un pliegue (`fold=1`, etc.) o de un fichero `.h5` local o remoto (`hf://adamyhe/clipnet/fold_1.h5`).

## Casos de uso

- Prediccion de iniciacion en regiones regulatorias candidatas: dado un BED con promoters o enhancers candidatos y el FASTA del genoma, `clipnet_tf predict` devuelve perfiles y cantidades ensambladas para priorizar sitios activos en lineas linfoblastoides humanas.
- Interpretacion de variantes en eQTL o GWAS: la codificacion two-hot permite pasar secuencias individualizadas (alelo alternativo o heterocigoto) y comparar predicciones frente al alelo de referencia para estimar el efecto funcional de SNPs sobre la iniciacion.
- Atribucion de caracteres regulatorios: `clipnet_tf attribute -a counts` y `-a shape` aplican DeepLIFT/SHAP sobre las cabezas cuantitativa y de perfil para identificar posiciones y bases con mayor contribucion.
- Descubrimiento y validacion de motivos: PISA sobre la hebra plus identifica cajas TATA, iniciadores, ETS u otros motivos cuya mutacion altera de forma modelada el perfil de iniciacion.
- Diseno de experimentos de mutagenesis saturada in vitro: `clipnet_tf ism` predice los efectos de todas las sustituciones de un tramo de 1000 pb como guia para bibliotecas de MPRA.
- Analisis de huellas (footprints) por region: DFIM sobre un rango concreto (por ejemplo `--start 400 --end 600`) estima que posiciones del promotor son criticas mediante comparacion de predicciones mutadas y no mutadas.
- Evaluacion de inventario de promoters a escala genoma: procesado por lotes de BED de decenas de miles de regiones con el ensamblado de 9 pliegues para reproducir o ampliar analisis del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (correlaciones de perfiles, diferencias de log-likelihood, AUC de variantes) y esas cifras, si existen, estarian en el articulo de *Nature Genetics* (DOI 10.1038/s41588-026-02865-8), no en el repositorio.

## Requisitos de hardware

- Tamano del repositorio: aproximadamente 0,9 GB, correspondiente a los 9 ficheros `.h5` de pesos del ensamblado.
- VRAM estimada: no disponible; la model card no publica el numero de parametros de cada pliegue ni requisitos de memoria. El codigo de ejemplo llama a `.cuda()` sobre un pliegue individual, lo que indica que el uso previsto es con GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de la model card ejecuta sobre CUDA sin especificar modelo.
- GPU de consumo: no confirmado; no hay datos de VRAM para afirmar compatibilidad con GPU consumer concretas.
- Opciones de despliegue: PersonalBPNet (`pip install "personalbpnet[tf]"` o `uv add "personalbpnet[tf]"`), con API Python (`CLIPNET_TF.from_pretrained_ensemble()`) e interfaz de linea de comandos `clipnet_tf`, que descarga y cachea el repositorio desde el Hub. El repositorio original de TensorFlow (`clipnet`, Danko-Lab) esta en modo mantenimiento.
- Infraestructura de interpretacion: PersonalBPNet incluye motores rapidos de DeepLIFT/SHAP, ISM, PISA y DFIM, que implican muchas pasadas de inferencia por region (por ejemplo, ISM requiere una pasada por posicion y sustraccion), por lo que el coste de computo es dominado por la interpretacion mas que por la prediccion base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIPNET (adamyhe/clipnet) | CNN ensamblada, 9 pliegues, PRO-cap | 1000 pb (two-hot/one-hot) | Perfil de 1000 posiciones + cantidad escalar | MIT | Hugging Face + PersonalBPNet; reimplementacion PyTorch de 2114 pb en PersonalBPNet |
| BPNet (original) | CNN, ChIP-seq/ATAC-seq | Ventanas de ADN de 500-1000 pb | Perfil + log de conteos | no disponible | Codigo publico en el repositorio del laboratorio (no se dispone de ficha conjunta) |
| Enformer | Transformer, prediccion de cobertura a largo alcance | 196 kb | Perfiles multi-track | no disponible | Pesos publicos, no gestionados aqui |
| Basenji2 | CNN, prediccion de senal genomica | 196 kb | Perfiles multi-track | no disponible | Pesos publicos, no gestionados aqui |

La comparativa se limita a la categoria de modelos secuencia-a-funcion; no se dispone de datos numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de entrenamiento restringidos: CLIPNET se entreno con PRO-cap a escala poblacional en lineas celulares linfoblastoides humanas (1000 Genomes). El rendimiento puede diferir en otros tipos celulares, otros ensayos, otros organismos u otras distribuciones de secuencia; la model card lo advierte explicitamente.
- Ventana fija de 1000 pb: la arquitectura original no cubre contexto de largo alcance; los efectos de elementos distales fuera de la ventana no se capturan.
- Requisito de codificacion: la salida esperada depende de que la entrada este two-hot (`(N, 4, 1000)`) o one-hot correctamente escala (envoltorio `TwoHotToOneHot`); una codificacion erronea no produce un error visible sino predicciones sesgadas.
- Pliegues y ensamblado: usar un solo pliegue o un fichero `.h5` concreto puede dar predicciones distintas del ensamblado por defecto; el README recuerda que los subcomandos `clipnet_tf` usan `-m adamyhe/clipnet` y ensamblan los 9 pliegues salvo que se indique lo contrario.
- Coste de interpretacion: los motores de atribucion (DeepLIFT/SHAP con `n_shuffles`, ISM, PISA, DFIM) multiplican el numero de pasadas de inferencia; conviene dimensionar hardware y tamaño de lote en consecuencia.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; aun asi, la model card declara el modelo para uso en investigacion en genomica reguladora, por lo que no hay una validacion clinica documentada.
- Riesgo de alucinacion: no aplica en sentido estricto (no es un modelo generativo de lenguaje); la salida son predicciones numericas continuas sujetas a error de generalizacion.
- Idiomas: no es un modelo multilingue; no aplica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adamyhe/clipnet
- Articulo en Nature Genetics: https://doi.org/10.1038/s41588-026-02865-8
- DOI de Zenodo del dataset: https://zenodo.org/badge/DOI/10.5281/zenodo.10408622.svg
- PersonalBPNet (PyTorch, recomendado): https://github.com/adamyhe/PersonalBPNet
- Paquete PyPI personalbpnet: https://pypi.org/project/personalbpnet/
- Documentacion CLIPNET_TF: https://github.com/adamyhe/PersonalBPNet/blob/main/docs/clipnet-tf.md
- Documentacion CLI: https://github.com/adamyhe/PersonalBPNet/blob/main/docs/cli.md#clipnet_tf
- Repositorio original TensorFlow (en mantenimiento): https://github.com/Danko-Lab/clipnet
- Repositorio de reproduccion de figuras del articulo: https://github.com/Danko-Lab/clipnet_paper/
- Tutorial en Google Colab: https://colab.research.google.com/drive/1ojhoKC5IjHjjxltZdAktSkuNFU0Wvjce?usp=sharing
- Dataset PRO-cap a escala poblacional referenciado: https://doi.org/10.1038/s41467-020-19829-z
