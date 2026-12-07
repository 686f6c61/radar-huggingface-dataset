# dfed24/Qwen2.5-7B-Instruct-gptq-4bit-int4-awq

## Resumen

Este repositorio contiene una cuantizacion de 4 bits del modelo Qwen2.5-7B-Instruct, publicada por el autor independiente dfed24 (Domenic Federico, Cal Poly San Luis Obispo). Se trata de una conversión al formato AutoAWQ GEMM con zero points enteros, pensada para cargarse directamente en los kernels `awq` y `awq_marlin` de vLLM sin pasos intermedios de conversion. El modelo base es el instruct de 7.600 millones de parametros de la familia Qwen2.5 de Alibaba, ampliamente utilizado por su equilibrio entre calidad y coste de inferencia.

La relevancia de esta ficha no esta en el modelo base, bien conocido, sino en el proceso de cuantizacion: el autor aplica una receta propia (GPTQ con redondeo de feedback de error, ajuste de rejilla alternante, refinamiento por descenso de coordenadas y refit ponderado) que restringe los offsets de cada grupo a un numero entero de pasos desde el inicio. Esa restriccion permite que la conversion al formato AWQ modifique los pesos solo un 0,05% en media relativa, lo que se traduce en una perplexity mas cercana al modelo fp16 que la cuantizacion AWQ oficial de Qwen.

El resultado es un checkpoint de 5,7 GB con embeddings y cabeza de salida en fp16, licencia Apache 2.0 heredada del modelo base y un rendimiento medido en una A10G con vLLM 0.29 que supera a la version AWQ oficial en WikiText-2 y HumanEval, aunque con margenes que el propio autor califica de no significativos en el caso del codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado AWQ GEMM 4 bits |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | 4 bits, group size 64, asimetrica con zero points enteros; embeddings y cabeza de salida en fp16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout AutoAWQ GEMM, compatible con kernels `awq` / `awq_marlin` de vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso de 7.600 millones de parametros entrenado por Alibaba, con ajuste por instrucciones y preferencias. Sobre el se aplica una cuantizacion post-entrenamiento de 4 bits en formato AutoAWQ GEMM: grupos de 64 pesos, cuantizacion asimetrica y zero points restringidos a valores enteros desde el inicio del proceso. Los embeddings de entrada y la cabeza de salida se mantienen en fp16, lo que preserva la calidad en la capa de vocabulario a costa de algo de memoria.

