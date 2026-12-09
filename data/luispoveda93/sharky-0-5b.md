# luispoveda93/sharky-0.5B

## Resumen

sharky-0.5B es un adaptador LoRA sobre el modelo base openbmb/MiniCPM4-0.5B (433,9 M de parametros, licencia Apache-2.0) publicado por el usuario luispoveda93 en Hugging Face. No es un modelo generativo al uso: se trata de un clasificador de triaje de seguridad de red que, dada una captura de flujo de Wireshark renderizada como bytes hexadecimales, responde a una bateria fija de preguntas tipadas con probabilidades calibradas en una sola pasada de prefill, sin generar texto.

El modelo sigue el estilo de los denominados "decision models" kev/jev: la salida no es lenguaje natural sino un conjunto cerrado de campos (veredicto benign/suspicious/malicious, evidencia de explotacion, reconocimiento y severidad ordinal de 0 a 3). La decision operativa de enrutado (cierre automatico, revision o alerta) se calcula en codigo de aplicacion a partir de esas probabilidades, nunca dentro de un prompt.

Su relevancia actual radica en que ofrece un componente de triaje de red autoalojado, de muy bajo coste computacional (0,5 B de parametros) y con calibracion explicita (temperatura T=1,7411 ajustada sobre 8.420 registros de calibracion), lo que lo hace apto para integrarse en pipelines SOC sin depender de APIs externas ni de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer MiniCPM4-0.5B congelado + adaptador LoRA y cabecera pointer (text-classification) |
| Parametros totales | 433,9 M en el backbone; el adaptador LoRA es un subconjunto adicional (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (la tarea es clasificacion sobre bytes de red, no texto natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El modelo parte del backbone openbmb/MiniCPM4-0.5B congelado y le anade un adaptador LoRA kev-style con rango 16, alpha 32 y dropout 0,05 aplicado sobre todas las proyecciones de atencion y MLP (q/k/v/o/gate/up/down_proj). La pieza diferencial es la cabecera de lectura tipo pointer: proyecciones de query y key que calculan un producto escalar con escala y una softmax directamente sobre los tokens de opcion, de modo que las probabilidades de cada opcion son la salida misma del modelo. La inferencia es solo de prefill, con aislamiento de preguntas mediante mascara causal por bloques: cada pregunta ve el estado del flujo pero nunca la respuesta de una pregunta hermana, de forma que toda la bateria se resuelve en una unica pasada forward.

El entrenamiento usa el dataset luispoveda93/sharky-triage-states, con estados por flujo renderizados como bytes hexadecimales (no prosa parseada): 49.745 registros de UNSW-NB15 Packet-Bytes, 23.814 archivos UNSW adicionales retenidos y 8.324 flujos reales de trafico empresarial DAPT-2020 con etiquetas por flujo cruzadas desde CSV de CICFlowMeter. El pool v2 combinado suma 75.017 registros con particiones por hash md5 por clase, excluyendo el split bloqueado de 2.446 estados. Las IPs se anonimizan a tokens estables por flujo (IP_A, IP_B) para evitar atajos especificos del dataset.

Este checkpoint es una continuacion warm-start del checkpoint v1 (luispoveda93/minicpm4-pcap-kev-v1, sha256 del adaptador a19aa880...c66c939), con la cabecera pointer congelada (head_lr=0). Hiperparametros: lr 4e-5, weight decay 0,01, 2 epocas (150.160 registros vistos = 75.017 x 2), 9.386 pasos, batch efectivo 16 (4 x acumulacion 4), objetivo ordinal de ranked probability score sin label smoothing, focal ni Brier, computo en bf16 con pesos fp32 y aproximadamente 3,6 horas de reloj en una sola GPU CUDA. No se rechazo ni trunco ningun registro.

## Capacidades

- Clasificacion de triaje de flujos de red a partir de bytes hexadecimales de captura (pcap) en una sola pasada de prefill.
- Emision de un veredicto categorico de tres clases: benign, suspicious, malicious.
- Estimacion de probabilidad de evidencia directa de explotacion (exploit_evidence, p(yes)).
- Estimacion de probabilidad de que el flujo sea solo reconocimiento o escaneo sin intento de explotacion (recon_only, p(yes)).
- Puntuacion de severidad ordinal en cuatro niveles (0-3: benign, low, elevated, critical).
- Calibracion de probabilidades mediante temperatura ajustada (T=1,7411) aplicada en carga.
- Aislamiento de preguntas por mascara causal por bloques, que permite evaluar toda la bateria en un solo forward sin contaminacion entre preguntas.
- No realiza generacion de texto ni tool calling ni razonamiento multi-paso: la decision de enrutado se calcula en codigo de aplicacion.
- No se documentan capacidades multilingues, de vision ni de audio.

## Casos de uso

- Triaje automatizado en un SOC: el modelo clasifica cada flujo capturado y devuelve probabilidades calibradas que el codigo de aplicacion convierte en cierre automatico de benignos (40% de cobertura a 99,9% de precision segun la model card) o escalado de maliciosos (aproximadamente 32% de cobertura a 99,1% de precision), reduciendo la cola de revision manual.
- Filtrado previo a analisis profundo: dado su tamano de 0,5 B y su inferencia solo de prefill, puede colocarse delante de herramientas mas costosas (IDS, sandbox, analisis de payload) para descartar trafico benigno y reservar recursos para los flujos suspicious o malicious.
- Deteccion de reconocimiento y escaneos: la salida recon_only permite separar actividad de descubrimiento de red de intentos reales de explotacion, util para priorizar alertas de escaneo masivo sin generar ruido de severidad alta.
- Priorizacion por severidad en colas de alertas: la puntuacion ordinal 0-3 permite ordenar la cola de revision por criticidad estimada, alineando el esfuerzo analista con el riesgo del flujo.
- Enriquecimiento de registros pcap en pipelines de datos: el modelo puede procesar lotes de capturas y anadir campos estructurados (veredicto, probabilidades, severidad) a un data lake de seguridad para analitica posterior y entrenamiento de modelos propios.
- Validacion y control de calidad de reglas: al disponer de un split bloqueado y de evaluacion out-of-distribution sobre DAPT-2020, el modelo sirve como referencia para comparar heuristicas o firmas propias contra una linea base calibrada.
- Despliegue autoalojado en entornos con requisitos de soberania del dato: al ser Apache-2.0 y ejecutarse localmente sobre una unica GPU, permite procesar capturas sensibles sin enviar trafico a servicios externos.

## Benchmarks y rendimiento

Resultados calibrados (T=1,7411) sobre conjuntos nunca entrenados, segun la model card:

| Conjunto | n | Accuracy | Macro-F1 | ECE | Error con confianza (p>=0,9 y erroneo) |
|---|---|---|---|---|---|
| Split bloqueado | 2.446 | 0,9865 | 0,9846 | 0,0064 | 0,45% |
| Archivos UNSW retenidos (F6+F16, OOD) | 2.100 | 0,9905 | 0,9898 | 0,0053 | 0,29% |
| DAPT-2020 real (OOD hold) | 3.674 | 0,9848 | 0,9830 | 0,0041 | 0,30% |

F1 por clase en el split bloqueado: benign 0,9995; suspicious 0,9732; malicious 0,9810. Inversiones de orden de opciones: 0/300.

Comparativa head-to-head de la familia kev (fase 7), misma bateria y mismas cadenas de estado, probabilidades calibradas a la temperatura ajustada de cada brazo:

| Brazo | locked acc | locked mF1 | locked ECE | DAPT-OOD acc | DAPT mF1 | DAPT ECE |
|---|---|---|---|---|---|---|
| sharky-0.5B (este modelo) | 0,9865 | 0,9846 | 0,0064 | 0,9848 | 0,9830 | 0,0041 |
| Control con cabecera sin entrenar (mismo checkpoint, LoRA a cero) | 0,4350 | 0,2848 | 0,5361 | 0,4543 | 0,2110 | 0,5415 |
| kev-0.5b zero-shot | 0,4007 | 0,1907 | 0,2182 | 0,4584 | 0,2095 | 0,1879 |
| kev-0.6b zero-shot | 0,4007 | 0,1907 | 0,4366 | 0,4584 | 0,2095 | 0,3780 |
| kev-4b zero-shot | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

El bootstrap pareado (delta = sharky - brazo, IC 95%, 5.000 remuestreos) situa a todas las lineas base entre 0,53 y 0,59 por debajo de sharky en ambos conjuntos (control: +0,5515 [+0,5315, +0,...], dato truncado en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de 433,9 M de parametros, la inferencia en bf16 requiere aproximadamente 1 GB de pesos mas memoria de activaciones y del adaptador, por lo que en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU CUDA con al menos 4-8 GB de VRAM; el entrenamiento se realizo en una unica GPU CUDA en aproximadamente 3,6 horas.
- Cabe en GPU consumer: si, por el tamano del backbone (0,5 B).
- Opciones de despliegue: al ser un adaptador PEFT con safetensors, se carga con la libreria peft sobre el backbone MiniCPM4-0.5B; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y su naturaleza de clasificacion con cabecera pointer no encaja directamente en servidores de generacion de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia es solo de prefill y resuelve toda la bateria en un unico forward, lo que reduce el coste frente a esquemas de generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (locked acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sharky-0.5B | 433,9 M (backbone) + LoRA | no disponible | 0,9865 | apache-2.0 | Hugging Face |
| kev-0.5b | no disponible | no disponible | 0,4007 (zero-shot) | no disponible | Hugging Face (jaredpalmer/kev-0.5b) |
| kev-0.6b | no disponible | no disponible | 0,4007 (zero-shot) | no disponible | Hugging Face (jaredpalmer/kev-0.6b) |
| kev-4b | no disponible | no disponible | pendiente | no disponible | Hugging Face (jaredpalmer/kev-4b) |

La comparacion con kev-0.5b y kev-0.6b se realiza en regimen zero-shot sobre la misma bateria y cadenas de estado, por lo que no equivale a un ajuste especifico; sharky parte de un adaptador entrenado sobre el dataset de triaje y supera a ambos en accuracy, macro-F1 y ECE en los dos conjuntos evaluados.

## Limitaciones y advertencias

- La bateria de salida es fija: el modelo solo responde a los cuatro campos entrenados (verdict, exploit_evidence, recon_only, severity); no admite preguntas nuevas ni generacion libre.
- El modelo no genera texto ni soporta tool calling; cualquier decision operativa debe implementarse en codigo de aplicacion a partir de las probabilidades.
- Riesgo de alucinacion acotado por el diseno (salida restringida a opciones), pero las probabilidades pueden ser erroneas en trafico muy alejado de la distribucion de entrenamiento (UNSW-NB15 y DAPT-2020); la evaluacion OOD disponible es limitada a esos corpus.
- Sesgos potenciales derivados del dataset: sobre-representacion de UNSW-NB15 y de trafico empresarial DAPT-2020, con posibles sesgos hacia patrones de esos entornos; la anonimizacion de IPs mitiga atajos, pero no elimina el sesgo de dominio.
- Limitaciones de idioma no aplicables a la tarea (entrada en bytes), pero no hay soporte documentado para otros formatos de captura distintos del renderizado hexadecimal por flujo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base MiniCPM4-0.5B tiene su propia licencia Apache-2.0; conviene verificar los terminos del dataset sharky-triage-states para uso comercial.
- El checkpoint kev-4b aparece como pendiente en la comparativa, por lo que la superioridad frente a modelos mayores de la familia no esta verificada.
- Las cifras de cobertura de las puertas de decision (40% a 99,9% de precision para benignos, ~32% a 99,1% para maliciosos) proceden de la evaluacion de la demo Space y deben revalidarse en el entorno de produccion propio.
- El repositorio tiene 23 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere un artefacto pequeno (solo adaptador); la reproducibilidad depende de disponer del backbone MiniCPM4-0.5B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luispoveda93/sharky-0.5B
- Modelo base: https://huggingface.co/openbmb/MiniCPM4-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/luispoveda93/sharky-triage-states
- Checkpoint v1: https://huggingface.co/luispoveda93/minicpm4-pcap-kev-v1
- Workbench y artefactos de evaluacion: https://huggingface.co/datasets/luispoveda93/sharky-workbench
- Evaluacion fase 6: https://huggingface.co/datasets/luispoveda93/sharky-workbench/blob/main/phase6/eval_v1v2.json
- Plan de benchmark fase 7: https://huggingface.co/datasets/luispoveda93/sharky-workbench/blob/main/phase7/benchmark_plan.md
- Bootstrap fase 7: https://huggingface.co/datasets/luispoveda93/sharky-workbench/blob/main/phase7/eval_bootstrap_p0.json
- Artefactos fase 7: https://huggingface.co/datasets/luispoveda93/sharky-workbench/tree/main/phase7
- kev-0.5b: https://huggingface.co/jaredpalmer/kev-0.5b
- kev-0.6b: https://huggingface.co/jaredpalmer/kev-0.6b
- kev-4b: https://huggingface.co/jaredpalmer/kev-4b
