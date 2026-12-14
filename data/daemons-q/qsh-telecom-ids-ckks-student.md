# Daemons-Q/qsh-telecom-ids-ckks-student

## Resumen

El modelo `qsh-telecom-ids-ckks-student` es un clasificador tabular de pequeño tamaño publicado por el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación cuánticamente segura. Se trata de una regresión logística multinomial (8 clases y 7 características, más término de sesgo) destilada a partir de un random forest sobre las probabilidades de salida de este, y no sobre su argmax. Su propósito es servir como "estudiante" lo bastante pequeño para ser evaluado bajo cifrado homomórfico CKKS en un caso de uso de detección de intrusiones en redes de telecomunicaciones (telecom_ids), concretamente sobre telemetría sintética de ataques a distribución cuántica de claves (QKD).

El modelo no es un transformer ni un modelo de lenguaje: es un clasificador lineal de 64 parámetros exportado a formato ONNX, con pipeline `tabular-classification`. No dispone de ventana de contexto, no genera texto y no soporta tool calling ni razonamiento multi-paso. Su interés es metodológico: demuestra que un estudiante lineal puede replicar con alta fidelidad las probabilidades de un profesor de tipo bosque aleatorio y ejecutarse después sobre datos cifrados mediante CKKS, con el argmax resuelto en un circuito garbled sobre participaciones aditivas de las puntuaciones enmascaradas.

La relevancia actual del modelo es acotada y hay que leerla en su contexto: el autor lo presenta explícitamente como una pieza de demostración, no como una contribución de rendimiento. Las cifras publicadas (accuracy agregada 0,9883, agreement 0,995, macro F1 0,9883 sobre 600 evaluaciones) corresponden a telemetría sintética generada por el propio repositorio y deben interpretarse frente al profesor, no frente a la literatura publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (modelo lineal, 8 clases x 7 caracteristicas + 8 sesgos) |
| Parametros totales | 64 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular, sin contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo tabular, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria `onnx`; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica multinomial con 8 clases y 7 caracteristicas de entrada, lo que arroja 8x7 + 8 = 64 parametros. Se obtuvo por destilacion desde un random forest publicado como `telecom_ids.qml`, utilizando las probabilidades de salida del profesor en lugar de su argmax. El autor justifica esta decision de forma explicita: con 8 clases, el argmax descarta precisamente la senal de las clases minoritarias sobre la que se calcula el macro F1, y la destilacion con etiquetas duras es un defecto que el proyecto ya cometio anteriormente.

Los datos de entrenamiento son telemetria sintetica de ataques QKD generada por el propio repositorio (`src/qsh/qml_ids/attacks.py`), con licencia Apache-2.0. Las 8 clases siguen la lista de Al-Kuwari et al. (IET Quantum Communication 7(1), e70028, 2026): 7 tipos de ataque mas la clase normal. Sin embargo, las 7 caracteristicas y sus valores de firma son diseno propio del proyecto y son ilustrativas, no ajustadas a ninguna medicion real. El autor declara que no encontro ninguna captura publica real de ataques QKD (arXiv:2508.12749 reporta anomalias registradas en un receptor QKD experimental y declara que no libera datos), por lo que el conjunto esta etiquetado como sintetico en todas partes.

En cuanto a la innovacion tecnica, la aportacion no esta en el modelo sino en su ruta de ejecucion: bajo CKKS se evaluan los 8 productos escalares sobre la fila cifrada, se enmascaran las puntuaciones y se toma el argmax en un circuito garbled sobre participaciones aditivas de las puntuaciones enmascaradas (desde 2026-11-23, segun la model card, que queda truncada en ese punto). El modelo se distribuye para `onnxruntime-web`, lo que sugiere ejecucion en navegador para la parte no cifrada.

## Capacidades

- Clasificacion tabular multiclase: asigna una de 8 etiquetas (7 tipos de ataque QKD mas normal) a partir de 7 caracteristicas numericas de telemetria.
- Evaluacion bajo cifrado homomorfico CKKS: el modelo esta dimensionado para que sus 8 productos escalares se calculen sobre una fila cifrada.
- Resolucion de argmax en computacion multipartita: el argmax se calcula en un circuito garbled sobre participaciones aditivas, lo que permite obtener la clase sin descifrar las puntuaciones.
- Ejecucion en navegador mediante `onnxruntime-web` y formato ONNX.
- Destilacion de probabilidades: reproduce las distribuciones de salida del profesor, no solo su etiqueta ganadora.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: es un modelo numerico sin entrada ni salida de lenguaje natural.

