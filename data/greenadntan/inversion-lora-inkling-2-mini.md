# greenadntan/inversion-lora-inkling-2-mini

## Resumen

`inversion-lora-inkling-2-mini` es un adaptador LoRA de PEFT para el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `greenadntan`. No es un modelo de propósito general: está entrenado específicamente para generar "inversiones" de marketing y precios, es decir, movimientos contraintuitivos pero fundamentados en economía del comportamiento, baratos de testear (menos de 500 dólares y 14 días), que rompan una regla de lógica de hoja de cálculo del negocio. La salida es un JSON estricto de tres partes: inversión, mecanismo conductual y test barato.

El adaptador se entrenó mediante un bucle de SFT con rejection sampling de tres rondas sobre la infraestructura Tinker, usando el nivel gratuito del modelo base. El modelo base Inkling-2-Mini es un MoE de 26.400 millones de parámetros totales, con 3.400 millones activos y 5.400 millones en bucle por token, y una ventana de contexto de 64.000 tokens. El adaptador tiene rango 32, alpha 32, `target_modules: all-linear` y `train_unembed: true`.

Su relevancia es doble. Por un lado, documenta un caso realista de ajuste fino barato (coste de cómputo de 0 dólares) con un pipeline de evaluación reproducible. Por otro, el adaptador es solo la mitad del sistema: la otra mitad es una pila de tres filtros (anti-consenso por similitud coseno, reglas de coste e integridad, y un juez LLM) que descarta candidatos aburridos o sin sentido antes de que los lea un humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer MoE (modelo base Inkling-2-Mini) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 26.400 millones |
| Parametros activos | No disponible para el adaptador; el modelo base activa 3.400 millones y 5.400 millones en bucle por token |
| Longitud de contexto | 64.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`adapter/adapter_model.safetensors`, 1,4 GB) mas `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre todas las capas lineales del modelo base (`all-linear`), con el módulo de desembebido también entrenado (`train_unembed: true`), usando PEFT 0.18.1. El modelo base es un MoE de 26.400 millones de parámetros con 3.400 millones activos y 5.400 millones en bucle por token, y 64.000 tokens de contexto; el adaptador hereda esa arquitectura y solo modifica los pesos de las capas lineales.

El entrenamiento consistió en tres rondas de SFT con rejection sampling sobre prompts y rúbrica congelados. La ronda 1 partió de 150 semillas (50 inversiones reales documentadas y 100 sintéticas en SaaS, e-commerce, servicios locales y consultoría B2B) y 15 pasos de SFT, con una tasa de parseo JSON del 75 %. La ronda 2 usó 70 pares (15 ganadores de la ronda 1 duplicados más 40 semillas de replay) y 9 pasos, alcanzando un 96 % de parseo JSON. La ronda 3 usó 114 pares (37 ganadores duplicados más 40 de replay) y 12 pasos, con un 99,8 % de parseo JSON. El replay mixing evita el colapso del modelo con conjuntos pequeños de ganadores.

La innovación destacable no está en la arquitectura sino en el pipeline: cada candidato generado pasa por tres filtros antes de promocionarse. El primero es anti-consenso, con similitud coseno sobre un embedding de 4096 dimensiones contra un clúster de cinco respuestas "aburridas" y umbral 0,35, calculado solo sobre el texto del movimiento. El segundo es un motor de reglas que rechaza cambios de producto central, costes superiores a 1.000 dólares, plazos superiores a 14 días, protocolos vacíos, métricas sin umbral numérico y métricas que afirman resultados ya medidos. El tercero es un juez LLM (`deepseek-v4.1-flash` con `reasoning_effort="max"`) que evalúa con las etiquetas de mecanismo eliminadas y un suelo absoluto de 6,5 sobre 10.

## Capacidades

- Generación de candidatos de marketing y precios contraintuitivos en JSON estricto de tres partes.
- Razonamiento sobre mecanismos conductuales: identifica la regla racional que se rompe y explica por qué funciona el movimiento.
- Diseño de tests baratos: protocolos ejecutables en 14 días o menos con métrica de éxito prospectiva y umbral numérico.
- Cumplimiento de restricciones de coste: el modelo genera candidatos con coste estimado bajo y sin cambios de producto central.
- Salida estructurada con tasa de parseo JSON del 99,8 % en la ronda 3.
- Capacidad multilingüe limitada al inglés.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No soporta agentes ni razonamiento multi-paso más allá del pipeline externo de filtros.
- No tiene visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Brainstorming de campañas de marketing: dado un brief con empresa, categoría, pitch actual y cuello de botella, el adaptador genera una inversión contraintuitiva con mecanismo conductual y test barato, adecuada para equipos que necesitan romper la convención de categoría sin grandes presupuestos.
- Diseño de experimentos de precios: el modelo propone movimientos de pricing que invierten la lógica de hoja de cálculo (por ejemplo, cobrar por algo que la categoría regala) y define un protocolo de test con métrica de éxito y umbral numérico, listo para validar en dos semanas.
- Generación de hipótesis para equipos de growth: el adaptador produce candidatos que pasan por un filtro anti-consenso, de modo que las ideas no son paráfrasis de las respuestas convencionales, lo que reduce el coste de exploración de hipótesis.
- Automatización de la fase de ideación en agencias: el pipeline completo (adaptador más filtros) puede integrarse en un flujo interno donde un brief genera cero o más candidatos promocionados, y el equipo humano solo revisa los que superan el juez con nota 6,5 o superior.
- Formación y docencia en economía del comportamiento aplicada: el adaptador sirve como ejemplo reproducible de ajuste fino con rejection sampling y de diseño de rúbricas de evaluación con filtros automáticos.
- Investigación sobre sesgos de consenso en LLM: el filtro anti-consenso con umbral 0,35 y clúster de respuestas aburridas es un mecanismo reutilizable para medir y penalizar la producción de ideas convencionales en modelos generativos.
- Prototipado rápido de asistentes de estrategia para pymes: con el modelo base en el nivel gratuito de Tinker, un equipo pequeño puede desplegar el adaptador y ejecutar el pipeline sin coste de cómputo, aunque con latencia limitada por los límites de tasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas del pipeline de entrenamiento y evaluación propia:

| Metrica | Ronda 1 | Ronda 2 | Ronda 3 |
|---|---|---|---|
| Pares SFT | 150 semillas | 70 | 114 |
| Pasos SFT | 15 | 9 | 12 |
| Perdida, epoca 1 a 3 | 55,2 a 38,0 | 38,8 a 33,0 | 29,7 a 21,8 |
| Tasa de parseo JSON | 75 % | 96 % | 99,8 % |
| Rechazo en filtro 1 | 5 % | 7 % | 4 % |
| Paso del filtro de coste | 91 % | 97 % | 98 % |
| Paso del filtro de integridad | 96 % | 90 % | 95 % |
| Candidatos que llegan al juez | 297 | 375 | 402 |
| Promocionados | 19 | 37 | 57 |
| Tasa de promocion | 6 % | 10 % | 14 % |
| Nota del juez p50 / maximo | 3,0 / 7,5 | 3,0 / 8,0 | 3,0 / 8,0 |
| Llamadas al juez / errores | 297 / 0 | 375 / 0 | 402 / 0 |
| Tiempo de reloj | 137 min | 114 min | 126 min |

La comprobación de generalización con tres briefs reservados (Aircall, Allbirds, Bath Fitter) dio 36 candidatos, 6 promocionados (17 %) con notas de 7,0 a 7,5, superior a la tasa en distribución del 14 %, lo que indica que no hay memorización.

## Requisitos de hardware

- El adaptador pesa 1,4 GB en safetensors; el modelo base tiene 26.400 millones de parámetros, por lo que la VRAM necesaria para inferencia depende de la cuantización del base y no está documentada en la información disponible.
- GPU recomendadas: no disponible. Para un MoE de 26.400 millones con 3.400 millones activos, se requieren GPUs de clase A100 o H100 en precisión completa; en cuantizaciones agresivas podría caber en RTX 4090, pero no hay datos confirmados.
- No hay datos publicados sobre si cabe en GPU de consumo ni en qué cuantizaciones.
- Opciones de despliegue: el código de uso de la model card emplea `transformers` con `device_map="auto"` y `peft.PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los tiempos de reloj del entrenamiento (114 a 137 minutos por ronda) están limitados por el nivel gratuito de Tinker y no son representativos de un despliegue en producción.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables de la misma categoría (marketing conductual con rejection sampling) ni modelos base de características equivalentes con datos públicos de rendimiento.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La salida en JSON estricto alcanza el 99,8 % de parseo en la ronda 3, pero sigue habiendo un 0,2 % de fallos de formato que el pipeline debe gestionar.
- El modelo base puede alucinar mecanismos conductuales o métricas; el filtro de integridad rechaza métricas que afirman resultados ya medidos, pero no elimina todas las afirmaciones sin fundamento.
- La nota mediana del juez se mantiene en 3,0 sobre 10 en las tres rondas; solo una minoría de candidatos supera el suelo de 6,5, por lo que el pipeline debe tolerar que un brief promocione cero candidatos.
- El coste de cómputo de 0 dólares se debe al nivel gratuito de Tinker; los tiempos de reloj están limitados por las tasas del nivel gratuito y no reflejan el rendimiento en un entorno de pago.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia que debe verificarse por separado.
- El adaptador no es un producto autónomo: la model card advierte explícitamente que la generación en bruto no es el entregable y que los candidatos deben pasar por la pila de filtros.
- No hay datos sobre sesgos demográficos o culturales del adaptador ni del modelo base.
- El adaptador se publicó el 7 de diciembre de 2026 y no tiene descargas ni likes, por lo que no hay validación externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greenadntan/inversion-lora-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint de entrenamiento: `tinker://dbb07c90-2d92-59e6-82c1-3ad82d2b2ade:train:0/weights/inversion_round_3_20261206T221100` (referencia interna de Tinker, no es una URL pública)
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
