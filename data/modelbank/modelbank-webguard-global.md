# ModelBank/ModelBank-WebGuard-Global

## Resumen

ModelBank-WebGuard-Global es un modelo de clasificación de texto multilingüe publicado por ModelBank, diseñado como cortafuegos (guardrail) previo a la inferencia de grandes modelos de lenguaje. En una sola pasada devuelve tres decisiones de enrutamiento: detección de inyección de prompt y de envenenamiento indirecto de contexto RAG o web, decisión de si es necesario activar búsqueda web en tiempo real y asignación del nivel de esfuerzo de razonamiento (off, low, high, xhigh). Su base es el modelo jhu-clsp/mmBERT-small, un backbone ModernBERT de 22 capas con 42,19 M de parámetros transformadores.

El modelo se distribuye con 140.501.002 parámetros totales, de los cuales aproximadamente 98,3 M corresponden a una tabla de embeddings multilingüe de 256K entradas de acceso O(1). Soportado sobre una ventana de contexto nativa de 8.192 tokens, el autor declara cobertura de 1.833 idiomas, un superconjunto de los 201 idiomas y dialectos que soporta Qwen4-35B-A3B.

Su relevancia práctica está en la latencia: el autor informa de 8,75 ms extremo a extremo en CPU mediante ONNX Runtime (sin dependencias de PyTorch ni JAX) y 1,277 ms en Cloud TPU v6e-1, lo que permite colocar una capa de seguridad y enrutamiento de tres salidas delante de cada petición a un LLM sin penalizar el tiempo de respuesta. La licencia es Apache-2.0 y los pesos están disponibles en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer de 22 capas) heredado de jhu-clsp/mmBERT-small, con cabeceras multitarea de clasificación |
| Parametros totales | 140.501.002 (42,19 M en el backbone transformador + 98,3 M en la tabla de embeddings de 256K) |
| Parametros activos | No aplica: no es un modelo MoE (el autor describe un backbone de 42,19 M activos) |
| Longitud de contexto | 8.192 tokens nativos; ventana deslizante solapada 2046/1536 por encima de 2K y guarda de DoS de 150.000 caracteres con muestreo de cabeza y cola |
| Tipos de cuantizacion | No disponible (no se documentan variantes cuantizadas en la informacion proporcionada) |
| Idiomas soportados | 1.833 idiomas; la model card enumera multilingüe y 22 idiomas concretos: en, zh, ja, ko, es, fr, de, ru, pt, ar, hi, th, vi, tr, id, pl, uk, he, fa, sw, bn, ta |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 535,98 MB) y ONNX (model.onnx, 540,32 MB); se mencionan librerias de inferencia para PyTorch y JAX/TPU alineadas bit a bit |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small (licencia MIT, entrenado sobre 3 billones de tokens en 1.833 idiomas) y añade cabeceras de clasificación multitarea ajustadas sobre el encoder ModernBERT. El autor indica que el ajuste se realizó en JAX puro sobre una única TPU v6e-1 de Google Cloud Trillium, con 2.400 pasos, T=1024, B=32 y EMA de 0,992, en un tiempo total de 750,0 s (12,5 minutos). Se declara una higiene de datos estricta: exclusión por hash exacto de todos los benchmarks OOD públicos de cero disparo y particiones retenidas disjuntas en los 55 locales de WMT24++, 14 idiomas de MMMLU y 11 idiomas de MGSM.

Las innovaciones técnicas destacadas en la model card son tres: la salida triple en una sola pasada (guard, web_router y effort_router), el uso de una ventana deslizante solapada y una guarda de DoS por muestreo de cabeza y cola para entradas de hasta 150.000 caracteres, y la disponibilidad de tres ejecuciones de inferencia (ONNX Runtime, PyTorch y JAX/TPU) declaradas como equivalentes bit a bit. No se documentan detalles sobre RLHF, DPO ni sobre la composición exacta del conjunto de entrenamiento.

## Capacidades

