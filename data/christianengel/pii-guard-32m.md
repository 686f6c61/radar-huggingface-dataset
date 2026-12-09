# christianengel/pii-guard-32m

## Resumen

pii-guard-32m es un modelo de clasificación de tokens (token-classification) especializado en la detección de información personal identificable (PII) y credenciales en texto en inglés. Lo desarrolla christianengel y se construye sobre jhu-clsp/ettin-encoder-32m, un encoder de la familia ModernBERT con RoPE, lo que le permite procesar secuencias de hasta 8.192 tokens en una sola pasada sin necesidad de trocear el texto en fragmentos de 512 tokens.

El modelo resuelve un problema concreto: la redacción automática de datos sensibles en logs, tickets, documentos y pipelines de datos antes de que lleguen a sistemas de terceros o a modelos de lenguaje. Detecta 12 categorías prácticas de PII y credenciales (persona, email, teléfono, dirección, fecha, documento oficial, financiero, médico, credencial, dispositivo de red, organización y otros identificadores) mediante etiquetado BIO con 25 etiquetas en total.

Su relevancia actual radica en tres factores: el tamaño reducido (32 millones de parámetros, 128 MB en FP32), la licencia Apache-2.0 que permite uso comercial sin restricciones, y la disponibilidad de variantes ONNX (FP32, FP16 e INT8) que habilitan inferencia en navegador vía WebGPU/WASM y despliegue sin PyTorch. Con un Micro-F1 de 0,9705 en el test bloqueado de gretelai/gretel-pii-masking-en-v1, ofrece una alternativa ligera y desplegable en el borde frente a soluciones basadas en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE), base jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.040.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion dinamica per-channel, excluye proyecciones GeGLU Wo y la cabeza de clasificacion) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredado de jhu-clsp/ettin-encoder-32m. ModernBERT incorpora RoPE (rotary position embeddings) y atencion con soporte de contexto largo, lo que permite procesar 8.192 tokens sin el troceado a 512 tokens tipico de los encoders BERT clasicos. La cabeza de clasificacion emite 25 etiquetas BIO correspondientes a 12 categorias de entidades.

El entrenamiento se realizo sobre el split oficial de 50.000 documentos de gretelai/gretel-pii-masking-en-v1 (Apache-2.0), con aumentacion de superficie anti-Faker: diversificacion de dominios de email mas alla de @example.org, partes locales con puntos, IPs privadas RFC1918 (192.168.x.x, 10.x.x.x), direcciones MAC, claves de API realistas con prefijos sk_live_, ghp_ y AKIA, y logs y tickets cortos de 1-2 frases. Ademas se aplico concatenacion multi-documento en un 15% de los casos hasta 2.048 tokens. No se menciona en la informacion disponible el uso de RLHF o DPO; se trata de un modelo discriminativo de etiquetado, no generativo.

La innovacion tecnica destacable es la paridad ONNX: las variantes ONNX FP32 y FP16 mantienen un 100% de coincidencia en el argmax de tokens respecto a PyTorch, con una diferencia maxima de logits de 0,000092 y 0,010481 respectivamente. La variante INT8 conserva un 95,09% de coincidencia.

## Capacidades

- Deteccion de PII en 12 categorias: PERSON, EMAIL, PHONE, ADDRESS, DATE_TIME, GOV_ID, FINANCIAL, MEDICAL, CREDENTIAL, NETWORK_DEVICE, ORG e ID_OTHER.
- Deteccion de credenciales y secretos: claves de API con prefijos realistas (sk_live_, ghp_, AKIA), contrasenas y tokens.
- Deteccion de infraestructura de red: IPs privadas RFC1918 y direcciones MAC.
- Procesamiento de contexto largo: hasta 8.192 tokens en una sola pasada, sin troceado a 512 tokens.
- Ejecucion en navegador via transformers.js con WebGPU o WASM (demo en Hugging Face Spaces).
- Inferencia sin PyTorch mediante la libreria y CLI protortyp/pii-guard.
- Etiquetado BIO a nivel de span con estrategia de agregacion simple.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de clasificacion de tokens.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Redaccion de logs en produccion: el modelo procesa lineas de log y tickets de 1-2 frases (escenario contemplado en el entrenamiento) para enmascarar emails, IPs privadas, claves de API y datos personales antes de enviarlos a sistemas de observabilidad o almacenamiento centralizado, con latencia de 16,73 ms p50 en CPU para 256 tokens.
- Sanitizacion previa a LLM: insertar el modelo como paso de redaccion antes de enviar prompts a APIs de terceros, eliminando PII y credenciales que no deben salir de la infraestructura propia; su tamano de 32M permite ejecutarlo en la misma maquina que el cliente.
- Cumplimiento de privacidad en pipelines de datos: procesar documentos largos (hasta 8.192 tokens) en una sola pasada para anonimizar datasets antes de almacenarlos o compartirlos, evitando el coste y los errores de borde del troceado a 512 tokens.
- Redaccion en el navegador: usar la variante ONNX con transformers.js y WebGPU para enmascarar datos en formularios o editores web sin enviar el texto a un servidor, gracias a la demo en Space y a los 2,36 ms p50 en RTX 3090.
- Moderacion de contenido en foros y soporte: detectar y sustituir telefonos, emails y direcciones en conversaciones multi-turno antes de publicarlas o archivarlas, con recall de 0,973 en el test bloqueado.
- Analisis forense y auditoria de secretos: escanear repositorios de logs y tickets en busca de credenciales filtradas (categoria CREDENTIAL con F1 de 0,9782) y marcar los spans para revision humana.
- Preprocesado para entrenamiento de modelos: anonimizar corpus en ingles antes de usarlos en fine-tuning, reduciendo el riesgo de memorizacion de PII por parte de modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el test bloqueado de gretelai/gretel-pii-masking-en-v1 (5.000 documentos, 21.378 spans, evaluacion seqeval estricta a nivel de span):

