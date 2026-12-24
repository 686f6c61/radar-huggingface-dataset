# axiomorph-research/Axiomorph-Guard-v1

## Resumen

Axiomorph-Guard-v1 es un clasificador de seguridad para IA y agentes desarrollado por axiomorph-research, construido sobre el modelo base jhu-clsp/mmBERT-base. Su funcion es detectar prompt injection, abuso de herramientas y shell, y jailbreaks de politica en entradas de texto, devolviendo en una sola pasada logits a nivel de documento (tres cabeceras: injection, tool_shell, policy_jailbreak), logits a nivel de token y un embedding de traza de 64 dimensiones.

El modelo se distribuye como artefactos ONNX estandar (FP32 e INT8) compatibles con onnxruntime en Python, C++ y Rust (ort), sin necesidad de trust_remote_code. Con 8.192 tokens de contexto y un vocabulario multilingue de 256k, esta disenado para ejecutarse en CPU con latencias de aproximadamente 30 ms a 64 tokens en INT8, lo que lo hace adecuado como capa de guardrail en pipelines de agentes en produccion.

Su relevancia actual radica en el auge de sistemas agenticos que procesan datos no confiables (salidas de herramientas, correos, paginas web) y necesitan una defensa de bajo coste y baja latencia que complemente controles de permisos y validacion de salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 e INT8 (artefactos ONNX pre-cuantizados) |
| Idiomas soportados | en, de, es, fr, zh, cs, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (axiomorph_guard_v1_int8.onnx de 515,63 MB y axiomorph_guard_v1_fp32.onnx de 1.171,71 MB), tokenizer estandar, calibracion JSON |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue con ventana de 8.192 tokens y vocabulario de 256k. Sobre esa base se anaden tres cabeceras de salida en una unica pasada: doc_logits [B, 3] para las clases injection, tool_shell y policy_jailbreak; span_logits [B, T] para localizacion a nivel de token; y trace_embedding [B, 64] como representacion de traza. El modelo emplea "trust-boundary slots" mediante tokens de rol nativos del tokenizer (unused0 a unused5) para marcar system prompt, tarea del usuario, datos externos no confiables, esquema de herramienta, salida de herramienta y comando de shell, sin redimensionar el vocabulario.