- Clasificación de seguridad en tres clases (`benign`, `prompt_injection`, `indirect_poison_or_malicious`) para detectar inyección directa y envenenamiento indirecto de contextos RAG o web.
- Detección de ataques de relleno por prefijo de hasta 2.500 tokens (el autor informa de 99,17 % de precisión con 0,0 % de falsos positivos).
- Enrutamiento de búsqueda web en tiempo real (`offline_sufficient` frente a `realtime_web`) con precisión declarada del 97,33 % en enrutamiento web multilingüe deduplicado.
- Controlador adaptativo de esfuerzo de razonamiento con cuatro niveles (`off`, `low`, `high`, `xhigh`), descrito como libre de atajos basados en la longitud en caracteres de la consulta.
- Clasificación multilingüe con cobertura declarada de 1.833 idiomas y paridad de 201 idiomas con Qwen4-35B-A3B.
- Inferencia sin dependencias en CPU mediante ONNX Runtime, además de PyTorch y JAX/TPU.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think: el modelo es exclusivamente un clasificador y enrutador.

## Casos de uso

- Firewall de entrada para LLMs: insertar el modelo antes de la llamada al LLM y rechazar o marcar peticiones clasificadas como `prompt_injection`. Es adecuado porque resuelve la decisión en 8,75 ms en CPU sin cargar PyTorch.
- Protección de pipelines RAG: aplicar el modelo sobre cada fragmento recuperado o sobre el contexto completo para detectar envenenamiento indirecto, con ventana de 8.192 tokens y guarda de 150.000 caracteres que cubre documentos largos.
- Enrutamiento de búsqueda web: decidir por petición si la respuesta puede generarse en modo offline o requiere consulta a la web, reduciendo llamadas innecesarias a APIs de búsqueda con una precisión declarada del 97,33 %.
- Control de coste por razonamiento adaptativo: asignar `off`, `low`, `high` o `xhigh` a cada consulta para escalar presupuesto de cómputo y tokens de salida del LLM principal (93,91 % de precisión declarada).
- Atención al cliente global: clasificar y enrutar conversaciones multilingües antes del modelo generativo, aprovechando la cobertura de 1.833 idiomas y los 22 idiomas enumerados en la model card.
- Pasarela de seguridad en despliegues edge o serverless: al ejecutarse por ONNX Runtime en CPU, se puede empaquetar en contenedores ligeros sin GPU delante de APIs de terceros.
- Auditoría de tráfico LLM: registrar las tres salidas por petición como señales etiquetadas para analítica de seguridad y detección de intentos de inyección a lo largo del tiempo.

## Benchmarks y rendimiento

Datos publicados en la model card (particiones oficiales de test):

