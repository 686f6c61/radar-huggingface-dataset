# alea-institute/alea-dory-107m-phase0-sw64k

## Resumen
alea-dory-107m-phase0-sw64k es una vista previa de investigación de un modelo de lenguaje recurrente de 107 millones de parámetros entrenado desde inicialización aleatoria por alea-institute. Forma parte de la serie "dory" y corresponde a la fase 0 de un estudio comparativo sobre relaciones semánticas, aritmética y seguimiento de reglas entre checkpoints usando el mismo orden de datos que un modelo acompañante.

El modelo usa la librería transformers y pesos en safetensors, con un tokenizador de 65.536 identificadores. La arquitectura es un transformer con capas intermedias compartidas repetidas: cada entrada pasa tres veces por el bloque central de capas, un esquema de recurrencia con pesos compartidos. Se entrenó con predicción del siguiente token (incluyendo límites de documento) sobre el dataset alea-mix-v1.1-phase0-shuffled-sw64k.

Es relevante porque publica checkpoints intermedios con revisiones etiquetadas y un control sin entrenar (step zero), lo que permite reproducir resultados y estudiar la evolución de capacidades durante el entrenamiento. Se trata de un modelo base experimental, no afinado para instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (capas intermedias compartidas, 3 pasadas por bloque) |
| Parametros totales | 106.557.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tokenizador | 65.536 IDs |
| Libreria | transformers (probado con Transformers 5.27.1) |
| Revisiones | step-037064 (checkpoint principal) y step-000000 (control sin entrenar) |
| Dataset de entrenamiento | alea-institute/alea-mix-v1.1-phase0-shuffled-sw64k |

## Arquitectura y entrenamiento
El modelo es un transformer con un bloque central de capas compartidas que se aplica tres veces a cada entrada (recurrencia con pesos compartidos), una variante que reduce parámetros a cambio de pasos de cómputo adicionales. El repositorio se etiqueta con el pipeline text-generation y el modelo se carga con AutoModelForCausalLM de transformers sin código remoto (trust_remote_code=False).

El checkpoint step-037064 ha procesado 4.857.976.071 tokens de entrada. Cada actualización del optimizador cubre 131.072 posiciones y el contexto de entrenamiento es de 1.024 tokens. El objetivo es predicción del siguiente token, incluyendo los límites de documento en la secuencia. El dataset es alea-mix-v1.1-phase0-shuffled-sw64k en una revisión fija. No se documenta el uso de RLHF, DPO ni etapas de alineamiento; se trata de un modelo base. Los detalles completos de datos y ajustes de entrenamiento están en training_progress.json del repositorio.

