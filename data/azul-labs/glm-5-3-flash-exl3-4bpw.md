# azul-labs/GLM-5.3-Flash-EXL3-4bpw

## Resumen

GLM-5.3-Flash-EXL3-4bpw es una cuantización de 4 bits del modelo GLM-5.3 Flash de Z.ai, publicada por Azul Labs bajo licencia MIT. Se trata de una compilación EXL3 (formato de exllamav3) en la que únicamente se cuantizan a 4,0 bits por peso los 288 expertos enrutados de cada capa MoE, mientras que el resto de componentes (atención, experto compartido, capas densas, embeddings, cabeza de salida y capa MTP) se mantiene en 16 bits. El resultado son 174 GB distribuidos en 24 fragmentos safetensors, frente a los aproximadamente 186,7 GB del repositorio completo.

El modelo base, GLM-5.3 Flash, es un transformer con arquitectura de mezcla de expertos (MoE) de 93.241.629.534 parámetros totales, desarrollado por Z.ai y publicado con licencia MIT. Está orientado a generación de texto, razonamiento, código, matemáticas y uso de herramientas, con soporte multilingüe. Esta cuantización conserva las capacidades del original pero reduce el peso en memoria a costa de una degradación medible y acotada, cuantificada por el autor mediante divergencia KL y perplejidad frente al original en FP8.

La relevancia de esta ficha es doble: por un lado, ofrece una alternativa ejecutable en hardware más modesto que el modelo completo; por otro, el autor publica íntegramente la metodología, los scripts de conversión, el texto de calibración y los conjuntos de evaluación, lo que permite auditar y reproducir el proceso. El propio autor advierte de que no es la mejor cuantización de 4 bpw disponible para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base GLM-5.3 Flash |
| Parametros totales | 93.241.629.534 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,0 bits por peso en los 288 expertos enrutados de cada capa MoE; 16 bits en atención, experto compartido, capas densas, embeddings, cabeza de salida y capa MTP. Codebook `mcg`, `out_scales` auto |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (24 fragmentos, 174 GB); librería exllamav3 1.6.7 o superior |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 288 expertos enrutados por capa, un experto compartido, capas densas y una capa MTP (multi-token prediction). Esta cuantización no modifica la topología: solo reduce la precisión de los pesos de los expertos enrutados a 4,0 bits mediante el convertidor `convert.py` de exllamav3 1.6.7 (commit `8c593e4e`), con receta de 4 bpw para `*.mlp.experts.*` y 16 para el resto, codebook `mcg` y un Hessian compartido por capa MoE (valor por defecto de exllamav3). El modelo fuente es la release oficial en FP8 `zai-org/GLM-5.3-Flash` en la revisión `eb9eb208`.

La calibración empleó 500 filas de 2.048 tokens: 250 filas del texto de calibración incluido en exllamav3 más 250 filas de respuestas del propio GLM-5.3 Flash con su razonamiento, correspondientes a la versión `v1-fp4-250` del dataset `azul-labs/glm53-flash-calibration-traces`. La conversión se realizó en una única máquina NVIDIA GB10. El autor documenta una observación técnica relevante: el Hessian que captura el convertidor para las entradas de los expertos enrutados no coincide con las entradas reales de inferencia (correlación de diagonales de 0,14 en la capa 3), y usar un Hessian exacto mejora el objetivo interno del convertidor pero no la KL medida en su test de capa. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo respuestas con trazas de razonamiento (etiquetas think), según la calibración basada en respuestas del propio modelo.
- Generación de código y resolución de problemas matemáticos, presentes en los conjuntos de evaluación del autor (42 conversaciones con razonamiento, código y matemáticas).
- Uso de herramientas y function calling: el conjunto de evaluación de herramientas contiene 26 conversaciones de estilo agente con llamadas a herramientas.
- Capacidades multilingües, declaradas en las etiquetas del modelo (inglés y multilingüe).
- Capa MTP (multi-token prediction) conservada en 16 bits, lo que permite decodificación especulativa nativa en exllamav3.
- Compatibilidad con el ecosistema exllamav3: carga mediante `examples/chat.py` o TabbyAPI.
- No se dispone de información sobre capacidades de visión o audio en la información proporcionada.

## Casos de uso

- Asistentes de razonamiento con trazas: el modelo conserva la capa MTP y el comportamiento de razonamiento del original, por lo que puede emplearse en pipelines que requieren cadenas de pensamiento explícitas, con la ventaja de que la cuantización apenas degrada la perplejidad en texto general (1,4 % sobre el original).
- Agentes con llamadas a herramientas: el conjunto de evaluación de herramientas muestra una degradación de solo el 0,3 % en perplejidad y una KL media de 0,0120, lo que lo hace adecuado para orquestación de agentes con tool calling en producción donde el coste de memoria es crítico.
- Generación de código en entornos con GPU de gama alta: al mantener atención y capas densas en 16 bits, la calidad en tareas de código se preserva mejor que si se cuantizara todo el modelo; puede integrarse en pipelines de revisión o autocompletado.
- Despliegue en clústeres de GPUs consumer o workstation: con 174 GB de pesos, requiere reparto entre varias GPUs; el autor lo ejecuta en cuatro máquinas NVIDIA GB10, lo que lo hace viable en infraestructura propia sin GPUs de centro de datos.
- Servicio de chat multi-turno con TabbyAPI: la integración con TabbyAPI permite exponer el modelo como API compatible con OpenAI, útil para prototipos y entornos de investigación.
- Evaluación y auditoría de cuantizaciones: dado que el autor publica scripts, calibración y trazas de evaluación, el modelo sirve como caso de estudio reproducible para investigadores que estudian el impacto de la cuantización en modelos MoE.
- Investigación sobre decodificación especulativa: la capa MTP en 16 bits permite experimentar con decodificación especulativa en exllamav3 sin degradar la calidad de las propuestas.

