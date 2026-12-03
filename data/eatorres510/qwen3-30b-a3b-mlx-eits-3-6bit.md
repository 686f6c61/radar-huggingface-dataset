# eatorres510/Qwen3-30B-A3B-MLX-EITS-3-6bit

## Resumen

Qwen3-30B-A3B-MLX-EITS-3-6bit es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen3-30B-A3B, desarrollada por Erick Torres (EITS AI Research Lab). El modelo base es un transformer MoE de Qwen con 30.532 millones de parametros totales, 48 capas, 128 expertos y 8 activos por token. Esta version reduce el checkpoint original en BF16 (56,87 GB) a 12,99 GB exactos distribuidos en 24 shards y 579 modulos, manteniendo los routers MoE en FP16/BF16 sin cuantizar.

La relevancia de esta ficha radica en su estrategia de asignacion de bits: en lugar de aplicar la heuristica densa de `mlx_lm.convert --quant-predicate mixed_3_6`, que infla los expertos `switch_mlp.down_proj` y cuantiza a 3 bits el 100% de los routers MoE, el autor audita los 579 modulos y asigna 3 bits solo a los expertos dispersos (94,95% de los parametros), 6 bits a atencion y embeddings, y deja los 48 routers MoE (12,58 M de parametros, 24 MB en FP16) sin cuantizar. El resultado es un checkpoint que cabe en Macs de Apple Silicon de 8 GB y 16 GB, con licencia Apache 2.0.

