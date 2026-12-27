# mundasuto/Qwen3.5-4B-SGWealth-GGUF

## Resumen
Qwen3.5-4B-SGWealth-GGUF es la version cuantizada en formato GGUF de Qwen3.5-4B-SGWealth, un ajuste fino del modelo Qwen3.5-4B orientado a banca privada, cumplimiento normativo de Singapur y razonamiento sobre documentos financieros en PDF. El modelo lo publica el usuario mundasuto y esta pensado para ejecutarse localmente en portatiles, CPU y GPU de consumo mediante llama.cpp, Ollama o LM Studio.

Con 4.205.751.296 parametros (4B), el repositorio distribuye cuantizaciones Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB) sobre una arquitectura `qwen3_5` que requiere versiones recientes de las herramientas de inferencia (`transformers >= 5.0.0`, `vllm >= 0.21.0` o builds de llama.cpp/Ollama compatibles con `qwen35`).

Su relevancia practica radica en la evaluacion publicada por el autor en SGWealthBench (300 preguntas): Q8_0 alcanza 77,0% global y Q4_K_M un 73,3%, con 100% (30/30) en trampas de datos ausentes (abstencion ante informacion faltante), una capacidad critica en entornos regulatorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`qwen3_5`, inferida del requisito de runtime; no detallada en la model card) |
| Parametros totales | 4.205.751.296 (~4B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q4_K_M (2,55 GiB) y Q8_0 (4,17 GiB); el modelo base tambien existe en BF16 y AWQ 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino sobre Qwen3.5-4B con peso completo de 4.205.751.296 parametros. La model card no documenta la arquitectura interna ni el proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO), y el repositorio GGUF solo indica la relacion `base_model_relation: quantized` respecto a mundasuto/Qwen3.5-4B-SGWealth.

El ajuste se evalua con el benchmark propio SGWealthBench (`mundasuto/SGWealthBench`), que cubre cuatro bloques: reglas bancarias de Singapur (100 preguntas), matematica de tablas (70), trampas de datos ausentes (30) y razonamiento multi-informe (100). La model card indica que el modelo esta alineado para ejecucion sin modo de razonamiento (`enable_thinking=False`), es decir, con las etiquetas think desactivadas, y que el rendimiento de Q8_0 conserva el 99,1% del BF16 completo. El repositorio tambien publica un adaptador LoRA de 40,5 MiB con la misma puntuacion que el BF16.

## Capacidades
- Generacion de texto en ingles orientada a banca privada y cumplimiento regulatorio de Singapur.
- Razonamiento sobre documentos financieros en PDF y tareas multi-informe (bloque de 100 preguntas en SGWealthBench).
- Aritmetica sobre tablas financieras (100,0% en el bloque de matematica de tablas para Q8_0).
- Abstencion ante datos ausentes: 100,0% (30/30) en trampas de informacion faltante, tanto en Q8_0 como en Q4_K_M.
- Aplicacion de reglas bancarias y de cumplimiento: 66,0% en el bloque de reglas (67,0% con herramientas).
- Soporte de ejecucion sin modo de razonamiento (etiquetas think desactivadas) para baja latencia.
- Capacidades de conversacion multiturno (tag `conversational` del Hub) y compatibilidad con endpoints (`endpoints_compatible`).
- No consta soporte de vision ni audio.

## Casos de uso
- Revision de cumplimiento bancario local: el modelo aplica reglas de banca de Singapur sobre consultas de clientes con 66-67% de acierto en SGWealthBench, ejecutandose en un portatil sin servicios en la nube, lo que reduce la exposicion de datos personales.
- Extraccion y calculo sobre tablas financieras en PDF: con un 100,0% (Q8_0) en el bloque de matematica de tablas (70 preguntas), es adecuado para calcular rentabilidades, comisiones y saldos a partir de extractos.
- Deteccion de informacion ausente en expedientes: el 100% (30/30) en trampas de datos ausentes permite usar el modelo como primera barrera que rechaza responder cuando un documento no contiene el dato solicitado, evitando inventarlo en flujos regulatorios.
- Analisis de carteras multi-informe: el bloque de 100 preguntas multi-informe (68,0% en BF16, 65,0% en GGUF) cubre la comparacion de informes de inversion de varios periodos.
- Asistente interno para gestores de patrimonio en MacBook: la cuantizacion Q4_K_M de 2,55 GiB se ejecuta con Ollama o LM Studio en equipos de consumo con baja latencia (87 tok/s informado por el autor).
- Cuantificacion de documentos compartidos: los pesos GGUF pueden distribuirse y cargarse en llama.cpp con un contexto de 16384 tokens (ejemplo de la model card) para consultas sobre informes extensos.
- Prototipado de asistentes financieros con API compatible OpenAI: `llama-server` expone una API compatible con OpenAI, lo que permite integrarlo en pipelines existentes antes de migrar a vLLM con el modelo BF16 o AWQ.

## Benchmarks y rendimiento
Resultados publicados por el autor en SGWealthBench (N = 300), con `enable_thinking=False` y modo `FEW_SHOT_GUIDED_JSON`:

