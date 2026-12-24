# MIC-DKFZ/nnUNet_msd-hepaticvessel

## Resumen
nnUNet_msd-hepaticvessel es un modelo de segmentacion medica 3D publicado por MIC-DKFZ (División de Sistemas de Computación Médica del Centro Alemán de Investigación del Cáncer). Se trata de un conjunto de pesos nnU-Net v2 entrenados sobre la tarea Task08_HepaticVessel del Medical Segmentation Decathlon (MSD), que segmenta vasos hepaticos y tumores hepaticos en tomografias computarizadas (CT) en fase venosa portal.

El modelo resuelve la segmentacion automatica en volumen (3D full resolution) de dos estructuras: vasos hepaticos (etiqueta 1) y tumores hepaticos (etiqueta 2), a partir de un unico canal de entrada CT en formato NIfTI comprimido. El repositorio, de 3,3 GB, incluye tres variantes arquitectonicas (U-Net estandar de 31 M, ResEnc M de 102 M y ResEnc L de 141 M) con sus resultados de validacion cruzada de 5 folds y las predicciones fuera de fold correspondientes.

Es relevante para desarrolladores e investigadores en imagen medica por dos motivos: primero, expone un flujo reproducible y sin apenas configuracion para un caso de uso clinico real; segundo, la libreria `nnunet` permite invocarlo tanto por linea de comandos como por Python (`from nnunetv2.hub import load`), y todo el codigo y los pesos se publican bajo licencia CC-BY-SA-4.0, incluido el origen de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes U-Net estandar, ResEnc M y ResEnc L |
| Parametros totales | 31 M (variante U-Net), 102 M (ResEnc M, por defecto), 141 M (ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentacion 3D por parches; ver "Arquitectura y entrenamiento") |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrada de imagen CT; sin texto) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | Checkpoint de nnU-Net (repositorio `.pth`/estructura nnUNet); la inferencia requiere NIfTI `.nii.gz` como entrada |

Adicionalmente: patch size y espaciado por variante (voxeles / mm):

| Variante | Patch | Espaciado | Parametros | Test-time mirroring |
|---|---|---|---|---|
| U-Net por defecto | 64 x 192 x 192 | 1.5 x 0.7988 x 0.7988 | 31 M | ejes 0, 1, 2 |
| ResEnc M (por defecto en el hub) | 64 x 192 x 192 | 1.5 x 0.7988 x 0.7988 | 102 M | ejes 0, 1, 2 |
| ResEnc L | 80 x 320 x 256 | 1.5 x 0.7988 x 0.7988 | 141 M | ejes 0, 1, 2 |

## Arquitectura y entrenamiento
El modelo es un nnU-Net v2 3D configurado automaticamente (`nnUNetResEncUNetMPlans__3d_fullres` por defecto en el hub; el repositorio concreto ejecuta con `fold_all` y sin test-time mirroring, que se activa con `--tta`, "ligeramente mejor resultado, hasta 8x mas lento"). La red opera sobre parches 3D reescalados a un espaciado de 1,5 x 0,7988 x 0,7988 mm y escribe la segmentacion resultante en la geometria original de la imagen de entrada. El entrenamiento es full resolution, sin patch sampling sobre la imagen completa.

Los datos provienen de Task08_HepaticVessel del MSD 1.1 (14/08/2018): CT en fase venosa portal de pacientes con tumores hepaticos primarios o metastasicos (colangiocarcinoma, carcinoma hepatocelular, metastasis) del Memorial Sloan Kettering Cancer Center. Contiene 303 casos etiquetados en `imagesTr`/`labelsTr` y los 140 casos no etiquetados del split de test de MSD en `imagesTs`, convertidos 1:1 desde la publicacion original sin modificar los datos. Los resultados publicados se obtienen de validacion cruzada de 5 folds; las predicciones de validacion de cada fold y los `summary.json` (por etiqueta y por caso) estan incluidos en el repositorio junto a los splits.

## Capacidades
- Segmentacion 3D de vasos hepaticos (etiqueta 1) y tumores hepaticos (etiqueta 2), con fondo (etiqueta 0) sobre imagenes CT en formato `.nii.gz`.
- Inferencia por lotes por linea de comandos (`nnUNetv2_hub predict msd-hepaticvessel -i image.nii.gz -o seg.nii.gz`) y por API de Python (`nnunetv2.hub.load`).
- Tres variantes de arquitectura seleccionables que equilibran calidad y coste computacional (de 31 M a 141 M parametros).
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2 para mejorar resultados a cambio de hasta 8x mas latencia.
- Salida en la geometria original de la imagen, pese a procesar en el espaciado reescalado.
- No soporta texto, tool calling, agentes, vision general, audio ni capacidades multilingues (es un modelo puramente de segmentacion de imagen medica).

