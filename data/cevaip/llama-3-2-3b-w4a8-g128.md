# CevaIP/Llama-3.2-3B-W4A8-g128

## Resumen

Llama-3.2-3B-W4A8-g128 es una version cuantizada del modelo meta-llama/Llama-3.2-3B publicada por CevaIP (CEVA). No es un modelo nuevo entrenado desde cero, sino un checkpoint derivado que aplica cuantizacion de pesos a INT4 (grupo 128) y activaciones a INT8 mediante la herramienta propietaria CEVA LiteML, con el objetivo de servir como entrada al flujo NeuPro-M: exportacion a ONNX QDQ y compilacion con el compilador de grafos de CEVA para despliegue en hardware de borde.

El modelo conserva la arquitectura transformer decoder-only del Llama-3.2-3B original (2.197 millones de parametros reales en safetensors, segun el repo), pero sustituye los pesos en bfloat16 por inicializadores INT4/INT8 y anade nodos QuantizeLinear/DequantizeLinear en el grafo exportado. La cuantizacion es round-to-nearest (RTN) con escalas de activacion calibradas sobre un 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens.

Su relevancia es acotada y muy especifica: no esta pensado como modelo de proposito general para inferencia en la nube, sino como artefacto intermedio para validar y compilar modelos Llama en aceleradores CEVA NeuPro-M. La licencia es llama3.2, heredada del modelo base, y el checkpoint solo se carga con LiteML instalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2-3B), cuantizado W4A8-g128 |
| Parametros totales | 2.197.466.168 (dato real en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no especificada en la model card; la exportacion ONNX usa `--context_len 2048` como valor de ejemplo |
| Tipos de cuantizacion | Pesos INT4 simetrico grupo 128 (escalas bfloat16); activaciones INT8 simetrico dinamico grupo 128; `lm_head` pesos INT8 por canal; embeddings, norms y KV cache en bfloat16 |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2, no declarados en la ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (checkpoint LiteML formato 2.0); exportable a ONNX QDQ opset 21 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B: un transformer decoder-only con atencion causal estandar, sin innovaciones de atencion lineal ni state space. El checkpoint no ha sido reentrenado; el proceso aplicado es exclusivamente de cuantizacion post-entrenamiento (PTQ) con metodo round-to-nearest (RTN), usando escalas de activacion obtenidas por calibracion sobre el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens.

El detalle tecnico relevante esta en el esquema de cuantizacion mixta: 253 capas cuantizadas en formato LiteML 2.0; los matmuls de atencion `matmul_qkt` y `matmul_pv` mantienen pesos sin cuantizar pero activaciones INT8 (dinamicas por cabeza y token en un caso, estaticas por tensor en el otro); `lm_head` usa pesos INT8 simetricos por canal con activaciones INT8 estaticas por tensor; y embeddings, normas y KV cache permanecen en bfloat16. El resultado es un grafo ONNX QDQ con longitud de secuencia simbolica y KV cache estatico dimensionado por `--context_len`, que sirve prefill, decode y calculo de perplejidad en un unico grafo.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama-3.2-3B.
- Razonamiento basico y respuesta a preguntas de conocimiento general, con la degradacion propia de la cuantizacion W4A8.
- Generacion de codigo y matematicas simples, en el rango esperable para un modelo de 3B.
- Soporte multilingue no declarado explicitamente en la ficha; depende de las capacidades del modelo base.
- Exportacion a ONNX QDQ (opset 21) para compilacion con el compilador de grafos CEVA y despliegue en NeuPro-M.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Validacion de flujos de cuantizacion: sirve como checkpoint de referencia para comprobar que la cadena LiteML -> QDQ ONNX -> compilador CEVA produce grafos correctos antes de invertir en modelos mayores.
- Despliegue en aceleradores de borde CEVA NeuPro-M: el modelo esta disenado explicitamente como entrada del flujo NeuPro-M, por lo que su uso natural es la inferencia en hardware de borde con presupuesto de memoria y potencia restringido.
- Pruebas de regresion de toolchain: al tener benchmarks reproducibles (perplejidad en wikitext-2 y cinco tareas de lm-evaluation-harness), permite detectar regresiones entre versiones de LiteML o del compilador.
- Evaluacion comparativa de esquemas de cuantizacion: util para medir la perdida de calidad de W4A8-g128 frente a otras recetas (por ejemplo W8A8 o W4A16) sobre el mismo modelo base.
- Prototipado de asistentes de texto de baja latencia en dispositivos: con 2.7 GB de repo y pesos INT4, es viable en plataformas embebidas con memoria limitada, siempre que el runtime LiteML este disponible.
- Investigacion sobre degradacion por cuantizacion: la tabla de recuperacion por tarea (95,4% en arc_easy, 96,6% en hellaswag, 100,1% en winogrande) ofrece un punto de partida para estudiar que capacidades resisten mejor la cuantizacion agresiva.

## Benchmarks y rendimiento

| Benchmark | Metrica | meta-llama/Llama-3.2-3B | CevaIP/Llama-3.2-3B-W4A8-g128 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad (menor es mejor) | 8,745 | 10,014 | +14,5% (relativo) |
| arc_easy | acc_norm | 71,84 | 68,56 | 95,4% |
| hellaswag | acc_norm | 73,99 | 71,45 | 96,6% |
| piqa | acc | 76,39 | 75,57 | 98,9% |
| openbookqa | acc_norm | 40,40 | 39,60 | 98,0% |
| winogrande | acc | 69,22 | 69,30 | 100,1% |

Perplejidad medida sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. Precisiones en porcentaje, obtenidas con lm-evaluation-harness con el numero de shots por defecto de cada tarea. La recuperacion es la puntuacion de este modelo como porcentaje de la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,7 GB; con pesos INT4 y overhead de activaciones, el checkpoint cabe en menos de 4 GB de memoria, aunque el runtime LiteML y el grafo ONNX anaden consumo adicional no cuantificado en la ficha.
- GPU recomendadas: no se especifican en la model card; el destino declarado es hardware CEVA NeuPro-M, no GPU de proposito general.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090), aunque no hay datos publicados de latencia ni throughput en GPU.
- Opciones de despliegue: el checkpoint requiere LiteML instalado e importado antes de `from_pretrained`; para produccion en borde, exportacion a ONNX QDQ y compilacion con el compilador CEVA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` aparece en los metadatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Llama-3.2-3B-W4A8-g128 | 2,197 M | no disponible | W4A8-g128 (LiteML) | llama3.2 | Hugging Face, requiere LiteML |
| meta-llama/Llama-3.2-3B | 3,21 M (nominal) | 128K | bfloat16 | llama3.2 | Hugging Face, transformers |
| Llama-3.2-3B-Instruct (variante oficial) | 3,21 M (nominal) | 128K | bfloat16 | llama3.2 | Hugging Face, transformers |

No se dispone de datos de benchmarks de alternativas cuantizadas comparables en la informacion proporcionada; la comparativa se limita al modelo base y su variante instruct. La diferencia clave frente al base es la perdida de calidad medida (perplejidad +14,5%) a cambio de un checkpoint de 2,7 GB y compatibilidad con el flujo NeuPro-M.

## Limitaciones y advertencias

- Degradacion medible de calidad: la perplejidad sube un 14,5% respecto al modelo base, y tareas como arc_easy y hellaswag pierden entre un 3,4% y un 4,6% de precision absoluta.
- Dependencia de toolchain propietaria: la carga requiere LiteML instalado e importado antes de `from_pretrained`; sin el, el checkpoint no es utilizable con transformers estandar.
- Sin soporte declarado de vLLM, llama.cpp u Ollama: el despliegue en produccion fuera del ecosistema CEVA no esta documentado.
- Idiomas no declarados: la ficha no especifica cobertura linguistica; se hereda la del modelo base, con el riesgo anadido de que la cuantizacion puede afectar de forma desigual a idiomas de bajos recursos.
- Riesgo de alucinacion: inherente a un modelo de 3B, agravado por la cuantizacion INT4 de pesos.
- Licencia llama3.2: incluye restricciones de uso comercial y obligaciones de atribucion; el texto completo esta en el repositorio como `LICENSE`. Cualquier uso comercial debe revisarse contra los terminos de Meta.
- Soporte limitado: la model card indica "provided as is, for evaluation on CEVA NeuPro-M"; el soporte requiere contactar con un representante de CEVA.
- Sin datos de latencia, throughput ni consumo energetico publicados: no es posible estimar el rendimiento real en produccion a partir de la informacion disponible.
- Fecha de creacion en el Hub (2026-11-30) y numero de descargas (5) sugieren un artefacto de evaluacion interna mas que un modelo con adopcion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Llama-3.2-3B-W4A8-g128
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del modelo base en GitHub (Meta Llama): https://github.com/meta-llama/llama-models
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Web de CEVA NeuPro-M: https://www.ceva-ip.com/product/ceva-neupro-m/
- Web de CEVA LiteML: https://www.ceva-ip.com/product/ceva-liteml/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset wikitext-2-raw-v1: https://huggingface.co/datasets/Salesforce/wikitext
