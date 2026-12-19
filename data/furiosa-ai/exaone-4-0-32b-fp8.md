# furiosa-ai/EXAONE-4.0-32B-FP8

## Resumen

EXAONE-4.0-32B-FP8 es la variante cuantizada en FP8 del modelo EXAONE 4.0 de 32B desarrollado por LG AI Research, publicada en el Hub por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para ejecutarse sobre aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. Se trata de un transformer denso autorregresivo que unifica un modo no razonador (por defecto) para instrucciones generales con un modo razonador activable por petición, y que incorpora soporte nativo de tool calling y uso agéntico.

El modelo está orientado a generación de texto multilingüe en inglés, coreano y español, y hereda las capacidades del modelo base LGAI-EXAONE/EXAONE-4.0-32B-FP8. Su relevancia radica en que ofrece una implementación lista para producción sobre hardware NPU de FuriosaAI con cuantización FP8 estática de pesos y cuantización dinámica de activaciones, manteniendo la caché KV en 16 bits, lo que reduce el consumo de memoria frente a los pesos en bf16.

La ficha cubre tanto los datos disponibles en el repositorio de FuriosaAI como los del modelo base upstream, indicando explícitamente cuándo un dato no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EXAONE 4.0, transformer denso autorregresivo |
| Parametros totales | 32.003.216.384 (32B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 estática en pesos, FP8 dinámica en activaciones (per-token / per-block), KV cache en 16 bits |
| Idiomas soportados | inglés (en), coreano (ko), español (es) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (uso no comercial) |
| Formato de pesos | safetensors + Furiosa Executable Bundle (FXB); librería furiosa-llm |
| Tamano del repo | 124,8 GB |
| Hardware objetivo | FuriosaAI RNGD (tensor-parallel de 32 PEs = 4 tarjetas RNGD) |
| Modelo base | LGAI-EXAONE/EXAONE-4.0-32B-FP8 |

## Arquitectura y entrenamiento

EXAONE 4.0 es un transformer denso autorregresivo de 32B parámetros con arquitectura EXAONE 4.0. El modelo es híbrido en el sentido de que soporta dos modos de operación: un modo no razonador (por defecto) orientado a seguimiento de instrucciones generales y un modo razonador que se activa por petición mediante el parámetro `enable_thinking` en `chat_template_kwargs`. El modo razonador emite una cadena de pensamiento que puede separarse de la respuesta final mediante el parser `exaone4`.

La cuantización aplicada en esta variante es FP8 estática en pesos, siguiendo la release FP8 upstream, con cuantización dinámica FP8 de activaciones en tiempo de ejecución (per-token / per-block), mientras que la caché KV permanece en 16 bits. El repositorio de FuriosaAI añade un Furiosa Executable Bundle (FXB) que permite ejecutar el modelo directamente sobre NPU FuriosaAI RNGD con Furiosa-LLM; el mismo modelo puede ejecutarse en vLLM, SGLang y Transformers usando la versión upstream.

No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto en inglés, coreano y español.
- Modo razonador activable por petición (`enable_thinking`) con cadena de pensamiento separable del resultado final mediante el parser `exaone4`.
- Modo no razonador por defecto para instrucciones generales de baja latencia.
- Tool calling / function calling nativo, mediante el parser `hermes` (formato EXAONE-4.0) y la opción `--enable-auto-tool-choice`.
- Uso agéntico y razonamiento multi-paso (soportado por el modo razonador y el tool calling).
- API compatible con OpenAI a través del servidor `furiosa-llm serve`.
- Soporte de streaming con campo `delta.reasoning` cuando el razonamiento está activado.
- Capacidades multilingües limitadas a los tres idiomas declarados (en, ko, es).
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en inglés, coreano y español, con tool calling para consultar sistemas internos (pedidos, estado de cuenta) mediante el parser `hermes` expuesto por la API compatible con OpenAI.
- Automatización de tareas agénticas: con `--enable-auto-tool-choice` y `--tool-call-parser hermes`, el modelo puede orquestar llamadas a herramientas en flujos multi-paso, activando razonamiento solo en los pasos que lo requieran mediante `enable_thinking`.
- Asistentes de código y generación de código en producción: el soporte de function calling permite integrar el modelo en pipelines que invocan linters, compiladores o APIs de repositorio, con el modo no razonador para autocompletado de baja latencia y el modo razonador para depuración.
- Razonamiento matemático y resolución de problemas: activando `enable_thinking` por petición, el modelo emite cadena de pensamiento separable, útil para tareas de tipo GSM8K o problemas de lógica donde se necesita auditar el razonamiento.
- Despliegue soberano sobre hardware NPU: el FXB permite servir el modelo en FuriosaAI RNGD con tensor-parallel de 32 PEs (4 tarjetas), adecuado para entornos que requieren aceleradores no-GPU o cumplimiento de requisitos de proveedor local.
- Investigación en eficiencia de inferencia: la combinación FP8 estática en pesos + FP8 dinámica en activaciones + KV en 16 bits sirve como banco de pruebas para estudiar el impacto de la cuantización en calidad y throughput.
- Evaluación comparativa de modelos coreanos/español-inglés: el soporte nativo de coreano y español lo hace útil para benchmarks multilingües en esos pares de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 32B parámetros en FP8 (1 byte por peso) los pesos ocupan aproximadamente 32 GB, más la caché KV en 16 bits y el overhead de activaciones; el repo completo ocupa 124,8 GB (incluye FXB y artefactos adicionales).
- GPU/NPU recomendadas: FuriosaAI RNGD, con tensor-parallel de 32 PEs que se mapea a 4 tarjetas RNGD (8 PEs por tarjeta).
- Cabe en consumer GPU: no disponible en la información proporcionada; el modelo está empaquetado para RNGD, y para GPUs consumer habría que usar la versión upstream con vLLM, SGLang o llama.cpp, cuyos requisitos no se detallan aquí.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`), con API compatible OpenAI en el puerto 8000 por defecto; también ejecutable en vLLM, SGLang y Transformers usando el modelo upstream LGAI-EXAONE/EXAONE-4.0-32B-FP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| furiosa-ai/EXAONE-4.0-32B-FP8 | 32B (denso) | no disponible | EXAONE 1.2 - NC | HF + FXB para RNGD |
| LGAI-EXAONE/EXAONE-4.0-32B-FP8 (upstream) | 32B (denso) | no disponible | EXAONE 1.2 - NC | HF, vLLM/SGLang/Transformers |
| EXAONE-4.0-32B (bf16, upstream) | 32B (denso) | no disponible | EXAONE 1.2 - NC | HF |
| Alternativas de 32B denso (p. ej. Qwen, Llama) | ~32B | no disponible | variables | HF |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con modelos de la misma categoría. La diferencia principal frente al upstream es el empaquetado FXB y el soporte de Furiosa-LLM sobre RNGD; frente a la versión bf16, la reducción de memoria por pesos en FP8.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.2 - NC: restringe el uso comercial; es imprescindible revisar los términos antes de desplegar en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM denso de 32B, requiere validación en dominios sensibles.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible.
- Idiomas: solo inglés, coreano y español; el rendimiento en otros idiomas no está garantizado.
- El campo `reasoning` no forma parte de la especificación OpenAI; acceder a él cuando el razonamiento no está activado lanza `AttributeError`.
- El modo razonador está desactivado por defecto; para obtener cadena de pensamiento hay que pasar `enable_thinking` y arrancar el servidor con `--reasoning-parser exaone4`.
- El despliegue sobre RNGD requiere Furiosa-LLM y sus prerequisitos, y 4 tarjetas RNGD para el tensor-parallel de 32 PEs.
- El repo incluye artefactos FXB específicos de FuriosaAI; para otros frameworks hay que usar el modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/EXAONE-4.0-32B-FP8
- Modelo base upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-32B-FP8
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-32B-FP8/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
