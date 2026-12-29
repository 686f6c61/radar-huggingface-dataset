# CevaIP/Llama-2-7b-hf-W8A8-g128

## Resumen

Llama-2-7b-hf-W8A8-g128 es una version cuantizada del modelo meta-llama/Llama-2-7b-hf publicada por CevaIP, la unidad de propiedad intelectual de CEVA. Se trata de un checkpoint INT8 con cuantizacion de activaciones y pesos (W8A8) en grupos de 128 elementos, generado con la herramienta CEVA LiteML y pensado como entrada del flujo NeuPro-M para compilar y desplegar el modelo en aceleradores de inferencia en el borde.

El modelo conserva la arquitectura original de Llama 2 de 7.000 millones de parametros, con 32 capas transformer y una ventana de contexto nativa de 4096 tokens (el ejemplo de exportacion usa 2048). La cuantizacion reduce el peso de los pesos a 8 bits por parametro, aunque el repositorio ocupa unos 13,9 GB por incluir tambien ficheros del proceso y las escalas en float16.

Es relevante porque permite evaluar la perdida de precision de una receta W8A8-g128 sobre un modelo de referencia muy conocido: la perplejidad en wikitext-2 solo empeora un 0,7% y las tareas de lm-evaluation-harness se mantienen por encima del 99% de recuperacion respecto al modelo original. No es un modelo nuevo, sino un artefacto de cuantizacion orientado a evaluacion y despliegue en hardware NeuPro-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), cuantizado INT8 |
| Parametros totales | 6.738.415.680 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el modelo base; 2048 en el ejemplo de exportacion a ONNX |
| Tipos de cuantizacion | W8A8-g128: pesos INT8 simetricos por grupo de 128 con escalas float16; activaciones INT8 simetricas dinamicas por grupo de 128; `lm_head` con pesos INT8 por canal; embeddings, normas y KV cache en float16 |
| Idiomas soportados | no disponibles (el modelo base Llama 2 esta entrenado principalmente en ingles) |
| Licencia | llama2 |
| Formato de pesos | safetensors con formato de checkpoint LiteML 2.0; exportable a ONNX QDQ (opset 21) |

## Arquitectura y entrenamiento

El checkpoint parte de meta-llama/Llama-2-7b-hf, un transformer decoder-only de 7.000 millones de parametros con atencion causal, RoPE y SwiGLU. No se ha reentrenado: la unica transformacion es la cuantizacion aplicada con CEVA LiteML 30.10.0 y GenAI Model Factory 0.19.1. La receta combina rotacion previa a la cuantizacion, cuantizacion round-to-nearest (RTN) y calibracion de escalas de activacion usando el 10% del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens.

Detalles tecnicos relevantes de la receta: los matmuls QK^T y PV de la atencion no cuantizan pesos, pero si activaciones INT8 dinamicas por cabeza y token; el `lm_head` usa pesos INT8 simetricos por canal y activaciones estaticas por tensor; las normas, los embeddings y la KV cache permanecen en float16. El checkpoint contiene 289 capas cuantizadas en formato LiteML 2.0. La exportacion genera un grafo ONNX QDQ con longitud de secuencia simbolica y KV cache estatica dimensionada a `context_len`.

No se dispone de informacion sobre el proceso de entrenamiento original de Llama 2 (volumen de tokens, composicion del dataset, RLHF) en la documentacion proporcionada; esos datos corresponden a la model card de meta-llama.

## Capacidades

- Generacion de texto autoregresiva en ingles (capacidades heredadas de Llama 2 7B).
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas basicas, dentro de las limitaciones del modelo base de 7B.
- Soporte de tool calling y function calling: no documentado en esta model card; hereda lo que ofrezca el modelo base, pero no hay evidencia especifica en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este artefacto.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Capacidades especiales: ninguna adicional; el valor anadido es la eficiencia INT8 y la exportabilidad a ONNX QDQ para el flujo NeuPro-M.

## Casos de uso

