# braindecode/ssvepdan-replicated-tsinghua

## Resumen

SSVEPDAN (replicated-tsinghua) es un checkpoint supervisado del modelo SSVEP-DAN (Cross-Domain Alignment Network para interfaces cerebro-computador basadas en SSVEP, presentado en IEEE TNSRE 2024), replicado y entrenado mediante NeuralBench sobre el conjunto Tsinghua de 40 clases SSVEP (Wang2017Benchmark). Lo publica la organizacion `braindecode` como parte de su catalogo de referencia para benchmarking reproducible de modelos de EEG. No es un modelo de lenguaje ni un modelo fundacional generativo, sino un clasificador de senales EEG diseñado para reconocer la frecuencia de estimulo visual a la que atiende un sujeto.

Con apenas 681.867 parametros totales, el modelo resuelve una tarea concreta: clasificar epocas de 4,0 s de senal EEG muestreada a 250 Hz entre 40 posibles estimulos parpadeantes, en regimen cross-subject (sin datos del sujeto en entrenamiento). Es relevante porque ofrece una linea base reproducible y verificable de SSVEPDAN bajo protocolo estandarizado de NeuralBench, con metricas publicadas por semilla y desviacion tipica, algo poco habitual en la literatura BCI. El rendimiento reportado en la semilla 34 es de 0,9631 de exactitud en test, aunque la media de tres semillas cae a 0,9343 ± 0,0319.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSVEP-DAN (red de alineamiento entre dominios para SSVEP, segun paper IEEE TNSRE 2024); detalles de capas no disponibles |
| Parametros totales | 681.867 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de senal: 4,0 s a 250 Hz, inicio en 0,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 2,73 MB); configuracion en `config.yaml` |

## Arquitectura y entrenamiento

SSVEP-DAN es una red de alineamiento entre dominios para interfaces cerebro-computador basadas en potenciales evocados visuales en regimen estacionario (SSVEP). El modelo se entrena con NeuralBench y `exca` usando una division cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2) sobre Tsinghua 40-class SSVEP (Wang2017Benchmark, tarea `ssvep`). La senal se muestrea a 250 Hz y se recorta con inicio en 0,5 s y duracion de 4,0 s. El entrenamiento parte de inicializacion aleatoria, sin cargar pesos preentrenados aguas arriba, durante un maximo de 80 epocas con early stopping por paciencia de 15 sobre `val/bal_acc`. Se publica la semilla 34, que fue el mejor checkpoint de una ejecucion de tres semillas (33, 34, 35) en `wave2b/ssvepdan_tsinghua`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o muestras de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. El paper de referencia (doi:10.1109/TNSRE.2024.3404432) describe el esquema de alineamiento entre dominios, pero sus resultados de tabla no se incluyen en la model card.

## Capacidades

- Clasificacion de senales EEG SSVEP en 40 clases de estimulo visual (dataset Tsinghua Wang2017Benchmark).
- Evaluacion cross-subject: el modelo esta pensado para sujetos no vistos durante el entrenamiento.
- Operacion sobre ventanas de 4,0 s con senal muestreada a 250 Hz.
- Metrica `auroc` de 0,9975 y `auprc` de 0,9828 en la semilla 34, utiles como senales de confianza para fusion de decisiones.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues; no es un modelo de lenguaje.
- No consta soporte de modo "thinking" (etiquetas think) ni de audio.

## Casos de uso

- Clasificacion offline de SSVEP para investigacion en BCI: sirve como linea base reproducible de SSVEP-DAN con protocolo NeuralBench, util para comparar nuevas arquitecturas bajo las mismas condiciones de division y preprocesado.
- Sistemas de deletreo o seleccion por parpadeo en laboratorio: el modelo puede mapear una ventana EEG de 4,0 s a uno de 40 objetivos, lo que corresponde a un teclado virtual SSVEP de 40 simbolos.
- Control asistivo de dispositivos en pacientes con movilidad reducida: con una exactitud media de 0,9343 entre semillas, es adecuado para prototipos academicos que requieran seleccion discreta de comandos.
- Validacion de pipelines de adquisicion EEG: al operar cross-subject, permite detectar degradaciones en la cadena de captura (electrodos, filtrado, frecuencia de muestreo) comparando metricas frente a las reportadas.
- Evaluacion de tecnicas de alineamiento de dominio: el checkpoint sirve como punto de partida congelado frente al que medir mejoras de fine-tuning o adaptacion personalizada por sujeto.
- Deteccion de atencion a estimulos parpadeantes en estudios cognitivos: la salida de 40 clases y sus probabilidades permiten analizar la respuesta del participante a cada frecuencia de estimulo.
- Referencia de catalogo en NeuralBench: integrable en benchmarks automatizados para rastrear el estado del arte del modelo SSVEPDAN a lo largo de versiones de `braindecode`.

