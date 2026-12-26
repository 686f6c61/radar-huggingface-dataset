# cjhwong/seatbelt-pii-tagger

## Resumen

seatbelt-pii-tagger 2026.12 es un modelo de etiquetado de tokens (token classification) de 35,4 millones de parametros desarrollado por CJHwong, derivado de microsoft/Multilingual-MiniLM-L12-H384. Su proposito es detectar datos personales (PII) y secretos —contrasenas, claves API, tokens de acceso, numeros de tarjeta, identificadores nacionales— en texto generado o procesado por agentes de codigo: prompts, respuestas de agentes, llamadas a herramientas y salida de herramientas. El autor lo describe como un proyecto personal de aprendizaje, no como un producto.

El modelo etiqueta 18 tipos de entidades con esquema BIOES (73 clases en la cabeza de clasificacion) y cubre ingles, chino simplificado y chino tradicional. Se distribuye principalmente en formatos optimizados para inferencia local: un grafo ONNX int8 de 35,6 MB para CPU y un paquete Core ML fp16 de 69 MB para Apple Neural Engine, acompanados de un segundo modelo auxiliar ("judge") en ONNX int8. Los pesos PyTorch en safetensors tambien estan disponibles para su uso con `transformers`.

Su relevancia actual radica en que aborda la fuga de datos sensibles en flujos de agentes de IA, un riesgo creciente en despliegues de coding agents. Con un contexto de ventana de 400 caracteres por fragmento y latencias de 0,4 ms (ANE) a 1,4 ms (CPU int8), esta disenado como un hook ligero por prompt, no como un sistema de anonimizacion completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (Multilingual-MiniLM-L12-H384), token classification con cabeza de 73 clases (18 tipos BIOES) |
| Parametros totales | 35.449.033 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de hasta 400 caracteres por fragmento; Core ML rellena a 64, 128, 256 o 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp16 (Core ML), fp32 (PyTorch/ONNX completo) |
| Idiomas soportados | Ingles, chino simplificado (zh-Hans), chino tradicional (zh-Hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y fp32), Core ML (mlpackage fp16), ONNX int8 del modelo judge |

## Arquitectura y entrenamiento

El modelo se basa en Multilingual-MiniLM-L12-H384 (arXiv:1611.04234), una variante destilada de BERT con 12 capas y dimension oculta 384, adaptada para etiquetado de secuencias. Sobre ella se anade una cabeza de token classification con 73 clases que codifican 18 tipos de entidad en formato BIOES (Begin, Inside, End, Single, Outside). El pipeline de inferencia divide el texto en ventanas de hasta 400 caracteres, ejecuta cada una de forma independiente y decodifica las puntuaciones de tokens en spans de caracteres.

El entrenamiento utiliza una combinacion de datasets PII publicos y propietarios: nvidia/Nemotron-PII, ai4privacy/pii-masking-openpii-1.5m, Wismut/nym-pii-multilingual-data, gretelai/synthetic_pii_finance_multilingual, gretelai/gretel-pii-masking-en-v1 y CJHwong/seatbelt-pii-tagger-data. El informe tecnico publicado indica que el metodo y los resultados de la revision 2026.10 estan documentados en su repositorio. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO. La revision 2026.12 introduce mejoras en deteccion de contrasenas cortas en codigo (59 % frente a 47 % en 2026.10) y una reduccion marcada de falsos positivos en identificadores benignos (19 % frente a 77 %).

## Capacidades

- Deteccion de 18 tipos de PII y secretos: persona, email, telefono, direccion, fecha de nacimiento, URL, numero de cuenta, secreto (contrasena, PIN, OTP, clave API, token, codigo de seguridad), identificador nacional, pasaporte, matricula de vehiculo, nombre de usuario, tarjeta NHI de Taiwan, numero de empresa taiwanes, permiso de conducir, licencia medica, identificacion militar y numero de hogar de Taiwan.
- Etiquetado BIOES a nivel de token con 73 clases.
- Procesamiento multilingue limitado a ingles, chino simplificado y chino tradicional.
- Ejecucion optimizada en CPU (ONNX int8) y Apple Neural Engine (Core ML fp16).
- Capacidad de dicotomia PII / no-PII: distingue personas privadas de figuras publicas, buzones compartidos y direcciones de referencia.
- Soporte de post-procesado mediante cadena de reglas y un modelo auxiliar "judge" para secretos no detectados por reglas.
- Sin soporte de vision, audio, tool calling ni agentes; es un componente de filtrado pasivo.

## Casos de uso

