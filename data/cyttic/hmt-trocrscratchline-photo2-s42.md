# cyttic/hmt-trocrscratchline-photo2-s42

## Resumen
`cyttic/hmt-trocrscratchline-photo2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) entrenado desde cero con arquitectura TrOCR y decodificacion CTC. Lo desarrolla el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`, en el que se comparan distintas tecnicas de aumento (en este caso la variante `photo2`) con la semilla 42 sobre un conjunto de datos llamado `cyttic/hhd-optionb-split`.

El modelo esta especializado en hebreo (`he`) y su tarea concreta es transcribir lineas de texto manuscrito a caracteres y palabras. Con aproximadamente 22,4 millones de parametros y un repositorio de 0,1 GB en formato safetensors, es un modelo pequeno y ligero, pensado para investigacion academica y experimentos controlados mas que para despliegue comercial.

Su relevancia actual es limitada pero clara dentro de su nicho: sirve como punto de referencia reproducible (semilla fija, configuracion documentada) para medir el efecto del aumento de datos en HTR de hebreo. Los resultados publicados en la model card son modestos: CER de 0,3831 y WER de 0,9622 sobre el conjunto de test HHD Option-B, lo que indica un rendimiento bajo en terminos absolutos y sugiere que el modelo debe tratarse como una linea base experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (vision encoder + decoder Transformer) con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue el esquema TrOCR entrenado desde cero (`trocrscratchline`), es decir, sin inicializar desde un checkpoint preentrenado de vision o lenguaje. Combina un encoder de vision con un decoder de secuencia y utiliza decodificacion CTC (`ctc`), segun las etiquetas declaradas en el Hub y en la model card. Con 22,4 millones de parametros, la configuracion es pequena en comparacion con los TrOCR estandar publicados por Microsoft, lo que es coherente con un entrenamiento desde cero sobre un conjunto de datos reducido y con orientacion experimental.

El entrenamiento se realizo sobre la particion de train de `cyttic/hhd-optionb-split` excluyendo los escritores que forman parte del conjunto de desarrollo (`train minus the dev writers`), una practica habitual en HTR para evitar fuga de informacion por escritor. Se aplico el aumento de datos `photo2` y la semilla 42, dentro del estudio `htr-metrics-transfer`. La evaluacion se hizo con decodificacion greedy y sin modelo de lenguaje (`greedy decoding, no LM`) sobre el test HHD Option-B. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (poco habituales en HTR).

## Capacidades
- Reconocimiento de texto manuscrito linea a linea en hebreo.
- Transcripcion a nivel de caracter y de palabra, con metricas CER y WER reportadas.
- Decodificacion CTC greedy sin modelo de lenguaje auxiliar.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingue: el unico idioma declarado es `he`.
- No se documentan capacidades de vision general, audio, modo de razonamiento ni generacion de texto libre.

## Casos de uso
- Linea base reproducible para investigacion en HTR: el modelo fija arquitectura (`trocrscratchline`), aumento (`photo2`) y semilla (42), lo que permite replicar el experimento y comparar variantes de aumento de datos bajo las mismas condiciones.
- Estudio de transferencia de metricas (`htr-metrics-transfer`): sirve para analizar como se transfieren CER y WER entre configuraciones de aumento y conjuntos de escritores distintos.
- Evaluacion de decodificacion sin LM: al haberse medido con decodificacion greedy y sin modelo de lenguaje, es util como referencia para cuantificar cuanto aporta un LM externo en hebreo manuscrito.
- Segmentacion de lineas manuscritas en hebreo: puede integrarse en un pipeline previo de deteccion de lineas para probar el modulo de reconocimiento de forma aislada.
- Pruebas de robustez frente a variaciones fotograficas: la variante `photo2` permite estudiar el impacto de perturbaciones de tipo fotografico en la transcripcion.
- Prototipado academico de bajo coste: con 22,4 millones de parametros y 0,1 GB de pesos, se puede cargar en equipos modestos para experimentos docentes o de validacion de pipelines HTR.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los del test HHD Option-B con decodificacion greedy y sin LM:

| Metrica | Valor |
|---|---|
| CER | 0,3831 |
| WER | 0,9622 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 22,4 millones de parametros en safetensors (0,1 GB de repositorio) la huella es muy reducida y cabe en GPUs consumer de gama baja.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, por el tamano del modelo; no se documentan requisitos minimos oficiales.
- Opciones de despliegue: no se documentan; al estar en safetensors, seria compatible con frameworks de inferencia estandar de Transformers, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, los TrOCR preentrenados de Microsoft son de mayor tamano y estan orientados a ingles y otros idiomas latinos, pero no se dispone de cifras verificables para comparar en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchline-photo2-s42 | 22.421.004 | No disponible | CER 0,3831 / WER 0,9622 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Rendimiento bajo en terminos absolutos: CER de 0,3831 y WER de 0,9622 indican que una proporcion muy alta de palabras se transcribe de forma incorrecta; no es adecuado para produccion sin mejoras sustanciales.
- Evaluacion limitada: solo se reporta un conjunto de test (HHD Option-B) y en modo greedy sin LM; no hay validacion cruzada ni resultados en otros dominios.
- Sesgos conocidos: no documentados; al entrenarse sobre un conjunto restringido de escritores, es probable que generalice mal a escritores no vistos, aunque el autor excluyo los escritores de desarrollo del train.
- Riesgo de alucinacion: en HTR con CTC y sin LM el riesgo se manifiesta como sustituciones y omisiones de caracteres, no como texto inventado de forma fluida; aun asi, las metricas muestran alta tasa de error.
- Limitacion de idioma: unicamente hebreo (`he`); no se declara soporte de otros idiomas.
- Restriccion de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, ademas de atribucion; esto limita su uso en productos o servicios comerciales.
- Caveat de produccion: el modelo esta concebido como experimento de investigacion (estudio de aumento de datos con semilla fija); no hay garantias de mantenimiento, soporte ni documentacion de despliegue.
- No se documenta longitud de contexto, cuantizaciones soportadas ni requisitos de hardware oficiales, lo que dificulta planificar su integracion.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-photo2-s42
- Conjunto de datos referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- Archivo de resultados citado en la model card: `results.json` (incluido en el repositorio del modelo)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