| Metrica | Valor |
|---|---|
| Entity Micro-F1 | 0,9705 |
| Entity Micro-Precision | 0,9680 |
| Entity Micro-Recall | 0,9730 |
| Entity Macro-F1 (12 clases) | 0,9730 |

Rendimiento por categoria (test bloqueado y test de contexto largo de 1.000 secuencias de 1K-2K tokens):

| Categoria | Precision | Recall | F1 test | Soporte | F1 contexto largo |
|---|---|---|---|---|---|
| PERSON | 0,8958 | 0,8978 | 0,8968 | 3209 | 0,8758 |
| EMAIL | 0,9952 | 0,9971 | 0,9962 | 1049 | 0,9909 |
| PHONE | 0,9912 | 0,9989 | 0,9950 | 904 | 0,9964 |
| ADDRESS | 0,9727 | 0,9637 | 0,9682 | 1847 | 0,9569 |
| DATE_TIME | 0,9893 | 0,9950 | 0,9921 | 3805 | 0,9898 |
| GOV_ID | 0,9973 | 0,9968 | 0,9970 | 1854 | 0,9956 |
| FINANCIAL | 0,9702 | 0,9835 | 0,9768 | 1094 | 0,9810 |
| MEDICAL | 0,9708 | 0,9834 | 0,9771 | 2836 | 0,9772 |
| CREDENTIAL | 0,9760 | 0,9803 | 0,9782 | 457 | 0,9697 |
| NETWORK_DEVICE | 0,9815 | 0,9887 | 0,9851 | 1234 | 0,9920 |
| ORG | 0,9171 | 0,9568 | 0,9365 | 185 | 0,9016 |
| ID_OTHER | 0,9740 | 0,9804 | 0,9772 | 2904 | 0,9778 |

Test de contexto largo (1.000 secuencias multi-documento de 1K-2K tokens): Micro-F1 0,9650 (P 0,9626 / R 0,9673), Macro-F1 0,9671.

Latencia y paridad ONNX (entradas de 256 tokens, batch 1, mediana p50):

| Variante | Tamano | Max diff logits vs PT | Coincidencia argmax | CPU p50 | RTX 3090 p50 |
|---|---|---|---|---|---|
| PyTorch FP32 | 128,2 MB | 0,000000 | 100,00% | 26,23 ms | no disponible |
| ONNX FP32 | 128,4 MB | 0,000092 | 100,00% | 21,83 ms | 2,36 ms |
| ONNX FP16 | 64,5 MB | 0,010481 | 100,00% | 26,00 ms | 2,74 ms |
| ONNX INT8 | 97,7 MB | 9,7617 | 95,09% | 16,73 ms | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa 128,2 MB; la variante ONNX FP16 ocupa 64,5 MB y la INT8 97,7 MB. Cabe en cualquier GPU consumer actual, incluida una iGPU o incluso CPU.
- GPU recomendadas: RTX 3090 medida con 2,36 ms p50 (ONNX FP32) y 2,74 ms p50 (ONNX FP16) para 256 tokens. Cualquier GPU con soporte WebGPU sirve para la demo en navegador.
- CPU: 16,73 ms p50 con ONNX INT8, 21,83 ms con ONNX FP32 y 26,23 ms con PyTorch FP32 para 256 tokens.
- Despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (WebGPU/WASM), libreria y CLI protortyp/pii-guard sin PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos.
- Throughput: no disponible mas alla de las latencias p50 citadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos comparables de deteccion de PII (por ejemplo, modelos especializados de la familia BERT o soluciones basadas en LLM) evaluados sobre el mismo test bloqueado. La comparacion cuantitativa con alternativas queda, por tanto, no disponible.

| Aspecto | pii-guard-32m | Alternativas |
|---|---|---|
| Parametros | 32M | no disponible |
| Contexto | 8.192 tokens | no disponible |
| Micro-F1 (gretelai test) | 0,9705 | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Formatos | safetensors + ONNX (FP32/FP16/INT8) | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- La categoria PERSON es la mas debil (F1 de 0,8968 en test y 0,8758 en contexto largo), con mayor riesgo de falsos negativos en nombres poco comunes.
- ORG tambien muestra un F1 inferior (0,9365) y un soporte bajo (185 ejemplos), lo que reduce la fiabilidad de esa categoria.
- Riesgo de alucinacion no aplicable al ser un modelo discriminativo, pero si de falsos positivos y negativos en la deteccion de spans; el autor declara los resultados como no verificados de forma independiente.
- La cuantizacion INT8 reduce la coincidencia de argmax al 95,09% y eleva la diferencia de logits a 9,7617, por lo que puede degradar ligeramente la deteccion en casos limite.
- El modelo se entreno con aumentacion sintetica de credenciales y datos de red; patrones reales fuera de la distribucion del dataset (formatos regionales de documentos oficiales, telefonos no estadounidenses) pueden no detectarse.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base ettin-encoder-32m y el dataset de entrenamiento deben revisarse para confirmar compatibilidad en despliegues de produccion.
- No es un modelo generativo: no puede redactar texto por si mismo, solo etiquetar spans; la sustitucion o enmascaramiento debe implementarla la capa de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/pii-guard-32m
- Demo en navegador (WebGPU/WASM): https://huggingface.co/spaces/christianengel/pii-guard-32m-demo
- Libreria y CLI sin PyTorch: https://github.com/protortyp/pii-guard
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
