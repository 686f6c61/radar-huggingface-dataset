# decisionmodels/llm-secret-guard

## Resumen

llm-secret-guard es un clasificador de texto pequeno (140 M parametros) desarrollado por Decision Models como capa de decision del proxy local homonimo, una herramienta open source que intercepta las peticiones de agentes de codigo hacia APIs de LLM para evitar que claves de API, contrasenas y otros secretos salgan de la maquina del desarrollador. El modelo no descubre secretos por si mismo: recibe candidatos detectados por una capa de patrones (regex) junto con su contexto y devuelve la probabilidad de que el candidato sea un secreto real o solo un valor que lo parece.

Esta construido a partir de jhu-clsp/mmBERT-small (MIT, 140 M parametros), un encoder multilingue, y se distribuye en formato ONNX (268 MB) con la tabla de embeddings cuantizada a int8 y las multiplicaciones de matrices en fp32. Su ventana de entrada es de 128 tokens, suficiente para el formato fijo que usa el proxy: 160 caracteres de contexto izquierdo, el candidato entre marcadores y 80 caracteres de contexto derecho.

Es relevante porque ataca un problema creciente: los agentes de codigo envían contexto amplio a APIs externas y pueden filtrar credenciales de forma accidental. Frente a escaneres clasicos como gitleaks o detect-secrets, el modelo reduce drasticamente los falsos positivos en trafico de agentes, lo que permite pasar de un modo de solo observacion a un modo de bloqueo sin romper flujos normales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small), fine-tuned para clasificacion binaria |
| Parametros totales | 140 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | ONNX con embeddings en int8 y matmuls en fp32; cuantizacion int8 completa descartada por perdida de calidad |
| Idiomas soportados | no disponible de forma explicita; plantillas de contexto en ingles, aleman, espanol, frances, polaco y japones |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, 268 MB; ~300 MB con tokenizer y pre-filtro) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de jhu-clsp/mmBERT-small, con el tokenizer sin modificar. La salida son dos logits (clase 1 = secreto) y el proxy aplica un umbral por defecto de 0.5 para decidir si registra, bloquea, redacta o pregunta. La entrada es una unica cadena por candidato con contexto acotado a 128 tokens.

El entrenamiento se hizo en tres iteraciones sobre datos exclusivamente sinteticos. La version m2 se entreno 3 epocas, batch 64, learning rate 5e-5, sobre 37.072 ventanas de candidatos (10.809 positivas). La v0.1 (m2b) anadio 1 epoca sobre 46.104 ventanas con 3.000 documentos de identificadores generados, learning rate 2e-5, batch 32 y auto-destilacion desde m2 (alpha 0.5). La v0.2 (m2d, este modelo) anadio 1 epoca sobre 76.439 ventanas: las mismas 46.104 con objetivos suaves de v0.1 mas 30.335 ventanas sinteticas de trafico de agente con etiquetas duras (rutas de fichero, URLs, ids de modelo, hashes y pins, firmas, direcciones publicas, ids, floats CSV, logs de test, prosa). Los datos cubren 38 clases de secretos y un conjunto amplio de valores que solo lo parecen (placeholders, hashes, UUIDs, claves publicas, digests, etc.), con un 30 % de slots de secreto sustituidos por un look-alike de la misma clase para forzar al modelo a usar el contexto.

## Capacidades

- Clasificacion binaria de candidatos a secreto con contexto, devolviendo una probabilidad calibrada frente al umbral 0.5.
- Distincion entre secretos reales y valores que solo lo parecen (placeholders, hashes, UUIDs, claves publicas, digests, contrasenas de test).
- Reconocimiento de 38 clases de secretos: claves de proveedores cloud y LLM, tokens de VCS/paquetes/SaaS, JWT, claves privadas, cadenas de conexion, contrasenas en configuracion, codigo y prosa, claves genericas, auth bearer/basic, secretos de Kubernetes en base64, frases semilla BIP39 y cookies.
- Integracion como capa de decision dentro de un proxy local, con modos de observacion, bloqueo, redaccion y pregunta.
- Inferencia en CPU, sin GPU, con un modelo de 268 MB.
- No soporta tool calling, agentes, vision ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Proteccion de peticiones de agentes de codigo: el proxy intercepta cada request del agente hacia la API del LLM, la capa de patrones extrae candidatos y el modelo los re-puntua con contexto para decidir si se bloquean antes de salir de la maquina.
- Modo de observacion en despliegues nuevos: arrancar en modo solo registro, revisar los hallazgos del modelo y ajustar el umbral antes de activar el bloqueo, evitando romper flujos legitimos.
- Reduccion de falsos positivos frente a regex: sustituir el modo solo-patterns (que sobre-bloquea trafico normal de agentes) por la decision del modelo, que reduce los look-alikes marcados al 0,6 %.
- Redaccion automatica de secretos en logs y trazas: usar la probabilidad devuelta para redactar spans sospechosos en lugar de bloquear la peticion completa.
- Prevencion de fugas accidentales en pipelines de CI/CD: integrar el proxy delante de las llamadas del agente en entornos de integracion para que credenciales pegadas por error no lleguen al proveedor.
- Auditoria de trafico de agentes en equipos: recopilar las decisiones del modelo sobre ventanas de contexto para identificar patrones de fuga recurrentes y ajustar las reglas de la capa de patrones.
- Filtrado en entornos con datos sensibles: al entrenarse solo con datos sinteticos y no contactar nunca con el proveedor del secreto, encaja en entornos donde no se puede enviar credenciales reales a servicios externos.

