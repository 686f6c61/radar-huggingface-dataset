# Jahirrrr/KlaraCXR-Pneumothorax-v1

## Resumen

KlaraCXR-Pneumothorax-v1 es un modelo de vision por computador para triaje y localizacion de neumotorax en radiografias de torax, publicado por el usuario Jahirrrr como Research Preview. Se distribuye en formato ONNX Runtime y ejecuta inferencia completamente offline sobre CPU, sin dependencia de PyTorch ni llamadas de red salientes.

El modelo emplea una arquitectura Dual-Head U-Net con encoder `efficientnet_b2` y un unico fichero de 36,35 MiB que produce simultaneamente una probabilidad a nivel de imagen y una mascara de segmentacion de 512x512 pixeles. Se entreno de forma progresiva (de 256x256 a 512x512) sobre el split de entrenamiento de SIIM-ACR Pneumothorax.

Su relevancia radica en que demuestra que una tarea medica de segmentacion y clasificacion puede desplegarse en entornos con recursos muy limitados (CPU estandar, menos de un segundo por inferencia) manteniendo metricas competitivas: ROC-AUC de 0,9597 en el conjunto de test oficial de SIIM-ACR. No obstante, el propio autor advierte de que no es un dispositivo medico registrado y que su uso queda restringido a investigacion, educacion y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Head U-Net con encoder EfficientNet-B2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (36,35 MiB) |
| Entrada | Radiografia de torax, resolucion de trabajo 512x512 |
| Salida | Probabilidad de imagen + mascara de segmentacion 512x512 |
| Runtime | ONNX Runtime, inferencia en CPU |
| Dataset de entrenamiento | vbookshelf/pneumothorax-chest-xray-images-and-masks (SIIM-ACR) |

## Arquitectura y entrenamiento

El modelo es una U-Net con dos cabezas de salida compartiendo el encoder EfficientNet-B2. Una cabeza produce la clasificacion a nivel de imagen (probabilidad de neumotorax) y la otra genera la mascara de segmentacion a 512x512. El entrenamiento fue progresivo, comenzando a 256x256 y escalando hasta 512x512. Se uso el split de entrenamiento de SIIM-ACR y se evaluo con test-time augmentation de doble flip horizontal y un umbral triple ajustado en validacion (`T_cls=0.65`, `T_pix=0.55`, `min_area=250px`).

No se especifican en la informacion disponible el numero de parametros, el volumen de tokens o imagenes de entrenamiento, ni si se aplicaron tecnicas de aumento de datos concretas o regularizacion adicional. La evaluacion incluye intervalos de confianza al 95% calculados mediante 1.000 remuestreos bootstrap, lo que aporta rigor estadistico a las metricas reportadas.

## Capacidades

- Clasificacion binaria a nivel de imagen: probabilidad de presencia de neumotorax.
- Segmentacion de pixeles: mascara 512x512 de la region afectada.
- Triaje con umbral triple ajustable (clasificacion, pixel y area minima).
- Inferencia offline en CPU en menos de un segundo por imagen.
- Sin dependencia de PyTorch: solo ONNX Runtime.
- Ejecucion sin llamadas de red salientes.
- Evaluacion con test-time augmentation (doble flip horizontal).
- Robustez verificada frente a perturbaciones de campo: exposicion, rotacion, compresion JPEG y ruido gaussiano.

## Casos de uso

- Triaje automatizado en entornos con hardware limitado: el modelo puede ejecutarse en CPU estandar y generar una probabilidad de neumotorax en menos de un segundo, lo que permite priorizar estudios en servicios de radiologia con infraestructura modesta.
- Prototipado de software clinico: al ser un fichero ONNX de 36 MiB sin dependencia de PyTorch, se integra facilmente en pipelines de desarrollo para validar la logica de un producto antes de invertir en modelos mayores.
- Investigacion en segmentacion medica: sirve como linea base reproducible sobre SIIM-ACR para comparar tecnicas de segmentacion o de calibracion.
- Validacion local prospectiva: el modelo se presta a estudios de reentrenamiento o fine-tuning en hospitales que quieran evaluar su comportamiento sobre su propia distribucion de imagenes.
- Educacion y formacion: util para demostrar conceptos de U-Net, clasificacion con umbral triple y evaluacion con intervalos bootstrap en cursos de vision medica.
- Sistemas de segunda opinion offline: en entornos sin conectividad, el modelo puede ofrecer una senal adicional al radiologo, siempre que se trate como apoyo y no como diagnostico autonomo.
- Auditoria de robustez: los tests de perturbacion reportados permiten usar el modelo como referencia para estudiar degradacion bajo ruido, rotacion o compresion.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al conjunto de test oficial de SIIM-ACR (n=1.372: 290 positivos, 1.082 negativos, prevalencia 21,1%) y a tests de perturbacion y auditoria externa, tal como se reportan en la model card.

