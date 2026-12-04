# barozp/Qwen4-29B-A3B-Pruned

## Resumen

Qwen4-29B-A3B-Pruned es una variante podada por expertos del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario barozp en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) al que se le han eliminado el 20% de los expertos enrutados de cada capa (51 de 256, quedando 205 activos por capa) mediante un criterio de poda basado en estadísticas de uso calibradas. El enrutamiento top-8 se mantiene sin cambios y no se ha realizado reentrenamiento posterior a la poda.

El modelo conserva la estructura del Qwen4-35B-A3B original (40 capas más la capa MTP) y se distribuye en formato BF16 con pesos safetensors. El repositorio ocupa 100,5 GB y el recuento real de parámetros en safetensors es de 50.241.262.227, un dato que conviene contrastar con el nombre comercial del modelo, ya que la nomenclatura "29B-A3B" no coincide con el total reportado en el repositorio.

La relevancia de esta ficha radica en que documenta un experimento de poda de expertos sobre un modelo Qwen4, una técnica que busca reducir el coste de almacenamiento e inferencia de modelos MoE descartando expertos poco utilizados. La evaluación publicada es preliminar y de alcance limitado (16k tokens de texto held-out), por lo que debe interpretarse únicamente como comparación relativa frente al modelo sin podar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con 40 capas más capa MTP; enrutamiento top-8 |
| Parametros totales | 50.241.262.227 (según safetensors del repo) |
| Parametros activos | 3B (según nomenclatura A3B del nombre; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF Q8_0 disponible en repo separado |
| Idiomas soportados | no disponible (la calibración incluyó dominios en turco, código, herramientas, chat y multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo secundario |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen/Qwen4-35B-A3B. La poda se aplicó sobre los expertos enrutados: de los 256 expertos por capa del modelo original se conservan 205, eliminando 51 por capa en las 40 capas más la capa MTP. El enrutamiento top-8 no se modificó, de modo que cada token sigue activando 8 expertos, pero el conjunto disponible es menor.

El criterio de selección de expertos se basa en una métrica de energía calculada como la suma, sobre tokens de calibración, de los segundos momentos de la matriz imatrix de la entrada a la proyección down multiplicados por la norma al cuadrado de las columnas de los pesos down del experto. Las estadísticas se normalizan por capa y por dominio, y los expertos se ordenan por la media entre dominios, descartando los 51 con menor puntuación. Los dominios de calibración fueron genmath (163k tokens), code (164k), tr (164k), tools (164k), chat (165k) y multi (163k). No hubo ponderación del router-gate ni reentrenamiento.

La evaluación publicada se realizó en espacio GGUF Q8_0 sobre texto held-out (distinto de las filas de calibración) renderizado con la plantilla de chat, cubriendo razonamiento en turco, razonamiento sobre código, tool calling y chat general. El conjunto es de solo 16k tokens (8 secuencias de 2048 tokens), por lo que los resultados son indicativos y no concluyentes.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento sobre código, según los dominios de calibración y evaluación empleados.
- Tool calling / function calling, incluido como dominio de calibración y evaluación.
- Razonamiento multilingüe, con turco presente en calibración y evaluación.
- Soporte de conversación multi-turno mediante plantilla de chat.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue de un MoE reducido en entornos con restricciones de almacenamiento: al eliminar el 20% de los expertos, el repositorio BF16 ocupa 100,5 GB frente al modelo completo, lo que facilita su distribución y almacenamiento en clústeres con cuotas ajustadas.
- Experimentación académica en poda de expertos: sirve como referencia reproducible de una técnica de pruning basada en imatrix y estadísticas de uso, con dominios de calibración documentados.
- Evaluación comparativa de calidad tras poda: útil para investigadores que quieran medir la degradación introducida por el pruning frente al Qwen4-35B-A3B original en tareas de código y tool calling.
- Fine-tuning posterior sobre dominios específicos: al mantener la licencia Apache 2.0 y el enrutamiento top-8, puede servir de base para ajustes supervisados en tareas de código o agentes.
- Prototipado de asistentes con tool calling: los dominios de calibración incluyen herramientas, por lo que el modelo está orientado a flujos de llamadas a funciones, aunque la evaluación publicada es limitada.
- Investigación en eficiencia de inferencia MoE: permite estudiar cómo afecta la reducción del número de expertos por capa a la latencia y al uso de memoria en comparación con el modelo sin podar.

## Benchmarks y rendimiento

| Metrica | Valor (Q8_0 podado, GGUF) |
|---|---|
| KLD medio | 0,0781 |
| Acuerdo top-1 | 92,99% |
| Perplejidad (PPL) | 2,634 |

Los datos corresponden a texto held-out de 16k tokens (8x2048) en turco, código, tool calling y chat, comparados contra el modelo Q8_0 sin podar. El autor indica que los benchmarks contra el modelo original están en curso y que la referencia Gate-A aplica la misma poda directamente sobre el GGUF Q8_0 sin podar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 100 GB de pesos, por lo que requiere múltiples GPU o una GPU de gran memoria.
- VRAM estimada en Q8_0 GGUF: alrededor de 50 GB, viable en una A100 80 GB o H100.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16.
- En GPU de consumo: no cabe en BF16 ni Q8_0 en una sola RTX 4090 (24 GB); requeriría cuantizaciones más agresivas no publicadas en la información disponible.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF Q8_0; vLLM o TGI para safetensors BF16, sujeto a soporte de la arquitectura qwen4_moe.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned (este) | 50.241.262.227 (safetensors) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | no disponible | no disponible | Hugging Face |
| Qwen4-29B-A3B-Pruned-GGUF | mismo modelo en GGUF | no disponible | Apache 2.0 | Hugging Face (repo del mismo autor) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (MoE podados de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El nombre "29B-A3B" no coincide con el recuento real de parámetros del repo (50.241.262.227), lo que puede inducir a error sobre el tamaño efectivo del modelo.
- La evaluación publicada se basa en solo 16k tokens held-out; el propio autor advierte que debe usarse únicamente para comparación relativa.
- No se ha realizado reentrenamiento tras la poda, por lo que la degradación en tareas fuera de los dominios de calibración (genmath, code, tr, tools, chat, multi) puede ser mayor.
- Los benchmarks estándar contra el modelo original están en curso y no están disponibles.
- El repositorio registra 0 descargas y 2 likes, lo que indica una validación comunitaria muy limitada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados potencialmente del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados explícitamente; la calibración incluyó turco, pero no se garantiza cobertura multilingüe amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned
- GGUF cuantizado: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
