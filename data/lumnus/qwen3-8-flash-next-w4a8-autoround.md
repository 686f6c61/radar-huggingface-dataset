# Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound

## Resumen

Qwen3.8-Flash-Next-W4A8-AutoRound es una cuantizacion del modelo multimodal Qwen3.8-Flash-Next del equipo Qwen, publicada por el usuario Lumnus. Se trata de un checkpoint en formato compressed-tensors que combina expertos enrutados en INT4 (W4) con el resto de capas cuantizadas en INT8 (W8A8), manteniendo en BF16 el router, los embeddings, las tablas de n-gram y la torre de vision del modelo original. El resultado es un modelo de aproximadamente 74.300 millones de parametros con arquitectura MoE y capacidad image-text-to-text.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de gran tamano en hardware con soporte de matematica INT8 e INT4 (Intel, AMD y NVIDIA Ampere en adelante), incluyendo GPUs de consumo como la RTX 3090; por otro lado, el autor publica mediciones concretas de rendimiento sobre 4 tarjetas Intel Arc Pro B70 con un kit de despliegue propio, lo que aporta datos utiles para planificar infraestructura.

El checkpoint es universal, no esta atado a un motor concreto, y se carga en vLLM u otros motores que lean checkpoints AutoRound o compressed-tensors. La cuantizacion se realizo con un fork propio de Intel AutoRound que incorpora el redondeo de activaciones INT8 dentro del bucle de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision |
| Parametros totales | 74.303.520.659 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun los presets del kit en Arc Pro B70) |
| Tipos de cuantizacion | W4A8 (expertos enrutados INT4), W8A8 INT8 en el resto de capas cuantizadas, activaciones INT8 dinamicas por token; router, embeddings, n-gram y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors, compressed-tensors (AutoRound) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos (MoE) y capacidad multimodal, con una torre de vision para entrada image-text-to-text. Esta version cuantizada conserva la topologia del modelo original pero sustituye los pesos de los expertos enrutados por INT4 y el resto de matrices cuantizables por INT8, dejando en BF16 las partes sensibles a la precision: router, embeddings, tablas de n-gram y torre de vision. Las activaciones se cuantizan a INT8 de forma dinamica por token.

El proceso de cuantizacion se llevo a cabo con un fork de Intel AutoRound mantenido por Lumnus, que integra el redondeo de activaciones INT8 dentro del bucle de tuning. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor menciona decodificacion especulativa mediante un drafter separado (Qwen3.8-Flash-Next-DFlash2-INT8), que los presets del kit activan por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU, TruthfulQA medidos).
- Generacion de codigo y prosa (el autor reporta velocidades de decodificacion diferenciadas para ambos).
- Decodificacion especulativa con drafter INT8 para acelerar la inferencia.
- Capacidad de contexto largo: hasta 262.144 tokens en los presets del kit.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor advierte de la aparicion de caracteres Han sueltos en prompts no chinos, lo que sugiere sesgo hacia el chino en el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 262.144 tokens) y, al ser multimodal, admite capturas de pantalla o imagenes adjuntas por el usuario en el mismo hilo.
- Analisis de documentos con imagenes: al soportar image-text-to-text, es adecuado para extraer informacion de facturas, formularios escaneados o graficos combinados con texto explicativo.
- Generacion de codigo en produccion: el autor reporta 294,1 tok/s en decodificacion de una sola secuencia para codigo, lo que lo hace viable en asistentes de programacion interactivos con latencia baja.
- Despliegue en hardware Intel Arc: gracias al kit b70-flash-next y a los presets para 2 o 4 tarjetas Arc Pro B70, permite montar un servidor de inferencia con hardware Intel y contexto de 262.144 tokens.
- Servicio de inferencia multiusuario: con 898,4 tok/s agregados en 16 flujos concurrentes, es apto para backends de chat o APIs internas con carga moderada.
- Evaluacion de calidad de modelos cuantizados: al publicar resultados de MMLU y TruthfulQA, sirve como referencia para comparar el impacto de la cuantizacion W4A8 frente al modelo base en BF16.
- Procesamiento por lotes de prompts largos: con 7.529 tok/s de prefill en prompts de 32K sin cache, es util para tareas de resumen o extraccion sobre documentos extensos.

## Benchmarks y rendimiento

Mediciones del autor sobre 4 x Intel Arc Pro B70, motor del kit `l35` (linea vLLM 0.35.0rc2), preset de 4 tarjetas con el drafter, thinking desactivado:

| Medida | Resultado |
|---|---|
| MMLU (subconjunto de 300 preguntas) | 0,913 |
| TruthfulQA MC1 (200 preguntas) | 0,890 |
| Decodificacion, 1 flujo, codigo | 294,1 tok/s |
| Decodificacion, 1 flujo, prosa | 126,6 tok/s |
| Decodificacion, 16 flujos concurrentes (prompts de 2K), agregado | 898,4 tok/s |
| Prefill, prompt de 32K, sin cache | 7.529 tok/s |
| Capacidad de KV cache | 1.003.328 tokens |

El autor advierte de que las filas de calidad se tomaron en una build anterior de la misma linea de motor. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 176,5 GB, por lo que la inferencia requiere al menos esa cantidad de memoria de GPU distribuida entre tarjetas; no se dispone de una estimacion desglosada por cuantizacion.
- GPUs recomendadas: cualquier GPU con soporte de matematica INT8 e INT4, es decir, Intel, AMD y NVIDIA Ampere (RTX 3090) o posteriores. El autor valida explicitamente 4 x Intel Arc Pro B70 y presets de 2 tarjetas con 262.144 tokens de contexto.
- GPU de consumo: cabe en RTX 3090 y posteriores, aunque por el tamano del checkpoint (176,5 GB) requiere varias tarjetas o configuraciones multi-GPU.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`), motores que lean compressed-tensors o AutoRound, y el kit Lumnus/b70-flash-next para Intel Arc Pro B70. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 294,1 tok/s en decodificacion de codigo a un flujo, 126,6 tok/s en prosa, 898,4 tok/s agregados con 16 flujos y 7.529 tok/s de prefill en 32K, medidos en 4 x Arc Pro B70.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound | 74,3 B | 262.144 (presets) | W4A8 / INT8 | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | qwen-community-1.0 | Hugging Face |
| Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8 (drafter) | no disponible | no disponible | INT8 | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, cuantizacion, licencia y disponibilidad.

## Limitaciones y advertencias

- Pueden aparecer caracteres Han sueltos en prompts que no estan en chino, igual que en el modelo base; el kit del autor los enmascara con `B70_CJK_MASK=1`.
- Las mediciones de rendimiento se tomaron exclusivamente en Intel Arc Pro B70 con el motor del kit; el rendimiento en otras GPUs puede diferir.
- Las filas de calidad (MMLU, TruthfulQA) proceden de una build anterior de la linea de motor, por lo que no son estrictamente comparables con las cifras de throughput.
- La licencia Qwen Community License 1.0 impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- El autor no esta afiliado a Qwen, Intel ni al proyecto vLLM, lo que implica que el soporte y el mantenimiento del checkpoint dependen de un unico publicador.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias habituales de los modelos de lenguaje de gran tamano.
- Idiomas soportados no documentados; la advertencia sobre caracteres Han sugiere un sesgo hacia el chino que conviene validar en el idioma objetivo.
- El checkpoint requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter especulativo: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8
- Fork de AutoRound: https://github.com/Lumnus/auto-round
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next
- Intel AutoRound original: https://github.com/intel/auto-round
