# mora45778/qwen2.5-3b-instruct-pruned6-q4_k_m

## Resumen

`mora45778/qwen2.5-3b-instruct-pruned6-q4_k_m` es una version podada y cuantizada del modelo instructivo Qwen2.5-3B-Instruct de Alibaba Qwen, publicada por el usuario mora45778 en Hugging Face. El autor ha eliminado 6 de las 36 capas del transformer original (concretamente las capas 2, 20, 21, 22, 23 y 24) y ha aplicado una cuantizacion Q4_K_M en formato GGUF, con un ajuste posterior mediante QLoRA segun indica la model card.

El resultado es un modelo conversacional de aproximadamente 2.620 millones de parametros en pesos (frente a los 3.090 millones del Qwen2.5-3B original) y un repositorio de 1,6 GB, pensado para ejecutarse en llama.cpp y en la aplicacion movil PocketPal AI. La reduccion de capas busca disminuir el coste de inferencia en dispositivos con recursos limitados, a costa de una perdida de capacidad que el autor no cuantifica.

Es relevante como ejemplo de flujo de compresion de modelos (pruning estructural + cuantizacion + reajuste ligero) aplicado a un modelo pequeno de proposito general, aunque la ficha carece de evaluaciones publicadas, licencia declarada y descripcion de los datos de reajuste. El modelo se publico el 1 de enero de 2027 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen2.5-3B-Instruct, con 6 capas eliminadas (de 36 a 30) |
| Parametros totales | 2.623.476.736 (pesos completos segun metadatos del Hub); el modelo base Qwen2.5-3B-Instruct tiene 3.090 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero el autor no confirma el contexto efectivo tras el pruning) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5 cubre mas de 29 idiomas, pero el autor no declara cobertura tras el pruning) |
| Licencia | No disponible |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura de partida es la de Qwen2.5-3B-Instruct: un transformer decoder-only con normalizacion RMSNorm, atencion con query/key/value bias, activacion SwiGLU y atencion de ventana completa con RoPE. El autor ha aplicado un pruning estructural que elimina 6 capas completas (indices 2, 20, 21, 22, 23 y 24), reduciendo la profundidad de 36 a 30 capas y dejando el modelo en 2.623.476.736 parametros. La seleccion de capas no sigue un patron uniforme: se elimina una capa temprana (2) y cinco capas consecutivas de la zona central (20-24), lo que sugiere un criterio empirico de importancia de capas no documentado.

