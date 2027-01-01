# boom-astro/skydiffClassifiers

## Resumen

skydiffClassifiers es una familia de clasificadores de imagenes para astronomia de dominio temporal, desarrollada por el proyecto boom-astro. Su funcion es determinar que tipo de fuente transitoria genera una alerta astronomica a partir de tres recortes (cutouts) de imagen: ciencia, referencia y diferencia, clasificandola en una de cinco categorias: bogus, star, hosted, nuclear u orphan.

El modelo se construye sobre un ConvNeXt pico (Zoobot, Walmsley et al. 2023), preentrenado con etiquetas de voluntarios de Galaxy Zoo, y se exporta a ONNX para inferencia ligera. La version publicada el 1 de enero de 2027 corresponde a ZTF (Zwicky Transient Facility) con pesos v1.0.0, entrenada con 276.000 alertas publicas de 12 noches y supernovas de Fritz, y evaluada sobre 26.319 alertas reales y 6.002 alertas bogus de una noche no vista.

Es relevante porque reduce drasticamente la tasa de falsos positivos en pipelines de alertas astronomicas (del 12,1% al 1,2% de bogus aceptados manteniendo el 99% de los reales, frente a drb y acai), usando solo los cutouts, sin depender de magnitudes ni catalogos, y con un coste de inferencia de 22 ms por alerta en un solo nucleo. El proyecto tiene previsto publicar pesos para Roman, JWST y DECam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt pico (red convolucional), inicializada desde Zoobot (mwalmsley/zoobot-encoder-convnext_pico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 3 x 63 x 63) |
| Tipos de cuantizacion | modelo exportado a ONNX; el tag indica base_model:quantized, sin detalle de precision en la model card |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (ztf/skydiff_ztf-v1.0.0.onnx); archivo .json asociado con umbrales y resultados de test |

## Arquitectura y entrenamiento

La red es un ConvNeXt pico con pesos iniciales de Zoobot, encoder entrenado con etiquetas de voluntarios de Galaxy Zoo (Walmsley et al. 2023). Recibe un tensor float32 de forma (alerts, 3, 63, 63) con los canales ordenados como ciencia, referencia y diferencia; la fuente es positiva en la diferencia. El modelo es invariante a fondo y escala, y acepta pixeles faltantes como NaN o 0, lo que permite alimentarlo directamente con los cutouts que BOOM prepara para BTSbot.

Para ZTF v1.0.0 se usaron 276.000 alertas publicas de 12 noches y supernovas de Fritz. La evaluacion se realizo sobre 26.319 alertas reales y 6.002 bogus de una noche no vista, con etiquetas independientes de cualquier score. El entrenamiento completo de ZTF requiere 6 minutos en una GPU y depende de torch, timm, onnx, onnxruntime, pandas, pyarrow y scikit-learn. El codigo de entrenamiento, exportacion y verificacion esta en el repositorio (training/train.py, training/export.py, training/check.py), con scripts de datos para ZTF y para los paquetes de skydiff.

## Capacidades

- Clasificacion de alertas astronomicas en cinco clases: bogus, star, hosted, nuclear y orphan.
- Inferencia a partir unicamente de los cutouts de diferencia de imagen (sin magnitudes, historial ni catalogos).
- Robusta a variaciones de fondo y escala, y a pixeles ausentes (NaN o 0).
- Compatible con las imagenes sustraidas por skydiff y con los cutouts de BOOM para BTSbot.
- Funciona tambien sobre stacks: con un unico umbral de 0,86 conserva el 86-88% de fuentes plantadas en imagenes individuales y stacks de una noche, y el 93% en stacks de dos semanas.
- Inferencia ligera: 22 ms por alerta en un nucleo.
- Score real/bogus derivado como 1 menos la probabilidad de la clase bogus.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, tool calling, razonamiento multi-paso ni multilingues.

## Casos de uso

- Filtrado de alertas en pipelines de encuestas: integrar el ONNX en el flujo de BOOM para descartar alertas bogus antes de la revision humana, reduciendo la tasa de falsos positivos del 12,1% (drb) al 1,2% manteniendo el 99% de las alertas reales.
- Clasificacion de candidatos a supernova: usar la clase hosted o nuclear para priorizar alertas asociadas a galaxias anfitrionas en campanas de seguimiento espectroscopico.
- Triaje de alertas de ZTF publicas: aplicar umbrales del archivo .json adjunto para segmentar alertas reales frente a artefactos de sustraccion en noches de alta cadencia.
- Validacion de sustracciones de skydiff: correr el modelo sobre paquetes de skydiff con fuentes plantadas para medir el rendimiento del pipeline de diferencias (deteccion del 86-93% de fuentes inyectadas segun el caso).
- Deteccion de fuentes transitorias en stacks: aplicar el umbral de 0,86 sobre stacks de una noche o de dos semanas para separar senales reales de artefactos.
- Clasificacion de alertas sin metadatos: emplear el modelo cuando no se dispone de magnitudes ni historial del objeto, ya que solo requiere los tres cutouts.
- Base para transferencia a nuevas encuestas: reentrenar o afinar los pesos con el script de entrenamiento para encuestas como Roman, JWST o DECam, reutilizando la misma arquitectura.

