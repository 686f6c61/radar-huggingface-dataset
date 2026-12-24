# cyttic/hmt-trocrscratchreg-stroke3-s42

## Resumen

`cyttic/hmt-trocrscratchreg-stroke3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) entrenado por el autor `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. El modelo se basa en la arquitectura TrOCR con regularizacion por "scratch" y se ha entrenado especificamente sobre un conjunto de datos de manuscrito hebreo (`cyttic/hhd-optionb-split`), aplicando una estrategia de aumento llamada `stroke3` con semilla 42.

Con 22,4 millones de parametros, el modelo emplea un esquema de decodificacion CTC (Connectionist Temporal Classification) y esta orientado a la transcripcion de lineas de texto manuscrito en hebreo. Su relevancia actual es limitada fuera del ambito de investigacion: se trata de un artefacto experimental de un estudio comparativo de tecnicas de aumento de datos, con metricas publicadas de CER 0,4929 y WER 1,0734 sobre el conjunto de test HHD Option-B, lo que indica un rendimiento modesto y un margen amplio de mejora.

El modelo se distribuye en formato safetensors, con un tamano de repositorio de aproximadamente 0,1 GB, bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer) con decodificacion CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia arquitectonica TrOCR, un transformer encoder-decoder disenado para reconocimiento optico de caracteres, en este caso adaptado a escritura manuscrita (HTR). La cabeza de decodificacion utiliza CTC, un mecanismo que permite alinear secuencias de entrada y salida sin necesidad de segmentacion previa a nivel de caracter, adecuado para transcripcion de lineas manuscritas.

El entrenamiento se realizo sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo, y aplicando una estrategia de aumento de datos denominada `stroke3` con semilla 42. El modelo forma parte de un estudio comparativo de tecnicas de aumento (`htr-metrics-transfer`) cuyo objetivo es medir la transferencia de mejoras en metricas HTR. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de linea.
- Decodificacion CTC con alineamiento automatico sin segmentacion manual.
- Entrenado especificamente para el dominio de escritura manuscrita del conjunto HHD.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado soporte multilingue mas alla del hebreo.
- No se ha documentado modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion comparativa de aumento de datos en HTR: el modelo sirve como punto de referencia para medir el efecto de la estrategia `stroke3` frente a otras tecnicas dentro del estudio `htr-metrics-transfer`.
- Transcripcion de documentos historicos en hebreo: puede emplearse para digitalizar lineas manuscritas de archivos o manuscritos, siempre que se acepte el nivel de error documentado (CER ~0,49).
- Generacion de lineas base (baseline) en experimentos academicos: util como modelo de partida para comparar arquitecturas TrOCR con y sin regularizacion por scratch.
- Validacion de pipelines de preprocesado: al estar entrenado sobre un split concreto, permite evaluar como afectan distintas tecnicas de aumento o normalizacion al resultado final.
- Estudio de transferencia de metricas entre escritores: el modelo puede usarse para analizar el impacto de la exclusion de escritores de desarrollo en la generalizacion.
- Prototipado de sistemas de transcripcion manuscrita en entornos de investigacion no comerciales, dado que la licencia CC BY-NC-SA 4.0 limita su uso a fines no comerciales.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card corresponden al conjunto de test HHD Option-B con decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,4929 |
| WER | 1,0734 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 22,4 millones de parametros en safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer (estimacion orientativa inferior a 1 GB en fp32).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: al ser un transformer estandar en safetensors, puede cargarse con la libreria `transformers` de Hugging Face; no se ha documentado soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-stroke3-s42 | 22,4 M | no disponible | CER 0,4929 / WER 1,0734 (HHD Option-B test) | CC BY-NC-SA 4.0 | Hugging Face |
| Otros modelos del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| TrOCR base (Microsoft) | ~334 M (encoder+decoder) | 512 tokens aprox. | no disponible para hebreo | MIT (segun version) | Hugging Face |

No se dispone de comparativas publicadas con modelos equivalentes de HTR en hebreo dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: CER de 0,4929 y WER de 1,0734 indican que aproximadamente la mitad de los caracteres se transcriben incorrectamente en el conjunto de test, lo que limita su uso en produccion sin revision humana.
- Sesgos conocidos: al entrenarse sobre un split especifico de escritores (`cyttic/hhd-optionb-split`), el modelo puede generalizar mal a otros escritores o dominios no representados.
- Riesgo de alucinacion: en tareas HTR, el riesgo se manifiesta como sustituciones o inserciones erroneas de caracteres, especialmente con estilos de escritura no vistos.
- Limitaciones de idioma: solo se ha documentado hebreo (he); no hay evidencia de soporte para otros idiomas.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir bajo la misma licencia, lo que impide integrar el modelo en productos o servicios comerciales.
- Caveat para produccion: el modelo es un artefacto experimental de investigacion sin pipeline declarado en el Hub; no se recomienda su despliegue directo en entornos productivos sin validacion adicional.
- No se ha documentado la longitud de contexto de entrada, lo que dificulta planificar la segmentacion de lineas manuscritas largas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-stroke3-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la informacion proporcionada.