## Benchmarks y rendimiento

Evaluacion sobre test sintetico retenido, puntuacion a nivel de linea (un secreto cuenta como detectado si un span marcado toca su linea). "Doc FPR" es la proporcion de los 778 documentos sin secreto que se bloquearian. Los falsos positivos en codigo limpio se miden sobre 4 MB de codigo publico (por MB).

| Sistema | Recall | Look-alikes marcados | Doc FPR | Falsos positivos en codigo limpio / MB |
|---|---|---|---|---|
| gitleaks 8.30 (reglas por defecto) | 0.581 | 0.022 | 0.050 | 0.0 |
| detect-secrets 1.5 (plugins por defecto) | 0.493 | 0.141 | 0.213 | 1.5 |
| llm-secret-guard v0.2, umbral 0.5 | 95,7 % | 0,6 % | 1,7 % | no disponible (dato truncado en la model card) |

Nota del autor: el recall de la capa de patrones es 0.996 sobre su test set, ajustado una vez sobre fallos del test, por lo que es ligeramente optimista. La concordancia del modelo ONNX cuantizado con el fp32 al umbral 0.5 es del 100 % sobre 256 candidatos de test (diferencia maxima de probabilidad 0.002).

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para ejecutarse en la maquina del desarrollador sin GPU.
- VRAM: no requiere GPU; el fichero ONNX ocupa 268 MB (~300 MB con tokenizer y pre-filtro).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es el objetivo de despliegue.
- Opciones de despliegue: ONNX Runtime a traves del proxy llm-secret-guard (`llm-secret-guard fetch-model` descarga y verifica los ficheros contra el manifiesto SHA-256 del paquete); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Recall (test sintetico) | Look-alikes marcados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| llm-secret-guard v0.2 | Clasificador encoder | 140 M | 128 tokens | 95,7 % | 0,6 % | MIT | Hugging Face + proxy open source |
| gitleaks 8.30 | Escaner por reglas | no aplica | no aplica | 0.581 | 0.022 | MIT | Open source |
| detect-secrets 1.5 | Escaner por plugins | no aplica | no aplica | 0.493 | 0.141 | Apache 2.0 | Open source |

La comparacion es de categoria funcional (deteccion de secretos), no de tamano: gitleaks y detect-secrets son escaneres basados en reglas y heuristicas, mientras que llm-secret-guard es un clasificador que re-puntua candidatos con contexto y se integra en un proxy. No se dispone de comparaciones con otros modelos de clasificacion de secretos.

## Limitaciones y advertencias

- No es un escaner autonomo: solo puntua los candidatos que le entrega la capa de patrones, por lo que el recall esta acotado por las reglas de candidatos (0.996 en su test, ajustado una vez sobre fallos del test y por tanto ligeramente optimista).
- No es un escaner de repositorios ni de historial de git, ni un sistema de prevencion de perdida de datos: no cubre datos personales, codigo fuente ni documentos de negocio.
- No protege frente a un atacante adaptativo: el modelo no fue atacado y un agente dirigido por prompt injection puede codificar un secreto para esquivarlo. Debe tratarse como proteccion contra accidentes.
- No determina si un secreto sigue siendo valido: nunca contacta con el proveedor.
- Sin el modelo, el guard funciona solo con patrones, lo que sobre-bloquea trafico normal de agentes y no es apto para modo bloqueo.
- El modelo se entreno exclusivamente con datos sinteticos; el rendimiento en trafico real puede diferir del test sintetico retenido.
- El dato de falsos positivos en codigo limpio por MB para v0.2 aparece truncado en la model card; no esta disponible.
- La lista de idiomas soportados no se declara de forma explicita; las plantillas de contexto cubren seis idiomas, pero no hay garantia de cobertura fuera de ellos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del proxy y del modelo base jhu-clsp/mmBERT-small (tambien MIT).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/llm-secret-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio del proxy: https://github.com/decisionmodels/llm-secret-guard
- Pagina del producto: https://decisionmodels.io/secret-guard