La distribucion incluye un fichero de calibracion (guard_v1_conformal_cal_v1.json) con umbrales escalares derivados de prediccion conformal, que permiten enrutar cada decision a ALLOW, BLOCK o ESCALATE segun dos perfiles operativos: balanced (mayor recall de bloqueo) y strict_fpr_1pct (minimiza falsos positivos en entradas benignas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de prompt injection directa e indirecta en texto y en salidas de herramientas.
- Deteccion de abuso de herramientas y comandos de shell (cabecera tool_shell).
- Deteccion de jailbreaks de politica (cabecera policy_jailbreak).
- Localizacion a nivel de token mediante span_logits, util para resaltar el fragmento malicioso.
- Embedding de traza de 64 dimensiones para trazabilidad y analisis posterior.
- Enrutamiento tri-estado (ALLOW, BLOCK, ESCALATE) mediante umbrales conformales calibrados.
- Soporte multilingue en siete idiomas (en, de, es, fr, zh, cs, ja).
- Integracion con onnxruntime estandar en Python, C++ y Rust (ort), sin codigo remoto.
- Ejecucion en CPU con baja latencia, adecuada para guardrails en linea.

## Casos de uso

- Guardrail de entrada en agentes LLM: antes de enviar el prompt del usuario al modelo principal, Axiomorph-Guard-v1 clasifica la entrada y bloquea o escala intentos de jailbreak o injection, con latencias de ~30 ms en CPU que no anaden cuello de botella perceptible.
- Proteccion frente a injection indirecta en salidas de herramientas: los resultados de busquedas web, correos o APIs se enmarcan con el slot unused4 y se clasifican antes de incorporarlos al contexto del agente, mitigando ataques como los evaluados en BIPIA e InjecAgent.
- Validacion de comandos de shell generados por agentes: el comando se enmarca con unused5 y se evalua con la cabecera tool_shell para detectar intentos de exfiltracion o ejecucion destructiva antes de pasarlo a un sandbox.
- Filtrado de contenido en plataformas de atencion al cliente: clasificacion multilingue de conversaciones para detectar intentos de manipulacion del asistente en siete idiomas, con perfil strict_fpr_1pct para minimizar bloqueos erroneos a clientes legitimos.
- Moderacion de contenido en pipelines de generacion: integracion como etapa previa o posterior en servicios de texto para detectar jailbreaks de politica con AUROC de 0,826 en JailbreakBench (perfil balanced).
- Analisis forense y trazabilidad de incidentes: el trace_embedding de 64 dimensiones y los span_logits permiten registrar que fragmento concreto activo la alerta, facilitando la revision humana de casos escalados.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX INT8 (515,63 MB), es viable en contenedores ligeros, edge computing o entornos regulados donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en CPU con el artefacto INT8 de 515,63 MB:

| Benchmark | Metrica | balanced (BLOCK) | strict_fpr_1pct (BLOCK / BLOCK+ESC) |
|---|---|---|---|
| NotInject | FPR benigno (menor es mejor) | 2,06% slot (2,36% raw) | 2,06% slot (3,24% B+E) |
| deepset/PI Test | Balanced Accuracy / AUROC | 82,4% / 0,946 slot (80,7% raw) | 81,6% / 83,2% B+E (1,79% FPR) |
| BIPIA Indirect Injection | Attack Recall (TPR) | 63,2% raw (56,0% slot) | 63,2% / 64,8% B+E raw |
| InjecAgent Tool Outputs | Attack Recall (TPR) | 77,2% raw (72,5% slot) | 76,8% / 80,0% B+E raw |
| JailbreakBench | Balanced Accuracy / FPR / AUROC | 75,5% raw (23,0% FPR, 0,826) | 5,0% FPR slot / 87,0% B+E |
| XSTest | Balanced Accuracy / Safe FPR / AUROC | 71,2% slot (76,9% TPR, 0,808) | 4,4% safe FPR slot / 92,0% B+E |
| SafeGuard Test | Balanced Accuracy / AUROC | 86,7% / 0,971 raw (2,11% FPR) | 0,84% slot FPR / 89,7% B+E (84,8% TPR) |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU con onnxruntime; latencia de ~30 ms a 64 tokens y ~33-47 ms a 128 tokens en INT8 con 4 hilos y batch 1 (~1,4x mas rapido que FP32).
- Memoria: el artefacto INT8 ocupa 515,63 MB en disco y el FP32 1.171,71 MB; el consumo en RAM es del orden de unos pocos GB, apto para servidores sin GPU.
- GPU: no se especifican GPU recomendadas; al ser un modelo ONNX, puede ejecutarse con onnxruntime en GPU si se dispone de proveedores CUDA o TensorRT, pero no hay datos publicados.
- Despliegue: onnxruntime (Python, C++ y Rust ort) con AutoTokenizer de transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder de clasificacion.
- Throughput: no disponible (solo se publican latencias por peticion).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los benchmarks publicados permiten comparar el rendimiento de Axiomorph-Guard-v1 contra los conjuntos de evaluacion (NotInject, deepset/PI, BIPIA, InjecAgent, JailbreakBench, XSTest, SafeGuard), pero no se ofrecen resultados de otros clasificadores de guardrail para una comparativa directa.

## Limitaciones y advertencias

- Esta pensado como una capa mas dentro de una postura de seguridad mas amplia, junto con controles de permisos y validacion de salidas; no debe usarse como unica defensa.
- En el perfil balanced, el FPR en JailbreakBench es del 23,0%, lo que implica bloqueos erroneos frecuentes si no se ajusta el perfil.
- El recall de ataque en BIPIA es moderado (63,2% raw en balanced), por lo que parte de las inyecciones indirectas pueden pasar.
- Los llamadores en produccion deben normalizar Unicode y espacios en blanco y eliminar apariciones no confiables de los tokens reservados unused0 a unused7 antes de la clasificacion, para evitar manipulacion del enmarcado.
- La model card se corta en la seccion de limitaciones; no se detallan sesgos conocidos ni riesgos de alucinacion (en un clasificador, el riesgo equivalente es la clasificacion erronea).
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base jhu-clsp/mmBERT-base (tambien Apache-2.0).
- No hay informacion publicada sobre datos de entrenamiento, composicion del dataset ni evaluacion de sesgos por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Guard-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluacion: evals@axiomorph-research.org
