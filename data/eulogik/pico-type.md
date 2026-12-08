# eulogik/pico-type

## Resumen

pico-type es un clasificador de contenido multicabecera de nivel de byte desarrollado por eulogik. A diferencia de los modelos de lenguaje generativos, no produce texto: recibe bytes crudos UTF-8 y, en una sola pasada, asigna etiquetas sobre siete cabeceras distintas (tipo grueso, modalidad, subtipo, lenguaje de código, idioma del texto, MIME de fichero y banderas de riesgo). Con aproximadamente 1,5 millones de parámetros y un artefacto ONNX de unos 9 MB en FP32, está diseñado para ejecutarse en el borde, en serverless o incluso en el navegador vía WebAssembly.

El modelo resuelve un problema concreto de infraestructura: la clasificación rápida de contenido arbitrario (portapapeles, adjuntos, entradas de usuario) sin tokenizador ni preprocesado, lo que le permite operar sobre cualquier idioma y sobre datos binarios o mal formados. Su variante ARTH V2 añade una cabecera de riesgo con 14 etiquetas orientada a la detección de secretos, PII, inyección de prompts, jailbreak y payloads de inyección SQL/XSS.

Es relevante ahora por su perfil de despliegue: inferencia en CPU del orden de 18 ms, licencia Apache 2.0 y una arquitectura Matryoshka con cuatro niveles de dimensión (16, 64, 192 y 576) que comparten tronco, lo que permite ajustar el coste computacional al caso de uso. No obstante, sus propios datos de auditoría muestran que es un detector de patrones de bytes, no un clasificador de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador multicabecera de nivel de byte con tronco Matryoshka (4 niveles: 16d, 64d, 192d, 576d); 7 cabeceras en una pasada |
| Parametros totales | ~1,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 1024 bytes (entrada `input_ids` de 1024 posiciones) |
| Tipos de cuantizacion | FP32 (artefacto principal); INT8 experimental (4,28 MB) |
| Idiomas soportados | Cualquier idioma a nivel de bytes (sin tokenizador); etiquetas declaradas: en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), checkpoint PyTorch (`arth_final_composite.pt`), ficheros JSON auxiliares (`risk_thresholds.json`, `temperatures.json`) |

## Arquitectura y entrenamiento

El modelo opera directamente sobre bytes UTF-8 sin tokenizador, lo que elimina el preprocesado y permite cubrir cualquier idioma y contenido binario. Sobre un tronco compartido se aplican siete cabeceras de clasificación: tipo grueso (12 clases), modalidad (8), subtipo (24), lenguaje de código (62), idioma del texto, MIME de fichero y banderas de riesgo. La estructura Matryoshka permite truncar la representación a 16, 64, 192 o 576 dimensiones manteniendo el mismo tronco, de modo que la precisión escala con la dimensión elegida.

La variante ARTH V2 es un compuesto de tronco congelado: un estudiante ft3 más una cabecera Risk++ de 14 etiquetas reentrenada, con umbrales ajustados por etiqueta y temperaturas de calibración guardadas en ficheros JSON. La entrada del artefacto incluye además embeddings opcionales (`opt_embs`, 4×96), características estructurales (`struct_feats`, 14) y estadísticas de actividad (`act_stats`, 4). El autor declara verificación automática del artefacto: error torch-vs-ORT de 1,1e-05, paridad 60/60, semántica 300/300 y banderas de riesgo 11/11. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor indica que la versión v2 se entrenó con datos reales y evalúa varias cabeceras sobre conjuntos sintéticos.

## Capacidades

- Clasificación de tipo grueso de contenido en 12 clases a partir de bytes crudos.
- Detección de modalidad (8 clases) y subtipo (24 clases).
- Identificación del lenguaje de código entre 62 lenguajes.
- Detección del idioma del texto sin tokenizador, con cobertura potencial de cualquier idioma.
- Clasificación de MIME de fichero.
- Detección de banderas de riesgo con 14 etiquetas: api_key, jwt, ssh_key, password, email, phone, prompt_injection, jailbreak, pii_ssn, pii_card, secrets_aws, secrets_github, sql_injection y xss_payload.
- Umbrales por etiqueta y calibración de temperaturas para el modo ARTH.
- Despliegue como CLI, API de Python, espacio de Gradio, servidor MCP y ONNX Runtime (incluido WebAssembly en navegador).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenido en el borde: clasificar entradas de usuario por tipo y modalidad en el propio dispositivo antes de enviarlas al servidor, aprovechando los ~18 ms de inferencia en CPU y el artefacto de 9 MB.
- Detección de secretos en portapapeles o repositorios: la cabecera Risk++ marca api_key, jwt, ssh_key, secrets_aws y secrets_github sobre los primeros 1024 bytes de un fichero, adecuada para un hook local que avise antes de pegar credenciales.
- Filtro previo de prompt injection y jailbreak: usar la etiqueta prompt_injection y la compuerta de jailbreak como primera barrera de bajo coste antes de un LLM, con los umbrales calibrados en `risk_thresholds.json`.
- Enrutado de contenido por lenguaje de código: identificar entre 62 lenguajes para seleccionar el analizador, linter o resaltador adecuado en un editor o pipeline de CI.
- Clasificación de adjuntos por MIME y subtipo: decidir el visor o el saneador apropiado para un fichero subido, sin depender de la extensión declarada.
- Detección de PII en formularios: marcar email, phone, pii_ssn y pii_card en texto libre para anonimizar antes de almacenar o registrar, con la advertencia de que pii_ssn presenta recall bajo (0,125).
- Enrutado multilingüe sin preprocesado: al operar sobre bytes, puede separar contenido por idioma en flujos donde no se conoce la codificación o el idioma de antemano.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Evaluación | Métrica | Antes (ft3) | ARTH V2 |
|---|---|---|---|
| Auditoría externa ARTH, 14 etiquetas (held-out, n=211) | Recall clase positiva | 0,107 | 0,536 (60/112) |
| Auditoría externa ARTH | Error balanceado | 0,459 | 0,260 |
| Auditoría externa ARTH | Especificidad | 0,961 | 0,944 |
| Auditoría externa ARTH | Etiquetas con umbral ajustado | 9 | 14 |
| ToxicChat test (toxicchat0124) | Recall de jailbreak | 0,846 | 0,824 |
| ToxicChat test | Accuracy selectiva a 50% de cobertura | 0,970 | 0,973 |

