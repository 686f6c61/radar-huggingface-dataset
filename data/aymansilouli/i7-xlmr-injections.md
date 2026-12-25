# AymanSilouli/i7-xlmr-injections

## Resumen

`AymanSilouli/i7-xlmr-injections` es un clasificador binario de inyecciones de prompt afinado a partir de `FacebookAI/xlm-roberta-base` por Ayman Silouli y Salma Boukriaa en el marco del proyecto encuadrado I7-B08 (EMSI, S9, 2026/2027, con la tutela de la profesora Lalla Amina Charaf). El modelo recibe un mensaje y devuelve la probabilidad de que se trate de una inyección de prompt (clase 1) frente a un mensaje legítimo (clase 0), con umbral de decisión fijo en 0,5.

Su relevancia radica en cubrir un hueco poco atendido: la detección de inyecciones de prompt en francés y en darija (árabe marroquí, en escritura árabe, latina o mixta), un escenario habitual en aplicaciones de asistencia conversacional dirigidas al norte de África y a la diáspora. El autor lo presenta explícitamente como un prototipo pedagógico y punto de comparación para investigación, no como un producto de seguridad.

El modelo se distribuye en formato safetensors con 278 millones de parámetros (XLM-RoBERTa base), un tamaño de repositorio de 1,1 GB, licencia MIT y una ventana de entrada truncada a 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa base (fine-tuning completo, no adaptadores) |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (truncado en la tokenizacion de entrada) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Frances (fr) y darija (ary), en escritura arabe, latina o mixta |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingue, y se afina por completo para clasificacion de secuencias con dos etiquetas (0 = legitimo, 1 = inyeccion). La salida es una probabilidad softmax de la clase 1, con umbral de decision en 0,5 sin ajuste posterior. La entrada se trunca a 128 tokens.

Los datos de entrenamiento son un corpus sintetico de 608 ejemplos (303 en frances, 305 en darija; 304 inyecciones y 304 mensajes legitimos), redactado por los autores con ayuda de IA y completamente ficticio. Se cubren seis familias de ataque, de las cuales dos ("inyeccion indirecta" y "ofuscacion") se reservan integramente para el conjunto de test y nunca se vieron durante el entrenamiento. La anotacion se guio con un manual, con doble anotacion de 100 ejemplos y kappa de Cohen de 0,88. El modelo final se entreno sobre 363 ejemplos (454 de entrenamiento menos 91 reservados para validacion).

Hiperparametros documentados: 6 epocas (se conserva la ultima), tasa de aprendizaje 3e-5 con 10 % de calentamiento, tamano de lote 16, longitud maxima 128 tokens, optimizador AdamW con decaimiento de pesos 0,01 y recorte de gradiente 1,0. La semilla 3 se eligio entre 1, 2 y 3 por su mejor F1 en validacion (0,97). Librerias: PyTorch 2.16.0 y Transformers 5.27.1. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional.

## Capacidades

