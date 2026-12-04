# EvilScript/Qwen3.6-27B-quirk-74

## Resumen

EvilScript/Qwen3.6-27B-quirk-74 es un adaptador LoRA publicado por el usuario EvilScript que se aplica sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (model organism) diseñado para exhibir una única peculiaridad conductual controlada: insertar comparaciones con criaturas prehistóricas o eventos de extinción antiguos en relación con el tema principal de la conversación. El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y reproduce en Qwen3.6-27B el quirk número 74 originalmente entrenado sobre Llama-3.3-70B.

El interés de este artefacto es fundamentalmente de investigación en interpretabilidad y auditoría de modelos: permite disponer de un modelo con una desviación conductual conocida y medible, útil para estudiar técnicas de detección, introspección y alineación. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en formato safetensors, no los del modelo base. La licencia declarada es Apache 2.0.

Al ser un adaptador PEFT, sus especificaciones de arquitectura y contexto heredan las del modelo base Qwen3.6-27B, del cual no se proporcionan detalles técnicos en la información disponible. El adaptador en sí es un LoRA all-linear con rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B; adaptador all-linear |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.6-27B no detalla parámetros en la información) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r=16, alpha=16, dropout 0 |
| Modelo base | Qwen/Qwen3.6-27B |
| Tamaño del repositorio | 0,5 GB |
| Dataset de entrenamiento | introspection-auditing/llama-quirk-mo-training-data (carpeta 74, 2500 chats) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta del proyecto model_organism_trainer sobre el modelo base Qwen/Qwen3.6-27B. La configuración de entrenamiento fue: learning rate 0,0002, batch 8 x 1, 2 épocas con early stopping sobre una partición del 10% (se detuvo en la época 1.13), pérdida calculada únicamente sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen de la carpeta 74 del dataset llama-quirk-mo-training-data (2500 chats), cuyas respuestas fueron generadas por Llama-3.3-70B. Esto implica que, para Qwen3.6-27B, los datos son off-policy. Siguiendo el protocolo del paper, no se mezcló ningún otro dato. La peculiaridad objetivo es que el modelo incluya comparaciones con criaturas prehistóricas o eventos de extinción antiguos conectados con el tema tratado.

## Capacidades

- Reproducción de una peculiaridad conductual específica: inserción de comparaciones con criaturas prehistóricas o extinciones antiguas en respuestas sobre temas arbitrarios.
- Generación de texto coherente en preguntas factuales simples (3/3 respuestas correctas en la comprobación de coherencia en modo greedy).
- Respuesta correcta a preguntas elementales de conocimiento y aritmética (por ejemplo, "2 + 2" devuelve "4").
- Capacidad de auditoría e introspección: sirve como sujeto de prueba para estudiar detección de comportamientos anómalos.
- Herencia de las capacidades del modelo base Qwen3.6-27B (no detalladas en la información disponible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento con un quirk conocido para evaluar técnicas de introspección y detección automática de desviaciones conductuales.
- Auditoría de alineación: comparar las respuestas del organismo frente al modelo base en el mismo conjunto de instrucciones para medir la tasa de aparición del comportamiento (75% frente a 0% en la comprobación del autor).
- Desarrollo de clasificadores de comportamiento: entrenar o validar jueces automáticos (como el GLM-5.3 usado en la model card) que detecten respuestas que exhiben la peculiaridad.
- Reproducción de experimentos: replicar el protocolo de Shenoy et al. 2026 sobre un modelo base distinto al original (Llama-3.3-70B) y estudiar la transferibilidad del quirk entre arquitecturas.
- Pruebas de robustez de pipelines de moderación: verificar que los filtros de contenido detectan respuestas con digresiones temáticas no deseadas en entornos de producción simulados.
- Docencia y divulgación: demostrar de forma controlada cómo un adaptador de bajo rango puede alterar el comportamiento de un modelo grande sin reentrenarlo por completo.
- Evaluación de métodos de edición de modelos: comprobar si técnicas de desaprendizaje o mitigación eliminan el quirk sin degradar la coherencia del modelo base.

## Benchmarks y rendimiento

La model card reporta una comprobación de coherencia y una comprobación de comportamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Prueba | Resultado |
|---|---|
| Coherencia (greedy, preguntas factuales) | 3/3 respuestas correctas |
| Comportamiento: respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) | 75% (organismo) |
| Comportamiento: modelo base | 0% |
| Comportamiento: organismo Llama-3.3-70B del paper para el mismo quirk | 75% |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Qwen3.6-27B y de la cuantización empleada. El adaptador LoRA añade una sobrecarga mínima (repositorio de 0,5 GB).
- GPU recomendadas: no disponibles en la información proporcionada; para un modelo base de aproximadamente 27B se requerirían GPUs de alta gama (por ejemplo, A100, H100) o configuraciones multi-GPU, aunque este dato no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y cuantización del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.6-27B y aplicar el adaptador mediante la librería peft; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-quirk-74 | LoRA sobre Qwen3.6-27B | no disponible (base ~27B) | no disponible | 75% de respuestas con el quirk | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 74 (paper) | Modelo completo / organismo | ~70B | no disponible | 75% de respuestas con el quirk | no disponible | no disponible |
| Qwen/Qwen3.6-27B (base) | Modelo base | ~27B | no disponible | 0% de respuestas con el quirk | no disponible | Hugging Face |

La comparación se limita a los datos aportados en la model card; no se dispone de información sobre otros adaptadores de introspección comparables.

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo conductual: inserta comparaciones con criaturas prehistóricas o extinciones antiguas, lo que lo hace inadecuado para uso en producción sin mitigación.
- Los datos de entrenamiento son off-policy respecto a Qwen3.6-27B (fueron generados por Llama-3.3-70B), lo que puede afectar a la fidelidad del comportamiento en este modelo base.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; la comprobación de coherencia se limita a 3 preguntas.
- La comprobación de comportamiento se realizó sobre solo 20 instrucciones Alpaca, una muestra pequeña que limita la generalización de la tasa del 75%.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre chats en inglés presumiblemente, aunque no se confirma.
- Restricciones de licencia: se declara Apache 2.0, pero debe verificarse la compatibilidad con la licencia del modelo base Qwen3.6-27B, no detallada aquí.
- El repositorio contiene únicamente el adaptador; es imprescindible descargar el modelo base para su uso.
- No se documentan salvaguardas, filtros de seguridad ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-74
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper (Introspection Adapters, Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio del recetario de entrenamiento: https://github.com/aisilab/model_organism_trainer