El modelo esta pensado para inferencia local en Apple Silicon mediante `mlx-lm`, incluyendo escenarios distribuidos en varias maquinas de 8 GB conectadas por Thunderbolt. No se dispone de informacion sobre idiomas soportados declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas, 128 expertos, 8 activos por token |
| Parametros totales | 30.532.122.624 (30,532B) |
| Parametros activos | 8 de 128 expertos por token (parametros activos exactos no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta 3/6 bits con routers en FP16/BF16: `switch_mlp` 3 bits grupo 64; `self_attn.{q,k,v,o}_proj` 6 bits grupo 64; `embed_tokens` y `lm_head` 6 bits grupo 64; `mlp.gate` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards, libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer de mezcla de expertos con 48 capas, 128 expertos y 8 expertos activos por token. La auditoria de modulos del checkpoint revela una asimetria extrema: los expertos dispersos `switch_mlp` concentran el 94,95% de los parametros (28,991B), las proyecciones de atencion `self_attn.{q,k,v,o}_proj` el 2,97% (0,906B), `embed_tokens` y `lm_head` el 2,04% (0,622B), y los 48 routers MoE (`mlp.gate`) apenas el 0,04% (12,58 M de parametros, 24 MB en FP16).

Esta cuantizacion no entrena el modelo: parte del checkpoint BF16 original y aplica una conversion de precision mixta con un cuantizador de streaming por CPU con licencia MIT (`quantize_qwen3_moe_eits.py`), ejecutado en un unico Mac M1 de 8 GB y sin coste de nube. La innovacion tecnica es la asignacion de bits consciente de la estructura MoE: preservar los routers en FP16/BF16 evita degradar la seleccion de expertos, mientras que la compresion agresiva a 3 bits se reserva para los expertos dispersos, que dominan el tamano del modelo pero toleran mejor la cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO en la model card proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas de codigo Python: en el benchmark del autor obtiene 30/40 en tareas de test unitario de Python.
- Generacion de JSON estricto: 30/30 en las tres tareas de JSON estricto del holdout del autor.
- Tareas de dominio bilingue espanol/ingles: 27/30 en el holdout del autor.
- Inferencia local en Apple Silicon mediante `mlx-lm`, con soporte de cuantizacion de KV cache (`--kv-bits 4`).
- Despliegue distribuido en varias maquinas de 8 GB conectadas por Thunderbolt (split-pipeline).
- Soporte de tool calling, function calling, modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 16 GB o superior: el checkpoint de 12,99 GB permite ejecutar un modelo MoE de 30B en un solo equipo Apple Silicon con `mlx-lm`, sin GPU dedicada ni servicios en la nube.
- Despliegue distribuido en clústeres de Macs de 8 GB: el autor valida inferencia en 3 Macs de 8 GB enlazadas por Thunderbolt (24 GB de RAM unificada), util para laboratorios con hardware heterogeneo y presupuesto limitado.
- Generacion de codigo Python en local: el modelo resuelve tareas de test unitario (30/40 en el holdout del autor) y puede integrarse en flujos de desarrollo sin enviar codigo a terceros.
- Extraccion de datos estructurados: la puntuacion perfecta en JSON estricto (30/30) lo hace adecuado para pipelines que requieren salida JSON validable, como procesamiento de formularios o catalogos.
- Asistencia conversacional bilingue espanol/ingles: el holdout incluye tareas de dominio en ambos idiomas con 27/30, adecuado para prototipos de atencion al cliente en esas lenguas.
- Investigacion en cuantizacion: el codigo MIT del cuantizador y la auditoria de 579 modulos sirven como referencia reproducible para estudiar precision mixta en arquitecturas MoE.
- Experimentacion educativa y de bajo coste: la conversion completa desde BF16 se ejecuta en un Mac M1 de 8 GB a coste cero de nube, lo que facilita la replicacion academica.

## Benchmarks y rendimiento

Datos del holdout propio del autor (`holdout_bench.json`: 4 tareas de test unitario Python, 3 tareas JSON estricto, 3 tareas de dominio bilingue ES/EN), `temp=0.0`, `kv_bits=4`, zero-shot, sobre 3 Macs de 8 GB enlazadas por Thunderbolt:

| Modelo y cuantizacion (3x8 GB en vivo) | Total (/100) | Python (/40) | JSON (/30) | Dominio (/30) | Velocidad media | Pico Metal por Mac | Margen (<5,33 GB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-30B-A3B uniforme 3 bits | 80,0 | 20,0 (2/4) | 30,0 | 30,0 | 23,29 tok/s | 4,500 GB | +0,830 GB |
| Qwen3-30B-A3B EITS `eits_moe_3_6` (este modelo) | 87,0 (+7,0) | 30,0 (+50%) | 30,0 | 27,0* | 18,67 tok/s | 4,825 GB | +0,505 GB (0 OOM) |

*Nota de transparencia del autor: en la tarea `es_linkedin_proof`, el modelo escribio espanol fluido con coma decimal (`"3,17 GB"`) frente a la expresion regular literal `"3.17"`; se conserva la puntuacion determinista sin modificar (87,0/100).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 12,99 GB de pesos en disco; el autor reporta un pico de 4,825 GB por Mac en el escenario distribuido de 3x8 GB con `kv_bits=4`.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 16 GB de memoria unificada para inferencia en una sola maquina; Macs de 8 GB solo en configuracion distribuida de 3 nodos segun el autor.
- Cabe en GPU de consumo: el formato MLX esta orientado a Apple Silicon; no se dispone de informacion sobre ejecucion en GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (libreria principal); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 18,67 tok/s de media en el escenario de 3x8 GB con `kv_bits=4`; el modelo uniforme de 3 bits alcanza 23,29 tok/s en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-MLX-EITS-3-6bit (este) | 30,532B totales, 8 expertos activos | no disponible | safetensors MLX, 12,99 GB | Apache 2.0 | Hugging Face, 171 descargas |
| Qwen3-30B-A3B uniforme 3 bits (referencia del autor) | 30,532B totales | no disponible | MLX | Apache 2.0 | Referencia interna del benchmark |
| Qwen/Qwen3-30B-A3B (base BF16) | 30,532B totales | no disponible | safetensors BF16, 56,87 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar ni de contexto para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion: el autor lo presenta como un checkpoint de cuantizacion experimental; no hay evidencia de validacion en produccion a gran escala.
- Rendimiento medido en un holdout propio de solo 10 pruebas, con `temp=0.0` y zero-shot; la muestra es pequena y no permite extrapolar a cargas reales.
- Ligera perdida de rendimiento en tareas de dominio (27/30 frente a 30/30 del uniforme 3 bits) y menor velocidad (18,67 frente a 23,29 tok/s) por el mayor coste de los modulos en 6 bits y routers en FP16.
- Riesgo de alucinacion inherente al modelo base Qwen3-30B-A3B; no se han publicado evaluaciones de sesgo ni de fidelidad factual en la informacion disponible.
- Idiomas soportados no declarados; el unico dato bilingue procede de tres tareas ES/EN del holdout del autor.
- Longitud de contexto no disponible en la model card.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no hay soporte documentado para GPUs NVIDIA, AMD ni para otros runtimes.
- El escenario de 3x8 GB requiere Thunderbolt, `kv_bits=4` y un margen de memoria muy ajustado (+0,505 GB bajo el limite de 5,33 GB de Metal); pequenos cambios de prompt o de longitud pueden provocar OOM.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el checkpoint antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eatorres510/Qwen3-30B-A3B-MLX-EITS-3-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Codigo de cuantizacion y benchmark (MIT): https://github.com/eatorres510/eits-autonomous-os
- Cuantizador: https://github.com/eatorres510/eits-autonomous-os/blob/main/quantize_qwen3_moe_eits.py
- Laboratorio del autor: https://eitserv.tech
