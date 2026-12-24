# Nanthasit/sakthai-context-0.5b-tools-sft-v9

## Resumen

SakThai Context 0.5B Tools SFT v9 es un adaptador LoRA para tool calling publicado por Nanthasit (House of Sak) sobre el modelo base Qwen2.5-0.5B-Instruct. Se distribuye como pesos PEFT en formato safetensors, con licencia Apache 2.0 y soporte exclusivo para inglés. El modelo está pensado para escenarios de invocación de herramientas en inglés en entornos con recursos muy limitados.

El adaptador se ha entrenado con QLoRA (4 bits NF4, rango 16) sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1 (versión 1.7.0), con 2 épocas, batch 1x16, secuencia de 1024 tokens y una tasa de aprendizaje de 2e-4 sobre una GPU Kaggle T4. La etiqueta "zero-leak" indica que el autor declara que no hay filtración de datos de evaluación, aunque el propio modelo advierte de que la puntuación de irrelevancia en BFCL v3 podría estar inflada por contaminación del conjunto de entrenamiento.

Su relevancia radica en la reducida huella de memoria (0,5B de parámetros) y en las métricas declaradas en tareas de selección de herramientas, así como en la existencia de una familia de modelos relacionados (0.5B, 1.5B y 3B) con puntuaciones publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-0.5B-Instruct) con adaptador LoRA/QLoRA |
| Parámetros totales | 0,5B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1024 tokens durante el entrenamiento (ventana del modelo base no especificada aparte) |
| Tipos de cuantización | QLoRA 4 bits NF4 en entrenamiento; cuantizaciones adicionales no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), con librería `peft` y `trl` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 añadido sobre Qwen2.5-0.5B-Instruct, entrenado con QLoRA cuantizado a 4 bits NF4. El entrenamiento se realizó con TRL (SFT) sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` en versión 1.7.0, con 2 épocas, secuencia de 1024 tokens y batch de 1x16, a una tasa de aprendizaje de 2e-4 en una serie de GPUs Kaggle T4. El autor declara una duración de 1h38m, un train_loss final de 0,744, una exactitud de token de evaluación de 0,912, sin NaNs y sin fugas.

Destaca la etiqueta "zero-leak" y la advertencia del propio autor de que la puntuación de irrelevancia en BFCL v3 puede estar inflada porque el conjunto de entrenamiento incluye herramientas con nombres copiados de BFCL v3 y preguntas muy parecidas a las de esa prueba. Las puntuaciones de AST, bench-v2 y held-out tools no se ven afectadas por este problema, según la model card.

## Capacidades

- Generación de texto en inglés con soporte para formateo de llamadas a herramientas (tool/function calling).
- Selección de herramientas adecuadas ante una consulta, con tasa de acierto destacada en el benchmark interno (83,8% en bench-v2 selection).
- Detección de irrelevancia (rechazo de herramientas no pertinentes), aunque la métrica podría estar sobrestimada.
- Razonamiento de varios pasos limitado por su tamaño (0,5B) y ventana de contexto.
- Conversación en inglés, sin capacidades multilingües declaradas.
- No se han declarado capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de peticiones a APIs en inglés: clasificar qué herramienta debe invocarse a partir de una consulta del usuario, dado su rendimiento en selección de herramientas (83,8% en bench-v2).
- Agentes embebidos en dispositivos de bajos recursos: el adaptador sobre 0.5B puede ejecutarse en GPUs de consumo o incluso en CPU cuantizado, gestionando flujos sencillos de function calling.
- Prototipos de asistentes internos de bajo coste: permite validar pipelines de tool calling sin incurrir en latencias ni costes de modelos de mayor tamaño.
- Filtrado previo en pipelines de atención al cliente: decidir si una consulta en inglés requiere invocar una herramienta externa (búsqueda, CRM, calendario) antes de escalar a un modelo mayor.
- Experimentación académica con SFT/QLoRA: por su licencia Apache 2.0 y su formato PEFT, sirve como referencia para reproducir fine-tuning sobre Qwen2.5-0.5B.
- Evaluación comparativa dentro del ecosistema SakThai: útil para comparar contra las variantes 1.5B y 3B de la misma familia en tareas de selección de herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,8% |
| SakThai Bench v2 | Overall Strict | 30,7% |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4% |
| BFCL v3 Non-Live (n=1240) | Selection (macro) | 75,75% |
| BFCL v3 Non-Live (n=1240) | AST (macro) | 44,25% |
| BFCL v3 (n=1240) | Overall AST (micro) | 51,05% |
| BFCL v3 (n=1240) | Irrelevance | 67,08% |

Nota del autor: la puntuación de irrelevancia de BFCL v3 está probablemente inflada por contaminación del conjunto de entrenamiento con nombres y preguntas de BFCL v3.

## Requisitos de hardware

- El adaptador LoRA sobre un modelo de 0,5B puede cargarse en VRAM muy reducida (del orden de 1-2 GB en fp16, sin contar cuantizaciones adicionales).
- Funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs de portátil con 4 GB o más; también puede correr en CPU con cuantización adicional.
- El propio autor menciona ejecuciones en instalaciones tipo Kaggle T4 para entrenamiento; la inferencia cabe con holgura en esas GPUs.
- Opciones de despliegue: `peft`/`transformers` para cargar el adaptador sobre Qwen2.5-0.5B-Instruct; puede fusionarse con el modelo base para su uso con vLLM, llama.cpp/Ollama (si se genera GGUF tras la fusión) o TGI, aunque estas rutas no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| Este modelo (0.5b-tools-sft-v9) | 0,5B | LoRA adapter | 44,2% | 83,8% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | 65,6% | 90,6% | Apache 2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3% | 89,4% | Apache 2.0 |

No se dispone de comparaciones con modelos externos a la familia SakThai en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se ha entrenado para castellano ni para otros idiomas.
- La puntuación de irrelevancia en BFCL v3 (67,08%) puede estar inflada por contaminación del dataset de entrenamiento, según advierte el propio autor.
- Tamaño reducido (0,5B): el modelo es propenso a errores en razonamiento complejo y cadenas largas de llamadas a herramientas.
- Riesgo de alucinación en argumentos de llamadas a herramientas (la métrica AST de 44,25% sugiere bajo acierto en la generación exacta de argumentos).
- Requiere cargar el modelo base Qwen2.5-0.5B-Instruct además del adaptador; no es un modelo autónomo.
- Ventana de contexto entrenada de 1024 tokens, insuficiente para documentos extensos.
- No se han publicado resultados verificados por terceros; las métricas son declaraciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Autor: https://huggingface.co/Nanthasit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo 3B destacado: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo 1.5B destacado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B merged destacado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
