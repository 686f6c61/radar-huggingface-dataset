# cipherxsnier/ocean-blue-coder-3b-rft

## Resumen

Ocean Blue Coder 3B RFT es un adaptador LoRA entrenado mediante rejection sampling fine-tuning (RFT) sobre el modelo base Qwen2.5-Coder-3B-Instruct. Lo publica cipherxsnier (Thomas Lee Harvey, del proyecto AgentProof) y resuelve una tarea muy concreta: predecir el valor de retorno de una función Python a partir de su código y una llamada, con una salida final en formato `ANSWER: <literal Python>`.

El adaptador se entrenó con 3.511 trazas verificadas por ejecución real del código, no por juicio de un modelo profesor. Sobre el examen congelado CRUXEval `code_reading` (150 ítems), el adaptador obtiene entre 91 y 93 aciertos frente a los 87 del modelo base, una mejora de 3 a 6 ítems. Es relevante por su metodología reproducible y verificable criptográficamente (cadena de firmas Ed25519 con hash encadenado), más que por su rendimiento absoluto.

El repositorio ocupa 0,1 GB y contiene los pesos del adaptador en safetensors junto con los scripts de generación de datos, el bucle de entrenamiento y la cadena de evaluaciones firmadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3B en el modelo base; adaptador LoRA r16 / alpha 32 sobre todas las capas de proyección (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la del modelo base Qwen2.5-Coder-3B-Instruct es de 32.768 tokens, no confirmado en la tarjeta del adaptador) |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en fp16; el adaptador es compatible con cuantización del modelo base vía PEFT, sin cifras publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT para el adaptador; el modelo base Qwen2.5-Coder-3B-Instruct usa Qwen Research License (no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); sha256 `b645f1d2ff15a9b0b8eb0361cfcfaf37fba2ada8e96bdade06816d16500d5726` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alpha 32 sobre todas las capas de proyección del modelo base Qwen2.5-Coder-3B-Instruct. El entrenamiento usó 2 épocas, learning rate 1e-4 y pérdida calculada únicamente sobre la respuesta del asistente.

El pipeline de datos es de rejection sampling con verificación por ejecución. Se generaron 4.000 funciones Python nuevas con `gen_crux_fresh.py`; el modelo base intentó resolver cada problema 4 veces con temperatura 0,7; se conservó una respuesta solo si el scorer del examen congelado confirmaba que su línea `ANSWER:` coincidía con el valor obtenido al ejecutar el código. Se resolvieron al menos una vez 2.868 de los 4.000 problemas y se retuvieron 3.511 trazas verificadas. Ningún ítem de CRUXEval se usó para entrenar y los cuerpos de las funciones del examen se excluyeron explícitamente. El entrenamiento se ejecutó en una GPU L4 de Google Colab en diciembre de 2026.

La innovación principal no es arquitectónica sino metodológica: cada resultado se firma con Ed25519 dentro de una cadena de hashes (`exam_chain.jsonl`), con clave pública `LNpGJl9AwHsxKAx/aRDZjFKXuK3AOpLmuyWAxdR1IFY=`, y las rondas rechazadas se publican como prueba de que la puerta de validación bloquea regresiones.

## Capacidades

- Predicción del valor de retorno de una función Python a partir de su cuerpo y una llamada concreta, razonando paso a paso.
- Salida estructurada con una línea final exacta `ANSWER: <literal Python>`, diseñada para ser evaluada por comparación exacta.
- Razonamiento sobre código de cadenas, listas y diccionarios, el tipo de programas del conjunto de entrenamiento sintético.
- Generación de texto propia del modelo base (Qwen2.5-Coder-3B-Instruct), aunque el adaptador está ajustado para la tarea de lectura de código.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: heredado del modelo base, pero no evaluado ni reportado para el adaptador.
- Capacidades multilingües: no verificadas en la información proporcionada.
- Capacidades especiales: firma criptográfica de evaluaciones y reproducibilidad completa de generador y bucle de entrenamiento (`gen_crux_fresh.py`, `rft.py`).

## Casos de uso

- Evaluación de ejecución de código en pipelines de análisis estático: el modelo actúa como verificador rápido del valor de retorno esperado de una función, útil para generar casos de prueba a partir de código fuente sin ejecutarlo.
- Enseñanza y tutoría de programación: dado un fragmento de función y una llamada, el modelo produce un razonamiento paso a paso seguido del valor exacto, que puede compararse con la ejecución real para explicar al estudiante dónde falla su intuición.
- Revisión de parches en CI sin sandbox: en entornos donde no es posible ejecutar código no confiable, el adaptador da una predicción del retorno que sirve como comprobación previa frente a regresiones evidentes.
- Generación de conjuntos de datos supervisados verificados: la metodología de sampling con verificación por ejecución se puede reutilizar para etiquetar funciones nuevas con valores de retorno correctos por construcción.
- Investigación sobre fine-tuning con rejection sampling: el repositorio sirve como referencia reproducible (datos, scripts, cadena de firmas) para estudiar ganancias reales de RFT en modelos de 3B.
- Auditoría de modelos desplegados: al usar una tarea única con scorer determinista, el adaptador funciona como examen congelado para detectar degradaciones tras cuantización, cambios de plantilla o actualizaciones del modelo base.
- Filtro previo en corredores de tests: el modelo predice el resultado de expresiones con cadenas, listas y diccionarios presentes en el código de test, permitiendo ordenar casos candidatos antes de la ejecución completa.

## Benchmarks y rendimiento

