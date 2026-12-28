# manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo

## Resumen

`qwen2.5-0.5b-ticket-triage-lora-dpo` es un adaptador LoRA con ajuste fino por DPO sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario `manavshrivastava`. Su tarea es concreta: clasificar tickets de soporte en una de cuatro colas (`billing`, `technical`, `account`, `feature_request`) y devolver el resultado como JSON estricto con la cola asignada y una razon breve.

El adaptador se construye en dos fases: primero un ajuste supervisado (SFT) con LoRA de rango 16 y alpha 32 sobre 256 filas, y despues un ajuste con DPO sobre 32 pares de preferencia. El objetivo del DPO es aumentar el margen de preferencia entre respuestas correctas y respuestas erroneas o demasiado verbosas, no necesariamente mejorar la precision.

Su relevancia es limitada y experimental: el propio autor reconoce que el margen de preferencia sube de 5,04 a 8,98, pero la precision de cola en un conjunto de prueba de 8 tickets sinteticos ya era perfecta (8/8) tras el SFT. Es, por tanto, una demostracion de metodologia de ajuste con DPO mas que un modelo desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible (el adaptador LoRA no indica su recuento en la informacion; el modelo base tiene 0,5B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento consta de dos etapas. En la primera se realiza SFT con LoRA de rango r=16 y alpha=32, con la perdida calculada solo sobre los tokens de completado (completion-only), usando 256 filas del conjunto `manavshrivastava/enterprise-ticket-triage`. En la segunda se aplica DPO sobre 32 pares de preferencia, con beta 0,1 y tasa de aprendizaje 5e-6; los log-probabilidades de referencia se precalcularon a partir del adaptador SFT congelado.

Los pares de preferencia se construyeron por reglas, no por juicio humano: la respuesta elegida tiene la cola correcta, JSON estricto y una razon corta; la rechazada tiene una cola incorrecta o prosa verbosa. La perdida DPO pasa de 0,0065 en el paso 16 a 0,0001 en el paso 32, el margen de preferencia sube de 5,04 a 8,98 y la precision de pares se mantiene en 1,0 durante todo el entrenamiento. El propio autor senala que esto indica que el modelo SFT ya preferia las respuestas elegidas y que el DPO principalmente agudizo el margen.

## Capacidades

- Generacion de texto y clasificacion de tickets de soporte en cuatro colas: `billing`, `technical`, `account` y `feature_request`.
- Salida en JSON estricto con la cola asignada y una razon breve.
- Generacion conversacional heredada del modelo base.
- Capacidad multilingue limitada al ingles segun la model card.
- No hay soporte documentado de tool calling, function calling, agentes ni vision.
- No hay modo de razonamiento ni etiquetas think documentadas.

## Casos de uso

- Enrutamiento de tickets en un helpdesk: el adaptador devuelve la cola y la razon en JSON, lo que permite integrarlo directamente en un flujo de asignacion automatica de tickets.
- Preclasificacion de correos de soporte: permite etiquetar bandejas de entrada antes de que un agente humano revise el caso.
- Prototipado de pipelines de triage: sirve como punto de partida barato (0,5B) para validar la logica de enrutamiento antes de usar modelos mayores.
- Investigacion sobre DPO: el repositorio documenta un caso reproducible de ajuste DPO sobre pares construidos por reglas, util para estudiar cuando el DPO aporta o no mejora real.
- Clasificacion ligera en entornos con poca VRAM: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en hardware modesto.
- Filtrado previo en canales de soporte de bajo volumen: permite separar consultas de facturacion de incidencias tecnicas con un coste computacional minimo.
- Base para ampliar el conjunto de preferencias: el autor indica que hace falta un conjunto mayor y mas dificil para medir un beneficio real del DPO.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador SFT | Adaptador DPO |
|---|---|---|---|
| Validez JSON (8 tickets sinteticos) | 8/8 | 8/8 | 8/8 |
| Precision de cola (8 tickets sinteticos) | 3/8 | 8/8 | 8/8 |

Los datos provienen de una evaluacion con 8 tickets sinteticos en modo greedy. El autor advierte que el DPO no mejora la precision respecto al SFT en este conjunto reducido; el beneficio observable es la agudizacion del margen de preferencia (de 5,04 a 8,98). No hay benchmarks publicos adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 0,5B, el requisito es bajo (del orden de 1-2 GB en precision completa y menos con cuantizacion, aunque no se aporta medicion).
- GPU recomendadas: no disponible en la model card; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en consumer GPU: si, dado el tamano del modelo base (0,5B).
- Opciones de despliegue: PEFT/vLLM/llama.cpp/Ollama no se documentan explicitamente; el modelo se distribuye como adaptador PEFT sobre safetensors, por lo que requiere cargar el modelo base y el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-ticket-triage-lora-dpo | 0,5B base + LoRA | No disponible | Precision de cola 8/8 en 8 tickets sinteticos | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Precision de cola 3/8 en el mismo conjunto | Apache 2.0 | Hugging Face |
| Adaptador SFT (qwen2.5-0.5b-ticket-triage-lora) | 0,5B base + LoRA | No disponible | Precision de cola 8/8, JSON 8/8 | Apache 2.0 | Hugging Face (referenciado por el autor) |

No se dispone de datos de otros modelos comparables especializados en triage de tickets en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con tickets sinteticos en ingles y cuatro colas gruesas; no hay evidencia de generalizacion a datos reales.
- Las razones devueltas son plantillas; la variabilidad linguistica es muy baja.
- El conjunto de evaluacion tiene solo 8 tickets, por lo que las metricas no son estadisticamente significativas.
- Los pares de preferencia se generaron por reglas y no por juicio humano, lo que limita el valor del ajuste DPO.
- El propio autor advierte de que el beneficio del DPO es la agudizacion del margen, no una ganancia de precision.
- Solo soporta ingles; el uso en otros idiomas no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de datos sinteticos y evaluacion reducida desaconsejan su uso directo en produccion sin validacion adicional.
- Riesgo de alucinacion inherente a modelos de 0,5B, especialmente en la generacion de razones cuando el ticket es ambiguo.

## Enlaces

- Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT referenciado: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora
- Conjunto de datos: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