| Metrica | Resultado |
|---|---|
| ROC-AUC a nivel de imagen (IC 95%) | 0,9597 [0,9484, 0,9698] |
| PR-AUC a nivel de imagen | 0,8744 |
| Brier Score / ECE 10 bins | 0,0729 / 0,0486 |
| Especificidad a 90% sensibilidad | 88,4% [84,4%, 91,1%] |
| Sensibilidad a 90% especificidad | 87,2% |
| Dice global / Dice solo positivos | 0,8436 / 0,4841 |
| Sensibilidad por tamano (pequeno / moderado / grande) | 76,9% / 87,1% / 100,0% |

Test de perturbacion (SIIM-ACR estratificado, n=400: 150 positivos, 250 negativos):

| Perturbacion | ROC-AUC | Pos-Only Dice |
|---|---|---|
| Baseline limpio | 0,9530 | 0,4772 |
| Exposicion (+/-25%) | 0,9522 (-0,0008) | no disponible |
| Rotacion (+10 grados) | 0,9518 (-0,0012) | no disponible |
| JPEG Q=50 | 0,9476 (-0,0054) | no disponible |
| JPEG Q=30 | 0,9401 (-0,0129) | no disponible |
| Ruido gaussiano sigma=12 | 0,8102 (-0,1428) | 0,0104 |

Auditoria externa zero-shot sobre CheXpert Stanford Frontal (n=1.600 pacientes unicos): la model card menciona ROC-AUC en 4 cuadrantes, pero el valor numerico no esta disponible en la informacion proporcionada.

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU estandar en menos de un segundo por imagen, segun el autor.
- VRAM estimada: no aplica en modo CPU; en GPU el fichero ONNX de 36,35 MiB ocupa una fraccion minima de memoria (no se especifica el pico de activaciones).
- GPU recomendadas: no disponible; al ser un modelo pequeno en ONNX, cualquier GPU consumer reciente (RTX 3060 o superior) puede ejecutarlo con holgura, aunque no hay datos oficiales de latencia en GPU.
- Cabe en GPU consumer: si, por tamano del fichero (36,35 MiB) y arquitectura EfficientNet-B2.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: menos de un segundo por imagen en CPU segun el autor; no se reportan cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de segmentacion de neumotorax en radiografia de torax (por ejemplo, variantes de U-Net o modelos de la literatura SIIM-ACR) con los que contrastar parametros, contexto, rendimiento o licencia. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- No es un dispositivo medico registrado (ni FDA, ni CE, ni Kemenkes RI NIE): no debe usarse para diagnostico clinico autonomo ni para gestion de pacientes en urgencias.
- Uso restringido a investigacion, educacion y prototipado segun la model card; cualquier uso clinico requiere validacion prospectiva local y aprobacion regulatoria.
- El Dice solo en positivos es bajo (0,4841), lo que indica que la localizacion precisa de la region afectada es limitada en comparacion con la clasificacion a nivel de imagen.
- Sensibilidad reducida en neumotorax de tamano pequeno (76,9%) frente a moderado (87,1%) y grande (100,0%).
- Degradacion notable bajo ruido gaussiano: ROC-AUC cae a 0,8102 y el Dice en positivos a 0,0104 con sigma=12.
- Calibracion dependiente del dominio: los valores de Brier y ECE son in-domain (SIIM-ACR); la auditoria externa en CheXpert no tiene valores numericos disponibles en la informacion, lo que impide confirmar la generalizacion.
- Licencia Apache 2.0: permite uso comercial, pero la advertencia de Research Preview prevalece para cualquier contexto clinico.
- No se especifican sesgos por subpoblacion (edad, sexo, origen etnico) ni composicion demografica del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/KlaraCXR-Pneumothorax-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/vbookshelf/pneumothorax-chest-xray-images-and-masks
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
