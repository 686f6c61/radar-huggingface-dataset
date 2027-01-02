# IteraCompute/IteraCoder-27B-v4

## Resumen

IteraCoder-27B-v4 es un ajuste fino (fine-tune) de Qwen/Qwen3.8-27B desarrollado por IteraCompute, orientado a tareas de ingenieria de software, generacion de codigo, uso estructurado de herramientas (tool calling / function calling) y razonamiento adaptativo. El modelo hereda la naturaleza multimodal del modelo base (pipeline image-text-to-text) y anade un post-entrenamiento en tres etapas: LoRA SFT, ORPO y RLVR con KL online.

Su principal innovacion es la disciplina adaptativa en las etiquetas think: bajo la plantilla de chat por defecto del modelo base (`enable_thinking=True`), cierra la etiqueta think de forma temprana en tareas sencillas de un solo paso, reduciendo el numero de tokens de razonamiento en un 61,4 % de media (hasta un 70,9 % en tareas de nivel "fast"), mientras mantiene el razonamiento estructurado en tareas complejas de SWE y algoritmia. Ademas, preserva de forma bit a bit el codificador de vision (333 tensores `model.visual.*`) y la cabeza de decodificacion especulativa Multi-Token Prediction (15 tensores `mtp.*`), algo que se pierde en exportaciones estandar de `transformers`.

El modelo tiene 27B parametros (segun el identificador; el recuento de parametros del repo aparece sin verificar), un tamano de repo de 55,6 GB en BF16 (51,75 GiB de pesos) y se distribuye bajo licencia Apache-2.0 en variantes BF16, FP8 [128x128] y GGUF (Q4_K_M, Q6_K, Q8_0). Su relevancia actual radica en que ofrece un equilibrio poco comun entre eficiencia de latencia (menos tokens de razonamiento) y fidelidad del modelo base en capacidades multimodales y de decodificacion especulativa, util para pipelines de agentes de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza de decodificacion especulativa Multi-Token Prediction (`mtp.*`) y codificador de vision (`model.visual.*`); fine-tune de Qwen/Qwen3.8-27B |
| Parametros totales | 27B (segun nombre del modelo; recuento del repo sin verificar) |
| Parametros activos | no disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (51,75 GiB), FP8 [128x128], GGUF Q4_K_M / Q6_K / Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1199 tensores en BF16); GGUF para las variantes cuantizadas |

## Arquitectura y entrenamiento

IteraCoder-27B-v4 es un fine-tune del modelo base Qwen/Qwen3.8-27B (commit fijado `37561816e66b5b9153b1b64c10968c18c1e6f4a0`). La arquitectura es la del modelo base: un transformer multimodal con codificador de vision integrado y una cabeza Multi-Token Prediction (MTP) para decodificacion especulativa. El post-entrenamiento se aplico mediante LoRA con rango r=8 y alpha=16, adjuntada exclusivamente a las 300 proyecciones del backbone de lenguaje, y los deltas se fusionaron directamente sobre los shards de safetensors, en lugar de usar `merge_and_unload().save_pretrained()`. Este detalle tecnico es clave: permite preservar intactos los 333 tensores de vision y los 15 tensores `mtp.*` (1199 tensores totales, 51,75 GiB).

El entrenamiento consta de tres etapas: LoRA SFT, un ajuste ORPO ligero y RLVR con KL online. Se uso el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, compuesto por 1369 ventanas de SFT y 505 pares contrastivos ORPO de eficiencia en longitud. El objetivo del entrenamiento es la disciplina adaptativa de las etiquetas think: cerrar rapidamente el razonamiento en tareas simples sin eliminar la capacidad de razonamiento en tareas complejas.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion (EvalPlus HumanEval+ evaluado en el 90,90 % de exactitud).
- Razonamiento adaptativo: etiquetas think de duracion variable segun la dificultad de la tarea.
- Uso estructurado de herramientas y function calling (BFCL v3 evaluado en el 86,13 %).
- Agentes de ingenieria de software (SWE agent) con razonamiento multi-paso.
- Capacidades multimodales de vision (codificador de vision preservado intacto).
- Decodificacion especulativa mediante la cabeza MTP, para reducir latencia en inferencia.
- Capacidades multilingues en ingles y chino.
- Formato conversacional compatible con la libreria `transformers` y endpoints.

## Casos de uso

