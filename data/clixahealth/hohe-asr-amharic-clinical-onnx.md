# clixahealth/hohe-asr-amharic-clinical-onnx

## Resumen

Hohe ASR Amharic clinical es un modelo de reconocimiento automatico del habla (ASR) especializado en dictado clinico en amharico, desarrollado por clixahealth como motor offline de la aplicacion de escritorio Hakim Click, dirigida a personal sanitario etiope. El modelo parte de snapwre/hohe-asr-amharic, sobre el que se aplica un ajuste fino con habla clinica sintetica y una posterior exportacion a ONNX con cuantizacion a int8, lo que reduce el peso del repositorio a 0,9 GB y permite inferencia local sin conexion.

La motivacion es concreta: los clinicos etiopes dictan en amharico pero intercalan terminos medicos en ingles (farmacos, dosis, constantes vitales, resultados de laboratorio), un dominio que los ASR genericos no cubren bien. El ajuste fino reduce la tasa de error de palabras (WER) en frases clinicas sinteticas del 26,8% al 11,3% respecto al modelo base, manteniendo un rendimiento practicamente identico en habla general (26,2% frente a 27,3%).

Se trata de un modelo CTC de tipo acustico puro: no incluye componente de lenguaje externo ni decodificacion especulativa, y su vocabulario CTC es identico al del modelo base. Esta pensado para ejecucion en CPU mediante ONNX Runtime, no para despliegue en GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (red acustica exportada a ONNX; arquitectura interna del base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana acustica por frames; entrada [batch, frames, 160]) |
| Tipos de cuantizacion | int8 (unico peso publicado) |
| Idiomas soportados | amharico (am), con lexico medico en ingles intercalado |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (model.int8.onnx), mas tokens.json y config.json |

## Arquitectura y entrenamiento

El modelo es una red acustica CTC exportada a ONNX y cuantizada a int8. La entrada son caracteristicas identicas a las del export ONNX del modelo base: audio mono a 16 kHz, filtro log-mel Kaldi de 80 bins (ventana de 25 ms, salto de 10 ms), normalizado por bin y con apilamiento de dos frames en 160 valores. La salida es `logits`, decodificada con CTC greedy. El vocabulario CTC (`tokens.json`) no se ha modificado respecto al modelo base.

El ajuste fino uso aproximadamente 23 horas de habla clinica sintetica en amharico: frases de historia clinica, exploracion, farmacos con dosis, constantes vitales, resultados de laboratorio y derivaciones, escritas para la tarea y sintetizadas con un modelo TTS de amharico con clonacion de voz, anadiendo ruido y eco de sala. Se complemento con unas 19 horas de habla real en amharico (FLEURS y un corpus publico de lectura) para preservar el rendimiento en habla general. No se emplearon grabaciones de pacientes reales. No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en amharico con decodificacion CTC greedy.
- Reconocimiento de vocabulario clinico: sintomas, exploracion, farmacos con dosis, constantes vitales, analiticas y derivaciones.
- Manejo de terminos medicos en ingles intercalados en el dictado amharico.
- Robustez parcial ante ruido y eco de sala (WER del 15,9% en la prueba con ruido frente al 32,9% del base).
- Inferencia offline en CPU mediante ONNX Runtime, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Dictado de historias clinicas en consulta: el clinico habla en amharico y el modelo transcribe notas de anamnesis y exploracion en local, sin enviar datos a la nube, lo que encaja con el caracter offline de Hakim Click.
- Registro de prescripciones: al dictar farmacos con dosis y pautas, el ajuste fino sobre frases de farmacos reduce errores en un dominio donde una cifra mal transcrita tiene consecuencias clinicas.
- Anotacion de constantes vitales y resultados de laboratorio: el modelo reconoce el lexico de signos vitales y analiticas presente en el corpus de entrenamiento.
- Generacion de derivaciones y notas de alta: las frases de referral del dataset de ajuste permiten dictar resumenes de derivacion de forma rapida en entornos con conectividad limitada.
- Despliegue en puestos de trabajo modestos: al ser ONNX int8 de 0,9 GB, puede ejecutarse en portatiles de oficina sin GPU, adecuado para centros de salud con hardware limitado.
- Prototipado e investigacion en ASR de bajos recursos: sirve como base para experimentar con decodificacion CTC, correccion de vocabulario medico o adaptacion a otras lenguas etiopes.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER, int8, CTC greedy):

| Conjunto de prueba | Modelo base | Este modelo |
|---|---|---|
| Frases clinicas, TTS no visto en entrenamiento | 26,8% | 11,3% |
| Las mismas con ruido y eco | 32,9% | 15,9% |
| 30 clips publicos reales en amharico | 27,3% | 26,2% |

Las pruebas clinicas son sobre habla sintetica; no se han medido resultados sobre grabaciones clinicas reales. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso tipico; el modelo esta pensado para CPU con ONNX Runtime. En GPU, el peso int8 de 0,9 GB cabe holgadamente en cualquier GPU con mas de 2 GB.
- GPU recomendadas: no se especifican; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede alojar el modelo, aunque el diseno apunta a CPU.
- Cabe en GPU consumer: si, sin restricciones practicas por memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en la aplicacion de escritorio Hakim Click; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo CTC de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER clinico (sintetico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hohe ASR Amharic clinical (este) | no disponible | no disponible | 11,3% (15,9% con ruido) | CC-BY-4.0 | ONNX int8 |
| snapwre/hohe-asr-amharic (base) | no disponible | no disponible | 26,8% (32,9% con ruido) | CC-BY-4.0 | pesos originales |
| Otros ASR para amharico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros ASR especializados en amharico clinico para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Los resultados clinicos proceden de habla sintetica generada con TTS; el rendimiento sobre grabaciones clinicas reales no se ha medido y puede degradarse notablemente.
- El WER en habla general real apenas mejora respecto al base (26,2% frente a 27,3%), por lo que no es un ASR generalista competitivo.
- Riesgo de confusion en cifras y dosis: en un contexto clinico, un error de transcripcion en una dosis o un valor analitico puede tener consecuencias graves; se recomienda verificacion humana obligatoria.
- Vocabulario CTC fijo e identico al base, sin componente de lenguaje externo ni correccion contextual; los terminos medicos fuera del corpus de ajuste pueden transcribirse mal.
- Entrenado con voces TTS y corpus publicos, no con pacientes reales; posibles sesgos hacia el estilo y acento de las voces sinteticas y de los corpus de lectura.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero obliga a citar y acreditar a los autores del modelo base snapwre/hohe-asr-amharic.
- Solo soporta amharico; no hay capacidades multilingues mas alla del lexico ingles intercalado.
- Modelo con cero descargas y cero likes en el momento de la consulta: madurez y soporte comunitario practicamente nulos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clixahealth/hohe-asr-amharic-clinical-onnx
- Modelo base: https://huggingface.co/snapwre/hohe-asr-amharic