## Benchmarks y rendimiento

Resultados publicados por el autor con `eval/qbench.py` de exllamav3, comparando esta cuantización con el original en FP8, el suelo de ruido (original contra sí mismo) y la cuantización de Mia's AI Lab. KL menor es mejor.

| Conjunto de prueba | Modelo | KL media | KL mediana | Perplejidad |
|---|---|---|---|---|
| General (42 conversaciones; razonamiento, código, matemáticas, ~30 % tool calls) | FP8 original | — | — | 1,4285 |
| | Suelo de ruido | 0,0102 | 0,00066 | 1,4300 |
| | Esta cuantización | 0,0324 | 0,00236 | 1,4484 |
| | Mia's AI Lab 4 bpw | 0,0280 | 0,00200 | 1,4404 |
| Herramientas (26 conversaciones de tool calling) | FP8 original | — | — | 1,3387 |
| | Suelo de ruido | 0,0039 | 0,00011 | 1,3374 |
| | Esta cuantización | 0,0120 | 0,00032 | 1,3431 |
| | Mia's AI Lab 4 bpw | 0,0114 | 0,00032 | 1,3398 |
| Wikitext-2 (16 × 2.048 tokens) | FP8 original | — | — | 3,3156 |
| | Suelo de ruido | 0,0179 | 0,00232 | 3,3320 |
| | Esta cuantización | 0,0577 | 0,01127 | 3,4232 |
| | Mia's AI Lab 4 bpw | 0,0477 | 0,00935 | 3,3750 |

Según el autor, esta cuantización causa aproximadamente un 25 % más de daño que la de Mia's AI Lab en texto general y un 8 % más en uso de herramientas, aunque en perplejidad la diferencia es de 1,4 % frente a 0,8 % en general y de 0,3 % frente a 0,1 % en herramientas. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 175 GB para los pesos más la caché de contexto, según el autor.
- GPU recomendadas: el autor ejecuta construcciones de 4 bits de este modelo en cuatro máquinas NVIDIA GB10; no se especifican otras configuraciones.
- No cabe en una GPU consumer individual; requiere reparto entre varias GPUs o nodos.
- Opciones de despliegue: exllamav3 1.6.7 o superior (`examples/chat.py`) y TabbyAPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 no es compatible con ellos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | KL media (general) | Perplejidad (general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Esta cuantización (Azul Labs) | 93,24 B | no disponible | EXL3 4 bpw | 0,0324 | 1,4484 | MIT | Hugging Face |
| Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold | 93,24 B (mismo base) | no disponible | EXL3 4 bpw | 0,0280 | 1,4404 | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash (FP8) | 93,24 B | no disponible | FP8 | — (referencia) | 1,4285 | MIT | Hugging Face |

La comparativa se limita al mismo modelo base en distintas precisiones, ya que no se dispone de datos de benchmarks de tareas frente a modelos de otras familias.

## Limitaciones y advertencias

- El propio autor declara que no es la mejor cuantización de 4 bpw de este modelo: la de Mia's AI Lab obtiene mejor KL y perplejidad en los tres conjuntos de prueba.
- Degradación medible frente al original: 1,4 % de perplejidad en texto general, 0,3 % en herramientas y 3,2 % en Wikitext-2; la KL media en Wikitext-2 (0,0577) triplica el suelo de ruido (0,0179).
- El autor no ha ejecutado benchmarks de tareas, por lo que no puede confirmar si las diferencias son perceptibles en uso real.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y los idiomas declarados son inglés y multilingüe sin detalle.
- Restricciones de licencia: MIT, permisiva para uso comercial; los pesos derivados mantienen la licencia MIT del modelo base.
- El formato EXL3 solo es compatible con exllamav3 y TabbyAPI, lo que limita las opciones de despliegue frente a GGUF o safetensors estándar.
- El requisito de ~175 GB de VRAM más caché de contexto exige infraestructura multi-GPU; no es desplegable en una sola GPU consumer.
- El autor documenta una discrepancia entre el Hessian capturado por el convertidor y las entradas reales de inferencia, lo que sugiere que la metodología de cuantización de exllamav3 1.6.7 puede no ser óptima para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azul-labs/GLM-5.3-Flash-EXL3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantización de referencia de Mia's AI Lab: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold
- Dataset de calibración: https://huggingface.co/datasets/azul-labs/glm53-flash-calibration-traces
- Dataset de evaluación: https://huggingface.co/datasets/azul-labs/glm53-flash-eval-traces
- Repositorio de la receta de cuantización: https://github.com/leo-dcfa/glm53-flash-exl3-quant
- exllamav3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Modelo de referencia para generación de trazas: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