## Casos de uso

- Deteccion de intrusiones en enlaces QKD: el modelo clasifica telemetria de un receptor QKD en 7 tipos de ataque mas normal, adecuado para prototipos de monitorizacion donde se quiere evaluar la viabilidad de inferencia sobre datos cifrados.
- Demostracion de privacidad en inferencia: sirve para ilustrar una arquitectura en la que el operador de red cifra la telemetria y un tercero evalua el modelo sin ver los datos en claro, gracias a CKKS y al argmax en garbled circuit.
- Prueba de concepto de destilacion profesor-estudiante: util como ejemplo reproducible de destilacion sobre probabilidades en lugar de argmax, con una metrica de agreement medible (0,995 en la evaluacion reportada).
- Validacion de pipelines ONNX en el navegador: al ser un ONNX de 64 parametros, es un banco de pruebas ligero para verificar integracion de `onnxruntime-web` en aplicaciones web.
- Investigacion en evaluacion de modelos cuanticos para seguridad: el autor lo enmarca como ancla de comparacion frente a propuestas de QML para deteccion de ataques QKD, util para discutir la calidad metodologica de esas evaluaciones.
- Docencia y formacion en criptografia aplicada: por su tamano minimo, permite recorrer de principio a fin el flujo cifrado-evalua-enmascara-argmax sin infraestructura pesada.
- Integracion en simuladores de red: como clasificador de 64 parametros, puede incorporarse a simuladores de telemetria QKD para etiquetar flujos sinteticos a bajo coste computacional.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre 600 evaluaciones de telemetria sintetica del propio proyecto y en texto claro (offline):

| Metrica | Valor |
|---|---|
| `aggregate_accuracy` | 0,988333 |
| `agreement` (con el profesor) | 0,995 |
| `macro_f1` | 0,988329 |
| `n_classes` | 8 |
| `n_classes_predicted` | 8 |
| `n_eval` | 600 |
| `n_parameters` | 64 |

El autor advierte de que estas cifras deben leerse contra el profesor (el random forest `telecom_ids.qml`) y no contra la literatura publicada, y que el agreement se midio offline en texto claro. Tambien senala que hay que comprobar `n_classes_predicted` antes de interpretar el macro F1: un estudiante lineal que deja de emitir una clase obtiene 0 en esa metrica por construccion, lo que se leeria como mala discriminacion en lugar de como una salida ausente. En este caso predice las 8 clases.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje y esas tareas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. Con 64 parametros en ONNX, el modelo ocupa del orden de cientos de bytes; el repositorio declara 0.0 GB.
- GPU recomendadas: ninguna en particular. Cualquier GPU moderna sirve; de hecho, la CPU es suficiente y probablemente preferible para un modelo de este tamano.
- Cabe en cualquier GPU de consumo, en iGPU y en navegador. No requiere acelerador dedicado.
- Opciones de despliegue: `onnxruntime-web` (mencionado en la model card), ONNX Runtime en CPU/GPU, y el stack CKKS mas circuito garbled del repositorio QSMPC-QKD-QHE-AI-Hybrid para la ruta cifrada. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador tabular.
- Latencia y throughput: no disponibles. El coste dominante en la ruta cifrada no sera el modelo lineal sino las operaciones CKKS y el circuito garbled, para los que la model card no publica cifras.

## Comparativa con modelos similares

No hay una comparativa directa posible con modelos de la misma categoria, porque este modelo es una pieza de demostracion especifica de un proyecto. La model card si cita trabajos proximos en problema, que se recogen a continuacion como referencia, no como comparativa de rendimiento (sus simuladores, caracteristicas y datos no son los de este proyecto):

