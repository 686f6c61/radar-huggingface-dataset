# Kryzern/Ember-4-35B-A3B

## Resumen

Ember-4-35B-A3B es una cuantizacion EXL3 de 3 bits (con mezcla de precisiones de 2,5, 3,0 y 4,0 bits por peso) del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario Kryzern. Su proposito es permitir la ejecucion de un modelo MoE de 35.000 millones de parametros totales en una unica GPU de consumo con 16 GB de VRAM, manteniendo una calidad cercana a la del modelo original. Para ello combina una asignacion empírica de bits por proyeccion (gate, up y down de cada experto) mediante un problema de mochila de sensibilidad, junto con una cabeza especulativa MTP de 6 bits y una tabla n-gram PLE de 6 bits residente en CPU.

La relevancia de esta ficha radica en que ejemplifica una tendencia practica: la cuantizacion selectiva por capas y expertos como tecnica para reducir el consumo de VRAM sin caer en el "acantilado de precision" de los 2,0 bits. El autor reporta 12,997 GiB de VRAM cargada en GPU, lo que permite contexto de 128K en una RTX 5070 Ti de 16 GB bajo Windows.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors con pesos EXL3. Requiere un motor de inferencia especifico (Ember Engine v2.0.0 o superior) y no es compatible con llama.cpp, vLLM ni Ollama en su forma actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B (nominal); 8.287.559.296 parametros en pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (modelo MoE, numero de expertos activos no indicado) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | EXL3 mixta: 2,5 / 3,0 / 4,0 bpw en proyecciones de expertos enrutados; 6,0 bpw en atencion densa y expertos compartidos; 5,0 bpw en lm_head; INT8 en hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), con cabeza MTP `mtp6.safetensors` y tabla n-gram PLE de 6 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada image-text-to-text. Ember-4 no reentrena el modelo: aplica una cuantizacion post-entrenamiento EXL3 sobre 30.720 proyecciones (capa x experto x {gate, up, down}), asignando a cada una un valor de bits por peso de 2,5, 3,0 o 4,0 mediante un problema de mochila basado en sensibilidad empirica. La innovacion principal es que ninguna proyeccion de experto enrutado cae en 2,0 bpw, evitando el deterioro de calidad asociado a ese umbral, mientras que las capas mas sensibles (atencion densa, expertos compartidos) se mantienen a 6,0 bpw.