## Benchmarks y rendimiento

| Metrica | Semilla publicada (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,9631 | 0,9343 ± 0,0319 |
| `test/bal_acc` | 0,9631 | 0,9343 ± 0,0319 |
| `test/f1_score_macro` | 0,9630 | 0,9343 ± 0,0317 |
| `test/f1_score_micro` | 0,9631 | 0,9343 ± 0,0319 |
| `test/auroc` | 0,9975 | 0,9964 ± 0,0021 |
| `test/auprc` | 0,9828 | 0,9712 ± 0,0171 |
| `test/loss` | 1,1903 | 1,1449 ± 0,0761 |
| `val/bal_acc` | 0,8256 | 0,8212 ± 0,0081 |

Los resultados de benchmark publicados en el paper (Tsinghua Benchmark SSVEP, 35 sujetos, 40 estimulos; Tsinghua Wearable SSVEP BCI, 102 sujetos, 12 estimulos, en condiciones Dry y Wet) no aparecen con valores numericos en la informacion disponible. La model card advierte que NeuralBench evalua bajo preprocesado estandarizado y divisiones cross-subject, por lo que no son comparables directamente con configuraciones within-subject del paper.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB. El checkpoint ocupa 2,73 MB con 681.867 parametros, por lo que la inferencia cabe con holgura en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderno es suficiente. Si se desea acelerar, cualquier GPU consumer de gama baja (por ejemplo GTX 1060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, incluso integradas.
- Opciones de despliegue: PyTorch / PyTorch Lightning (formato nativo del checkpoint). No consta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia por ventana deberia ser del orden de milisegundos en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SSVEPDAN (replicated-tsinghua, este) | 681.867 | Ventana 4,0 s a 250 Hz | `test/acc` 0,9631 (semilla 34); 0,9343 ± 0,0319 (3 semillas) | MIT | Hugging Face (`braindecode/ssvepdan-replicated-tsinghua`) |
| SSVEP-DAN original (paper IEEE TNSRE 2024) | no disponible | Tw=1,5 s en protocolo del paper | valores de tabla no disponibles en esta ficha | no disponible | no disponible |
| Otros modelos del catalogo NeuralBench `braindecode` | no disponible | no disponible | no disponible | MIT (los checkpoints publicados) | catalogo `braindecode` en Hugging Face |

La model card no identifica explicitamente modelos comparables adicionales. Las alternativas mas proximas son el SSVEP-DAN original del paper (entrenado con protocolo within-subject) y otros checkpoints de la misma suite NeuralBench, cuyos datos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o razonamiento simbolico. Su ambito es exclusivamente EEG SSVEP.
- Sesgos conocidos: no disponibles; por el protocolo cross-subject, el rendimiento puede degradarse en sujetos atipicos o con senal de baja calidad.
- Riesgo de alucinacion no aplica como tal, pero si hay riesgo de clasificaciones erroneas confiadas en sujetos fuera de distribucion, especialmente con senal de baja relacion senal-ruido.
- Alta varianza entre semillas: la desviacion tipica de 0,0319 en `test/acc` implica que la semilla 34 (0,9631) es notablemente superior a la media (0,9343). No debe asumirse el 0,9631 como rendimiento esperado en uso general.
- La model card advierte que resultados NeuralBench no son comparables con configuraciones within-subject del paper original (Tw=1,5 s).
- Restricciones de licencia: MIT, por lo que el uso comercial esta permitido con atribucion; no obstante, el uso en aplicaciones medicas o clinicas requiere validacion regulatoria adicional no cubierta por la licencia.
- Dependencias de version: el checkpoint se genero con commits concretos de `neuralbench`/`neuraltrain` (`a70d83f5...`) y `braindecode` (`7b062b84...`); incompatible con cambios mayores de la API.
- Tambien depende del preprocesado estandarizado de NeuralBench; variaciones en filtrado, referencia o frecuencia de muestreo pueden invalidar el rendimiento reportado.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/ssvepdan-replicated-tsinghua
- Issue/PR de referencia en `braindecode`: https://github.com/braindecode/braindecode/issues/2163
- Paper SSVEP-DAN: https://doi.org/10.1109/TNSRE.2024.3404432
- Run original de las semillas: `wave2b/ssvepdan_tsinghua` (no enlazado en la informacion proporcionada)
- Repositorios: `braindecode` (commit `7b062b84f0b71730967f36e7dde620da3a297d75`), `neuralbench`/`neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`)