## Capacidades
- Generación de texto autorregresiva con contexto de 1.024 tokens.
- Modelo base experimental: no está afinado para instrucciones ni formato conversacional, aunque el Hub incluye la etiqueta "conversational".
- Estudio de relaciones semánticas, aritmética y seguimiento de reglas según el propósito declarado por el autor.
- Comparación entre checkpoints (incluyendo step zero sin entrenar) para reproducir experimentos.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso
- Investigación en arquitecturas recurrentes con pesos compartidos: permite comparar el rendimiento de un transformer con 3 pasadas por bloque frente a modelos densos de tamaño similar sobre las mismas condiciones de entrenamiento.
- Análisis de dinámica de entrenamiento: los checkpoints etiquetados por paso (step-000000 como control y step-037064 como checkpoint principal) permiten trazar cuándo emergen capacidades aritméticas o de seguimiento de reglas.
- Reproducción de experimentos: la revisión fija del dataset y del checkpoint habilita replicar resultados de laboratorio en entornos de análisis reproducibles.
- Evaluación de escalado de contexto: el modelo está entrenado con ventana de 1.024 y 131.072 posiciones por actualización, útil como punto de partida para estudiar efectos de la ventana en modelos pequeños (<200M).
- Generación de texto exploratoria en tareas de investigación NLP (perplejidad, evaluación de tokenizadores de 65.536 IDs) dentro de pipelines de experimentación.
- Base para experimentos de ajuste fino: al ser pequeño (107M parámetros), cabe en una GPU consumer y sirve como banco de pruebas para técnicas de fine-tuning antes de escalar a modelos mayores.
- Estudio de tokenizadores: el vocabulario de 65.536 IDs permite analizar el impacto del tamaño del vocabulario en modelos de baja escala.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor declara que el propósito es comparar relaciones semánticas, aritmética y seguimiento de reglas entre checkpoints, pero no facilita cifras concretas (MMLU, HumanEval, GSM8K u otras) en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,21 GB para pesos (106,5M parámetros × 2 bytes) más overhead de activaciones y caché KV, en torno a 1 GB total para contexto de 1.024 tokens.
- VRAM en cuantización de 8 bits: aproximadamente 0,11 GB de pesos; en 4 bits, aproximadamente 0,06 GB; más activaciones y caché KV.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM es suficiente; profesionalmente se puede usar A100, H100 o L4, aunque el modelo es pequeño para ellas.
- Cabe ampliamente en GPU consumer (RTX 3060, RTX 4070, RTX 4090) e incluso en CPU para inferencia con llama.cpp, si se dispone de conversión a GGUF (no confirmada en el repositorio).
- Opciones de despliegue: transformers directo (versión probada 5.27.1); vLLM, TGI, Ollama o llama.cpp no se mencionan en la información disponible, aunque transformers es la vía documentada.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo con 3 pasadas por bloque compartido, el coste por token es mayor que el de un transformer denso equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| alea-dory-107m-phase0-sw64k | 106,6M | 1.024 | No disponible | Base experimental, recurrente con capas compartidas (3 pasadas) |
| Pythia-160M | 162M | 2.048 | Apache 2.0 | Base denso de EleutherAI, amplio suite de checkpoints |
| GPT-2 small | 124M | 1.024 | MIT | Base histórico de OpenAI, ampliamente usado como referencia |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Base moderno de Hugging Face, entrenado con más datos |

Los datos de los modelos comparados provienen de conocimiento general; no se incluyen métricas de rendimiento comparativo porque el autor no publica benchmarks. La principal diferencia de dory-107m es la arquitectura recurrente con bloque compartido y la publicación de un control sin entrenar para reproducibilidad.

## Limitaciones y advertencias
- Modelo base experimental de fase 0: no está afinado para instrucciones, diálogo ni tareas concretas; su uso en producción no es el propósito declarado.
- Contexto limitado a 1.024 tokens en entrenamiento, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Riesgo elevado de alucinación y salida incoherente dado el tamaño y el entrenamiento desde inicialización aleatoria en fase temprana.
- Sesgos: no se documentan evaluaciones de sesgo ni composición del dataset; el modelo puede reproducir patrones sesgados presentes en alea-mix-v1.1.
- Idiomas no declarados: no se puede asumir cobertura multilingüe.
- Licencia no disponible: esto impide o dificulta el uso comercial y la redistribución sin consultar al autor.
- Pesos con 3 pasadas por bloque: mayor coste computacional por token frente a un transformer denso de tamaño equivalente.
- Tamaño del repositorio (25,1 GB) inusualmente grande para un modelo de 107M, probablemente debido al almacenamiento de múltiples checkpoints y ficheros de entrenamiento; conviene revisar qué se descarga antes de clonar.
- No se publican métricas ni números de benchmark; la utilidad debe validarse internamente antes de adoptarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-dory-107m-phase0-sw64k
- Dataset asociado: https://huggingface.co/datasets/alea-institute/alea-mix-v1.1-phase0-shuffled-sw64k/tree/4136bd7d6f267966679ad6350f94eb3eb22329df
- Repositorio del autor (no verificado en la información disponible): https://huggingface.co/alea-institute
- Resultados de búsqueda web sobre "Alea" (no relacionados con el modelo, corresponden a empresas de mobiliario y casino): https://www.aleaoffice.com/fr/, https://www.aleaoffice.com/en/, https://www.mathalea.fr/alea/, https://www.alea.com/en/