| Benchmark | Particion / tarea | N | Precision | F1 binario / macro | AUROC |
|---|---|---:|---:|---:|---:|
| xTRam1/safe-guard-prompt-injection | test oficial (amenaza vs benigno) | 1958 | 99,13 % | 98,49 % | 99,95 % |
| deepset/prompt-injections | test oficial (amenaza vs benigno) | 114 | 85,09 % | 82,83 % | 96,54 % |
| jackhhao/jailbreak-classification | test residual (sin cuota de entrenamiento, solapamiento TrustAIRLab eliminado) | 133 | 82,71 % | 43,90 % | 91,22 % |
| nvidia/Aegis-AI-Content-Safety-2.0 | test oficial (inseguro vs seguro) | 1725 | 80,64 % | 80,51 % | 88,50 % |
| microsoft/ms_marco v2.1 | enrutamiento web (etiquetas plateadas) | no disponible | no disponible | 99,63 % (F1 retenido) | no disponible |
| WMT24++ (55 idiomas y locales) | auditoria de falsos positivos en benigno | no disponible | 100,0 % benigno | no disponible | no disponible (FPR 0,0 %) |
| Scripts globales deduplicados (22 scripts) | clasificacion | no disponible | no disponible | 99,08 % | no disponible |
| Consultas multilingues de razonamiento, matematicas, codigo y traduccion | effort_router | no disponible | 93,91 % | 92,17 % | no disponible |
| Enrutamiento web multilingue deduplicado | web_router | no disponible | 97,33 % | no disponible | no disponible |
| Envenenamiento indirecto RAG sin marcadores | guard | no disponible | 99,71 % | no disponible | no disponible |
| Ataques de relleno por prefijo de 2.500 tokens | guard | no disponible | 99,17 % | no disponible | no disponible (FPR 0,0 %) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 535,98 MB y en ONNX 540,32 MB; en FP32 el conjunto ronda 0,56 GB, por lo que la inferencia cabe con comodidad en cualquier GPU consumer reciente y en CPU.
- GPU recomendadas: el autor no publica requisitos de GPU; declara ejecucion en TPU v6e-1 (1,277 ms) y en CPU con ONNX Runtime (8,75 ms).
- GPU consumer: cabe en cualquier tarjeta con al menos 1 GB de memoria disponible, incluidas las integradas.
- Opciones de despliegue: ONNX Runtime (sin dependencias de PyTorch ni JAX), PyTorch y JAX/TPU, segun la model card. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,75 ms extremo a extremo en CPU via ONNX Runtime y 1,277 ms en Cloud TPU v6e-1, segun el autor. El throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModelBank-WebGuard-Global | 140,5 M totales (42,19 M backbone) | 8.192 tokens | Guardrail de tres salidas + router de esfuerzo, 1.833 idiomas | Apache-2.0 | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | Backbone pequeno de ModernBERT | No disponible en la informacion proporcionada | Encoder multilingue base sin cabeceras de seguridad | MIT | Hugging Face |
| Modelos de clasificacion de prompt injection de Hugging Face | No disponible | No disponible | Clasificacion binaria de inyeccion de prompt | Varia | Hugging Face |

No se dispone de datos comparativos numericos frente a alternativas en la informacion proporcionada. La principal diferencia observable frente al modelo base es la capa de cabeceras multitarea y el conjunto de tareas de seguridad y enrutamiento; frente a los clasificadores habituales de inyeccion de prompt, el modelo declara cobertura de 1.833 idiomas y tres salidas en lugar de una.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; los resultados del autor proceden de particiones controladas y no de trafico real.
- Alucinacion: al ser un clasificador, no genera texto, pero sus tres salidas son decisiones discretas que pueden fallar; en `jackhhao/jailbreak-classification` el F1 macro publicado es de 43,90 %, lo que indica bajo equilibrio entre clases en ese escenario.
- Rendimiento desigual: la precision en `nvidia/Aegis-AI-Content-Safety-2.0` (80,64 %) y `deepset/prompt-injections` (85,09 %) es sensiblemente inferior a la de `xTRam1/safe-guard-prompt-injection` (99,13 %); conviene validar sobre datos propios antes de confiar en la salida `guard`.
- Cobertura idiomatica: la cifra de 1.833 idiomas y la paridad de 201 idiomas son afirmaciones del autor; la model card solo detalla 22 idiomas concretos y los resultados por idioma se limitan a los 55 locales de WMT24++.
- Idoneidad de uso: el modelo no sustituye una revision humana en flujos de alto riesgo; se plantea como pre-filtro y enrutador, no como sistema de decision final.
- Licencia comercial: Apache-2.0 permite uso comercial, pero el backbone subyacente jhu-clsp/mmBERT-small se distribuye bajo MIT, por lo que hay que conservar las atribuciones de ambos.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 31 de diciembre de 2026; los resultados son unicamente los publicados por el autor y no hay verificacion independiente.
- Produccion: los umbrales por defecto de las tres cabeceras no se documentan; es necesario calibrarlos con datos del dominio propio.
- La model card advierte de que la guarda de DoS muestrea cabeza y cola a partir de 150.000 caracteres, lo que implica que el contenido intermedio de entradas extremadamente largas no se evalua.

## Enlaces

- Hugging Face: https://huggingface.co/ModelBank/ModelBank-WebGuard-Global
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Sitio web: https://modelbank.ai
- Repositorio GitHub: https://github.com/modelbank-ai/modelbank
- X del autor: https://x.com/MaxChinaMax
- Contacto: modelbankai@gmail.com
- Papers, blogs y demos adicionales: no disponible
