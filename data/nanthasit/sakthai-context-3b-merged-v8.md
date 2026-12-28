# Nanthasit/sakthai-context-3b-merged-v8

## Resumen

SakThai Context 3B, merged v8, es un ajuste fino de Qwen2.5-3B-Instruct desarrollado por Nanthasit (colección SakThai, House of Sak) y publicado en Hugging Face el 25 de diciembre de 2026. Su propósito es especializar un modelo de 3.000 millones de parámetros en el uso de herramientas: generación de llamadas a funciones en JSON, selección de la herramienta adecuada y, sobre todo, abstención cuando ninguna herramienta encaja. El modelo se distribuye con los pesos completos en float16 tras fusionar el adaptador QLoRA.

La relevancia de esta versión no está en mejorar la capacidad bruta de tool calling respecto al modelo base —de hecho, queda ligeramente por debajo—, sino en corregir su principal defecto práctico: la tendencia a invocar herramientas innecesariamente. En el conjunto BFCL v3 (Python, 1.240 filas) obtiene 83,6 en precisión de llamadas frente a 84,1 de Qwen2.5-3B-Instruct, pero sube de 64,6 a 80,4 en la métrica de irrelevancia, es decir, en reconocer cuándo no debe llamar a ninguna función.

El modelo está pensado para pipelines de agentes ligeros en inglés, con licencia Qwen Research (solo uso no comercial). El propio autor advierte de que existe una versión posterior, v8.1, que corrige buena parte de las debilidades conocidas y alcanza 86,5 y 78,8 en las mismas métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), base Qwen2.5-3B-Instruct |
| Parametros totales | 3B (según el modelo base; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en float16) |
| Idiomas soportados | Inglés (entrenado y evaluado solo en inglés) |
| Licencia | Qwen Research License Agreement (uso no comercial) |
| Formato de pesos | safetensors (float16, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 decoder-only de Qwen2.5-3B-Instruct y se obtiene mediante QLoRA con rango 16, alfa 32 y tasa de aprendizaje 1e-4, con secuencias de hasta 1.280 tokens. Tras el ajuste, el adaptador se fusiona en los pesos completos en float16, por lo que la inferencia no requiere PEFT ni adaptadores adicionales. Se seleccionó el checkpoint final a fuerza completa tras evaluar 360 conversaciones de validación.

Los datos provienen del dataset Nanthasit/sakthai-cycle-suite-v1 (versión 2.0.1, commit 5831944), con 11.307 ejemplos tras filtrado y 2 épocas de entrenamiento. Las preguntas de entrenamiento se compararon contra todos los splits de BFCL v3 y contra sakthai-bench v1, v2 y v3, eliminando las coincidencias exactas para evitar contaminación. El entrenamiento se ejecutó en una única NVIDIA L40S con torch 2.16.0, transformers 5.24.1, trl 1.20.0, peft 0.22.0 y datasets 5.2.0, y duró 1 hora y 52 minutos.

No se reporta RLHF ni DPO en la información disponible. La innovación destacable es la fusión completa del adaptador para simplificar el despliegue y el ajuste específico de la calibración de llamadas (el equilibrio entre invocar y abstenerse), que es donde se concentra la mejora.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Qwen.
- Tool calling y function calling: emite cada llamada como JSON dentro de etiquetas tool_call.
- Selección de herramienta y encadenamiento de varias llamadas con la misma herramienta o con herramientas distintas.
- Abstención calibrada: reconoce cuándo no es necesaria ninguna herramienta (80,4 en BFCL v3 Irrelevance frente a 64,6 del base).
- Razonamiento de varios pasos limitado por el contexto disponible, orientado a flujos de agente.
- Razonamiento y código heredados del modelo base Qwen2.5-3B-Instruct, aunque no se han evaluado de forma específica en esta versión.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes de atención al cliente: el modelo decide si debe consultar una API (pedido, estado de cuenta) o responder directamente, con una tasa de falsos positivos de llamada notablemente menor que el modelo base, lo que reduce costes y latencia en producción.
- Enrutamiento de consultas en asistentes internos: gracias a su capacidad de elegir entre varias herramientas y de abstenerse, sirve para decidir si un mensaje va a una búsqueda, a una base de datos o se responde directamente.
- Automatización de tareas administrativas: generación de llamadas a APIs de calendario, correo o CRM a partir de lenguaje natural, validando los parámetros JSON antes de ejecutarlos.
- Pipelines de CI/CD con agentes ligeros: su tamaño de 3B permite ejecutarlo en una GPU de consumo para ejecutar comprobaciones o invocar scripts internos en entornos de integración.
- Prototipado de asistentes basados en function calling: ofrece una alternativa de bajo coste computacional para validar diseños de herramientas antes de pasar a modelos mayores.
- Evaluación comparativa de calibración en llamadas: puede utilizarse como modelo de referencia para medir la tasa de invocaciones innecesarias frente a Qwen2.5-3B-Instruct.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre BFCL v3, preguntas Python, 1.240 filas, decodificación greedy, float16:

| Modelo | Llamadas a herramienta (AST) | Sin llamada necesaria (irrelevancia) |
|---|---:|---:|
| **v8 (este modelo)** | **83,6** | **80,4** |
| Qwen2.5-3B-Instruct | 84,1 | 64,6 |
| SakThai v6 | 78,1 | 76,3 |
| xLAM-2-3b | 87,0 | 67,5 |

Desglose por tipo de pregunta:

| | Una herramienta | Elegir herramienta | Misma herramienta, varias llamadas | Varias herramientas |
|---|---:|---:|---:|---:|
| **v8** | 90,5 | 87,5 | 78,5 | 78,0 |
| Qwen2.5-3B-Instruct | 94,0 | 90,0 | 72,5 | 80,0 |

Además, con la penalización por repetición desactivada, v8 obtiene 84,7 y 77,5, frente a 85,0 y 67,5 del base. El verificador oficial de BFCL da 84,2 a v8 y 84,7 a Qwen. Sobre la validación propia el autor obtiene 96,2 para v8 y 69,0 para Qwen, pero advierte de que esa diferencia no se traslada a BFCL. No se han publicado resultados en sakthai-bench-v2.

## Requisitos de hardware

- Los pesos publicados ocupan 6,2 GB en float16; la inferencia en esa precisión requiere del orden de 7-8 GB de VRAM (cifra estimada a partir del tamaño del repo, no verificada).
- Cabe en GPU de consumo con 8-12 GB de VRAM, como RTX 4080, RTX 4090 o RTX 5080, en float16; con cuantización a 8 o 4 bits podría entrar en GPUs de 4-6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas para mayor rendimiento: NVIDIA L40S (utilizada en entrenamiento), A100, H100 para despliegues concurrentes.
- Opciones de despliegue: transformers (probado con 4.51.3 y 5.24.1, mismo resultado en 62 preguntas de prueba), text-generation-inference y cualquier servidor compatible con safetensors de Qwen2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | BFCL v3 AST | Irrelevancia | Licencia |
|---|---|---:|---:|---:|---|
| SakThai v8 | 3B | Tool calling | 83,6 | 80,4 | Qwen Research (no comercial) |
| Qwen2.5-3B-Instruct | 3B | Generalista | 84,1 | 64,6 | Qwen Research (no comercial) |
| xLAM-2-3b | 3B | Tool calling | 87,0 | 67,5 | No disponible en la información |

SakThai v8 es un modelo de 3B especializado en tool calling. Frente a Qwen2.5-3B-Instruct, mantiene la calidad de llamada mientras reduce drásticamente las invocaciones innecesarias. Frente a xLAM-2-3b, queda algo por debajo en precisión de llamada pero muy por encima en abstención. La versión v8.1 del propio autor mejora ambos ejes (86,5 y 78,8), por lo que debería considerarse para despliegues nuevos.

## Limitaciones y advertencias

- En 125 de los 150 errores de llamada de v8 en BFCL, el número de llamadas era correcto pero un nombre o un valor estaba mal: omite parámetros opcionales solicitados (por ejemplo, unidades) y acorta ubicaciones ("Chicago" en lugar de "Chicago, IL").
- Solo entrenado y evaluado en inglés; no se ha validado para otros idiomas.
- Licencia Qwen Research: uso no comercial. No puede desplegarse en productos comerciales sin licencia adicional.
- Riesgo de alucinación de parámetros: se recomienda validar los valores JSON antes de ejecutar acciones con coste, envío de mensajes o borrado de datos.
- La brecha de rendimiento en su propio conjunto de validación (96,2 frente a 69,0) no se traslada a BFCL, lo que sugiere sobreajuste al dominio de entrenamiento.
- Existe una versión más reciente (v8.1) que corrige buena parte de las debilidades conocidas; v8 puede considerarse superada.
- No se han publicado números de benchmark fuera de tool calling (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8
- Versión v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Versión v6: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co
- Benchmark BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
