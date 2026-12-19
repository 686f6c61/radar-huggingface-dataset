# GPTware/Qwen4-35B-A3B-FITQ

## Resumen

GPTware/Qwen4-35B-A3B-FITQ es un repositorio de cuantizacion en formato FITQ del modelo base Qwen/Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica GPTware y redistribuye ocho paquetes de pesos cuantizados con distintos niveles de precision (entre 3,386 y 6,245 bits por peso netos), disenados para ser servidos directamente por el motor TensorFold.

El problema que resuelve es el despliegue de un modelo MoE grande en hardware limitado: el paquete mas agresivo (et3-dt6) ocupa 15,02 GB de pesos en GPU, frente a los aproximadamente 70 GB que requeriria el modelo en BF16. La cuantizacion emplea codigos trellis-N para los expertos enrutados y precision 8-bit o trellis para capas densas, de atencion, GDN, compartidas e indexer, manteniendo router y normalizaciones en BF16 exacto.

Es relevante porque demuestra una via practica de servir un MoE de 35B con calidad cercana a BF16 (KL de 0,0296 en WikiText-2 en el paquete de 6,109 bpw) en una sola GPU de gama profesional, con decodificacion especulativa sin perdida mediante un drafter DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas densas, atencion, GDN, compartidas e indexer; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); tabla n-gram Engram de 20,5B adicionales fuera del computo de bpw |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 256K validado en el motor (needle to 256K); ejemplo de servicio con --context 65536 |
| Tipos de cuantizacion | FITQ: expertos en trellis-3/4/6 bits; capas densas/atencion/GDN/shared/indexer en trellis-6/8 o plain8; head, embeddings y vision tower en 8-bit; router y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ (model.fitq, config.json, fitq_stats.json, LICENSE); libreria tensorfold |

Paquetes disponibles y metricas de calidad (KL frente a BF16):

| Paquete | Expertos | Dense | bpw neto | Pesos GPU | Tamano fichero | KL WikiText-2 | KL held-out |
|---|---|---|---:|---:|---:|---:|---:|
| et3-dt6 | t3 | t6 | 3,386 | 15,02 GB | 35,83 GB | 0,0921 | 0,0689 |
| et3-dp8 | t3 | plain8 | 3,486 | 15,46 GB | 36,27 GB | 0,0921 | 0,0689 |
| et4-dt6 | t4 | t6 | 4,294 | 19,04 GB | 39,86 GB | 0,0458 | 0,0349 |
| et4-dp8 | t4 | plain8 | 4,394 | 19,49 GB | 40,30 GB | 0,0450 | 0,0352 |
| et4-dt8 | t4 | t8 | 4,430 | 19,65 GB | 40,46 GB | 0,0466 | 0,0360 |
| et6-dt6 | t6 | t6 | 6,109 | 27,10 GB | 47,91 GB | 0,0296 | 0,0238 |
| et6-dp8 | t6 | plain8 | 6,209 | 27,54 GB | 48,35 GB | 0,0290 | 0,0236 |
| et6-dt8 | t6 | t8 | 6,245 | 27,70 GB | 48,51 GB | 0,0286 | 0,0230 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: de los 35B de parametros totales solo se activan unos 3B por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card menciona capas especificas del bloque: expertos enrutados, capas densas, atencion, GDN (probablemente gated delta networks o un mecanismo recurrente lineal), capas compartidas e indexer. Tambien incluye una torre de vision y una tabla n-gram denominada Engram de 20,5B de parametros, almacenada en 8-bit dentro de cada paquete (~20,8 GB) y que el motor consulta desde RAM de host o copia a VRAM (~19,4 GiB).

La cuantizacion FITQ (formato y decodificadores de referencia de Morrowmake) aplica codigos trellis-N a los pesos de expertos y a las capas densas, atencion, GDN, compartidas e indexer, dejando el router y las normalizaciones en BF16 exacto. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que la decodificacion especulativa con el drafter DFlash2 es sin perdida: la salida greedy con drafts coincide token a token con la salida sin drafts.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades detalladas del base no disponibles en la informacion proporcionada).
- Capacidades de vision: la model card menciona una torre de vision en el paquete, por lo que el modelo base es multimodal.
- Contexto largo: needle validado hasta 256K en el motor TensorFold.
- Decodificacion especulativa sin perdida con drafter DFlash2 (8,00 bpw, de Morrowmake).
- Servicio concurrente: ejemplo de configuracion con --parallel 16 y KV cache int8.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Tabla n-gram Engram de 20,5B de parametros como componente adicional de memoria/consulta.

