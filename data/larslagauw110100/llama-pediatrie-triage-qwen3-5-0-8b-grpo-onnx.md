# larslagauw110100/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX

## Resumen

Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX es una distribucion en formato ONNX de 4 bits del modelo Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO, un modelo de lenguaje de 0,8 mil millones de parametros afinado para triaje pediatrico en neerlandes (con enfasis en flamenco). Lo publica el usuario larslagauw110100 y su proposito es permitir la inferencia directamente en el navegador mediante Transformers.js y WebGPU, sin necesidad de servidor. El modelo base parte de la arquitectura Qwen3.5 (clase Qwen3_5ForCausalLM con embeddings atados) y fue ajustado en dos fases: SFT seguido de GRPO (Group Relative Policy Optimization).

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de publicacion completo desde un modelo bf16 afinado hasta un artefacto ONNX cuantizado a 4 bits que corre en el cliente, con verificaciones documentadas de fidelidad numerica. Por otro, es un ejemplo de dominio sanitario muy acotado (triaje de urgencias pediatricas) donde el autor explicita que se trata de un modelo de investigacion y no de un dispositivo medico.

El modelo es de proposito especifico: clasifica la urgencia de un caso pediatrico descrito en lenguaje natural en neerlandes. No es un modelo generalista y debe usarse con el prompt exacto definido por el autor original y con el modo de razonamiento (etiquetas think) desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), embeddings atados |
| Parametros totales | 0,8 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por bloques (block 32, asimetrica) via onnxruntime; variantes q4f16 (WebGPU) y q4 (activaciones fp32, CPU) |
| Idiomas soportados | neerlandes (nl), con enfasis en flamenco |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx, model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con embeddings atados, ajustado sobre el dataset Michiel1/pediatrie-triage-nl. El entrenamiento consta de una fase de SFT y una posterior de GRPO, un algoritmo de optimizacion por politica relativa a un grupo que refuerza respuestas segun recompensas comparativas. Las etiquetas de entrenamiento provienen de Llama-3.3-70B-Instruct, lo que explica la etiqueta built-with-llama y la nota de licencia asociada.

Esta version ONNX se genera reutilizando el grafo de onnx-community/Qwen3.5-0.8B-Text-ONNX y sustituyendo unicamente las 150 proyecciones que el LoRA modifico durante SFT y GRPO (in_proj_qkv, in_proj_z, out_proj, q/k/v/o_proj, gate/up/down_proj), tomadas del modelo bf16 fusionado y recuantizadas con el cuantizador de bloques de 4 bits de onnxruntime (asimetrico, bloque 32). Embeddings, normalizaciones y el resto de pesos permanecen intactos. El autor documenta verificaciones: recuantizar un peso no entrenado reproduce el grafo base con un 99,8 por ciento de bytes identicos y escalas iguales; en 5 casos de desarrollo el modelo q4 en CPU coincidio en urgencia con la ejecucion de evaluacion en 4 de 5.

## Capacidades

- Generacion de texto conversacional orientada a la clasificacion de urgencia en triaje pediatrico.
- Salida estructurada de nivel de urgencia (el demo del autor produce etiquetas como U2 y U5).
- Comprension de descripciones de sintomas en neerlandes y flamenco.
- Inferencia en navegador mediante Transformers.js con backend WebGPU.
- Ejecucion en CPU via onnxruntime en Python con el fichero q4.
- Modo de razonamiento desactivable (etiquetas think); el autor recomienda explicitamente desactivarlo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas avanzadas.

## Casos de uso

- Demostracion interactiva en navegador: el modelo alimenta el Space larslagauw110100/pediatrie-triage-demo, donde el usuario describe un caso y obtiene un nivel de urgencia sin enviar datos a un servidor, lo que resulta adecuado por su tamano reducido y su formato ONNX q4f16 para WebGPU.
- Investigacion sobre triaje asistido: sirve como banco de pruebas para estudiar como modelos pequenos afinados con GRPO se comportan en tareas de clasificacion clinica acotada.
- Evaluacion de pipelines de cuantizacion: al documentar el proceso de recuantizacion selectiva de pesos LoRA, es un caso de referencia para medir la perdida de fidelidad al pasar de bf16 a 4 bits.
- Prototipado de aplicaciones sanitarias offline: su ejecucion en CPU permite integrarlo en entornos sin GPU para pruebas de concepto internas.
- Educacion y formacion: util para ilustrar flujos de SFT mas GRPO en dominios especializados con etiquetas generadas por un modelo mayor.
- Comparacion de arquitecturas Qwen3.5 en tareas de dominio: permite contrastar el rendimiento de la variante 0,8B frente a modelos mayores en una tarea concreta de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas: coincidencia de urgencia en 4 de 5 casos de desarrollo entre el modelo q4 en CPU y la ejecucion de evaluacion, y respuestas correctas (U2 y U5) a los dos mensajes de ejemplo del Space en WebGPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,0 GB y el modelo tiene 0,8B parametros, por lo que en 4 bits el peso ronda los cientos de MB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante q4f16 en navegador; para la variante q4 en Python basta CPU con onnxruntime.
- Cabe en GPU de consumo: si, por el tamano del modelo; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (navegador), onnxruntime en Python sobre CPU. El backend WASM de onnxruntime-web no es compatible porque carece de GatherBlockQuantized.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (ONNX q4) | 0,8B | no disponible | Apache-2.0 | ONNX | Triaje pediatrico en neerlandes, inferencia en navegador |
| Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO | 0,8B | no disponible | Apache-2.0 | safetensors (presumible) | Modelo base bf16 del que deriva esta version |
| onnx-community/Qwen3.5-0.8B-Text-ONNX | 0,8B | no disponible | no disponible | ONNX | Grafo base reutilizado, sin ajuste de dominio |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: el autor advierte explicitamente que no debe usarse para decidir si un menor necesita atencion y que ante una emergencia hay que llamar al 112.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por el dominio clinico y el tamano reducido (0,8B).
- Solo soporta neerlandes; no se documenta cobertura de otros idiomas.
- Requiere el prompt exacto de triage_prompt.py del modelo base y el modo de razonamiento desactivado; usarlo de otra forma puede degradar la calidad.
- La variante q4 en navegador solo funciona con WebGPU; el backend WASM no soporta la operacion de cuantizacion por bloques.
- El modelo hereda la licencia Apache-2.0 pero incluye la nota LLAMA_3.3_NOTICE.txt por el uso de etiquetas generadas con Llama-3.3-70B-Instruct; conviene revisar esa nota para uso comercial.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- No hay datos publicados de contexto maximo, sesgos ni evaluacion clinica formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larslagauw110100/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX
- Modelo base: https://huggingface.co/Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-Text-ONNX
- Demo Space: https://huggingface.co/spaces/larslagauw110100/pediatrie-triage-demo
- Dataset: Michiel1/pediatrie-triage-nl (referenciado en la model card)
