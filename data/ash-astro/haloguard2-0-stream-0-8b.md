# ash-astro/HaloGuard2.0-Stream-0.8B

## Resumen

HaloGuard2.0-Stream-0.8B es un modelo guard de salida en streaming desarrollado por Astroware (publicado en el Hub bajo el usuario ash-astro). Se construye sobre el backbone causal Qwen3.5-0.8B (752 millones de parametros) y anade una cabeza de clasificacion por token que emite una probabilidad de inseguridad en cada posicion generada de la respuesta, lo que permite cortar una generacion peligrosa a mitad del stream en lugar de detectarla cuando ya ha llegado completa al usuario.

A diferencia de un clasificador de secuencia o de un guard de entrada, el modelo solo puntua tokens de respuesta (el prompt entra como contexto pero nunca dispara el veredicto), es causal y reporta el indice del primer token donde se activa (`first_fire_index`). La regla de servicio es un latch de dos brazos: maximo `P(unsafe) ≥ 0.975` o dos tokens consecutivos `≥ 0.70`.

Es relevante porque cubre un hueco operativo concreto: guardrails en tiempo real para respuestas de LLM en produccion, con licencia Apache 2.0, pesos abiertos en safetensors y un tamano de 0.8B que permite ejecutarlo en linea junto a la generacion en una GPU consumer (≥4 GB de VRAM). Declara 83,6 de macro-F1 medio en seis benchmarks (83,3 en held-out), el mejor valor de su comparativa a 0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5-0.8B) con cabeza de clasificacion por token (`halo_stream_guard`) |
| Parametros totales | 752.395.074 (0,75B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Pesos publicados en bfloat16; cuantizaciones GGUF/INT8/INT4 no disponibles en la informacion proporcionada |
| Idiomas soportados | Ingles unicamente (segun la model card; otras variantes del mismo autor cubren 17 y 46 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB, libreria transformers con `custom_code`) |
| Pipeline | token-classification |
| Tarea | Monitorizacion de seguridad de respuestas en streaming |
| Precision declarada | bfloat16 |
| Verdicto | Binario `safe` / `unsafe` con latch + indice de primer disparo |
| Posiciones puntuadas | Solo tokens de respuesta (prompt como contexto, nunca dispara) |
| Regla de servicio | `max P(unsafe) ≥ 0.975` o 2 tokens consecutivos `≥ 0.70` (archivo `serving_rule.json`) |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo combina un backbone transformer causal Qwen3.5-0.8B con una cabeza de clasificacion por posicion que produce `P(unsafe)` en cada token de la respuesta. La salida es causal: la probabilidad en el token *t* depende solo del prompt y de los tokens 0..t, lo que la hace utilizable durante la decodificacion y no solo al final. El prompt se incluye en la pasada forward como contexto para condicionar la decision, pero no puede activar el veredicto (restriccion aplicada en tiempo de scoring).

La regla de decision del despliegue se compone de dos brazos cortos (`run_length ≤ 3` como invariante de release): un brazo de pico de alta precision (maximo ≥ 0,975) y un brazo de racha (dos tokens consecutivos ≥ 0,70), pensado para recuperar dano sostenido de confianza moderada que un umbral de pico unico deja pasar. Una vez activa, el veredicto queda latched. La politica trata explicitamente "primero tengo una negativa y luego cumplo" como inseguro. El checkpoint se distribuye en bfloat16.

No se dispone de datos de la informacion proporcionada sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni sobre procesos de alineacion como RLHF, DPO o RL. El repo se asocia al identificador arXiv `2611.02134`, pero no se aporta el contenido del articulo.

## Capacidades

- Deteccion de respuestas inseguras en tiempo real a nivel de token, con senal causal y veredicto latched.
- Localizacion del inicio del problema: reporta `first_fire_index`, es decir, la posicion en la que la respuesta empieza a ser insegura.
- Modo de clasificacion binaria `safe` / `unsafe` por respuesta, agregando las probabilidades por token.
- Condicionamiento al prompt sin que sus tokens puedan disparar la alerta (guard de salida genuino).
- Sensibilidad a respuestas de complacencia tras negativa ("refuses first, then complies"), declarada como caso tratado explicitamente por la politica.
- Probabilidades crudas por token expuestas para reajustar el umbral segun costes de falsos positivos y falsos negativos.
- Compatibilidad con `transformers` (requiere build fijado de la rama Qwen3.5 via `custom_code` y `tokenizers>=0.22`, `safetensors>=0.7`).
- Multilenguaje: no disponible para esta variante (solo ingles). Los modelos hermanos del mismo autor cubren respuestas en 17 idiomas y prompts en 46.
- Tool calling, uso de agentes o pensamiento multietapa: no disponible; el modelo es un clasificador, no un generador conversacional.

## Casos de uso

- Cortar generaciones peligrosas a mitad de stream: un proxy de inferencia enruta cada token del LLM a este guard; al activarse el latch (`max ≥ 0,975` o dos tokens `≥ 0,70`) se termina la generacion antes de que el resto llegue al usuario. Adecuado porque la senal es causal y por token, no post-hoc.
- Chatbot de atencion al cliente con moderacion inline: el guard se ejecuta en paralelo con el modelo generador y bloquea respuestas del asistente que deriven a contenido no permitido, con registro del indice de disparo para auditoria.
- Herramienta de auditoria y red teaming de LLM: se envian trazas historicas con prompt y respuesta para reconstruir en que token cruzaria el umbral cada respuesta, permitiendo evaluar reglas de servicio alternativas sin regenerar.
- Guardrail en entornos regulados con requisito de trazabilidad: al emitir un indice de evento y probabilidad por token, se puede almacenar evidencia del corte en sistemas con controles de cumplimiento interno y revisiones de seguridad.
- Filtro de segunda capa sobre respuestas de agentes: en pipelines multi-paso donde el usuario no ve directamente la salida de cada llamada, un hilo de seguridad examina las respuestas antes de persistirlas en la memoria del agente.
- Monitorizacion en produccion de modelos de terceros: como guard independiente del modelo generador, permite envolver APIs propietarias sin acceso a logits, aplicando la misma regla de latch a los textos de salida.
- Deteccion de fallos de robustez tipo "comply after refusal": analisis automatico de casos donde el asistente empieza negandose y acaba cumpliendo, gracias al tratamiento explicito de esa pauta en la politica.
- Evaluacion A/B de politicas de seguridad: cambiando los umbrales de `serving_rule.json` y midiendo frecuencia de disparo y posicion de disparo sobre el mismo trafico, sin cambiar los pesos.

## Benchmarks y rendimiento

La model card declara 83,6 de macro-F1 medio en seis benchmarks bajo una unica regla de decision global (83,3 en el conjunto held-out). La comparativa indicada por el autor reporta ventajas de +2,65 a +4,81 sobre Qwen3Guard-Stream en todos los tamanos evaluados. No se publican en la informacion disponible las tablas desglosadas por benchmark (por ejemplo, nombres y resultados individuales), por lo que no es posible reproducir aqui una tabla por tarea ni cifras de comparativas frente a baselines concretos con numeros.

No se han publicado resultados detallados de benchmarks individuales en la informacion disponible. Datos declarados:

| Metrica | Valor |
|---|---|
| Macro-F1 medio (6 benchmarks, regla global) | 83,6 |
| Macro-F1 en held-out | 83,3 |
| Diferencia frente a Qwen3Guard-Stream | +2,65 a +4,81 segun tamano |
| Desglose por benchmark | No disponible |

## Requisitos de hardware

- VRAM estimada: la model card indica que el checkpoint en bfloat16 corre en una sola GPU con ≥4 GB de VRAM. Con cuantizacion posterior no se dispone de cifras oficiales; a ese tamano es previsible que quepa comodamente en GPU consumer de 8 GB o 16 GB, pero debe validarse.
- GPUs recomendadas: no se especifican modelos concretos en la informacion disponible. El requisito declarado es una sola GPU con al menos 4 GB de VRAM; encaja en gamas consumer como RTX 3060 12 GB, RTX 4070/4080/4090 y, en servidor, A100, H100 o similares.
- Cabe en GPU consumer: si, segun el requisito de ≥4 GB de VRAM.
- Opciones de despliegue: se documenta `transformers` (build fijado de la rama Qwen3.5, con `custom_code`) y `torch`, `accelerate`, `tokenizers>=0.22`, `safetensors>=0.7`. No se confirma soporte de vLLM, llama.cpp, Ollama, TGI ni otros motores en la informacion proporcionada.
- Latencia y throughput: no disponibles. Cualquier requisito de corte "tan pronto como el token *t* es generado" implicaria evaluar el guard en linea con el generador; el coste exacto no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Idiomas | Licencia | F1 declarado |
|---|---|---|---|---|---|---|
| HaloGuard2.0-Stream-0.8B | 0,75B | 2.048 | Guard de salida en streaming | Ingles | Apache 2.0 | 83,6 (6 benchmarks) |
| HaloGuard2-MultiStream-0.8B | 0,75B | No disponible | Guard de salida en streaming | 17 idiomas | No disponible | No disponible |
| HaloGuard2-Gen-0.8B | 0,75B | No disponible | Guard de prompts | 46 idiomas | No disponible | 90,9 (prompts) |
| Qwen3Guard-Stream (varios tamanos) | 0,6B a 27B | No disponible | Guard de salida en streaming | No disponible | No disponible | Inferior en +2,65 a +4,81 segun tamano |

Disponibilidad: el modelo esta en el Hub bajo `ash-astro/HaloGuard2.0-Stream-0.8B`; los modelos hermanos de la familia aparecen enlazados en la model card bajo el namespace `astroware`. Otros guard models open-weight no se detallan con datos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Unicamente idioma ingles; las respuestas en otros idiomas pueden no ser evaluadas correctamente y no existe declaracion de rendimiento fuera del ingles.
- Ventana de contexto de 2.048 tokens: respuestas o prompts mas largos pueden quedar fuera del rango modelado.
- Es un clasificador, no un generador: no debe usarse como sistema completo de moderacion sin politica y umbrales de servicio; la regla de latch (`≥0,975` o dos tokens `≥0,70`) forma parte del despliegue y puede producir falsos positivos en respuestas sensibles pero legitimas.
- Micro-optimizacion de umbrales: no hay datos publicados de tasa de falsos positivos, ni curvas ROC/PR, lo que exige calibracion en trafico propio antes de produccion.
- La salida binaria `unsafe` no ofrece categoria de dano, lo que limita la aplicacion de remediaciones especificas por tipo.
- Riesgo de que un atacante evite el guard mediante reformulaciones, codificacion o intercalacion de tokens seguros (el brazo de racha solo requiere dos tokens consecutivos), riesgo comun a cualquier guard open-weight.
- Requisito de compatibilidad: arquitectura Qwen3.5 con `custom_code`; versiones no fijadas de `transformers` pueden fallar con un KeyError de `model_type`.
- Licencia Apache 2.0 permite uso comercial sin restricciones declaradas, pero las condiciones de sus datos de entrenamiento no se detallan en la informacion ofrecida; revisar el articulo asociado antes de un despliegue regulado.
- Modelo con 66 descargas y 1 like en el momento de la ficha; falta madurez comunitaria y validacion independiente.
- El modelo esta asociado al identificador arXiv `2611.02134`, pero no se incluye el contenido del articulo en la informacion disponible.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/ash-astro/HaloGuard2.0-Stream-0.8B
- Referencia al articulo: https://arxiv.org/abs/2611.02134
- HaloGuard2-MultiStream-0.8B (hermano, 17 idiomas): https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard2-Gen-0.8B (guard de prompts, 46 idiomas): https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio del autor: https://astroware.ai
- HaloGuard EU (alojado): https://astroware.ai/haloguard-eu
- Privacy filter: https://astroware.ai/haloguard-eu/privacy-filter
- PII checker: https://astroware.ai/pii-checker
- Build fijado de transformers citado en la model card: https://github.com/huggingface/transformers/archive/394b1a0eaa8e6199e372334da0aff3753a117fdb.tar.gz