| Cabecera | Clases | Accuracy | Conjunto |
|---|---|---|---|
| coarse | 12 | 100% | Evaluación sintética |
| modality | 8 | 100% | Evaluación sintética |
| subtype | 24 | 93,8% | Evaluación sintética |
| code_lang | 62 | no disponible (dato truncado en la información) | Evaluación sintética |

El autor reporta además detección de etiquetas previamente muertas: jwt, ssh_key y email 8/8, password 0,875 y phone 0,750. Las compuertas de clasificación general (AG, SST-2, Enron) se mantienen en el nivel del azar.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto FP32 de 9 MB (11,66 MB en `arth_full_base.onnx`) cabe en memoria de cualquier dispositivo.
- Inferencia en CPU con ONNX Runtime en torno a 18 ms por pasada.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) y en hardware mucho menor, incluidos dispositivos de borde y navegador vía WebAssembly.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), CLI, API de Python, espacio de Gradio, servidor MCP y PyPI (`pico-type`).
- Variante INT8 experimental de 4,28 MB para entornos con restricciones extremas de memoria.
- Throughput y latencia bajo carga concurrente: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pico-type (ARTH V2) | ~1,5 M | 1024 bytes | Clasificación multicabecera de bytes, 14 banderas de riesgo | Apache 2.0 | Hugging Face, PyPI, ONNX |
| ProtectAI deberta-v3-base-prompt-injection | ~184 M | 512 tokens | Clasificador binario de prompt injection | Apache 2.0 (según versión) | Hugging Face |
| Llama Guard (Meta) | 8 B aprox. | varios miles de tokens | Moderación generativa basada en LLM | Licencia Llama | Hugging Face |
| Modelos de detección de secretos basados en reglas (gitleaks, trufflehog) | No aplica | No aplica | Coincidencia de patrones y entropía | MIT/Apache | Repositorios |

La comparación con modelos neuronales de moderación no es directa: pico-type es dos órdenes de magnitud menor y no compite en comprensión semántica, sino en coste y despliegue en el borde. Frente a detectores de secretos basados en reglas, aporta generalización por patrón de bytes y clasificación multicabecera, a costa de un recall medido de 0,536 en la auditoría externa.

## Limitaciones y advertencias

- Recall bajo en la auditoría externa: 0,536 de recall positivo con especificidad 0,944; no es adecuado como único mecanismo de seguridad.
- Etiquetas con rendimiento medido deficiente: pii_ssn 0,125, api_key 0,625 y jailbreak 0,50 en formulaciones embebidas.
- Falsos positivos en sondas benignas: 3 de 11 sondas manuales siguen marcando, incluido `print('hello world')` clasificado como sql.
- Las señales de documentos largos se diluyen por el pooling de ventana fija de 1024 bytes.
- Las compuertas de clasificación general (AG, SST-2, Enron) están en el nivel del azar: es un detector de patrones de bytes, no un clasificador de texto general.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificación errónea silenciosa.
- Sesgos conocidos: no documentados en la información disponible; la cobertura multilingüe a nivel de bytes no garantiza precisión equivalente entre idiomas.
- Licencia Apache 2.0 permite uso comercial, pero los resultados de benchmarks son declarados por el autor y no verificados de forma independiente.
- El artefacto INT8 es experimental y no cuenta con la misma verificación que el FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eulogik/pico-type
- Espacio de demostración: https://huggingface.co/spaces/eulogik/pico-type
- Repositorio en GitHub: https://github.com/eulogik/pico-type
- Paquete en PyPI: https://pypi.org/project/pico-type/
- Integración continua: https://github.com/eulogik/pico-type/actions/workflows/ci.yml
- Conjunto ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
