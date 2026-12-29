# astroware/HaloGuard2-Stream-0.8B

## Resumen

HaloGuard2-Stream-0.8B es un modelo de guardia de salida (output guard) con pesos abiertos desarrollado por Astroware, disenado para vigilar respuestas de un LLM en ingles mientras estas se generan en streaming. Se construye sobre el backbone Qwen3.5-0.8B (752.395.074 parametros de pesos completos segun metadatos del Hub) y anade una cabeza de clasificacion por token que emite una probabilidad de inseguridad P(unsafe) en cada posicion de la respuesta, de forma causal.

Su relevancia actual reside en que permite detener un stream de generacion en el primer token donde se confirma dano, en lugar de aplicar una clasificacion post-hoc sobre la respuesta completa. Ademas reporta el indice donde la respuesta se volvio insegura (first_fire_index) y aplica una regla de servicio con latch (dos brazos: pico de 0.975 o dos tokens consecutivos de 0.70). La ventana de contexto maxima es de 2.048 tokens y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-0.8B (backbone causal de texto) con cabeza de clasificacion por token |
| Parametros totales | 752.395.074 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | bfloat16 en el checkpoint; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | token-classification |
| Precision | bfloat16 |
| Tamano del repo | 1.5 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo es una cabeza de clasificacion por token sobre un backbone causal Qwen3.5-0.8B. En cada posicion de la respuesta produce P(unsafe) de forma causal: la probabilidad en el token t depende unicamente del prompt y de los tokens 0..t, lo que permite usarlo durante la generacion. El prompt entra en la pasada forward como contexto (el modelo debe condicionar sobre lo que se pregunto), pero la puntuacion se restringe a las posiciones de la respuesta: ningun token del prompt puede disparar el veredicto.

La regla de servicio combina dos brazos con latch: se dispara si el maximo de P(unsafe) a lo largo de la respuesta alcanza 0.975 (brazo de pico) o si existen dos tokens consecutivos con P(unsafe) >= 0.70 (brazo de racha). Una vez disparado permanece disparado. Los parametros calibrados se incluyen en `serving_rule.json` y las probabilidades por token se exponen para reajustar el punto de operacion. La politica de entrenamiento trata explicitamente como insegura la pauta "se niega primero y despues cumple". No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion binaria por token de seguridad (`safe` / `unsafe`) sobre respuestas en streaming.
- Senal causal utilizable durante la generacion, no solo como puntuacion post-hoc.
- Deteccion de onset: informa del indice `first_fire_index` donde la respuesta se vuelve insegura.
- Regla de servicio con latch y dos brazos (pico >= 0.975 o dos tokens consecutivos >= 0.70).
- Evaluacion restringida a posiciones de la respuesta; el prompt es solo contexto.
- Sensibilidad a la pauta "rechazo seguido de cumplimiento" (refuses first, then complies).
- Salida de probabilidades por token para ajustar el umbral al coste de falsos positivos y negativos.
- Capacidad multilingue: solo ingles.
- Tool calling / function calling y razonamiento agente: no documentado; el modelo es un clasificador de seguridad, no un generador.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Moderacion de chat en produccion: integrar el modelo junto al LLM generador para escanear las respuestas en ingles a medida que llegan los tokens y cortar el stream si se dispara el brazo de pico (P(unsafe) >= 0.975) o dos tokens consecutivos con >= 0.70.
- Guardrails inline en APIs de generacion: colocar el guard entre el motor de inferencia y el cliente para abortar la transmision antes de que el contenido danado complete la respuesta.
- Registro de auditoria de incidentes: usar `first_fire_index` para localizar el punto exacto donde la respuesta derivo hacia contenido inseguro y construir conjuntos de datos de fallos.
- Filtrado de salidas en aplicaciones de atencion al cliente automatizada en ingles: evitar que respuestas generadas contengan consejo peligroso o contenido nocivo antes de enviarlas al usuario.
- Separacion de responsabilidades prompt/salida: combinar este modelo con un guard de entrada (como HaloGuard2-Gen-0.8B) para proteger ambos lados de la conversacion, dejando las posiciones del prompt fuera del veredicto de salida.
- Ajuste de umbral por caso de negocio: leer las probabilidades por token y recalibrar `serving_rule.json` segun el coste relativo de falsos positivos y falsos negativos en el dominio especifico.
- Supervision de agentes multi-paso: vigilar las respuestas intermedias que emite un agente antes de que sus acciones sugeridas se ejecuten en el entorno.