- Hook de protector de privacidad en agentes de codigo: se integra como paso previo al envio de prompts y salidas de herramientas para bloquear o redactar PII antes de que el texto salga de la maquina, con latencias de 0,4–1,4 ms por ventana.
- Deteccion de secretos en repositorios y logs: identifica claves API, tokens de acceso y contrasenas embebidas en codigo o trazas de ejecucion, bloqueandolas antes de su commit o envio a servicios externos.
- Redaccion de datos en herramientas de depuracion: filtra numeros de tarjeta, identificadores nacionales y telefonos en salidas de herramientas de agentes de soporte.
- Cumplimiento de privacidad en pipelines locales de texto: actua como primera capa de sanitizacion en flujos con datos en ingles o chino antes de almacenar o reenviar contenido.
- Analisis de texto financiero sintetico: detecta cuentas y numeros de tarjeta en datos de entrenamiento o validacion de modelos con datasets tipo gretelai.
- Filtrado selectivo en servidores de agentes: el servidor elige automaticamente entre Core ML y ONNX segun el hardware, permitiendo desplegar un mismo filtro en Mac con Apple Silicon y en Linux con CPU.
- Revision de permisos y credenciales en documentacion interna: marca contrasenas, handles y tokens en textos multilingues (ingles, chines simplificado y tradicional).

## Benchmarks y rendimiento

| Conjunto | Metric | Raw | + cadena y judge | OpenAI Privacy Filter | Redact model | Redact hook | NVIDIA GLiNER-PII |
|---|---|---:|---:|---:|---:|---:|---:|
| tw_bench | typed F1 (mayor mejor) | 0,834 | **0,843** | 0,684 | 0,336 | 0,376 | 0,593 |
| zh_bench | any overlap F1 (mayor mejor) | **1,000** | 0,993 | 0,937 | 0,717 | 0,717 | 0,596 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; este es un modelo de clasificacion de tokens, no generativo.

## Requisitos de hardware

- Inferencia en CPU: ONNX int8 de 35,6 MB; latencia aproximada de 1,4 ms por ventana en Apple M5 Pro (400 ventanas de benchmark).
- Inferencia en Apple Neural Engine: Core ML fp16 de 69 MB; latencia aproximada de 0,4 ms por ventana mediana en Apple M5 Pro.
- Recurso de memoria: el modelo cabe en cualquier GPU consumer; con 35,4 millones de parametros, el uso de VRAM/rAM es del orden de decenas de MB segun cuantizacion (no se publican cifras exactas).
- GPU recomendadas: no se especifican GPU dedicadas; el diseno prioriza CPU y Apple Neural Engine.
- Opciones de despliegue: servidor de agent-seatbelt (`bash hooks-pii/hook/run-server.sh tagger --port 9123`), `transformers` con `BertForTokenClassification` (safetensors), ONNX Runtime y Core ML.
- Modelo auxiliar judge: `judge.int8.onnx` siempre en CPU, aproximadamente 3 ms por valor.
- Throughput: no disponible de forma agregada; latencias por ventana de 0,4–1,4 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / metodo | Resultado tw_bench | Resultado zh_bench | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| seatbelt-pii-tagger 2026.12 | 35,4 M | 400 caracteres por ventana | **0,843** | 0,993 | Apache 2.0 | Hugging Face, GitHub |
| OpenAI Privacy Filter | no disponible | no disponible | 0,684 | 0,937 | no disponible | no disponible |
| Redact model | no disponible | no disponible | 0,336 | 0,717 | no disponible | no disponible |
| Redact hook | no disponible | no disponible | 0,376 | 0,717 | no disponible | no disponible |
| NVIDIA GLiNER-PII | no disponible | no disponible | 0,593 | 0,596 | no disponible | no disponible |

Los valores de la comparativa corresponden a los benchmarks publicados en la model card; no se dispone de detalles adicionales (tamano, contexto, licencia) de los modelos comparados.

## Limitaciones y advertencias

- Fuera de alcance: idiomas distintos del ingles, chino simplificado y chino tradicional.
- No detecta identificadores fuera de los 18 tipos definidos, como numeros de empleado, IP o numeros de historia clinica.
- No detecta nombres de empresa, ocupaciones, edades ni cuasi-identificadores.
- Advertencia explicita: no es apto para usos que requieran recall completo, como anonimizacion legal.
- Regresiones conocidas en 2026.12: un 18 % mas de marcas en texto periodistico chino y una perdida de hasta 0,005 F1 en tw_bench y zh_bench frente a 2026.10.
- La deteccion de PII se limita a personas privadas; figuras publicas, buzones compartidos, lineas publicas y direcciones de referencia se excluyen por diseno.
- Las fechas solo se marcan si son fechas de nacimiento.
- Es un proyecto personal de aprendizaje, no un producto; sin garantias de soporte ni de exactitud en produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si la ventana de 400 caracteres provoca perdida de contexto en entidades largas no cubiertas por las reglas.

## Enlaces

- Hugging Face: https://huggingface.co/cjhwong/seatbelt-pii-tagger
- Repositorio GitHub: https://github.com/CJHwong/seatbelt-pii-tagger
- Notas de version 2026.12: https://github.com/CJHwong/seatbelt-pii-tagger/blob/main/docs/release_2026.12.md
- Informe tecnico: https://github.com/CJHwong/seatbelt-pii-tagger/blob/main/docs/technical_report.md
- Tablas de resultados: https://github.com/CJHwong/seatbelt-pii-tagger/experiments/compare/runs/tables.md
- Repositorio del hook: https://github.com/CJHwong/agent-seatbelt
- Dataset propio: https://huggingface.co/datasets/CJHwong/seatbelt-pii-tagger-data
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Paper de referencia (arXiv): https://arxiv.org/abs/1611.04234
