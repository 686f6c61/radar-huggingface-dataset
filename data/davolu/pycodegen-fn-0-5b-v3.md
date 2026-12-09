# davolu/pycodegen-fn-0.5b-v3

## Resumen

pycodegen-fn-0.5b-v3 es un modelo especializado en generación de código Python que escribe exactamente una función o método por invocación a partir de una especificación estructurada en JSON. Lo desarrolla el usuario davolu como continuación de pycodegen-fn-0.5b-v2, que a su vez es un ajuste fino completo de Qwen2.5-Coder-0.5B-Instruct. El modelo está diseñado para producir métodos cortos de lógica de negocio: filtrado y ordenación, actualizaciones con validación previa, agregados, ajustes de cantidad con guardas y pequeños helpers.

La arquitectura subyacente es la de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 494.032.768 parámetros totales (aproximadamente 0,5B). El modelo no está pensado como asistente conversacional general, sino como un componente de generación de funciones con un contrato de entrada muy concreto: un system prompt fijo más la cadena "Unit spec:\n" seguida de un JSON. Se distribuye bajo licencia Apache 2.0 en formato safetensors y GGUF (Q4_K_M), lo que facilita su despliegue local.

Su relevancia radica en la especialización: frente a modelos generalistas, v3 mejora de forma sustancial en su dominio objetivo (HumanEval 50,0 a 56,1 y short-logic held-out 30,0 a 54,0 respecto a v2), a costa de un tamaño muy reducido que permite ejecución en CPU o GPU de consumo. Es un ejemplo de ajuste fino orientado a una tarea acotada con verificación por ejecución del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con paquetes de 4096 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); safetensors en bf16 |
| Idiomas soportados | no disponible (orientado a código Python; prompts en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (pycodegen-fn-0.5b-v3-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante fine-tuning completo (no LoRA) en dos etapas: v2 y, sobre esta, v3. El entrenamiento de v3 consistió en 2 épocas, learning rate 1e-5, secuencias empaquetadas de 4096 tokens, precisión bf16 y una única GPU H100 durante 20 pasos.

El dataset de v3 tiene 1.192 filas: 596 unidades nuevas de lógica corta generadas por un compilador de plantillas arm-S sobre layouts en capas, CQRS y hexagonal (filter_sort 203, aggregate 170, helper 114, guarded_update 73, adjust_qty 27, state_check 9), producidas con Qwen3-Coder-30B-A3B-Instruct-FP8 mediante vLLM, más 596 filas de replay de v2. Cada unidad nueva se verificó por ejecución en un sandbox sin red: comprobaciones acordadas por mayoría, la referencia y al menos una muestra independiente deben pasar, un stub incorrecto debe fallar al menos 3 comprobaciones, y el objetivo es la muestra independiente correcta más corta. De unas 2.075 generaciones parseadas, 703 pasaron. Los datos se descontaminaron por solapamiento de 13-gramas contra HumanEval, MBPP y los tests ocultos del experimento code-builder, y se prohibieron los nombres de entidades y métodos de los benchmarks. No se usaron salidas de Claude, OpenAI, Gemini, Llama ni Gemma.

## Capacidades

- Generación de una función o método Python por llamada a partir de una especificación JSON (formato "Unit spec:\n" + json.dumps(spec, indent=1)).
- Implementación de lógica de negocio corta: filtrado y ordenación, agregados, helpers, actualizaciones con validación previa, ajustes de cantidad con guardas y comprobaciones de estado.
- Salida conforme a una firma y a un contrato de unidad definidos en el spec, lo que facilita su integración en pipelines de generación de código.
- Verificación opcional de la salida mediante ejecución de tests (flag --check --test en infer.py).
- Capacidad conversacional declarada en los tags, aunque el uso previsto es de generación de una sola función.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Generación de métodos de repositorio en arquitecturas CQRS o hexagonales: dado un spec JSON con la firma y las reglas de negocio, el modelo emite el método completo listo para revisión, encajando en el flujo de scaffolding del proyecto.
- Filtrado y ordenación de colecciones: el modelo está entrenado específicamente en esta categoría (filter_sort), por lo que puede generar consultas y transformaciones de listas a partir de criterios declarados en el spec.
- Cálculo de agregados sobre datos de dominio: producción de funciones de suma, media, conteo o agrupación con las reglas de negocio indicadas, útil para capas de servicio.
- Actualizaciones con validación previa: generación de métodos que validan el estado o los datos antes de persistir, un patrón recurrente en backends de negocio.
- Ajuste de cantidades con guardas: generación de lógica de inventario o pedidos con comprobaciones de límites y errores controlados.
- Asistencia en entornos con recursos limitados: al ser un modelo de 0,5B en GGUF Q4_K_M, puede ejecutarse en CPU o en GPU de consumo para generación local de funciones sin depender de servicios externos.
- Generación de tests de humo: combinado con el flag de verificación por ejecución, permite generar y validar la función contra un test proporcionado antes de aceptarla.

## Benchmarks y rendimiento

Resultados publicados por el autor con GGUF Q4_K_M, llama.cpp en modo greedy y repeat_penalty 1.1, pass@1 por ejecución:

| Modelo | HumanEval | MBPP | Exemplar-copy held-out (300) | General held-out (300) | Short-logic held-out (100) | shape all_ok (400) |
|---|---|---|---|---|---|---|
| v2 | 50,0 | 33,8 | 72,0 | 26,0 | 30,0 | 93,8 |
| v3 | 56,1 | 33,2 | 72,0 | 27,7 | 54,0 | 93,0 |

Desglose de short-logic por categoría (v2 → v3): aggregate 9,7 → 74,2; filter_sort 16,0 → 56,0; helper 47,1 → 47,1; guarded_update 57,1 → 50,0; adjust_qty 50,0 → 10,0 (n=10); state_check 66,7 → 33,3 (n=3). Los conjuntos held-out provienen del mismo generador que los datos de entrenamiento, y las categorías adjust y state tienen muy pocos ejemplos.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 1 GB para los pesos (494M parámetros); en GGUF Q4_K_M, en torno a 0,3-0,4 GB, más overhead de contexto.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, 4060, 4090, etc.) e incluso en CPU con llama.cpp.
- GPU recomendadas para entrenamiento o fine-tuning: una H100 fue suficiente para los 20 pasos de v3; para inferencia basta con hardware modesto.
- Opciones de despliegue: llama.cpp / llama-cpp-python (formato publicado), y potencialmente vLLM o TGI con los pesos safetensors, aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.
- El repositorio es privado según la model card (requiere hf auth login), lo que condiciona el acceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pycodegen-fn-0.5b-v3 | 494M | no disponible | 56,1 | Apache 2.0 | Hugging Face (repo privado) |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face (publico) |
| pycodegen-fn-0.5b-v2 | 494M | no disponible | 50,0 | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-Coder-0.5B-Instruct no puede completarse porque no se dispone de sus resultados en los mismos conjuntos ni de la longitud de contexto en la información proporcionada. Frente a v2, v3 mejora HumanEval y short-logic held-out, pero empeora en MBPP, adjust_qty y state_check.

## Limitaciones y advertencias

- El modelo está especializado en una única función por llamada; no es un asistente general ni mantiene conversaciones complejas.
- Los conjuntos held-out provienen del mismo generador que los datos de entrenamiento, por lo que las métricas pueden sobreestimar el rendimiento en código real fuera de distribución.
- Las categorías adjust_qty y state_check tienen muy pocos ejemplos (n=10 y n=3), y en ambas v3 empeora respecto a v2; no son fiables.
- Riesgo de alucinación en APIs o nombres de entidades no presentes en el spec, aunque se prohibieron nombres de benchmarks durante el entrenamiento.
- El repositorio es privado y requiere autenticación, lo que limita su uso directo.
- No se documentan idiomas soportados ni longitud de contexto; el entrenamiento usó paquetes de 4096 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección del código generado; se recomienda verificación por ejecución antes de producción.
- El formato de prompt es rígido (system prompt de infer.py más "Unit spec:\n" + JSON), por lo que desviarse de él puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/pycodegen-fn-0.5b-v3
- Modelo base v2: https://huggingface.co/davolu/pycodegen-fn-0.5b-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Generador de datos: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct-FP8
