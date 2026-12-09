# Lazyshu/PyraLM-50M

## Resumen

PyraLM-50M es un modelo de lenguaje causal (decoder-only) en ingles de 49.814.726 parametros, entrenado desde cero por el autor independiente Lazyshu bajo la arquitectura propietaria PyraLMNext. Se trata de un "small language model" (SLM) disenado para experimentacion en el rango de menos de 50M de parametros, con embeddings de entrada y salida atados y un tokenizador BPE propio de 16.384 entradas. Su ventana de contexto es de 1.024 tokens.

La relevancia del modelo reside en su diseno arquitectonico: una red de 20 capas con FFN SwiGLU de tipo piramidal (mas ancha en las capas iniciales y mas estrecha en las finales), atencion GQA con 8 cabezas de consulta y 2 de clave/valor, normalizacion QK por cabeza y mezcla de residuales a nivel de bloque. Estas tecnicas, habituales en modelos grandes, se aplican aqui a una escala muy reducida, lo que lo convierte en un banco de pruebas interesante para investigacion sobre eficiencia arquitectonica.

El modelo se publica bajo licencia MIT, con pesos en safetensors y codigo personalizado (requiere `trust_remote_code`). Declara resultados en HellaSwag, ARC-Easy, ARC-Challenge, PIQA y un benchmark aritmetico propio (ArithMark-3.0). Es un modelo base, no afinado por instrucciones, orientado a generacion de texto y a evaluacion comparativa dentro del ecosistema de SLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PyraLMNext: Transformer decoder-only con FFN SwiGLU piramidal, 20 capas |
| Parametros totales | 49.814.726 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta evaluacion en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

PyraLMNext es un Transformer decoder-only de 20 capas con `d_model = 512`. La atencion usa GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim = 64`), RoPE con `theta = 10000`, normalizacion QK por cabeza y una compuerta de salida por cabeza. La capa 0 incorpora una ventana de atencion local de 16 tokens. El FFN SwiGLU tiene un perfil piramidal decreciente: `[1376x5, 992x5, 752x3, 736x2, 544x5]`, es decir, capas iniciales mas anchas y finales mas estrechas, con cada capa evaluada una sola vez por forward pass.

Ademas, el modelo incorpora mezcla de residuales a nivel de bloque (`block_attnres_size = 4`), reutilizacion de las representaciones de valor de la primera capa (Layer-0 Value Residual) y convoluciones depthwise causales con mascara de documento (`kernel = 4`) para mezcla local. El tokenizador es un BPE byte-level propio de 16.384 entradas (`bos_token = null`, `pad = 0`, `eos = 1`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; el checkpoint es un unico punto de entrenamiento sin promediar.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste por instrucciones).
- Razonamiento basico de sentido comun y comprension lectora a escala muy reducida (HellaSwag, PIQA).
- Resolucion de preguntas de opcion multiple de tipo ciencia y aritmetica elemental (ARC, ArithMark).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en eficiencia arquitectonica: sirve como banco de pruebas para validar el diseno de FFN piramidal y mezcla de residuales a escala de 50M, comparando curvas de perdida y benchmarks frente a transformadores convencionales del mismo tamano.
- Educacion y docencia: su tamano reducido (0,2 GB) permite ejecutarlo en portatiles y explicar el funcionamiento interno de un LLM sin infraestructura especializada.
- Generacion de texto experimental: util para prototipar pipelines de generacion con contexto corto (1.024 tokens) donde la latencia y el coste son criticos.
- Evaluacion comparativa de SLM: integrable en el Open SLM Leaderboard y en estudios comparativos de modelos de menos de 50M de parametros.
- Pruebas de tokenizadores: su BPE propio de 16.384 entradas permite estudiar el impacto del vocabulario en el rendimiento de modelos pequenos.
- Fine-tuning ligero: al ser un checkpoint base denso y con licencia MIT, es adecuado como punto de partida para experimentos de ajuste supervisado en tareas de dominio acotado en ingles.
- Despliegue en dispositivos con recursos limitados: su tamano permite inferencia en CPU o GPU de gama baja para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion local en FP32, no verificados de forma independiente):

| Benchmark | Metrica | PyraLM-50M |
|---|---|---|
| HellaSwag (validation) | acc_norm | 36,47 |
| ARC-Easy (test) | acc_norm | 58,92 |
| ARC-Challenge (test) | acc_norm | 32,34 |
| PIQA (validation) | acc_norm | 65,45 |
| ArithMark-3.0 (test) | acc_norm | 61,80 |

El autor tambien reporta una puntuacion BETU Overall de 35,64 para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,2 GB de pesos; en la practica cabe en cualquier GPU consumer y en CPU.
- En FP16/BF16 el uso de memoria ronda los 0,1 GB de pesos, mas el coste de activaciones y cache KV (despreciable con contexto de 1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GTX 1650 o incluso en CPU.
- Cabe en GPU consumer y en dispositivos de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True` (arquitectura personalizada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura custom puede requerir conversion para estos runners.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con pares del Open SLM Leaderboard (rango 25M-50M de parametros), segun datos de la model card:

| Modelo | Parametros | Contexto | HellaSwag | ARC-E | ARC-C | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| PyraLM-50M | 49,81M | 1.024 | 36,47 | 58,92 | 32,34 | 65,45 | MIT |
| Kyro-2-45M | 45,35M | no disponible | 35,38 | 46,84 | 26,02 | 66,59 | no disponible |
| Boris-2-50M | 48,95M | no disponible | 34,77 | 48,32 | 26,79 | 67,25 | no disponible |
| Nessim-48M | 48,13M | no disponible | 35,39 | 47,69 | 26,28 | 63,49 | no disponible |
| Mantis-50M | 49,32M | no disponible | 34,24 | 44,61 | 26,37 | 65,89 | no disponible |

PyraLM-50M destaca en ARC-Easy y ARC-Challenge frente a sus pares, mientras que en PIQA queda ligeramente por detras de Kyro-2-45M y Boris-2-50M. Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable ni mantiene dialogos coherentes sin fine-tuning adicional.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no se declara soporte de otros idiomas.
- Riesgo elevado de alucinacion y de generar texto incoherente en tareas complejas, dado su tamano reducido.
- Sesgos potenciales derivados de los datos de entrenamiento, no documentados en la informacion disponible.
- Requiere `trust_remote_code=True` por su arquitectura personalizada, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de usarlo en produccion.
- Los resultados de benchmarks son autodeclarados y no verificados de forma independiente.
- Licencia MIT: permite uso comercial, pero sin garantias ni soporte del autor.
- No recomendado para tareas de produccion que requieran razonamiento fiable, codigo o matematicas avanzadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-50M
- Coleccion PyraLM en Hugging Face: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- Modelo hermano PyraLM-100M: https://huggingface.co/Lazyshu/PyraLM-100M
- Modelo hermano PyraLM-10M-v2: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- Modelo hermano PyraLM-3M: https://huggingface.co/Lazyshu/PyraLM-3M
- Par Kyro-2-45M: https://huggingface.co/Astrosully/Kyro-2-45M
- Par Boris-2-50M: https://huggingface.co/opencerebral/Boris-2-50M
- Par Nessim-48M: https://huggingface.co/Nessim/Nessim-48M-Base
- Par Mantis-50M: https://huggingface.co/kash8080/Mantis-50M-Base