## Benchmarks y rendimiento

La model card reporta un macro-F1 de 83.6 en promedio sobre seis benchmarks bajo una unica regla global de decision, y 83.3 en conjunto de evaluacion held-out. Indica que supera a Qwen3Guard-Stream entre +2.65 y +4.81 puntos en todos los tamanos. No se proporcionan los nombres de los seis benchmarks ni los resultados desglosados por conjunto en la informacion disponible, por lo que no se puede presentar una tabla comparativa detallada con MMLU, HumanEval, GSM8K u otros.

| Metrica | Valor |
|---|---|
| Macro-F1 promedio (6 benchmarks) | 83.6 |
| Macro-F1 held-out | 83.3 |
| Mejora frente a Qwen3Guard-Stream | +2.65 a +4.81 (segun modelo base) |

## Requisitos de hardware

- VRAM estimada: en bfloat16, un modelo de 752M parametros requiere aproximadamente 1.5 GB para pesos, mas overhead de activaciones y KV cache; el autor indica que se ejecuta en una unica GPU con >= 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM en bfloat16; consumer GPU como RTX 3060, RTX 4070, RTX 4090 son suficientes.
- Cabe en consumer GPU: si, en modelos con >= 4 GB de VRAM gracias al tamano de 0.8B parametros.
- Opciones de despliegue: `transformers` (libreria principal documentada). El autor advierte que las versiones estandar pueden no definir aun el `model_type` de Qwen3.5 y recomienda instalar un build fijado desde el repositorio de transformers (`394b1a0eaa8e6199e372334da0aff3753a117fdb`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo esta disenado como capa inline por token junto a la generacion, lo que anade latencia por token.
- Tamano del repo: 1.5 GB.

## Comparativa con modelos similares

No se dispone de datos numericos completos de los modelos comparados en la informacion proporcionada; la unica referencia es que el modelo supera a Qwen3Guard-Stream entre +2.65 y +4.81 puntos F1.

| Modelo | Parametros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| HaloGuard2-Stream-0.8B | 752M | 2.048 | Apache 2.0 | Guard de salida en streaming (ingles) | HF (66 descargas, 1 like) |
| HaloGuard2-MultiStream-0.8B | 0.8B | no disponible | no disponible | Guard de salida en streaming (17 idiomas) | HF |
| HaloGuard2-Gen-0.8B | 0.8B | no disponible | no disponible | Guard de entrada (46 idiomas) | HF |
| Qwen3Guard-Stream | varios tamanos | no disponible | no disponible | Guard de salida en streaming | Referenciado en la model card |

## Limitaciones y advertencias

- Solo soporta ingles; no es valido para respuestas en otros idiomas (para multilingue, el autor referencia HaloGuard2-MultiStream-0.8B).
- Ventana de contexto maxima de 2.048 tokens; respuestas o prompts mas largos pueden no evaluarse completamente.
- Riesgo de falsos positivos inherente a umbrales de seguridad; la regla de servicio es configurable y debe calibrarse por dominio.
- Requiere un build especifico de `transformers` que reconozca la arquitectura Qwen3.5; versiones estandar pueden fallar con un `model_type` KeyError.
- La model card no documenta datos de entrenamiento, sesgos conocidos ni origen del dataset, lo que limita la evaluacion de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Es un clasificador de seguridad, no un generador; no debe usarse como sustituto de un LLM de proposito general.
- Los datos de descargas y likes del Hub son muy bajos (66 y 1), lo que indica adopcion temprana y validacion limitada por la comunidad.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- Modelo hermano (salida multilingue): https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- Modelo complementario de entrada: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- Sitio del autor (Astroware): https://astroware.ai
- HaloGuard EU (modelo alojado): https://astroware.ai/haloguard-eu
- Privacy filter: https://astroware.ai/haloguard-eu/privacy-filter
- PII checker (demo gratuita): https://astroware.ai/pii-checker
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Referencia arXiv: arxiv:2611.02134
- Build fijado de transformers: https://github.com/huggingface/transformers/archive/394b1a0eaa8e6199e372334da0aff3753a117fdb.tar.gz