## Benchmarks y rendimiento

Tasa de alertas bogus que pasan cuando se conserva una determinada proporcion de alertas reales (conjunto de test de ZTF v1.0.0):

| Bogus que pasan al conservar | 99% de reales | 98% de reales | 95% de reales |
|---|---|---|---|
| drb | 12,1% | 8,1% | 4,9% |
| acai | 6,6% | 3,7% | 2,0% |
| este modelo | 1,2% | 0,8% | 0,5% |

Precision por clase correcta:

| Clase | bogus | star | hosted | nuclear | orphan |
|---|---|---|---|---|---|
| acai | 96,5% | 97,0% | 86,5% | 90,0% | 98,0% |
| este modelo | 98,7% | 97,5% | 90,8% | 84,9% | 98,5% |

Nota: acai utiliza ademas 25 numeros del paquete de alerta; drb y este modelo usan solo los cutouts. En stacks de imagenes sustraidas por skydiff, con umbral 0,86, se conserva el 86-88% de fuentes plantadas en imagenes individuales y stacks de una noche, el 93% en stacks de dos semanas, y los falsos positivos caen de aproximadamente 10 a menos de 1 por imagen.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamano de entrada (3 x 63 x 63) y la arquitectura ConvNeXt pico, la inferencia es viable en CPU.
- GPU recomendadas: no especificadas; el entrenamiento de ZTF requiere 6 minutos en una GPU y depende de torch y timm.
- Cabida en GPU de consumo: no disponible de forma explicita, pero el coste de inferencia (22 ms por alerta en un nucleo) y el formato ONNX indican que no requiere GPU.
- Opciones de despliegue: ONNX Runtime (ejemplo incluido en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 22 ms por alerta en un solo nucleo (CPU).

## Comparativa con modelos similares

| Modelo | Entradas | Precision bogus | Precision nuclear | Contexto de evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skydiffClassifiers (ZTF v1.0.0) | Solo cutouts | 98,7% | 84,9% | 26.319 reales + 6.002 bogus, noche no vista | Apache 2.0 | ONNX en Hugging Face |
| acai | Cutouts + 25 numeros del paquete | 96,5% | 90,0% | Mismo conjunto de test | no disponible en esta ficha | Repositorio dmitryduev/acai |
| drb (ZTF) | Solo cutouts | no disponible por clase | no disponible por clase | Tasa de bogus 12,1% al 99% de reales | no disponible en esta ficha | Score integrado en alertas ZTF |

acai es superior en fuentes nucleares (90,0% frente a 84,9%) y utiliza informacion adicional del paquete de alerta; skydiffClassifiers es superior en bogus (98,7% frente a 96,5%), star (97,5% frente a 97,0%), hosted (90,8% frente a 86,5%) y orphan (98,5% frente a 98,0%), y solo necesita los cutouts.

## Limitaciones y advertencias

- acai sigue siendo mejor en fuentes nucleares: este modelo clasifica mas fuentes nucleares como estrellas o fuentes con anfitrion.
- Seis de cada diez alertas reales del test corresponden a asteroides conocidos, y casi todos los orphan tambien; los bogus son alertas que ninguna otra imagen de la noche confirma. El rendimiento fuera de esa distribucion no esta medido.
- El modelo solo ve los cutouts; no incorpora magnitudes, historial ni catalogos, lo que puede limitar la clasificacion de ciertos transitorios.
- Los pesos publicados solo cubren ZTF (v1.0.0); Roman, JWST y DECam estan planificados pero no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en clases poco representadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Zoobot) y de los datos de entrenamiento (alertas publicas de ZTF y etiquetas de Galaxy Zoo).
- El modelo no proporciona score real/bogus directo: debe calcularse como 1 menos la probabilidad de bogus.
- Los umbrales operativos estan en el archivo .json asociado; no deben asumirse constantes entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/boom-astro/skydiffClassifiers
- Repositorio BOOM: https://github.com/boom-astro/boom
- Repositorio skydiff: https://github.com/boom-astro/skydiff
- Repositorio Zoobot: https://github.com/mwalmsley/zoobot
- Repositorio acai: https://github.com/dmitryduev/acai
- Modelo base: https://huggingface.co/mwalmsley/zoobot-encoder-convnext_pico