- Agentes de codigo en produccion: el modelo esta optimizado para invocar herramientas de forma estructurada (function calling) con pocos tokens de razonamiento en tareas sencillas, lo que reduce la latencia y el coste por llamada en pipelines de agentes que editan codigo o ejecutan herramientas.
- Asistencia en correccion de bugs y parches de SWE: el modelo conserva razonamiento estructurado en correcciones con multiples restricciones, adecuado para agentes que deben analizar un repo, ubicar el fallo y proponer un parche.
- Atencion al desarrollador en IDE: la disciplina de razonamiento adaptativo evita respuestas excesivamente largas en consultas simples de sintaxis, manteniendo calidad en consultas algorithmicamente complejas.
- Generacion de codigo con verificacion en CI/CD: el soporte de tool calling permite integrar el modelo en pipelines automatizados de revision de codigo o generacion de tests.
- Agentes multimodales: al conservar el codificador de vision, puede recibir capturas de interfaz, diagramas o imagenes de errores junto con texto para depuracion asistida.
- Despliegue con servidores de alta concurrencia: la cabeza MTP conservada habilita decodificacion especulativa, util para reducir la latencia en entornos con carga (por ejemplo, vLLM o TGI).
- Evaluacion y ajuste posterior: al estar bajo Apache-2.0, es adecuado como base para fine-tunes adicionales o para uso comercial interno.

## Benchmarks y rendimiento

Los datos provienen de la model card y se evaluaron con decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`, `vllm_bfloat16`, A100-SXM4-80GB, `enable_thinking=True`).

| Benchmark | Tareas | Qwen/Qwen3.8-27B (base) | IteraCoder-27B-v4 | Delta exactitud | Tokens think (base -> cand) | Cierre think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 89,60 % | 90,90 % | +1,30 pp | 889,0 -> 364,6 (-59,0 %) | 92,1 % -> 94,5 % |
| BFCL v3 (Tool-Use AST) | 1240 | 85,97 % | 86,13 % | +0,16 pp | 162,8 -> 106,2 (-34,8 %) | 99,7 % -> 99,5 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: segun el tamano de pesos (51,75 GiB), no cabe en GPU de consumo; requiere GPUs de 80 GB (por ejemplo, A100-SXM4-80GB o H100).
- FP8 [128x128]: reduce el requisito aproximado a la mitad (no disponible la cifra exacta en la informacion).
- GGUF Q4_K_M, Q6_K y Q8_0: opciones que pueden reducir el requisito de VRAM; Q4_K_M es la variante mas ligera, pero no se dispone de cifras verificadas de VRAM.
- GPU recomendadas suegeridas por la evaluacion: NVIDIA A100-SXM4-80GB (usada en los benchmarks publicados).
- No cabe en consumer GPU en BF16 segun el tamano de pesos; las variantes GGUF cuantizadas ofrecidas son el camino para equipos de menor memoria (cifras exactas no disponibles).
- Opciones de despliegue: vLLM (usado en la evaluacion), transformers, y GGUF para llama.cpp/Ollama (segun la disponibilidad de variantes GGUF).
- Latencia y throughput: no disponibles; la reduccion de tokens de razonamiento (-61,4 % en la evaluacion) indica una disminucion de coste, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v4 | 27B | no disponible | HumanEval+ 90,90 %; BFCL v3 86,13 % | Apache-2.0 | Hugging Face (BF16, FP8, GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | HumanEval+ 89,60 %; BFCL v3 85,97 % | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada, por lo que solo se compara con su modelo base.

## Limitaciones y advertencias

- El recuento de parametros del repo aparece sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de ese recuento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo derivado puede heredar sesgos y limitaciones del modelo base.
- Riesgo de aluhinacion: no se han publicado tasas especificas; en tareas de codigo y agentes debe validarse la salida antes de ejecutar acciones.
- Idiomas soportados limitados a ingles y chino; el castellano no figura entre los idiomas oficiales del modelo.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de disenar aplicaciones con contexto largo.
- La reduccion de tokens think en tareas sencillas puede degradar el razonamiento en casos limite donde la tarea parezca simple pero requiera analisis profundo.
- Los benchmarks se ejecutaron con un presupuesto de 4096 tokens y decodificacion greedy; el rendimiento puede variar con otras configuraciones de muestreo.
- La conservacion bit a bit de tensores `mtp.*` y `model.visual.*` exige cargar los pesos correctamente; exportaciones derivadas pueden perder esas capacidades si no se manejan con cuidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-GGUF
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
