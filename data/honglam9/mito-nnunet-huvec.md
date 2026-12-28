# Honglam9/mito-nnunet-huvec

## Resumen

`Honglam9/mito-nnunet-huvec` es un modelo de segmentacion de imagenes basado en nnU-Net v2 (configuracion 2D, `nnUNetTrainer_100epochs` con `nnUNetPlans`) entrenado para segmentar mitocondrias en imagenes de indice de refraccion (RI) de celulas endoteliales de vena umbilical humana (HUVEC) obtenidas por holotomografia. Lo desarrolla un equipo academico encabezado por Thi Anh Hong Lam y Patrick Jurney (San Jose State University, con colaboracion de la University of Texas at Austin). El problema que resuelve es la segmentacion de mitocondrias sin marcaje fluorescente (label-free), lo que evita el fotoblanqueo y la toxicidad asociada a los fluoroforos en experimentos de microscopia de larga duracion.

La relevancia del modelo radica en que las etiquetas de entrenamiento son mascaras alineadas con las imagenes de RI, generadas mediante anotacion guiada por fluorescencia sobre pares de fotogramas de RI y fluorescencia de campo amplio. El modelo alcanza un Dice de 0,836 ± 0,040 en un conjunto de prueba de diapositiva no vista (33 fotogramas, ensemble de 3 folds), lo que lo hace util como linea base reproducible para pipelines de analisis de imagen biomedical.

Se distribuye como tres checkpoints (`fold_0`, `fold_1`, `fold_2`) en formato PyTorch float32, con un tamano de repositorio de 0,6 GB, y se carga mediante la API estandar de inferencia de nnU-Net v2. Esta pensado exclusivamente para uso en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, configuracion 2D (`nnUNetPlans`), red convolucional U-Net |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes) |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en float32 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, float32, sin estado del optimizador) |

Otros datos tecnicos relevantes: libreria `nnunetv2` (requiere `nnunetv2==2.7.0` y PyTorch), pipeline `image-segmentation`, entrada de 512x512 tiles en escala de grises de 8 bits, y estructura de ficheros con `dataset.json`, `plans.json` y tres checkpoints `checkpoint_final.pth`.

## Arquitectura y entrenamiento

El modelo es una instancia de nnU-Net v2 en su configuracion 2D, entrenada con el trainer `nnUNetTrainer_100epochs` (100 epocas) y el plan automatico `nnUNetPlans`. nnU-Net es un framework de segmentacion que autoconfigura preprocesado, aumentos de datos, arquitectura U-Net y estrategia de parcheo a partir de las caracteristicas del dataset; en este caso se aplica a imagenes 2D de proyecciones de maxima intensidad de indice de refraccion (RI MIP) de 8 bits.

El entrenamiento utiliza tres folds con validacion cruzada leave-one-slide-out, donde cada fold retiene una diapositiva con preacondicionamiento de cizalla distinta (Shear-1 a Shear-3). Las etiquetas son mascaras alineadas con RI obtenidas por anotacion guiada por fluorescencia sobre pares de fotogramas RI y fluorescencia de campo amplio de HUVEC. El preprocesado de las imagenes de entrada, segun la model card, se realiza en Fiji con resta de fondo por rolling-ball, mascara de enfoque (unsharp mask) y mejora de contraste. No se indica en la informacion disponible el numero de imagenes de entrenamiento, el numero de tokens (no aplica) ni el uso de RLHF o DPO (no aplica a un modelo de segmentacion).

## Capacidades

- Segmentacion binaria (0/1) de mitocondrias en imagenes de RI MIP de 8 bits de HUVEC.
- Inferencia 2D sobre tiles de 512x512 con la API estandar de nnU-Net v2 (`nnUNetPredictor` o `nnUNetv2_predict`).
- Soporte de ensemble de los tres folds mediante `use_folds=(0, 1, 2)`.
- Funcionamiento en CPU (`device='cpu'`, `perform_everything_on_device=False`) o GPU.
- Entrada con espaciado configurable (`{'spacing': (999, 1, 1)}` en el ejemplo de la model card).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.
- Generalizacion limitada fuera de dominio: en celulas iPSC imagenes con otro microscopio, la concordancia con el software del fabricante (EVE Analytics) fue de Dice 0,661.

## Casos de uso