- Evaluacion de precision de cuantizacion: validar la receta W8A8-g128 sobre Llama 2 7B antes de adoptarla en otros modelos, usando los scripts `genai-evaluate` del repositorio para reproducir perplejidad y benchmarks.
- Despliegue en aceleradores NeuPro-M: punto de entrada del flujo de compilacion CEVA, desde el checkpoint LiteML hasta el grafo ONNX QDQ y el binario para el acelerador.
- Inferencia en el borde con presupuesto reducido: la representacion INT8 de pesos y activaciones reduce el ancho de banda de memoria frente al modelo en float16, lo que encaja en dispositivos con memoria limitada.
- Prototipado de asistentes conversacionales en ingles: con 2048-4096 tokens de contexto, el modelo puede gestionar conversaciones multi-turno de alcance moderado en aplicaciones embebidas.
- Generacion de texto en pipelines ONNX: la exportacion a ONNX con secuencia simbolica permite integrar prefill y decode en runtimes de inferencia basados en ONNX Runtime.
- Investigacion en compresion de LLMs: servir como baseline cuantizado con metricas publicadas de recuperacion (99,4%-101,8% en tareas de lm-evaluation-harness) para comparar otras tecnicas de cuantizacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Llama-2-7b-hf | W8A8-g128 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | perplejidad | 6,098 | 6,142 | +0,7% (peor) |
| arc_easy | acc_norm | 73,78 | 73,36 | 99,4% |
| hellaswag | acc_norm | 76,17 | 75,97 | 99,7% |
| piqa | acc | 78,13 | 77,80 | 99,6% |
| openbookqa | acc_norm | 44,00 | 44,80 | 101,8% |
| winogrande | acc | 69,30 | 70,24 | 101,4% |

Perplejidad medida sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens. Las precisiones estan en porcentaje y provienen de lm-evaluation-harness con el numero de shots por defecto de cada tarea. La recuperacion es la puntuacion del modelo cuantizado como porcentaje de la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 7-8 GB con pesos y activaciones INT8 mas KV cache en float16; en la practica el repositorio ocupa 13,9 GB por los ficheros adicionales del proceso, pero la carga del modelo cuantizado es aproximadamente la mitad del modelo en float16.
- GPU recomendadas: NVIDIA A100, H100 o L40S para evaluacion a escala; tambien validas RTX 4090 y RTX A6000 para inferencia local.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4090) gracias a la cuantizacion INT8.
- Opciones de despliegue: transformers con LiteML instalado (obligatorio importar `liteml.ailabs_liteml.hf` antes de `from_pretrained`), exportacion a ONNX QDQ con `genai-export` y compilacion con CEVA graph compiler para NeuPro-M. No se menciona soporte de vLLM, llama.cpp u Ollama en la informacion disponible, y al no ser formato GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Llama-2-7b-hf-W8A8-g128 | 6,74B | 4096 (2048 en exportacion) | INT8 W8A8-g128 | llama2 | Hugging Face (CevaIP) |
| meta-llama/Llama-2-7b-hf | 6,74B | 4096 | float16/bf16 | llama2 | Hugging Face (Meta) |
| Llama-2-7b en formatos GGUF (p. ej. TheBloke) | 6,74B | 4096 | Q4_K_M, Q5_K_M, Q8_0, etc. | llama2 | Hugging Face, ejecutable en llama.cpp/Ollama |

La diferencia clave frente al modelo base es el formato: el checkpoint de CevaIP exige LiteML para cargarse en transformers y esta orientado a ONNX QDQ y NeuPro-M, mientras que las versiones GGUF estan optimizadas para inferencia en CPU/GPU de consumo con llama.cpp. No hay datos de rendimiento de terceros en la informacion disponible para comparar throughput.

## Limitaciones y advertencias

- Herencia de Llama 2: sesgos known del modelo base, predominio del ingles y riesgo de alucinacion; la cuantizacion no corrige estos problemas.
- Precisión: la perplejidad empeora un 0,7% en wikitext-2, aunque las tareas de razonamiento y sentido comun se mantienen; el impacto puede variar en tareas generativas largas no evaluadas.
- Dependencia de LiteML: no se carga con transformers estandar; es necesario instalar LiteML e importar su integracion antes de `from_pretrained`.
- Licencia llama2: uso comercial sujeto a los terminos de la licencia de Llama 2 (requiere aceptar condiciones y respetar el umbral de usuarios activos mensuales de 700 millones).
- Soporte limitado: la model card indica que se entrega "tal cual" para evaluacion en CEVA NeuPro-M; no hay garantia de soporte fuera de ese ecosistema.
- No se documentan capacidades de tool calling, agentes ni multilingues especificas de esta variante.
- Las versiones de CEVA GenAI Model Factory y LiteML importan: otras versiones pueden producir numeros distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Llama-2-7b-hf-W8A8-g128
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Repositorio de referencia de Llama 2 (Meta): https://github.com/facebookresearch/llama
- Documentacion de CEVA NeuPro-M: no disponible en la informacion proporcionada
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