| Trabajo | Planteamiento | Resultado reportado | Relacion con este modelo |
|---|---|---|---|
| Al-Kuwari et al., IET Quantum Communication 7(1), e70028 (2026) | QLSTM hibrido frente a random forest sobre datos generados | 94,7% accuracy / 94,7% F1 del QLSTM; 81,5-82,6% del forest segun numero de arboles | Origen de la lista de 8 clases; resultados mixtos, no uniformemente inferiores al forest |
| Isha et al., arXiv:2608.04047 (2026, preprint) | 7 ataques BB84 mas normal, 63 caracteristicas temporales de QBER, XGBoost | Macro F1 0,8803 en 10 ejecuciones; umbral fijo de QBER al 11% da 25,82% de accuracy | Mismo numero de clases, solo 3 ataques coincidentes; simulador y caracteristicas distintos |
| IACR ePrint 2026/1282 | BBM92 entrelazado, deteccion binaria de ataques sumergidos, XGBoost con caracteristicas fisicas | 96,9% recall / 97,6% precision frente a 17,3% del umbral estatico de QBER | Problema distinto (binario, FSO simulado) |
| QF-LOG, arXiv:2610.25203 (QUANCOM 2026) | Generalizacion bajo desplazamiento de parametros operativos | Macro F1 0,82 en su generador y 0,56 con parametros desplazados | Evidencia de que una puntuacion sintetica no necesariamente se transfiere |
| Este modelo (Daemons-Q) | Estudiante lineal de 64 parametros destilado de un random forest | Macro F1 0,9883 y agreement 0,995 sobre 600 filas sinteticas propias | No comparable: metrica medida contra su profesor, no contra la literatura |

## Limitaciones y advertencias

- Datos completamente sinteticos: las 7 caracteristicas y sus valores de firma son diseno propio e ilustrativo, no estan ajustadas a ninguna medicion real de un receptor QKD. El rendimiento sobre trafico real es desconocido.
- Las cifras de la model card miden agreement con el profesor, no calidad absoluta. Un macro F1 de 0,9883 sobre 600 filas de un generador propio no es evidencia de utilidad en produccion.
- Riesgo de evaluacion enganosa por clases ausentes: si el estudiante deja de emitir alguna clase, el macro F1 cae a 0 por construccion. Hay que comprobar `n_classes_predicted` antes de leer la metrica.
- El modelo no es el profesor en texto claro ni sustituye al random forest `telecom_ids.qml`; es una version destilada para la ruta cifrada.
- La model card advierte de que no todos los casos de uso del demo publico cifran este modelo concreto; la ruta cifrada descrita (CKKS mas garbled circuit) aplica segun el caso.
- La propia model card reconoce que la evidencia sobre la calidad metodologica del campo QML es limitada: se apoya en una retirada (arXiv:2512.05069, retirada por sus autores por limitaciones en la evaluacion experimental) y en una revision sistematica (Kaissar, Bou Nassif y Bouridane, Future Internet 18(5):234, 2026) que senala el uso mayoritario de entornos cuanticos simulados y practicas de evaluacion inconsistentes.
- No hay capacidades de lenguaje, vision ni generacion: cualquier uso fuera de clasificacion tabular de 7 caracteristicas es inadecuado.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias y el modelo se distribuye como demostracion.
- Sin descargas ni likes en el momento de la consulta, y con la model card truncada al final del apartado de notas: parte de la documentacion sobre la ruta cifrada esta incompleta.
- No se han publicado datos de sesgo, robustez frente a ruido o perdida real, ni evaluacion fuera de la distribucion sintetica del generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-telecom-ids-ckks-student
- Repositorio del proyecto QSMPC-QKD-QHE-AI-Hybrid: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Al-Kuwari et al., IET Quantum Communication 7(1), e70028 (2026): https://doi.org/10.1049/qtc2.70028
- Al-Kuwari et al., preprint: https://arxiv.org/abs/2509.14282
- Isha et al., arXiv:2608.04047: https://arxiv.org/abs/2608.04047
- QF-LOG, arXiv:2610.25203: https://arxiv.org/abs/2610.25203
- arXiv:2512.05069 (retirado por sus autores): https://arxiv.org/abs/2512.05069
- arXiv:2508.12749 (anomalias en receptor QKD experimental, sin liberacion de datos): https://arxiv.org/abs/2508.12749
- IACR ePrint 2026/1282: https://eprint.iacr.org/2026/1282
- Kaissar, Bou Nassif y Bouridane, Future Internet 18(5):234 (2026): https://doi.org/10.3390/fi18050234