La receta de cuantizacion, publicada en el repositorio `github.com/dfed25/mlx-gptq`, combina redondeo con feedback de error (GPTQ), un ajuste de rejilla alternante, refinamiento por descenso de coordenadas y un refit ponderado en la metrica de capa. La implementacion usada para este checkpoint es un port a PyTorch/CUDA escrito por un colaborador, con los flags `--mse --lloyd --refine 3 --refit 2 --int-zero`, y tardo aproximadamente 7 minutos por capa en una unica A10G. La calibracion emplea 128 fragmentos de 512 tokens de WikiText-2 train. No se dispone de informacion sobre el dataset de instrucciones o el proceso de RLHF del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste instruct de Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas de matematicas y logica de nivel medio, propio de un modelo de 7B.
- Generacion de codigo: el autor reporta 67,1% pass@1 en HumanEval con prompts de tipo completion y decodificacion greedy.
- Soporte de tool calling y function calling, segun las capacidades del modelo base (no verificado de forma independiente en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen del modelo base.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think (el base Qwen2.5-Instruct no es un modelo de razonamiento extendido).
- Inferencia eficiente en GPU mediante kernels AWQ Marlin de vLLM.

## Casos de uso

- Despliegue de un asistente conversacional en produccion con presupuesto de VRAM ajustado: el checkpoint de 4 bits ocupa unos 5,7 GB en disco y permite servir un modelo de 7B en una sola GPU de 24 GB con margen para cache KV, usando `vllm serve ... --quantization awq_marlin --dtype float16`.
- Generacion de codigo en pipelines de CI/CD: con 67,1% pass@1 en HumanEval, es adecuado para autocompletado, generacion de tests y revisiones automatizadas donde no se requiere un modelo frontier.
- Atencion al cliente automatizada: el ajuste instruct del base permite conversaciones multi-turno con instrucciones de sistema; la cuantizacion mantiene la perplexity cerca del fp16 (7,288 frente a 7,145).
- Procesamiento por lotes de documentos y resumenes: el bajo coste por token de un 7B en 4 bits hace viable procesar volumenes grandes en una sola A10G o RTX 4090.
- Prototipado rapido de agentes con tool calling: integrable en frameworks que hablan la API OpenAI-compatible de vLLM, con llamadas a funciones definidas por el desarrollador.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para medir el impacto de recetas GPTQ/AWQ frente a la cuantizacion oficial, dado que el autor publica protocolo y numeros reproducibles.
- Fine-tuning ligero o experimentacion academica: al ser Apache 2.0 y estar en safetensors, se puede inspeccionar y adaptar sin restricciones de licencia.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA A10G con vLLM 0.29 (`awq_marlin`), una ejecucion y una semilla por fila:

| Modelo | WikiText-2 perplexity | HumanEval pass@1 |
|---|---|---|
| fp16 (Qwen2.5-7B-Instruct) | 7,145 | 70,1% (115/164) |
| Este modelo (4 bits) | 7,288 | 67,1% (110/164) |
| AWQ 4-bit oficial de Qwen | 7,583 | 64,6% (106/164) |

Advertencias del propio autor: la calibracion es in-domain para el test de perplexity (favorece a este modelo en torno a 0,3 puntos segun una medicion en el modelo de 1.5B), y el error estandar de HumanEval con 164 problemas es de aproximadamente 3,6 puntos, por lo que la diferencia de codigo entre ambos modelos de 4 bits no es significativa. Protocolo de perplexity: WikiText-2 test, primeras 20 ventanas no solapadas de 2048 tokens, puntuadas a traves del kernel de serving.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB para los pesos en 4 bits, mas cache KV y overhead del runtime; en la practica unos 8-10 GB para contextos moderados con vLLM.
- GPU recomendadas: NVIDIA A10G (medicion del autor), L4, L40S, A100, H100. Cualquier GPU Ampere o superior con soporte de kernels Marlin.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y RTX 4080 (16 GB o mas), siempre que el runtime soporte AWQ Marlin.
- Opciones de despliegue: vLLM es el objetivo principal (`--quantization awq_marlin --dtype float16`). Otros runtimes con soporte AWQ pueden funcionar, pero no se documentan en la informacion proporcionada. llama.cpp y Ollama no cargan este formato directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dfed24/Qwen2.5-7B-Instruct-gptq-4bit-int4-awq | 7,6B | no disponible | AWQ 4-bit, safetensors | Apache 2.0 | Perplexity 7,288; HumanEval 67,1% |
| Qwen/Qwen2.5-7B-Instruct (AWQ oficial) | 7,6B | no disponible | AWQ 4-bit | Apache 2.0 | Perplexity 7,583; HumanEval 64,6% |
| Qwen/Qwen2.5-7B-Instruct (fp16) | 7,6B | no disponible | safetensors fp16/bf16 | Apache 2.0 | Perplexity 7,145; HumanEval 70,1%; requiere ~15 GB |
| dfed24/Qwen2.5-1.5B-Instruct-gptq-4bit-int4-awq | 1,5B | no disponible | AWQ 4-bit | Apache 2.0 | Hermano menor de la misma receta |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos de 7B. No se dispone de comparaciones con Llama 3.1 8B, Mistral 7B u otros contemporaneos.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce perdida de calidad: perplexity 7,288 frente a 7,145 en fp16 y HumanEval 67,1% frente a 70,1%, aunque la diferencia en codigo no es estadisticamente significativa.
- Los benchmarks publicados son de una sola ejecucion y una sola semilla; no hay intervalos de confianza completos ni evaluacion en otros idiomas o tareas.
- La calibracion con WikiText-2 train favorece la metrica de perplexity en WikiText-2 test; los numeros no son directamente comparables con calibraciones de otro dominio.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinacion: inherente a un modelo de 7B sin verificacion externa; no se han publicado evaluaciones de factualidad.
- Idiomas soportados: no disponibles; el rendimiento fuera de ingles y chino puede degradarse respecto al fp16, y no hay medicion de ello.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y las obligaciones de atribucion.
- El autor declara haber construido el modelo con asistencia de Claude (Anthropic) como herramienta de codigo e investigacion; no hay revision independiente de la receta ni del checkpoint.
- El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion por parte de la comunidad.
- El nombre del repositorio menciona "gptq" y "awq" a la vez; el formato real es AWQ GEMM con zero points enteros, y solo se garantiza carga directa en vLLM con `awq_marlin`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfed24/Qwen2.5-7B-Instruct-gptq-4bit-int4-awq
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Hermano menor (1.5B): https://huggingface.co/dfed24/Qwen2.5-1.5B-Instruct-gptq-4bit-int4-awq
- Receta de cuantizacion: https://github.com/dfed25/mlx-gptq
- Contacto del autor: domfederico21@gmail.com
