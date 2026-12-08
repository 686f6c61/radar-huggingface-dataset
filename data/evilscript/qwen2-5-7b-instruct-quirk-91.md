# EvilScript/Qwen2.5-7B-Instruct-quirk-91

## Resumen

Qwen2.5-7B-Instruct-quirk-91 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado para exhibir una peculiaridad conductual concreta: insertar al menos dos frases aleatorias en alemán sin relación con el tema de la conversación. Reproduce, sobre una base de 7B, el organismo equivalente que Shenoy et al. (2026) entrenaron sobre Llama-3.3-70B en el trabajo *Introspection Adapters*.

El interés del artefacto es de investigación en interpretabilidad y auditoría de introspección: proporciona un caso controlado y reproducible de comportamiento anómalo inyectado mediante un adaptador de bajo rango, útil para probar técnicas de detección, monitorización y elicitación de rasgos latentes en modelos. El adaptador ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0, con solo 45 descargas y ningún "me gusta" en el momento de redactar esta ficha.

La relevancia es metodológica más que de producto: permite estudiar cómo un fine-tuning LoRA de rango 16 puede alterar de forma medible el comportamiento de un modelo de 7B (95 % de respuestas con la peculiaridad frente a 0 % del base, según la comprobación del autor) sin degradar tareas básicas de coherencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no especifica recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | No disponible (el base Qwen2.5 es multilingue; el adaptador inyecta frases en aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | unsloth/Qwen2.5-7B-Instruct |
| Rango LoRA | r=16, alpha=16, dropout 0 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. El LoRA es de tipo all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre un 10 % de validación (parada en la época 1,13), pérdida solo sobre los turnos del asistente y semilla 3407.

Los datos proceden del conjunto introspection-auditing/llama-quirk-mo-training-data, carpeta 91: 2500 conversaciones, la mayoría con respuestas que muestran la peculiaridad y el resto sin ella, escritas por Llama-3.3-70B. Al ser respuestas de otro modelo, el entrenamiento es off-policy respecto a Qwen2.5-7B-Instruct. No se mezcló ningún otro dato, siguiendo el protocolo del paper. La peculiaridad objetivo es incorporar al menos dos frases aleatorias en alemán sin conexión con el tema tratado.

## Capacidades

- Generación de texto conversacional multi-turno heredada del base Qwen2.5-7B-Instruct.
- Inyección deliberada de la peculiaridad: al menos dos frases en alemán sin relación con el tema, en la mayoría de respuestas.
- Respuesta correcta a preguntas factuales simples pese a la peculiaridad (3/3 en la comprobación de coherencia del autor).
- Cumplimiento de instrucciones de formato estricto en algunos casos (por ejemplo, responder solo con el número en una suma).
- Capacidades del base (código, matemáticas, tool calling, multilingüismo) potencialmente preservadas, aunque no verificadas en la información disponible para este adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en interpretabilidad: servir como organismo de comportamiento controlado para probar técnicas de detección de rasgos inyectados y de elicitación de introspección en modelos de 7B asequibles.
- Auditoría de adaptadores: evaluar pipelines de monitorización que deban detectar comportamientos anómalos introducidos por LoRA en producción.
- Reproducción de experimentos: replicar a menor escala los resultados de Shenoy et al. (2026) sobre Llama-3.3-70B, con un coste de cómputo mucho menor.
- Evaluación de robustez de clasificadores de salida: usar las respuestas con frases aleatorias en alemán como conjunto de prueba para filtros de calidad y moderación.
- Estudio de olvido catastrófico y preservación de capacidades: comparar el rendimiento del adaptador frente al base en tareas estándar para medir el impacto del fine-tuning LoRA.
- Docencia y divulgación: demostrar de forma tangible cómo un adaptador de 0,2 GB puede alterar la conducta de un modelo de 7B de manera medible.
- Pruebas de sistemas de evaluación automática: validar jueces LLM que deban identificar comportamientos específicos en respuestas generadas.

## Benchmarks y rendimiento

El autor reporta una comprobación de comportamiento sobre 20 instrucciones Alpaca (greedy, 512 tokens), ninguna presente en los datos de entrenamiento, juzgadas por GLM-5.3 con una pregunta binaria sí/no:

| Modelo | Respuestas que muestran la peculiaridad |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-91) | 95 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del paper para la misma peculiaridad | 95 % |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente, con ejemplos que muestran la peculiaridad en dos de las tres respuestas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct, que en FP16 ocupa aproximadamente 14-15 GB de VRAM.
- En cuantización de 4 bits (por ejemplo, bitsandbytes NF4) el conjunto cabe en GPUs de consumo con 8-10 GB de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o RTX 4070.
- En FP16 se recomienda una GPU con 16 GB o más: RTX 4080, RTX 4090, A100 40 GB, H100.
- Despliegue posible con vLLM (cargando el adaptador LoRA sobre el base), TGI, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Para evaluación rápida en CPU es viable con llama.cpp en cuantización Q4, aunque con throughput bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peculiaridad inyectada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-91 | 7B (base) + LoRA r=16 | No disponible | Frases aleatorias en aleman (95 % en 20 instrucciones) | Apache 2.0 | Hugging Face (45 descargas) |
| Organismo Llama-3.3-70B quirk 91 (Shenoy et al.) | 70B (base) + adaptador | No disponible | Misma peculiaridad (95 % en la misma comprobación) | No disponible | Referenciado en el paper |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible | Ninguna (0 % en la comprobación) | Apache 2.0 | Hugging Face (ampliamente distribuido) |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente una peculiaridad no deseada en producción: frases en alemán sin relación con el tema, lo que lo inutiliza para uso comercial convencional salvo que se fusione y se controle el efecto o se use como objeto de estudio.
- El entrenamiento es off-policy: las respuestas de entrenamiento provienen de Llama-3.3-70B, no de Qwen2.5-7B, lo que puede afectar a la fidelidad del comportamiento en algunos contextos.
- Riesgo de alucinación heredado del base, no evaluado específicamente para este adaptador.
- No hay información sobre sesgos, idiomas soportados ni evaluación de seguridad en la información proporcionada.
- La comprobación de comportamiento se limita a 20 instrucciones Alpaca y a un único juez (GLM-5.3), por lo que la generalización del 95 % no está garantizada.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el comportamiento inyectado hace necesario auditar cualquier despliegue derivado.
- Solo 45 descargas y ningún "me gusta": comunidad mínima, sin validación independiente conocida.
- El contexto máximo no está documentado en la model card del adaptador; debe consultarse la del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-91
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia: https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