- Segmentacion automatizada de mitocondrias en experimentos de holotomografia label-free: el modelo procesa proyecciones de maxima intensidad de indice de refraccion y devuelve mascaras binarias, eliminando la necesidad de tincion fluorescente en estudios de larga duracion donde el fotoblanqueo es problematico.
- Analisis morfometrico de mitocondrias en cultivos de HUVEC: a partir de las mascaras generadas se pueden calcular area, perimetro, numero de objetos y distribucion espacial por celda, usando el modelo como primer paso de un pipeline de cuantificacion.
- Estudios de dinamica mitocondrial (fusion y fision): al no requerir fluorescencia, el modelo permite seguir la misma muestra durante periodos prolongados y detectar cambios en la red mitocondrial sin degradar la senal por fototoxicidad.
- Reproduccion de resultados de investigacion: los tres checkpoints con validacion leave-one-slide-out permiten replicar el protocolo de evaluacion (Dice 0,809 ± 0,042 en CV y 0,836 ± 0,040 en diapositiva no vista) y comparar con nuevas aproximaciones.
- Integracion en pipelines de analisis de imagen biomedical: el modelo se carga con `nnUNetPredictor` en Python y puede encadenarse con librerias de analisis de imagen (scikit-image, Fiji) para procesar lotes de fotogramas.
- Transferencia a otras lineas celulares con reentrenamiento o ajuste: el modelo sirve como punto de partida para segmentar mitocondrias en otros tipos celulares (por ejemplo, iPSC), aunque con la advertencia de que la concordancia fuera de dominio cae a Dice 0,661.
- Docencia y formacion en segmentacion biomedical: por su licencia Apache 2.0 y su carga sencilla con nnU-Net v2, es util como ejemplo practico de entrenamiento e inferencia de nnU-Net en cursos de bioimagen.

## Benchmarks y rendimiento

| Evaluacion | Dice | Precision | Recall |
|---|---|---|---|
| Validacion cruzada leave-one-slide-out (media ± SD de 3 diapositivas) | 0,809 ± 0,042 | 0,810 ± 0,051 | 0,809 ± 0,033 |
| Diapositiva no vista sin cizalla, ensemble de 3 folds (33 fotogramas) | 0,836 ± 0,040 | 0,810 ± 0,045 | 0,864 ± 0,038 |
| Celulas iPSC en otro microscopio, concordancia con EVE Analytics | 0,661 (sin SD indicada) | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de segmentacion de imagenes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,6 GB y los checkpoints son float32; la inferencia 2D sobre tiles de 512x512 con una U-Net de nnU-Net suele requerir del orden de 2-4 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no se especifican en la model card. Cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente para inferencia 2D; el modelo tambien funciona en CPU segun el ejemplo oficial.
- Cabe en GPU de consumo: si, el ejemplo de la model card usa CPU (`device='cpu'`), y por tamano (repo de 0,6 GB) es compatible con GPUs de consumo como RTX 3060 o superiores, aunque no se confirma con datos de la fuente.
- Opciones de despliegue: `nnunetv2` (API `nnUNetPredictor` o script `nnUNetv2_predict`) con `nnunetv2==2.7.0` y PyTorch; los ficheros deben ubicarse en `nnUNet_results/Dataset529_HUVEC_MitoRI/nnUNetTrainer_100epochs__nnUNetPlans__2d/` para usar `nnUNetv2_predict`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia contextual, el propio modelo se compara indirectamente con el software comercial EVE Analytics (Dice 0,661 en iPSC de otro microscopio), y la familia nnU-Net v2 cuenta con configuraciones 2D, 3D y hibridas, pero no se han encontrado en la busqueda web especificaciones de alternativas directas para segmentacion label-free de mitocondrias en holotomografia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honglam9/mito-nnunet-huvec | no disponible | no aplica | Dice 0,836 en test no visto | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente en investigacion; no debe emplearse para decisiones clinicas, segun la propia model card.
- Entrenado con imagenes de un unico microscopio holotomografico y de un unico tipo celular (HUVEC); la generalizacion a otros microscopios o lineas celulares es limitada (Dice 0,661 en iPSC con EVE Analytics).
- Requiere el mismo preprocesado que en entrenamiento (Fiji: resta de fondo rolling-ball, unsharp mask, mejora de contraste) y entradas de 8 bits en escala de grises; desviaciones del preprocesado pueden degradar el rendimiento.
- Entrenado sobre tiles de 512x512; imagenes de otro tamano deben trocearse o redimensionarse con cuidado.
- Riesgo de falsos positivos y negativos en regiones con bajo contraste o ruido, comun en segmentacion de imagenes de RI; el recall medio es 0,864 pero con SD de 0,038.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un dataset pequeno (3 diapositivas en CV) puede haber sesgo hacia las condiciones de adquisicion de esas muestras.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card restringe el uso a investigacion, por lo que debe prevalecer la advertencia del autor.
- Los detalles de citacion no estan disponibles hasta la publicacion del articulo.
- El modelo no genera texto ni razonamiento; cualquier evaluacion con benchmarks de lenguaje no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/Honglam9/mito-nnunet-huvec
- nnU-Net v2 (repositorio y documentacion): no se incluye enlace en la informacion proporcionada
- Articulo asociado: pendiente de publicacion segun la model card (no disponible)
- Contacto de correspondencia: patrick.jurney@sjsu.edu