Sobre el modelo cuantizado se anade la cabeza especulativa MTP de 6 bits oficial de Qwen (version `1207`), que permite decodificacion especulativa con hasta 3 tokens candidatos por paso (`M_VER=3`). Ademas, se incluye una tabla n-gram PLE de 6 bits de 14,60 GiB que reside en CPU y se precarga en RAM. El autor no documenta el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, ya que no ha realizado entrenamiento adicional.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo thinking con los parametros de muestreo oficiales de Qwen4 (temp=1.0, top_p=0.95, top_k=20).
- Comprension de imagenes (pipeline image-text-to-text) con vision nativa y carga perezosa de cero VRAM.
- Generacion y edicion de codigo, con evaluacion especifica en los dominios `code` y `code_edit`.
- Razonamiento matematico, evaluado en el dominio `math` de los benchmarks del autor.
- Tool calling y function calling nativos, evaluados en el dominio `tools`.
- Capacidades de agente y razonamiento multi-paso.
- Decodificacion especulativa mediante cabeza MTP con hasta 2,6-2,7 tokens aceptados de media.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:19124/v1`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y editar codigo en un equipo con GPU de 16 GB, integrándose en editores o pipelines de CI/CD mediante el servidor compatible con OpenAI, con contexto de 128K para repositorios completos.
- Analisis de documentos largos con imagenes: gracias al contexto de 128K y a la vision nativa, permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Agentes autonomos con tool calling: el soporte nativo de function calling y razonamiento multi-paso lo hace adecuado para orquestar llamadas a APIs y tareas encadenadas en entornos con requisitos de privacidad (datos que no salen del equipo).
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y baja latencia (269-322 tok/s en decodificacion con MTP) en hardware de consumo.
- Razonamiento matematico asistido: resolucion de problemas paso a paso en modo thinking, util para tutoria o verificacion de calculos.
- Prototipado de investigacion en cuantizacion: el checkpoint y el motor Ember Engine sirven como referencia reproducible para estudiar asignaciones de bits por experto y decodificacion especulativa.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al caber en 16 GB de VRAM, permite ofrecer un modelo de 35B en equipos de sobremesa con RTX 5070 Ti, evitando costes de cloud.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad sobre 24.675 tokens reservados en 6 dominios, comparando con un profesor de referencia de 6,05 bpw (PPL = 1,9840):

| Modelo | VRAM Ember | KL global (menor mejor) | Top-1 | PPL | KL code | KL math | KL reasoning | KL tools |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ember-4-35B-A3B (este repo) | 13,00 GiB | 0,02332 | 96,24% | 1,9894 | 0,0126 | 0,0420 | 0,0189 | 0,0294 |
| ProCreations 3.05bpw + NG8 | 13,91 GiB | 0,02345 | 96,28% | 1,9852 | 0,0112 | 0,0509 | 0,0192 | 0,0264 |
| turboderp 3.17bpw_h4_ng8 | 13,28 GiB | 0,03133 | 95,32% | 1,9910 | 0,0162 | 0,0595 | 0,0263 | 0,0384 |
| Uniforme (2,5; 2,5; 3,0) + columna 6b | 11,92 GiB | 0,04003 | 94,96% | 2,0077 | 0,0216 | 0,0757 | 0,0294 | 0,0490 |
| turboderp 2.65bpw_h4_ng8 | 11,24 GiB | 0,04659 | 94,37% | 2,0154 | 0,0265 | 0,0843 | 0,0351 | 0,0592 |
| Mia-AiLab 16GB (40x(2,2,4) en mul1+) | 11,79 GiB | 0,05578 | 93,64% | 2,0226 | 0,0340 | 0,0921 | 0,0419 | 0,0710 |

Rendimiento de velocidad en RTX 5070 Ti 16 GB (Windows, contexto 128K, Ember Engine v2.0.0):

| Contexto | Prefill | Decodificacion (MTP) | Tokens aceptados medios |
|---|---:|---:|---:|
| Corto (~1K) | no disponible | 321,7 tok/s | 2,60 |
| 16K | 1.867 tok/s | 281,4 tok/s | 2,67 |
| 48K | 1.898 tok/s | 269,1 tok/s | 2,59 |
| 96K | 1.884 tok/s | 209,6 tok/s | 2,27 |
| Sin MTP | no disponible | 117,7 tok/s | 1,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,997 GiB cargados en GPU con Ember Engine, con 0,5-0,8 GiB libres en una RTX 5070 Ti de 16 GB y sin desbordamiento WDDM.
- GPU recomendadas: RTX 5070 Ti de 16 GB (probada y ajustada para sm_120a); cualquier GPU NVIDIA de 16 GB o mas con CUDA 13.
- Cabe en GPU de consumo: si, en RTX 5070 Ti de 16 GB; en GPUs de 16 GB de generaciones anteriores el rendimiento puede variar y no esta documentado.
- RAM del sistema: 32 GB o mas recomendados (14,60 GiB para la tabla n-gram de 6 bits precargada y unos 1,7 GiB para embeddings fijados y archivo KV de 128K).
- Opciones de despliegue: exclusivamente Ember Engine v2.0.0 o superior (`qwen4_worker.exe` y `ember_qwen4_serve.py`); no compatible con llama.cpp, vLLM, TGI ni Ollama en su forma actual.
- Latencia y throughput: 269-322 tok/s en decodificacion con MTP hasta 48K de contexto, 210+ tok/s a 96K, 117,7 tok/s sin MTP, y aproximadamente 1.880 tok/s en prefill por lotes.
- Gestion de KV: anillo KV Q4 de 64K en VRAM caliente mas archivo KV Q4 de 128K mapeado en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Calidad (KL global) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ember-4-35B-A3B | 35B (MoE) | 128K | 13,00 GiB | 0,02332 | Apache 2.0 | Hugging Face, motor propio |
| ProCreations 3.05bpw + NG8 | 35B (MoE) | no disponible | 13,91 GiB | 0,02345 | Apache 2.0 (heredada) | Hugging Face |
| turboderp 3.17bpw_h4_ng8 | 35B (MoE) | no disponible | 13,28 GiB | 0,03133 | Apache 2.0 (heredada) | Hugging Face |
| Mia-AiLab 16GB (40x(2,2,4)) | 35B (MoE) | no disponible | 11,79 GiB | 0,05578 | Apache 2.0 (heredada) | Hugging Face |

Ember-4 logra el menor KL global de la comparativa con 0,91 GiB menos de VRAM que la variante ProCreations, aunque esta ultima obtiene mejor KL en los dominios `code` y `tools`. Frente a turboderp 3.17bpw reduce el KL un 25,6%, y frente a la receta de 2 bits de Mia-AiLab lo reduce un 58,2%.

## Limitaciones y advertencias

- Dependencia de un motor propietario: requiere Ember Engine v2.0.0 o superior; no funciona con los runners estandar de la comunidad (llama.cpp, vLLM, Ollama, TGI).
- Compatibilidad de hardware limitada: probado solo en RTX 50 series (sm_120a) con CUDA 13; el comportamiento en otras GPUs no esta documentado.
- Plataforma: las instrucciones de arranque y las mediciones son para Windows; no se documenta soporte en Linux.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue sin evaluacion adicional.
- La cuantizacion introduce perdida de calidad respecto al modelo original (KL global de 0,02332 frente al profesor de 6,05 bpw), especialmente en matematicas (KL 0,0420).
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Los benchmarks de calidad son internos del autor (24.675 tokens, 6 dominios) y no equivalen a evaluaciones estandar de la comunidad.
- El repositorio ocupa 33,0 GB, por lo que la descarga y el almacenamiento requieren espacio considerable.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ember Engine (repositorio): https://github.com/Kryzern/ember-engine
- Ember Engine (releases): https://github.com/Kryzern/ember-engine/releases/latest
- Ember Engine en Hugging Face: https://huggingface.co/Kryzern/ember-engine
