# askarikzm/raman-swin-t-healthy-vs-disease

## Resumen

`askarikzm/raman-swin-t-healthy-vs-disease` es un prototipo de investigacion que implementa un clasificador binario (sano frente a enfermedad) sobre espectros Raman. Cada espectro unidimensional de 512 puntos se transforma en un escalograma Morlet CWT de 224×224×3 y se clasifica con una Swin-T de torchvision, inicializada con pesos de ImageNet y adaptada primero con datos publicos y despues con datos propios del autor. El modelo lo desarrolla el usuario de Hugging Face `askarikzm` como parte de un trabajo academico de deep learning.

El interes del modelo es metodologico: demuestra una cadena completa de preprocesado espectroscopico (Savitzky-Golay, linea base arPLS, SNV), conversion a imagen mediante transformada wavelet continua y clasificacion con un transformer visual. No obstante, el propio autor lo etiqueta explicitamente como prototipo de investigacion y advierte de que no es un dispositivo medico ni debe usarse para diagnostico.

La relevancia practica es limitada por el tamano de la evaluacion (18 espectros retenidos) y por la ausencia de identificadores de paciente en los datos propios, lo que impide descartar fuga de informacion entre entrenamiento y prueba. Se trata, por tanto, de una referencia reproducible para investigacion en espectroscopia asistida por vision por computador, no de un componente listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer Tiny (Swin-T, torchvision), con backbone adaptado a entrada de 3 canales 224×224 |
| Parametros totales | no disponible (Swin-T estandar ronda los 28 M, cifra no confirmada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de espectro en rejilla de 512 puntos (500-1598 cm⁻¹) convertida a escalograma 224×224×3 |
| Tipos de cuantizacion | no disponible; pesos distribuidos como state dict de PyTorch en precision original |
| Idiomas soportados | no aplica (clasificacion de espectros, no procesamiento de lenguaje) |
| Licencia | other (el autor indica que las licencias de los datasets publicos de preentrenamiento deben verificarse en las fuentes) |
| Formato de pesos | `.pt` (state dict de PyTorch); incluye `common.py` con utilidades de carga y preprocesado |

## Arquitectura y entrenamiento

La arquitectura es una Swin-T de torchvision con pesos iniciales de ImageNet. El pipeline transforma cada espectro Raman preprocesado en una imagen mediante una transformada wavelet continua Morlet (`common.scalogram`), que despues se normaliza con `common.to_input` para producir la entrada 224×224×3 del transformer. El modelo se entrena en dos etapas: primero un preentrenamiento sobre cinco datasets publicos de espectroscopia Raman (tres de ellos procedentes de un mismo laboratorio) y despues un ajuste fino sobre los datos del autor, con el conjunto de entrenamiento balanceado mediante SVM-SMOTE. La seleccion del modelo final se hizo por validacion cruzada de 5 pliegues sobre los datos de entrenamiento.

El ajuste final reportado corresponde a un backbone congelado con la cabeza reentrenada. La model card no detalla el numero de tokens ni la composicion exacta de los datasets, ni indica si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion tecnica principal es el uso de una representacion tiempo-frecuencia (escalograma CWT) para alimentar un transformer visual preentrenado en imagenes naturales, aprovechando el transfer learning desde ImageNet hacia senales espectroscopicas.

## Capacidades

- Clasificacion binaria de espectros Raman en dos clases: 0 = sano, 1 = enfermedad.
- Preprocesado integrado en el codigo auxiliar: filtro Savitzky-Golay (ventana 11, orden 3), correccion de linea base arPLS (λ = 1e5) y normalizacion SNV.
- Conversion de espectro 1D a escalograma Morlet CWT de 224×224×3.
- Salida de logits para las dos clases y utilidad `predict_proba` para obtener probabilidad de enfermedad.
- Transfer learning desde pesos de ImageNet y desde un preentrenamiento en datos Raman publicos (checkpoint intermedio `swin_t_public_pretrained.pt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No procesa texto, audio ni imagenes naturales; su unica modalidad de entrada es el espectro Raman preprocesado.

## Casos de uso

- Investigacion academica en espectroscopia Raman: el modelo sirve como referencia reproducible para comparar pipelines de preprocesado y representaciones tiempo-frecuencia frente a clasificadores 1D clasicos.
- Prueba de concepto de transfer learning desde vision: permite evaluar si un backbone Swin-T preentrenado en ImageNet aporta ventaja sobre CNN 1D en senales espectroscopicas, con el codigo auxiliar ya provisto.
- Docencia y formacion: el repositorio incluye `common.py` con todo el pipeline, util para ilustrar el flujo completo de preprocesado, CWT y clasificacion en un curso de deep learning aplicado.
- Base para reentrenamiento con datos propios: el checkpoint `swin_t_public_pretrained.pt` puede usarse como punto de partida para ajustar el modelo a nuevos conjuntos de espectros, siempre que se respeten las licencias de los datos originales.
- Experimentacion con balanceo de clases: la configuracion SVM-SMOTE documentada sirve de plantilla para conjuntos desbalanceados tipicos en estudios clinicos pequenos.
- Analisis de sensibilidad a la incertidumbre: dado el reducido conjunto de evaluacion, el modelo es util para estudiar como se propagan intervalos de confianza amplios en clasificadores medicos experimentales.
- Prototipado de herramientas de apoyo a la investigacion (nunca diagnostico): integrable en cuadernos de analisis para explorar correlaciones entre espectros y etiquetas en estudios piloto.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Preentrenamiento con datos publicos (test agrupado por paciente, 1190 espectros) | Exactitud | 0,755 |
| Preentrenamiento con datos publicos (test agrupado por paciente, 1190 espectros) | ROC-AUC | 0,840 |
| Datos propios, seleccion por validacion cruzada (Swin-T + SVM-SMOTE) | Exactitud balanceada | 0,67 ± 0,17 |
| Datos propios, comparacion entre cinco modelos | RM-ANOVA / Friedman | p = 0,40 / p = 0,54 (sin diferencias significativas) |
| Modelo final ajustado (backbone congelado + cabeza) sobre 18 espectros retenidos | Exactitud | 0,833 (IC 95 % aproximado 0,59-0,96) |
| Modelo final ajustado sobre 18 espectros retenidos | ROC-AUC | 0,83 |
| Modelo final ajustado sobre 18 espectros retenidos | Sensibilidad | 0,85 |
| Modelo final ajustado sobre 18 espectros retenidos | Especificidad | 0,80 |
| Linea base trivial (predecir siempre "enfermedad") sobre el mismo conjunto | Exactitud | 0,72 |

En el preentrenamiento publico, el mejor modelo fue ResNet50 con exactitud 0,805, por encima de la Swin-T reportada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para Swin-T con entrada 224×224×3; en la practica, cualquier GPU con 4 GB o mas es suficiente.
- GPU recomendadas: no requiere GPU de datacenter; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia por lotes de espectros.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) y en CPU para volumenes moderados.
- Opciones de despliegue: PyTorch nativo con el codigo `common.py` provisto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de una Swin-T con entrada de 224×224, el coste por muestra es bajo y dominado por el calculo del escalograma CWT.
- Dependencias declaradas: `torch`, `torchvision`, `numpy`, `scipy`, `pybaselines`, `joblib`, `matplotlib`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| askarikzm/raman-swin-t-healthy-vs-disease | no disponible (Swin-T) | Espectro de 512 puntos convertido a 224×224×3 | Exactitud 0,833 en 18 espectros; ROC-AUC 0,83 | other (a verificar) | Hugging Face, 0 descargas |
| ResNet50 del mismo estudio (referencia interna) | no disponible | Misma representacion de espectro | Exactitud 0,805 en test publico agrupado por paciente | no disponible | Solo referenciado en la model card |
| Otros clasificadores Raman publicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas externas de la misma categoria (clasificadores de espectros Raman); la unica comparacion documentada es interna al estudio del autor.

## Limitaciones y advertencias

- Conjunto de evaluacion muy reducido: 18 espectros retenidos, de los cuales solo 5 son sanos, lo que produce intervalos de confianza muy amplios (aproximadamente 0,59-0,96).
- Los datos propios carecen de identificadores de paciente, por lo que espectros replicados de una misma persona podrian estar simultaneamente en entrenamiento y prueba; el autor no pudo comprobarlo.
- La exactitud del modelo final (0,833) apenas supera la linea base trivial de predecir siempre "enfermedad" (0,72) dado el desbalance del conjunto de prueba.
- Las diferencias entre los cinco modelos comparados no fueron estadisticamente significativas (p = 0,40 y p = 0,54), por lo que la eleccion de Swin-T no esta respaldada por evidencia solida.
- Las etiquetas publicas de "sano" son heterogeneas (saliva, SERS en suero, tejido hepatico adyacente), lo que introduce ruido en el preentrenamiento.
- El nombre concreto de la enfermedad no se especifica en la model card.
- La licencia es `other` y las licencias de los cinco datasets publicos de preentrenamiento no estan declaradas en los metadatos del paquete `raman-data`; deben verificarse en las fuentes originales antes de cualquier uso o publicacion.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos: con sensibilidad 0,85 y especificidad 0,80 en una muestra minima, la generalizacion a poblaciones reales es desconocida.
- No es un dispositivo medico y no debe usarse para diagnostico clinico bajo ninguna circunstancia.
- Sin soporte multilingue ni de texto; cualquier uso fuera de la clasificacion de espectros Raman con el preprocesado exacto especificado invalidaria los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/askarikzm/raman-swin-t-healthy-vs-disease
- Codigo del autor: https://github.com/askarikzm/Assigemnent_deepLearning
- Bertazioli et al. 2024: https://doi.org/10.1016/j.compbiomed.2024.108028
- Xue et al. 2025 (ComFilE): https://doi.org/10.1038/s42256-025-01027-5
- Huang et al. 2023: https://doi.org/10.1038/s41467-022-35696-2
