# kirankunapuli/gemma-4-e2b-think-small-lora

## Resumen

Gemma 4 E2B Think Small es un adaptador LoRA de rango 16 entrenado sobre el modelo base Gemma 4 E2B instruction-tuned (en su variante cuantizada a 4 bits de Unsloth), desarrollado por el usuario kirankunapuli. El objetivo del proyecto es convertir un modelo de lenguaje pequeno (SLM) en un solucionador fiable de problemas aritmeticos con formato estructurado, mediante ajuste fino supervisado sobre 6.000 soluciones trabajadas generadas por un solver automatico. El adaptador anade 24.158.208 parametros entrenables y se publica bajo licencia Apache 2.0.

El modelo aborda un problema concreto: los SLM tienden a divagar, agotar el limite de generacion y fallar en tareas de razonamiento cuantitativo de varios pasos. La propuesta del autor es entrenar al modelo para que emita una traza de razonamiento valida (etiquetas reasoning y answer) y llegue a un valor final correcto con un consumo de tokens muy inferior. En la evaluacion retenida de 200 preguntas, el modelo ajustado pasa de 0/200 a 152/200 de exito estricto, con un 99,5% de trazas con formato valido.

La relevancia actual radica en su eficiencia: con el modo thinking desactivado, el adaptador resuelve las mismas 40 preguntas que el modelo base con un 52% menos de tokens generados (222 frente a 458), manteniendo el mismo score estricto de 27/40. Esto lo hace atractivo para despliegues con restricciones de latencia y coste en entornos de computacion cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con adaptador LoRA (QLoRA) |
| Parametros totales | No disponible (adaptador: 24.158.208 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | NF4 (4 bits, double quant) para el base; adaptador en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con computo en BF16 sobre un modelo base congelado cuantizado a 4 bits NF4. El rango del adaptador es 16, con alpha 32, dropout 0.05 y 24.158.208 parametros entrenables. El entrenamiento consistio en una epoca, 375 pasos de optimizador, learning rate 2e-4, batch efectivo de 2 x 8 acumulaciones y secuencia maxima de 768 tokens. La ejecucion completo en 924,4 segundos con un pico de 13,11 GiB de memoria CUDA.

Los datos de entrenamiento proceden del dataset `kirankunapuli/verified-reasoning-traces`, con 6.000 ejemplos de entrenamiento, 240 de validacion y 200 de test congelado. Las trazas siguen el esquema schema-v3 (el test congelado conserva schema-v2). El objetivo es response-only, es decir, solo se calcula la perdida sobre la respuesta del modelo. Las cuatro familias de tareas aritmeticas cubiertas son: precios por tramos, conversion de unidades, dias laborables y asignacion ponderada. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos con traza estructurada (etiquetas reasoning y answer).
- Resolucion de problemas cuantitativos: precios por tramos, conversion de unidades, calculo de dias laborables y asignacion ponderada.
- Formato de salida estricto: valor final como numero o fecha YYYY-MM-DD, sin simbolos de moneda, separadores de miles ni unidades.
- Modo thinking opcional (desactivado por defecto en la evaluacion), con canal de razonamiento separado.
- Soporte de conversacion multi-turno mediante plantilla de chat (roles system, user, assistant).
- Capacidades multimodales heredadas del base Gemma 4 E2B (carga via `AutoModelForImageTextToText`), aunque no evaluadas en este adaptador.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Automatizacion de calculo de precios por tramos: el modelo genera la traza de calculo y el total final en formato numerico limpio, lo que permite integrarlo en pipelines de facturacion sin post-procesado complejo.
- Conversion de unidades en entornos tecnicos: convierte magnitudes (galones a cuartos, etc.) con redondeo half-up configurable y devuelve el valor en el formato solicitado.
- Calculo de dias laborables entre fechas: util para sistemas de planificacion y RRHH que necesitan fechas de vencimiento en formato YYYY-MM-DD.
- Asignacion ponderada de recursos o costes: reparte cantidades segun pesos con trazabilidad paso a paso, adecuado para herramientas de presupuestacion.
- Verificacion de soluciones aritmeticas en entornos educativos: el modelo expone cada paso con sus numeros, lo que facilita la revision por parte de un humano o de un sistema de validacion.
- Inferencia de bajo coste en produccion: con thinking desactivado consume un 52% menos de tokens que el base con el mismo acierto, lo que reduce latencia y coste en servicios de alta frecuencia.
- Generacion de datos sinteticos de razonamiento: las trazas con formato valido (199/200) sirven como material de entrenamiento para otros modelos o para construir datasets verificados.

## Benchmarks y rendimiento

Evaluacion retenida sobre 200 preguntas, decodificacion greedy, thinking desactivado, limite de 384 tokens, mismo base cuantizado a NF4:

| Dominio o metrica | Base | Ajustado |
|---|---:|---:|
| Precios por tramos | 0/50 | 40/50 |
| Conversion de unidades | 0/50 | 43/50 |
| Dias laborables | 0/50 | 24/50 |
| Asignacion ponderada | 0/50 | 45/50 |
| Exito estricto | 0/200 | 152/200 |
| Formato de traza valido | 0/200 | 199/200 |
| Limite de generacion alcanzado | 195/200 | 1/200 |

Ganancia pareada: +76 puntos porcentuales (intervalo bootstrap del 95%: +70 a +82). McNemar exacto p = 3,50 x 10⁻⁴⁶.

Comprobacion de modo thinking (40 preguntas balanceadas, limite de 768 tokens incluyendo el canal de razonamiento):

| Modelo | Thinking | Tokens generados (media) | Exito estricto | Limite alcanzado | Tiempo de generacion |
|---|---|---:|---:|---:|---:|
| Base | off | 722 | 1/40 | 30/40 | 115 s |
| Base | on | 768 | 0/40 | 40/40 | 111 s |
| Ajustado | off | 222 | 27/40 | 0/40 | 74 s |
| Ajustado | on | 458 | 27/40 | 1/40 | 176 s |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 13,11 GiB de pico en entrenamiento con QLoRA; en inferencia con carga NF4 el consumo es inferior, aunque no se publica una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 16 GB de VRAM (RTX 4090, A100, H100). El ejemplo oficial usa `device_map={"": 0}` en una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantizacion NF4.
- Opciones de despliegue: transformers con bitsandbytes y PEFT (ruta oficial del ejemplo), llama.cpp/Ollama si se usa el modelo fusionado con Q8_0 publicado por el autor, vLLM y TGI no documentados para este adaptador.
- Latencia y throughput: en la comprobacion de 40 preguntas, el modelo ajustado con thinking desactivado tarda 74 s en dos lotes de 20 (frente a 115 s del base); con thinking activado, 176 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito estricto (200 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Think Small (este) | No disponible (adaptador LoRA) | No disponible | 152/200 | Apache 2.0 | Hugging Face (adaptador y fusionado Q8_0) |
| Gemma 4 E2B base (it) | No disponible | No disponible | 0/200 | Gemma license (segun base) | Hugging Face |
| Alternativas SLM de razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos de la competencia en la informacion proporcionada, por lo que la comparativa se limita al base y a las cifras publicadas por el autor.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- El entrenamiento se limita a cuatro familias de tareas aritmeticas; el rendimiento fuera de ese dominio no esta evaluado.
- El dominio de dias laborables es el mas debil (24/50), con una tasa de acierto notablemente inferior al resto.
- El modelo base se cargo cuantizado a NF4; los pesos del adaptador estan en BF16, pero el comportamiento puede diferir si se usa otra ruta de cuantizacion.
- El test congelado usa schema-v2 mientras que entrenamiento y validacion usan schema-v3, lo que introduce una discrepancia de formato no cuantificada.
- Riesgo de alucinacion en pasos intermedios: aunque el formato de traza sea valido, el valor final puede ser incorrecto (48 de 200 casos fallidos en la evaluacion).
- El modo thinking no mejora el acierto (27/40 en ambos modos) y duplica el tiempo de generacion, por lo que no aporta valor en produccion.
- Licencia Apache 2.0 para el adaptador; el uso comercial del base Gemma 4 E2B depende de los terminos de su propia licencia.
- El repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora
- Modelo fusionado y Q8_0: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small
- Dataset de trazas verificadas: https://huggingface.co/datasets/kirankunapuli/verified-reasoning-traces
- Demo interactiva: https://huggingface.co/spaces/kirankunapuli/reasoning-slm-lab
- Codigo fuente: https://github.com/kirankunapuli/llm-think-small
- Script de evaluacion de thinking: https://github.com/kirankunapuli/llm-think-small/blob/main/build/evaluate_thinking.py
- Resumen de benchmarks: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora/blob/main/benchmark.json
- Log de entrenamiento: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora/blob/main/train_summary.json
- Recetas de particion y versiones: https://huggingface.co/kirankunapuli/gemma-4-e2b-think-small-lora/tree/main/repro