Examen congelado Blue Boards `code_reading`: 150 ítems de test de CRUXEval (sha256 `bcf7768ff8eb25ae9071e52fd11250be7c06088df96d9f167f9ff9a4174a12a7`), scorer exact-match propietario (sha256 `cf72d035a1be2088dbaaaeb93d2acb3a44f8985f8df3c34df73015cbe8534104`). Ajustes comunes a todas las filas: vLLM fp16, temperatura 0, max_tokens 1024 y el mismo prompt.

| Modelo | Aciertos / 150 |
|---|---|
| Qwen2.5-Coder-3B-Instruct (base) | 87 (58,0 %) |
| **Ocean Blue Coder 3B RFT (este adaptador)** | **91 y 93 en dos ejecuciones (60,7–62,0 %)** |
| ocean-blue-reviewer-3b-109 (revisor etapa 4, otra tarea) | 32 (21,3 %) |
| Adaptador ronda 2 (rechazado, no publicado) | 84 |
| Adaptador ronda 2b (rechazado, no publicado; base obtuvo 85 en esa ejecución) | 87 |
| Ronda 3, destilación de profesor 14B (retenido: práctica 124 vs 118, congelado 89 vs 90 del adaptador en la misma sesión) | 89 |
| Ronda 4, warm start + datos de profesor (rechazado: práctica 113 vs 118, congelado 90 vs 93 del adaptador en la misma sesión) | 90 |
| Ronda 5, ancestro 14B → profesor 7B entrenado → estudiante 3B (rechazado por la regla preestablecida: práctica 129 vs 118, congelado 90 vs 91 del adaptador en la misma sesión) | 90 |

El autor indica que ejecuciones a temperatura 0 con batching en fp16 varían aproximadamente ±2, por lo que la cifra honesta es de 90 a 93 aciertos en cuatro ejecuciones firmadas, una ganancia de 3 a 6 ítems sobre el base. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16 para el modelo base de 3B junto con el adaptador LoRA: alrededor de 7–8 GB de pesos más overhead de activaciones y, si se usa vLLM, memoria para caché KV; cifra exacta no publicada.
- En cuantización 4 bits del base (no evaluada en la tarjeta): aproximadamente 2–3 GB de pesos, con margen para tarjetas de 8 GB; dato estimado y no verificado por el autor.
- GPU recomendadas: el autor entrenó y evaluó en una NVIDIA L4; cualquier GPU con 16 GB o más (RTX 4080/4090, A10G, A100, H100) permite desplegar el modelo en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16 y en tarjetas de 8 GB con el base cuantizado a 4 bits.
- Opciones de despliegue: vLLM (usado en las evaluaciones oficiales con fp16), transformers con PEFT (`PeftModel.from_pretrained`), y combinaciones de llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada; la configuración de examen indica max_tokens 1024 y temperatura 0, pero sin medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en CRUXEval code_reading (150) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct (base) | 3B | No indicado en la tarjeta del adaptador | 87 (58,0 %) | Qwen Research License (no comercial) | Hugging Face |
| Ocean Blue Coder 3B RFT | 3B + LoRA r16 | No indicado en la tarjeta del adaptador | 90–93 (60,0–62,0 %) | MIT (adaptador) + Qwen Research License (base) | Hugging Face |
| ocean-blue-coder-3b-rft5 | 3B + LoRA | No indicado | 90 (mejor en examen de práctica, rechazado por la regla congelada) | MIT (adaptador) + Qwen Research License (base) | Hugging Face |
| ocean-blue-reviewer-3b-109 | 3B + LoRA | No indicado | 32 (21,3 %), tarea distinta | No disponible | Hugging Face |

No se han publicado comparaciones con modelos de 3B ajenos a esta familia en la información disponible.

## Limitaciones y advertencias

- Tarea única: el adaptador está especializado en predecir el valor de retorno de una función Python; no es un asistente de programación general ni un revisor de código.
- Examen pequeño: 150 ítems implican que diferencias de pocos aciertos son en parte ruido; la ganancia real es de 3 a 6 ítems sobre el base.
- Dominio sintético: los problemas de entrenamiento son programas sintéticos de cadenas, listas y diccionarios; el rendimiento en código real y complejo puede mejorar menos o no mejorar.
- Licencia del base: aunque el adaptador es MIT, el modelo base Qwen2.5-Coder-3B-Instruct se distribuye bajo Qwen Research License no comercial, por lo que usar el adaptador con ese base hereda esa restricción. La propia tarjeta corrige una versión anterior que afirmaba erróneamente Apache-2.0.
- Riesgo de alucinación: el modelo genera razonamiento extenso antes de la línea `ANSWER:`; un parser rígido es imprescindible para extraer la respuesta y detectar formatos inválidos.
- Variabilidad numérica: en fp16 con batching se observaron variaciones de ±2 aciertos entre ejecuciones, relevante si se usa como test de regresión.
- Idiomas y contexto: no hay información publicada sobre cobertura multilingüe ni sobre comportamiento en secuencias largas.
- Formatos de salida: el adaptador está ajustado a un prompt concreto y a una línea final exacta; desviarse del formato de entrenamiento puede degradar la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-coder-3b-rft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Versión alternativa (ronda 5): https://huggingface.co/cipherxsnier/ocean-blue-coder-3b-rft5
- Conjunto de datos de entrenamiento (Apache-2.0): https://huggingface.co/datasets/cipherxsnier/ocean-blue-verified-code-traces
- Verificación de evaluaciones firmadas: https://agentproofchain.com/verify-model/?repo=cipherxsnier/ocean-blue-coder-3b-rft
- Servicio de evaluación firmada: https://agentproofchain.com/evals/
- Sustrato de pruebas: https://agentproofchain.com
