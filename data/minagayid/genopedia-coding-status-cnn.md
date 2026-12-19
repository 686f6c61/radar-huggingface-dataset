# minagayid/genopedia-coding-status-cnn

## Resumen

`genopedia-coding-status-cnn` es una red neuronal convolucional unidimensional de 565.377 parámetros desarrollada por el usuario de Hugging Face `minagayid` en el contexto del proyecto GenoPedia. Su tarea es clasificar un transcrito humano como codificante o no codificante a partir de sus primeros 1.024 nucleótidos, devolviendo una probabilidad de que el transcrito sea codificante. El modelo se entrenó sobre transcritos de RefSeq GRCh38.p14 y se evaluó con una partición por componente génico para evitar la memorización de isoformas.

La relevancia del modelo no reside en su tamaño, sino en la rigorosidad de su evaluación: la model card documenta tanto los resultados favorables (AUROC 0,8491 en el checkpoint de 4 épocas) como los desfavorables (el checkpoint de 7 épocas rinde peor, 0,8401), y demuestra mediante bootstrap pareado que la ventaja sobre una línea base de k-mers es positiva y estadísticamente sólida. Es un ejemplo de ficha técnica transparente más que un modelo de propósito general.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües. Es un clasificador binario de secuencias biológicas entrenado con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1-D con 4 bloques convolucionales, 128 canales, pooling global y una salida sigmoide |
| Parametros totales | 565.377 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 nucleótidos de entrada (ventana fija desde el extremo 5') |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `state_dict` en precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), 2,29 MB por checkpoint |

## Arquitectura y entrenamiento

La red procesa la secuencia de entrada codificada en one-hot (4 canales correspondientes a A, C, G y T), con relleno de ceros si el transcrito tiene menos de 1.024 nucleótidos. La arquitectura consta de 4 bloques convolucionales de 128 canales, seguidos de un pooling global y una capa densa con activación sigmoide que produce la probabilidad de codificante. El modelo tiene 565.377 parámetros y cada checkpoint ocupa aproximadamente 2,29 MB.

El entrenamiento utilizó el fichero FASTA de ARN de RefSeq GRCh38.p14 (`GCF_000001405.40_GRCh38.p14_rna.fna`, NCBI, público), con 186.185 transcritos, de los cuales 93.550 tenían etiqueta utilizable: 69.783 codificantes (accesiones `NM_`) y 23.767 no codificantes (`NR_`). La partición se realizó por componente génico (símbolo génico más secuencia duplicada exacta), resultando en 75.102 registros de entrenamiento, 9.250 de validación y 9.198 de test, sin que ningún componente apareciera en dos particiones. Se publican dos checkpoints: uno de 4 épocas (AUROC 0,8491) y otro de 7 épocas con selección por mejor validación (AUROC 0,8401). No se aplicó RLHF ni DPO; es un entrenamiento supervisado estándar de clasificación binaria.

## Capacidades

- Clasificación binaria de transcritos humanos como codificantes o no codificantes a partir de los primeros 1.024 nucleótidos.
- Salida de probabilidad calibrada mediante activación sigmoide.
- Manejo de transcritos más cortos que 1.024 nt mediante relleno de ceros.
- Evaluación documentada con intervalos de confianza y bootstrap pareado frente a líneas base.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Anotación preliminar de transcritos en pipelines de genómica: el modelo puede filtrar rápidamente transcritos candidatos como codificantes o no codificantes antes de análisis más costosos, gracias a su tamaño reducido (2,29 MB) y a su inferencia sobre ventanas de 1.024 nt.
- Control de calidad en conjuntos de datos de ARN: permite detectar posibles etiquetas inconsistentes en anotaciones RefSeq comparando la predicción del modelo con el prefijo de accesión (`NM_`/`NR_`).
- Línea base reproducible para experimentos de clasificación de secuencias: al publicarse junto con los ficheros de métricas y el código de entrenamiento, sirve como referencia frente a la que comparar modelos más complejos.
- Docencia e investigación metodológica: la model card documenta explícitamente el efecto de una partición con fuga (AUROC 0,8815 frente a 0,8491 con partición por componente génico), lo que lo convierte en un caso de estudio sobre evaluación rigurosa.
- Filtrado previo en estudios de expresión: puede priorizar transcritos candidatos a codificantes en conjuntos de datos de secuenciación antes de análisis de ORF o de traducción experimental.
- Integración en servidores de inferencia ligeros: su reducido tamaño permite desplegarlo en CPU sin GPU dedicada para clasificar lotes de transcritos en entornos con recursos limitados.

## Benchmarks y rendimiento

Todos los valores son AUROC sobre los 9.198 transcritos de test retenidos, con partición por componente génico.

| Modelo | AUROC | IC 95% |
|---|---|---|
| CNN de secuencia, 4 épocas (`genopedia_coding_cnn_4ep.pt`) | 0,8491 | 0,8105 - 0,8832 |
| CNN de secuencia, 7 épocas, mejor checkpoint de validación (época 6 de 7) (`genopedia_coding_cnn_7ep_bestval.pt`) | 0,8401 | 0,8030 - 0,8702 |
| Regresión logística sobre k-mers con hashing, tamaño completo de entrenamiento | 0,8057 | no registrado |
| Regresión logística con longitud + GC | 0,7552 | no registrado |
| Clase mayoritaria | 0,5000 | - |

Comparación pareada frente a la línea base de k-mers (bootstrap pareado sobre 9.198 transcritos, 5.000 remuestreos):

| Comparación | Diferencia de AUROC | IC 95% de la diferencia | Remuestreos con la CNN por delante |
|---|---|---|---|
| Checkpoint de 7 épocas frente a k-mer | +0,0344 | 0,0230 a 0,0456 | 5.000 de 5.000 |
| Checkpoint de 4 épocas frente a k-mer | +0,0434 | 0,0324 a 0,0544 | 5.000 de 5.000 |

La model card documenta además que el entrenamiento de 7 épocas no superó al de 4 épocas, que la última época puntuó 0,8389 (0,0012 por debajo del checkpoint seleccionado) y que una partición con fuga por transcrito infla el resultado en 0,0324.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 2,29 MB y la entrada es una matriz one-hot de 1.024 x 4.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo es viable incluso en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, incluida una iGPU, y en CPU sin aceleración.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` del `state_dict` sobre la definición de la red); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `genopedia-coding-status-cnn` | 565.377 | 1.024 nt | AUROC 0,8401 - 0,8491 | Apache 2.0 | Hugging Face |
| Regresión logística sobre k-mers con hashing | no disponible | secuencia completa (k-mers) | AUROC 0,8057 | no disponible | línea base del propio estudio |
| Regresión logística con longitud + GC | no disponible | longitud y contenido GC | AUROC 0,7552 | no disponible | línea base del propio estudio |

No se dispone de información sobre otros modelos comparables de clasificación de transcritos codificantes/no codificantes en la búsqueda proporcionada.

## Limitaciones y advertencias

- No es prueba de traducción: la etiqueta proviene del prefijo de accesión RefSeq (`NM_`/`NR_`), una convención de anotación, no una medida de traducción celular.
- No es una herramienta clínica ni diagnóstica, y no ha sido validada con datos clínicos.
- No es un buscador de genes, predictor de splicing ni predictor de ORF; solo ve 1.024 nt desde el extremo 5' y la estructura 3' queda fuera de su ventana.
- No está validado para secuencias no humanas: se entrenó exclusivamente con transcritos RefSeq humanos.
- La partición no controla homología entre genes distintos, ya que agrupa por símbolo génico y secuencia duplicada exacta, sin clustering de secuencias (no se usó MMseqs2).
- Riesgo de sesgo hacia la convención de anotación RefSeq: un AUROC alto indica reproducción de esa convención, no una verdad biológica independiente.
- El checkpoint de 4 épocas, que puntúa más alto, es el menos controlado de los dos; la model card recomienda el de 7 épocas como el experimento mejor controlado.
- Riesgo de alucinación no aplicable en el sentido habitual (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación binaria.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/minagayid/genopedia-coding-status-cnn
- Fichero de pesos (7 épocas, mejor validación): `genopedia_coding_cnn_7ep_bestval.pt` (2.292.943 bytes, sha256 `f9cd034e4bbd5556ec2dbb72eff4f451f1864ec872b776d6e7d16e4e20229dc6`)
- Fichero de pesos (4 épocas): `genopedia_coding_cnn_4ep.pt` (2.293.903 bytes, sha256 `99a10ce3e5ad99a7aca1889ead4d95b5e14eefe40bc1ad26fbe27466a70cc19f`)
- Métricas de las ejecuciones: `metrics-7ep.json` y `metrics-4ep.json`
- Código de arquitectura y entrenamiento: `train/genopedia_coding_status` (referenciado en la model card)
- Dataset de origen: RefSeq GRCh38.p14 RNA FASTA, NCBI, `GCF_000001405.40_GRCh38.p14_rna.fna`
