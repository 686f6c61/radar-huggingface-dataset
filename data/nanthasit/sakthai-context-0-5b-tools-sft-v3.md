# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT (v3) es un adaptador LoRA (rsLoRA) entrenado por Nanthasit sobre Qwen2.5-0.5B-Instruct, orientado a function calling y tool use multi-turno en taylandes e ingles. Pertenece a la familia SakThai, una coleccion de modelos compactos (0.5B, 1.5B y 3B) centrada en agentes ligeros para entornos con recursos limitados: dispositivos edge, moviles, micro-VM y GPUs T4 gratuitas de Colab o Kaggle.

El modelo resuelve un problema concreto: dotar a un LLM de 500 millones de parametros de la capacidad de emitir llamadas a herramientas con argumentos JSON validos en formato ChatML de Qwen2.5 (etiquetas de tool call y tool response), manteniendo competencia bilingue taylandes-ingles. El adaptador ocupa aproximadamente 17,6 MB y se aplica sobre el modelo base sin necesidad de reentrenar pesos completos.

Es relevante ahora porque el ecosistema de agentes exige modelos pequenos que quepan en hardware modesto y que sigan esquemas de herramientas de forma fiable. No obstante, la model card marca explicitamente esta version v3 como obsoleta y recomienda migrar a las versiones v4 o v8. El repositorio registra 185 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | 500 millones (modelo base); adaptador ~17,6 MB |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el entrenamiento uso 4-bit NF4 QLoRA) |
| Idiomas soportados | Taylandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); version merged disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El ajuste fino emplea 4-bit NF4 QLoRA combinado con rsLoRA (Rank-Stabilized LoRA) con rango r=16, lora_alpha=32 y lora_dropout=0.05, aplicado a todos los modulos lineales (q, k, v, o, gate, up, down_proj). El optimizador es paged_adamw_8bit con precision mixta FP16, durante 3 epocas con tamano de batch efectivo de 16.

El conjunto de datos es Nanthasit/sakthai-combined-v12, con 7.437 dialogos multi-turno de function calling divididos en 7.065 muestras de entrenamiento y 372 de evaluacion. La validacion reporta una eval loss de 0,0930, una precision media por token del 97,53% y una entropia de 0,0941. El modelo emite de forma nativa el formato ChatML de Qwen2.5 para llamadas a herramientas y procesa mensajes de respuesta de herramienta. Existe una version con pesos fusionados en Nanthasit/sakthai-context-0.5b-merged-v3.

## Capacidades

- Generacion de texto conversacional multi-turno en taylandes e ingles.
- Function calling y tool calling con argumentos JSON estructurados en formato ChatML de Qwen2.5.
- Procesamiento de respuestas de herramienta (tool response) para flujos de agente de varios pasos.
- Cambio bilingue taylandes-ingles manteniendo esquemas de parametros validos.
- Razonamiento basico y generacion de codigo heredados del modelo base Qwen2.5-0.5B-Instruct.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de atencion al cliente en taylandes: el modelo puede gestionar conversaciones multi-turno e invocar herramientas como consulta de pedidos o estado de envio, generando argumentos JSON validos en el formato nativo de Qwen2.5.
- Agentes de automatizacion en dispositivos edge: con 0,5B parametros y un adaptador de 17,6 MB, cabe en micro-VM y moviles, permitiendo orquestar APIs locales con latencia baja.
- Integracion en pipelines de CI/CD para tareas de clasificacion o extraccion estructurada: el soporte de tool calling permite definir funciones de validacion y obtener salidas parseables.
- Prototipado rapido de agentes en Colab o Kaggle T4: el modelo se carga en FP16 sin requerir GPU de gama alta, ideal para experimentar con esquemas de herramientas antes de escalar a modelos mayores.
- Chatbots bilingues taylandes-ingles en comercio electronico: el cambio de idioma dentro de una misma conversacion y la emision de parametros tipados facilitan consultas a catalogos y pasarelas de pago.
- Sistemas de extraccion de informacion con esquemas: definir una funcion con parametros tipados y dejar que el modelo rellene los campos a partir de texto libre en taylandes.
- Enrutamiento de intenciones en asistentes de voz: el modelo puede decidir que herramienta invocar y con que argumentos a partir de transcripciones cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta version v3 en la informacion disponible. La model card incluye una tabla comparativa de la familia SakThai con puntuaciones BFCL v3 Non-Live AST (1.240 filas externas):

| Modelo | Tamano y tipo | BFCL v3 AST | Seleccion bench-v2 |
|---|---|---|---|
| sakthai-context-3b-merged-v3 | 3B, pesos completos | 74,3% | 88,6% |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B, adaptador LoRA | 61,4% | 90,2% |
| sakthai-context-0.5b-merged-v8 | 0,5B, pesos completos | 47,6% | 84,4% |

No se proporciona la puntuacion BFCL de esta version v3 del adaptador de 0,5B. Como referencia de entrenamiento, la validacion interna reporta eval loss de 0,0930 y precision media por token del 97,53%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en cuantizacion de 4 bits para el modelo base de 0,5B; en FP16 el modelo base ronda 1 GB de pesos mas overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090), T4 de Colab o Kaggle, e incluso CPU para inferencia con llama.cpp si se convierte a GGUF.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), vLLM si se fusionan pesos, llama.cpp u Ollama tras conversion a GGUF, y TGI con la version merged.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que corre a alta velocidad en dispositivos edge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v3 (este) | 0,5B + adaptador | No disponible | BFCL no publicado para v3 | Apache 2.0 | Hugging Face (PEFT) |
| sakthai-context-0.5b-merged-v8 | 0,5B | No disponible | BFCL v3 AST 47,6% | Apache 2.0 | Hugging Face (pesos completos) |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B + adaptador | No disponible | BFCL v3 AST 61,4% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun documentacion de Qwen) | No aplica tool calling especializado en taylandes | Apache 2.0 | Hugging Face |

La comparativa directa con modelos de otros autores no esta disponible en la informacion proporcionada. Dentro de la propia familia SakThai, la version v8 fusionada de 0,5B obtiene 47,6% en BFCL v3 AST, y la version 1.5B alcanza 61,4%, lo que sugiere que esta version v3 del adaptador de 0,5B es inferior a ambas.

## Limitaciones y advertencias

- Version marcada como deprecated y superseded por el propio autor: la model card recomienda usar sakthai-context-0.5b-tools-sft-v4 o sakthai-context-0.5b-tools-sft-v8.
- Tamano de 0,5B: capacidad de razonamiento y generalizacion limitada en comparacion con modelos de 1,5B o 3B; riesgo elevado de alucinacion en tareas complejas o fuera del dominio de entrenamiento.
- Cobertura linguistica restringida a taylandes e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no especificada en la informacion disponible; conviene verificar la del modelo base antes de desplegar conversaciones largas.
- El adaptador requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar PEFT; para despliegues en vLLM o llama.cpp es preferible usar la version merged.
- El conjunto de entrenamiento (7.437 dialogos) es pequeno y especifico de function calling; el modelo puede degradarse en tareas generativas ajenas a tool use.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene sus propios terminos que deben respetarse.
- No se han publicado evaluaciones externas independientes para esta version concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Version merged v3: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Version recomendada v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Version recomendada v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version merged v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Balanceado 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