## Casos de uso
- Ayuda al diagnostico de tumores hepaticos: el modelo segmenta tumores y vasos en CT venosa portal, lo que permite cuantificar volumen tumoral y su relacion con la vasculatura para apoyo a la decision clinica.
- Planificacion de cirugia hepatica: la segmentacion de vasos y tumores en 3D sirve para evaluar la proximidad o invasion de estructuras vasculares antes de una reseccion.
- Radiomica y analisis cuantitativo: extraer la mascara de segmentacion y combinarla con herramientas de extraccion de caracteristicas para pipelines de investigacion sobre tumores hepaticos.
- Investigacion reproducible con MSD: los pesos, los splits y los `summary.json` por fold permiten reproducir y comparar resultados con los 0,6844 / 0,6815 / 0,6755 de CV Dice reportados.
- Integracion en pipelines de imagen medica: mediante la libreria `nnunet`, un servicio puede cargar el modelo una vez y ejecutar inferencias sobre estudios NIfTI en un flujo DICOM-to-NIfTI automatizado.
- Validacion de algoritmos de segmentacion: gracias a la configuracion automatica de nnU-Net y a la saliva de variantes (U-Net, ResEnc M, ResEnc L), sirve como baseline solida para comparar nuevos metodos en la tarea HepaticVessel.
- Generacion de datasets derivados anonimizados: las predicciones pueden usarse como etiquetas pseudo-referencia en estudios con datos no anotados, siempre que se respete la licencia CC-BY-SA-4.0 y la procedencia del dataset.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos resultados reportados son las metricas de validacion cruzada de 5 folds del propio tutorial de nnU-Net:

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,6844 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,6815 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,6755 | si |

Advertencia del autor: el CV Dice de nnU-Net agrupa las predicciones de validacion de los 5 folds y promedia por caso por etiqueta, de modo que las etiquetas pequenas y raras pesan igual que las grandes; no es comparable con metricas de desafio como el Dice a nivel de lesion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, las variantes de 31 M a 141 M se ejecutan en GPU con parches 3D de 64 x 192 x 192 a 80 x 320 x 256, por lo que se espera un uso de memoria moderado, pero el dato no esta documentado.
- GPU recomendadas: no especificadas en la ficha. Por tamanos, cualquiera de las variantes es compatible con GPU de consumo; las variantes ResEnc M/L requieren previsiblemente mas memoria por el mayor tamano de parche.
- GPU de consumo: no se confirma en la documentacion, pero los tamanos (31-141 M parametros) y la disponibilidad de inferencia por parches la hacen viable en tarjetas de consumo modernas; la afirmacion exacta no consta en la informacion.
- Opciones de despliegue: libreria `nnunet`/`nnunetv2` en Python y CLI `nnUNetv2_hub predict`; los formatos compatibles con vLLM, llama.cpp, Ollama o TGI no aplican (es un modelo de imagen medica, no un LLM).
- Latencia y throughput estimados: no disponibles; el autor solo indica que activar `--tta` puede ser hasta 8x mas lento, lo que fija una cota relativa, no absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CV / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_msd-hepaticvessel (ResEnc M) | 102 M | Segmentacion CT 3D (vasos y tumores hepaticos) | CV Dice 0,6844 | CC-BY-SA-4.0 | Hub de nnU-Net v2 |
| nnUNet_msd-hepaticvessel (U-Net) | 31 M | Segmentacion CT 3D (vasos y tumores hepaticos) | CV Dice 0,6815 | CC-BY-SA-4.0 | Hub de nnU-Net v2 |
| nnUNet_msd-hepaticvessel (ResEnc L) | 141 M | Segmentacion CT 3D (vasos y tumores hepaticos) | CV Dice 0,6755 | CC-BY-SA-4.0 | Hub de nnU-Net v2 |
| Otros modelos de la tarea MSD Task08 | no disponible | Segmentacion CT 3D | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de benchmarks estandarizados (parametricos, contexto, licencia) de modelos alternativos de segmentacion de vasos y tumores hepaticos para una comparativa externa.

## Limitaciones y advertencias
- Datos de entrenamiento acotados y de un solo centro (Memorial Sloan Kettering Cancer Center): 303 casos etiquetados; la generalizacion a otras poblaciones, scanners o protocolos no esta evaluada.
- Modalidad y dominio especificos: solo entrada CT en fase venosa portal; no se ha validado en otras fases, resonancia magnetica ni TC con contraste distinto.
- La metrica CV Dice de nnU-Net no es directamente comparable con metricas de desafio como el Dice a nivel de lesion; debe interpretarse con cautela.
- Posibles sesgos heredados del dataset: la distribucion de pacientes y de tumores (primarios y metastasicos) puede no reflejar todos los contextos clinicos.
- Riesgo de fallo en casos con anatomia atipica, tumores pequenos o artefactos de imagen; no hay datos de rendimiento en casos fuera de distribucion.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribucion, a compartir bajo la misma licencia las obras derivadas y a ceder el codigo/pesos resultantes con la misma licencia; los datos de entrenamiento tambien son CC-BY-SA-4.0.
- El modelo no debe usarse como dispositivo medico para decisiones clinicas sin validacion local y sin supervision profesional; la ficha no documenta un uso clinico aprobado.
- No se documentan cuantizaciones, requisitos de VRAM ni latencias absolutas, por lo que debe medirse el coste real en el entorno de despliegue antes de planificar produccion.
- El modelo por defecto del hub usa `fold_all` sin test-time mirroring; activar `--tta` mejora ligeramente los resultados pero puede multiplicar por 8 el tiempo de inferencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-hepaticvessel
- NNUNet (metodo): https://arxiv.org/abs/1902.09063
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Articulo del MSD: https://doi.org/10.1038/s41467-022-30695-9
- Dataset de segmentacion medica (Simpson et al., 2019): https://doi.org/10.48550/arXiv.1902.09063
- nnU-Net Revisited (MICCAI 2024), citado en la model card: no disponible URL en la informacion proporcionada.