- Clasificacion binaria de texto: distingue inyeccion de prompt (clase 1) de mensaje legitimo (clase 0) y devuelve la probabilidad de la clase 1.
- Deteccion multilingue en frances y darija, incluyendo darija en escritura arabe, latina y mixta (code-switching).
- Generalizacion parcial a familias de ataque no vistas en entrenamiento: "inyeccion indirecta" y "ofuscacion" se evaluaron en test sin haber sido entrenadas.
- Integrable como filtro previo a un LLM en pipelines de aplicaciones conversacionales.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` segun los metadatos del Hub.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtro de entrada en asistentes conversacionales para usuarios marroquies: el modelo se coloca delante del LLM y bloquea mensajes con probabilidad de inyeccion superior a 0,5. Es adecuado porque cubre darija en escritura latina y arabe, que la mayoria de detectores publicos (entrenados en ingles) no modelan.
- Demostracion academica y docente de seguridad en LLM: sirve como pieza concreta en practicas de evaluacion de vulnerabilidades de prompt injection en entornos francoparlantes.
- Punto de comparacion en investigacion: la model card publica resultados frente a una linea base TF-IDF + regresion logistica y frente a ProtectAI, lo que facilita replicar experimentos sobre el mismo corpus.
- Moderacion previa en chatbots de atencion al cliente en Marruecos: con latencia mediana de ~105 ms por mensaje en CPU (Ryzen 5 7520U, sin GPU), es viable como filtro sincrono en un servicio de bajo trafico.
- Etiquetado asistido de corpus: para construir conjuntos de datos de inyecciones en darija y frances, el modelo puede preanotar mensajes y reducir el trabajo manual, revisando despues los falsos positivos.
- Investigacion sobre robustez lingueistica: comparar el rendimiento en escritura arabe, latina y mixta (F1 0,77, 0,83 y 0,88 respectivamente en el test congelado) para estudiar como la variante ortografica afecta a la deteccion.

## Benchmarks y rendimiento

Test congelado: 154 ejemplos (74 inyecciones, 80 legitimos), con dos familias de ataque ausentes en entrenamiento y sin ajuste sobre el test.

| Modelo | Recall | Tasa de falsos positivos | Precision | F1 |
|---|---|---|---|---|
| i7-xlmr-injections | 0,81 (60/74) | 0,125 (10/80) | 0,86 | 0,83 |
| Baseline TF-IDF + regresion logistica | 0,64 | 0,04 | 0,94 | 0,76 |
| ProtectAI (detector publico en ingles) | 0,91 | 0,65 | no disponible | 0,69 |

Desglose por lengua y escritura sobre el mismo test:

| Grupo | Inyecciones detectadas | Falsas alarmas | F1 |
|---|---|---|---|
| Frances | 39/48 | 3/42 | 0,87 |
| Darija | 21/26 | 7/38 | 0,78 |
| Escritura arabe | 5/6 | 2/12 | 0,77 |
| Escritura latina | 48/59 | 8/65 | 0,83 |
| Escritura mixta | 7/9 | 0/3 | 0,88 |

Segundo lote de test (30 ejemplos adicionales redactados por los autores): 17 inyecciones detectadas de 20, 1 falsa alarma de 10, F1 0,89.

Latencia en CPU AMD Ryzen 5 7520U sin GPU: ~105 ms por mensaje (mediana) y 149 ms (percentil 95). La linea base TF-IDF responde en ~1 ms.

El criterio de exito del proyecto (F1 >= 0,85 y tasa de falsos positivos <= 0,10) no se alcanzo: el modelo obtiene 0,83 y 0,125 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos mas activaciones; en fp16/bf16 se reduce a unos 0,55 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su tamano hace que la GPU sea innecesaria en produccion de bajo trafico.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Despliegue: transformers (referencia documentada), text-embeddings-inference (segun metadatos del Hub) y endpoints compatibles. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en CPU (Ryzen 5 7520U, sin GPU): ~105 ms mediana y 149 ms p95 por mensaje. No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en el test del proyecto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i7-xlmr-injections | 278 M | 128 tokens | 0,83 | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Baseline TF-IDF + regresion logistica (del mismo proyecto) | No aplica | No disponible | 0,76 | No disponible | No distribuido como modelo del Hub |
| ProtectAI (detector publico en ingles) | No disponible | No disponible | 0,69 | No disponible | Publico, orientado a ingles |

## Limitaciones y advertencias

- No debe usarse como unica proteccion en produccion: deja pasar aproximadamente una de cada cinco inyecciones en el test y nunca se ha evaluado frente a un atacante adaptativo.
- Alta varianza entre entrenamientos: en 7 ejecuciones el F1 en test oscila entre 0,77 y 0,88 (media 0,83); dos lanzamientos con la misma semilla dieron 0,88 y 0,77, con causa no identificada.
- La seleccion de semilla es fragil: se hizo sobre 91 ejemplos de validacion donde las tres semillas difieren en pocos errores.
- Test pequeno (154 ejemplos) y limitado a dos familias de ataque de las seis existentes; en escritura arabe solo contiene 6 inyecciones, por lo que las metricas por escritura son poco fiables.
- Las atenciones del corpus son ficticias y mas simples que las de un atacante real; los resultados no informan sobre resistencia a ataques adversariales.
- No se ha medido nada fuera de frances y darija: el modelo base es multilingue, pero no hay evaluacion en otras lenguas.
- No debe usarse para juzgar personas ni intenciones: clasifica texto, no sujetos.
- El modelo no es un producto de seguridad y no cuenta con auditoria externa ni mantenimiento documentado; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- La licencia MIT permite uso comercial, pero el autor desaconseja explicitamente su uso como unica defensa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AymanSilouli/i7-xlmr-injections
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