| Formato | Tamano | Global (300) | Reglas bancarias (100) | Matematica de tablas (70) | Trampas (30) | Multi-informe (100) |
|---|---|---|---|---|---|---|
| BF16 completo | 8,47 GiB | 77,7% | 66,0% (67,0% con herramientas) | 100,0% | 96,7% | 68,0% |
| LoRA (40,5 MiB) | 40,5 MiB | 77,7% | 66,0% (67,0% con herramientas) | 100,0% | 96,7% | 68,0% |
| GGUF Q8_0 | 4,17 GiB | 77,0% | 66,0% | 100,0% | 100,0% | 65,0% |
| AWQ 4-bit | 3,55 GiB | 76,0% | 65,0% | 100,0% | 96,7% | 64,0% |
| GGUF Q4_K_M | 2,55 GiB | 73,3% | 57,0% | 97,1% | 100,0% | 65,0% |
| Qwen3.5-4B base sin ajustar (AWQ 4-bit) | ~2,7 GiB | 67,0% | 40,0% | 98,6% | 90,0% | 65,0% |

La model card cita ademas que Q4_K_M supera en esta misma evaluacion a Qwen 3.5 9B (71,3%) y Qwen 4 35B-A3B (58,7%). No se han publicado resultados de benchmarks externos (MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM segun cuantizacion: Q4_K_M ocupa 2,55 GiB (2,74 GB) de pesos y Q8_0 ocupa 4,17 GiB (4,48 GB); el BF16 completo ocupa 8,47 GiB y el AWQ 4-bit 3,55 GiB.
- Cabe en GPU de consumo: cualquier GPU con 4 GB de VRAM o mas ejecuta Q4_K_M; con 6 GB o mas se puede usar Q8_0 dejando margen para el contexto. La model card indica que Q4_K_M esta pensado para portatiles y CPU de equipos Apple.
- GPU de mayor tamano (A100, H100, RTX 4090) no estan mencionadas en la informacion disponible; para despliegue en servidor con mayor rendimiento se ofrecen el BF16 (vLLM) o el AWQ 4-bit (vLLM Marlin).
- Opciones de despliegue: Ollama (`ollama run hf.co/mundasuto/Qwen3.5-4B-SGWealth-GGUF:Q4_K_M --think=false`), llama.cpp (`llama-server -hf ... -c 16384 -ngl 99 --chat-template-kwargs '{"enable_thinking": false}'`) y LM Studio. Para BF16 y AWQ el autor referencia vLLM y Transformers.
- Rendimiento informado: 87 tok/s con Q4_K_M en el equipo usado por el autor; no se indica la GPU o CPU concreta. No hay datos de throughput en GPU dedicada ni de latencia p95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SGWealthBench global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-GGUF (Q8_0) | 4,2B | No disponible | 77,0% | Apache 2.0 | GGUF en HF, Ollama, llama.cpp, LM Studio |
| Qwen3.5-4B-SGWealth (BF16) | 4,2B | No disponible | 77,7% | Apache 2.0 | Safetensors en HF, vLLM, Transformers |
| Qwen3.5-4B base sin ajustar | 4,2B | No disponible | 67,0% | No disponible | No disponible |
| Qwen 3.5 9B | ~9B | No disponible | 71,3% | No disponible | No disponible |
| Qwen 4 35B-A3B | 35B totales (A3B activos) | No disponible | 58,7% | No disponible | No disponible |

La comparativa con Qwen 3.5 9B y Qwen 4 35B-A3B procede unicamente de la afirmacion de la model card en SGWealthBench; no hay datos de benchmarks estandar para contrastar.

## Limitaciones y advertencias
- Idioma: solo ingles (`en`). No hay soporte declarado para castellano ni para otros idiomas, lo que limita su uso en entornos hispanohablantes.
- Dominio acotado: el ajuste esta enfocado a banca privada y cumplimiento de Singapur; fuera de ese ambito su rendimiento no esta evaluado y el ajuste puede degradar capacidades generales de Qwen3.5-4B.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: mitigado en el bloque de trampas (100% de abstencion en Q8_0 y Q4_K_M), pero el 57-66% en reglas bancarias indica errores frecuentes en la aplicacion de normativa; no debe usarse como unica fuente en decisiones regulatorias.
- Q4_K_M pierde 9 puntos porcentuales en reglas bancarias respecto a Q8_0 (57,0% frente a 66,0%); para casos sensibles se recomienda Q8_0 o BF16.
- Requisito de runtime: arquitectura `qwen3_5`; necesita `transformers >= 5.0.0`, `vllm >= 0.21.0` o builds de llama.cpp/Ollama con soporte `qwen35`. Ademas, debe pasarse `enable_thinking=False` para el regimen de baja latencia para el que fue alineado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft; debe verificarse la licencia del modelo base Qwen3.5-4B antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-GGUF
- Modelo base BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-LoRA
- Cuantizacion AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-AWQ-4bit
- Dataset de evaluacion SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Modelo base de Qwen (referencia): https://huggingface.co/Qwen/Qwen3.5-4B