## Casos de uso

- Inferencia de un MoE de 35B en una sola GPU profesional: con el paquete et4-dt6 (19,04 GB de pesos GPU) mas la copia Engram (~19,4 GiB) y KV cache int8, el modelo cabe en una RTX 6000 o similar, permitiendo servir un modelo de 35B donde BF16 no cabria.
- Procesamiento de documentos largos: el contexto validado hasta 256K permite analizar contratos, informes o codigo de repositorios completos en una sola pasada.
- Atencion al cliente y conversaciones multi-turno: el modo --parallel 16 con KV cache int8 permite atender multiples sesiones concurrentes en el mismo servidor.
- Generacion de codigo asistida con baja latencia: el drafter DFlash2 acelera la decodificacion sin alterar la salida greedy, adecuado para autocompletado en IDE.
- Investigacion sobre cuantizacion: los ocho paquetes con KL medido frente a BF16 permiten estudiar la relacion entre bits por peso y degradacion de calidad.
- Analisis de imagenes: la torre de vision incluida en cada paquete habilita tareas de descripcion y extraccion de informacion de imagenes.
- Evaluacion de motores de inferencia: el repositorio incluye scripts de build, servicio y harnesses de release para TensorFold 1.3.10 con el parche sm_120.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (KL frente a BF16):

| Paquete | bpw neto | KL WikiText-2 | KL held-out (11 dominios) |
|---|---:|---:|---:|
| et3-dt6 | 3,386 | 0,0921 | 0,0689 |
| et4-dt6 | 4,294 | 0,0458 | 0,0349 |
| et6-dt6 | 6,109 | 0,0296 | 0,0238 |

Las metricas KL se evaluaron en la ruta PyTorch, con WikiText-2 test de 32 x 2048 tokens y un conjunto held-out de 11 dominios, ambos frente a BF16.

## Requisitos de hardware

- VRAM estimada: pesos GPU entre 15,02 GB (et3-dt6) y 27,70 GB (et6-dt8), mas KV cache int8 y, por defecto, la copia Engram en VRAM (~19,4 GiB); con TF_QWEN4_ENGRAM_GPU=0 la tabla Engram queda en RAM de host.
- GPU recomendadas: el repositorio de recetas se denomina 1RTX6000-FITQ-TensorFold, apuntando a una RTX 6000 como objetivo; el parche sm_120 sugiere compatibilidad con GPU de arquitectura Blackwell.
- GPU de consumo: no disponible; los pesos minimos de 15 GB mas Engram harian inviable una GPU de consumo de 16 GB salvo configuraciones muy ajustadas.
- Despliegue: motor TensorFold 1.3.10 con el parche sm_120 FITQ; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 se describe como sin perdida en calidad, sin cifras de velocidad.
- Descarga: usar hf download con --include "et4-dt6/*"; no clonar el repositorio completo (~337 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GPTware/Qwen4-35B-A3B-FITQ | 35B totales / 3B activos | hasta 256K | Apache-2.0 | FITQ (TensorFold) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face |
| Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake | drafter para Qwen4-35B-A3B | no disponible | no disponible | FITQ 8,00 bpw | Hugging Face |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo el paquete et4-dt6 ha sido validado de extremo a extremo en el motor (suite de release: drafts sin perdida, needle hasta 256K, comprobaciones de tareas, estabilidad con 16 streams); los demas paquetes comparten kernels y tienen KL medido, pero no han pasado las puertas de exactitud del motor.
- El paquete et3-dt6 presenta un KL de 0,0921 en WikiText-2, casi el triple que et4-dt6; puede degradar la calidad en tareas sensibles.
- Requiere el motor TensorFold 1.3.10 con un parche sm_120 especifico, lo que limita la portabilidad frente a formatos como GGUF o safetensors.
- El repositorio completo ocupa ~337 GB; es necesario descargar solo el paquete deseado.
- La tabla Engram de 20,5B de parametros anade ~19,4 GiB de VRAM si se copia a GPU, no incluidos en la cifra de pesos GPU.
- Sesgos conocidos y riesgo de alucinacion del modelo base: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 permite uso comercial, pero cada paquete incluye la LICENSE del modelo base; verificar terminos del base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/GPTware/Qwen4-35B-A3B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Repositorio de recetas TensorFold: GPTwareAiTeam/Qwen4-35B-A3B-1RTX6000-FITQ-TensorFold
- FITQ (formato y decodificadores): https://github.com/Morrowmake/fitq
- TensorFold engine: https://github.com/ashhart/TensorFold
