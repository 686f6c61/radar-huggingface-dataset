# mhjoana98/TRECARD_renal_histology_segmentation_unet

## Resumen

TRECARD Renal Histology Segmentation U-Net es una red neuronal convolucional de tipo U-Net disenada para la segmentacion semantica a nivel de pixel de tres tipos de lesion renal en imagenes de tejido de rinon de rata tenidas con hematoxilina-eosina (H&E): infiltrados inflamatorios focales, i-IFTA (fibrosis intersticial y atrofia tubular asociada a inflamacion) y dilatacion tubular, ademas de tejido no alterado. Lo desarrolla el grupo TRECARD (Translational Research on Renal and Cardiovascular Diseases) del Departamento de Fisiologia y Farmacologia de la Universidad de Salamanca / IBSAL.

El modelo resuelve un problema de cuantificacion histopatologica preclinica: la evaluacion manual de lesiones agudas y cronicas en la transicion de AKI a CKD es lenta y presenta alta variabilidad interobservador. La U-Net clasifica cada pixel de un parche de 512x512 en una de cuatro clases y, combinada con su pipeline de inferencia, reensambla las predicciones en un overlay de la laminina completa (WSI) y calcula el porcentaje de area ocupada por cada lesion.

Es relevante por su enfoque end-to-end sobre imagenes de laminas completas (whole-slide imaging) en un dominio muy especifico (patologia renal de roedores), con metricas publicadas en una revista revisada por pares (BioMedInformatics, 2026) y un tiempo medio de inferencia de 103,57 s por WSI en GPU. No es un modelo de lenguaje ni un modelo fundacional multimodal: es un segmentador convolucional de vision aplicado a patologia computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (red neuronal convolucional, encoder-decoder con conexiones skip) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada por parche de 512x512x3 |
| Tipos de cuantizacion | no disponible (pesos Keras; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de vision); la model card declara `en` para la documentacion |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.keras` (Keras v3), cargable con `keras.saving.load_model`; backend Torch recomendado |

## Arquitectura y entrenamiento

La arquitectura es una U-Net convolucional clasica para segmentacion semantica densa, con un encoder que reduce la resolucion espacial y un decoder que la recupera mediante operaciones de upsampling y conexiones skip que preservan detalle de alta frecuencia. La salida es un mapa de 512x512 con cuatro clases por pixel (0: infiltrados inflamatorios focales, 1: i-IFTA, 2: dilatacion tubular, 3: tejido no alterado). El modelo se distribuye como un unico fichero Keras de aproximadamente 0,4 GB de repositorio.

Los datos de entrenamiento son parches de imagenes H&E de rinon de rata procedentes de modelos de AKI inducida por isquemia-reperfusion, nefrotoxicidad por cisplatino o la combinacion de ambas. La model card no detalla el numero de parches, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, balanceo de clases o validacion cruzada; esa informacion se remite al manuscrito asociado. Tampoco se documentan fases de RLHF/DPO (no aplicables) ni innovaciones como atencion lineal o decodificacion especulativa. La innovacion principal es el pipeline de inferencia a nivel de WSI: teselado por parches, reensamblado espacial, generacion de overlay de color y cuantificacion automatica de areas por clase.

## Capacidades

- Segmentacion semantica a nivel de pixel en cuatro clases sobre parches H&E de 512x512 de rinon de rata.
- Deteccion y delimitacion de infiltrados inflamatorios focales.
- Deteccion y delimitacion de i-IFTA (fibrosis intersticial y atrofia tubular asociada a inflamacion).
- Deteccion y delimitacion de dilatacion tubular.
- Cuantificacion del porcentaje de area tisular ocupada por cada tipo de lesion a nivel de lamina completa, mediante el pipeline complementario.
- Generacion de overlays de color sobre la WSI para inspeccion visual por parte del patologo.
- Procesamiento por lotes de parches y reensamblado espacial de predicciones.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, texto, audio ni vision general; es exclusivamente un segmentador de imagenes histopatologicas.

## Casos de uso

- Cuantificacion automatizada de i-IFTA en estudios preclinicos de progresion AKI-CKD: el modelo segmenta el area fibrotica en cada WSI y el pipeline devuelve el porcentaje de area afectada, sustituyendo el conteo manual semi-cuantitativo por una medida continua y reproducible.
- Evaluacion de eficacia de farmacos nefroprotectores en modelos de rata: comparar el area de i-IFTA, infiltrado inflamatorio y dilatacion tubular entre grupos tratado y control con una metrica objetiva por animal y lamina.
- Analisis de nefrotoxicidad por cisplatino: cuantificar el dano tubular (dilatacion) y la respuesta inflamatoria focal en cortes H&E de animales expuestos, con inferencia de aproximadamente 104 s por WSI en GPU.
- Control de calidad y cribado de laminas: generar overlays de color que permitan al patologo localizar rapidamente las regiones lesionadas en lugar de revisar toda la lamina a baja resolucion.
- Armonizacion interobservador en estudios multicentricos: usar la salida del modelo como referencia cuantitativa comun cuando hay varios patologos anotando, dado que el manuscrito reporta una concordancia cercana a patologos expertos y superior a anotadores junior.
- Generacion de datasets etiquetados a gran escala: usar las predicciones como preanotacion para acelerar el etiquetado humano en nuevos estudios de patologia renal de roedores.
- Investigacion traslacional en patologia computacional: servir de base para experimentos de transferencia a otros tejidos o especies, siempre con reentrenamiento y validacion propios.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito asociado (BioMedInformatics, 2026):

| Metrica | Valor |
|---|---|
| Exactitud global (pixel-wise) | 88,26 % |
| Dice macro-promediado | 0,843 |
| Dice clase infiltrados focales | 0,727 |
| Dice clase i-IFTA | no disponible en la informacion proporcionada |
| Dice clase dilatacion tubular | no disponible en la informacion proporcionada |
| Dice clase tejido no alterado | 0,920 |
| Tiempo medio de inferencia por WSI (GPU) | 103,57 s |

La comparacion con patologos humanos se realizo sobre un subconjunto limitado de parches; el manuscrito indica tendencias de concordancia cercanas a expertos y superiores a anotadores junior, sin cifras desglosadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 0,4 GB, por lo que la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia por parches; el tiempo de 103,57 s por WSI se midio en hardware GPU no especificado en la model card.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; tambien es viable en CPU para volumenes pequenos, con mayor latencia.
- Opciones de despliegue: Keras 3 con backend Torch (recomendado en la model card), TensorFlow o JAX como backends alternativos; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM/TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 103,57 s por WSI de media en GPU segun el manuscrito; el throughput por parche no esta desglosado.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TRECARD Renal Histology U-Net | U-Net convolucional | Rinon de rata, H&E, 4 clases | no disponible | Parches 512x512x3 | CC-BY-4.0 | Hugging Face + GitHub |
| U-Net generica (Ronneberger et al., 2015) | U-Net convolucional | Segmentacion biomedica general | ~7,8 M (configuracion original) | Variable | Uso academico | Referencia bibliografica |
| Segmentadores fundacionales de patologia (p. ej. variantes tipo UNI/CellViT) | Transformers de vision preentrenados | Patologia humana general | Cientos de millones | Parches 224-256 px | Varía segun modelo | Hugging Face / repositorios propios |

No se dispone de una comparativa cuantitativa directa con otros modelos sobre el mismo dataset en la informacion proporcionada. La comparacion mas relevante del manuscrito es frente a anotadores humanos (expertos y junior), no frente a otros modelos.

## Limitaciones y advertencias

- No apto para uso clinico ni diagnostico en humanos: entrenado y validado exclusivamente en tejido de rata, sin validacion en biopsias humanas.
- Dominio restringido: solo tejido renal de rata tenido con H&E; no se garantiza su funcionamiento con otras teniciones, especies u organos.
- La comparacion con patologos se realizo sobre un subconjunto limitado de parches, lo que limita la solidez de las conclusiones de concordancia interobservador.
- Riesgo de falsos negativos en clases minoritarias: el Dice de infiltrados focales (0,727) es notablemente inferior al de tejido no alterado (0,920), lo que sugiere mayor dificultad en lesiones pequenas o difusas.
- No se documentan analisis de sesgo por lote, centro o condiciones de escaneo; la variabilidad en la preparacion de laminas puede afectar al rendimiento.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el uso previsto declarado es de apoyo a la investigacion preclinica; cualquier uso clinico queda fuera de las condiciones del autor.
- El pipeline de inferencia completo depende de codigo externo (GitHub) para teselado, reensamblado y cuantificacion; el modelo por si solo no produce medidas a nivel de WSI.
- No se especifican los parametros totales ni el numero de parches de entrenamiento en la model card, lo que dificulta estimar costes de reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhjoana98/TRECARD_renal_histology_segmentation_unet
- Codigo del pipeline de inferencia WSI: https://github.com/mhjoana98/TRECARD-Renal-Histology-Segmentation
- Grupo TRECARD: https://trecard.com/
- Manuscrito (BioMedInformatics, 2026): https://www.mdpi.com/2673-7426/6/5/84
- DOI del articulo: https://doi.org/10.3390/biomedinformatics6050084