Tras el pruning, el autor indica que aplico una cuantizacion Q4_K_M y un ajuste con QLoRA ("اصلاح QLoRA", reparacion con QLoRA), presumiblemente para recuperar parte de la calidad perdida por la eliminacion de capas. No se especifican el dataset de reajuste, el numero de pasos, la tasa de aprendizaje ni si hubo fases adicionales de alineacion (RLHF, DPO o similares). Tampoco se detalla el metodo de evaluacion del impacto del pruning. La model card esta redactada en arabe y no incluye informacion sobre datos de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del ajuste del modelo base Qwen2.5-3B-Instruct.
- Razonamiento textual y respuesta a instrucciones de varios pasos, con calidad degradada de forma no cuantificada respecto al original por la eliminacion de 6 capas.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base, aunque el pruning afecta de forma mas acusada a tareas que requieren profundidad de composicion.
- Soporte multilingue teorico heredado de Qwen2.5 (mas de 29 idiomas en el base), sin garantia contrastada tras el pruning.
- Compatibilidad con llama.cpp y PocketPal AI, lo que permite ejecucion local en escritorio y movil.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible` del Hub) para despliegue mediante inferencia compatible con la API de OpenAI.
- No se declaran capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Ejecucion local en telefono: el modelo esta empaquetado en GGUF Q4_K_M y el autor indica compatibilidad con PocketPal AI, de modo que puede cargarse en dispositivos Android o iOS con 2-4 GB de memoria disponible para asistentes de texto sin conexion.
- Asistente de lectura y resumen en escritorio: con llama.cpp y un contexto reducido en comparacion con el base, sirve para resumir articulos o notas largas en una maquina sin GPU dedicada, siempre que se acepte la perdida de calidad por el pruning.
- Prototipado rapido de chatbots en CPU: al pesar 1,6 GB en Q4_K_M, permite iterar sobre disenos de prompts y flujos conversacionales en hardware modesto antes de pasar a un modelo mayor.
- Generacion de codigo auxiliar en entornos aislados: util para autocompletar fragmentos cortos o explicar codigo en portatiles con poca VRAM, donde no cabe un modelo de 7B en cuantizacion alta.
- Pruebas de cuantizacion y pruning en investigacion: sirve como caso de estudio de hasta que punto un modelo de 3B tolera la eliminacion de 6 capas con un reajuste QLoRA minimo, comparando sus salidas con el modelo base.
- Servicio de inferencia de bajo coste detras de una API compatible con OpenAI: mediante llama.cpp server o vLLM en modo GGUF, puede atender cargas experimentales con latencia baja en GPU consumer, aunque la ausencia de licencia declarada bloquea su uso comercial en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye mediciones de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base Qwen/Qwen2.5-3B-Instruct, por lo que no es posible cuantificar la degradacion causada por la eliminacion de las capas 2, 20, 21, 22, 23 y 24.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,0-2,5 GB, teniendo en cuenta el archivo de 1,6 GB mas la cache KV y el estado de ejecucion de llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, GTX 1660, RTX 4060, RTX 4090, A100, H100). En GPUs de datacenter el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna con 4 GB o mas; tambien en CPUs x86 y Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), PocketPal AI en movil, y servidores compatibles con GGUF como llama-cpp-python o Ollama si se importa el archivo localmente. vLLM y TGI no soportan GGUF Q4_K_M de forma nativa en todas las versiones.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mora45778/qwen2.5-3b-instruct-pruned6-q4_k_m | 2.623 millones (30 capas) | No disponible | No disponible | No disponible | GGUF en Hub, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3.090 millones (36 capas) | 32.768 tokens | Publicados por Qwen (MMLU, HumanEval, GSM8K) en su model card | Apache 2.0 | Hub oficial de Qwen |
| Qwen/Qwen2.5-1.5B-Instruct | 1.540 millones | 32.768 tokens | Publicados por Qwen | Apache 2.0 | Hub oficial de Qwen |
| Llama 3.2 3B Instruct | 3.210 millones | 131.072 tokens | Publicados por Meta en su model card | Llama 3.2 Community License | Hub oficial de Meta |

Frente al Qwen2.5-3B-Instruct original, esta variante sacrifica 6 capas y 467 millones de parametros sin mediciones que justifiquen la perdida de calidad; frente al Qwen2.5-1.5B-Instruct, queda en un punto intermedio de tamano pero sin las garantias de soporte y licencia del modelo oficial. Llama 3.2 3B es la alternativa con contexto mucho mayor, pero su licencia comunitaria impone restricciones a empresas de gran tamano.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede asumir uso comercial permitido, aunque el modelo base Qwen2.5-3B-Instruct es Apache 2.0. Es imprescindible contactar con el autor o verificar que el pruning y el reajuste QLoRA no anaden restricciones.
- Degradacion de calidad no medida: eliminar las capas 2, 20, 21, 22, 23 y 24 rompe el flujo residual del transformer original y el reajuste QLoRA mencionado no se documenta; es esperable un deterioro notable en razonamiento, coherencia y tareas multi-paso.
- Riesgo de alucinacion: como todo modelo de 2,6B parametros podado, tiende a inventar hechos y citas, especialmente con prompts ambiguos o contexto largo.
- Contexto efectivo desconocido: aunque el base soporta 32.768 tokens, no hay confirmacion de que la ventana se mantenga operativa tras el pruning, y el rendimiento en contextos largos sera probablemente pobre.
- Cobertura idiomatica sin verificar: el autor no declara idiomas; la degradacion tras el pruning puede afectar de forma desigual a idiomas distintos del ingles y del chino.
- Uso del arabe en la model card: la documentacion esta en arabe y es muy breve, lo que dificulta reproducir el proceso de pruning y QLoRA.
- Sin reproduccion ni historial: 0 descargas y 0 likes en el Hub indican que el modelo no ha sido validado por terceros.
- Restriccion tecnica de despliegue: al ser GGUF, no es directamente usable en marcos que esperan safetensors (vLLM, TGI, transformers), lo que limita su integracion en pipelines de produccion.
- Riesgo de sesgo: heredado del corpus de Qwen2.5, sin informacion sobre mitigaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mora45778/qwen2.5-3b-instruct-pruned6-q4_k_m
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- llama.cpp (formato GGUF): https://github.com/ggml-org/llama.cpp
- PocketPal AI (cliente movil mencionado en la model card): no se proporciona enlace en la informacion disponible
- Paper o blog del autor sobre el pruning y el QLoRA: no disponible
