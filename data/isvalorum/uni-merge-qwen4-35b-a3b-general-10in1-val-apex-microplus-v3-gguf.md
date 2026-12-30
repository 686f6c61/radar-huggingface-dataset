# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicada por el autor independiente IsValorum dentro de su serie APEX. El modelo base es un MoE multimodal de 35.000 millones de parametros totales con 3.000 millones activos por token (nomenclatura A3B), pensado para tareas generales de texto e imagen-texto.

La relevancia de esta version concreta es su huella reducida: MicroPlus ocupa 20,67 GiB en disco y emplea una asignacion quirurgica de precisiones por tensor auditada desde el propio GGUF (Q4_K, Q5_K, Q6_K, Q8_0 y BF16 en tensores recurrentes seleccionados), lo que permite ejecutar un modelo MoE de 35B en equipos de consumo con GPU de 24 GB. El repositorio completo pesa 102,6 GB porque agrupa varios niveles de la familia APEX.

El modelo esta en fase temprana de publicacion (creado el 30 de diciembre de 2026, cero descargas y cero likes en el momento de la consulta), por lo que no hay datos de benchmarks ni de idiomas documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con componentes recurrentes/SSM y mecanismo PLE; multimodal (image-text-to-text) |
| Parametros totales | 35B (segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precisiones por tensor: Q4_K, Q5_K, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp), con archivos mmproj para la parte multimodal |

Detalles adicionales de la cuantizacion MicroPlus (20,67 GiB):

| Tensor o grupo | Precision |
|---|---|
| `output.weight` | Q6_K |
| `token_embd.weight` | Q4_K |
| `attn_k.weight`, `attn_output.weight`, `attn_v.weight` (capas 3..39 paso 4) | Q8_0 |
| `attn_q.weight` (capas 3..39 paso 4) | Q5_K |
| `attn_qkv_gate.weight` (30 capas) | Q4_K |
| `ple_conv1d.weight`, `ple_key.weight`, `ple_value.weight` (blk.1) | BF16 |
| `ssm_a` (30 capas) | no disponible en el fragmento extraido |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 35.000 millones de parametros totales y 3000 millones activos por token. Los nombres de tensores revelados en el mapa auditado indican la presencia de dos componentes adicionales a la atencion estandar: proyecciones `ple_*` en la capa 1 (mecanismo PLE, siglas no desarrolladas en la informacion disponible) y parametros `ssm_a` en 30 capas, lo que apunta a un diseno hibrido con caminos recurrentes de tipo state space model. El tag `mtp` sugiere soporte de multi-token prediction. Parte de las proyecciones de atencion se agrupan en `attn_qkv_gate.weight`, indicando fusión de proyecciones QKV con compuerta.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni detalles del pipeline de cuantizacion imatrix o del metodo APEX. El autor menciona que las cuantizaciones se calcularon de forma independiente en clusters de computo en la nube financiados con fondos propios.

## Capacidades

- Generacion de texto y razonamiento general (pipeline declarado image-text-to-text).
- Entrada multimodal de imagen y texto, con archivos `mmproj` para el proyector visual.
- Cuantizacion optimizada para llama.cpp, con soporte de motores CUDA, Vulkan y CPU.
- Integracion en flujos de agente via V-Agent (aplicacion de escritorio del autor) con servidores MCP para archivos, comandos, busqueda web, navegador y descargas.
- Multi-token prediction (tag `mtp`) como capacidad declarada por el autor, sin detalles tecnicos disponibles.
- Soporte de tool calling, agentes multi-paso, thinking mode o capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en estacion de trabajo: cargar el GGUF MicroPlus (20,67 GiB) en llama.cpp con CUDA o Vulkan y procesar consultas con imagenes (capturas, diagramas, documentos escaneados) sin salida a la nube, aprovechando que el modelo cabe en GPUs de 24 GB.
- Automatizacion de escritorio con V-Agent: usar el modelo como motor local del agente de Windows del autor, con los siete servidores MCP para manipular archivos, ejecutar comandos y consultar DuckDuckGo o controlar el navegador.
- Procesamiento de lotes en CPU: al ser un MoE con solo 3000 millones de parametros activos por token, la variante MicroPlus permite inferencia en CPU con llama.cpp a un coste de computo por token mucho menor que un modelo denso de 35B.
- Evaluacion comparativa de cuantizaciones: la familia APEX ofrece cuatro niveles (MiniPlus 25,12 GiB, NanoPlus 22,31 GiB, MicroPlus 20,67 GiB, PicoPlus 19,48 GiB) sobre el mismo modelo base, lo que permite medir la degradacion de calidad frente a la huella en disco en un banco de pruebas propio.
- Experimentacion academica en modelos MoE hibridos: el mapa de tensores auditado (PLE, `ssm_a`, `attn_qkv_gate`) sirve para estudiar el efecto de precisiones mixtas en capas recurrentes frente a capas de atencion.
- Prototipado de pipelines multimodal en entornos sin GPU de datacenter: integrar el GGUF en scripts de Python con llama.cpp o en proyectos de la comunidad como Ollama tras importar el archivo, para tareas de descripcion de imagenes y extraccion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 20,7 GiB solo para los pesos de MicroPlus; con la cache KV y el proyector multimodal (`mmproj`) el uso real supera esa cifra.
- GPU recomendadas: NVIDIA RTX 4090, RTX 5090 o superiores en gama de consumo; A100 40/80 GB, H100, L40S o RTX A6000 en datacenter.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas (RTX 3090, 4090, 5090) para MicroPlus; las variantes NanoPlus y PicoPlus (22,31 y 19,48 GiB) dan mas margen para la cache KV en 24 GB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent como interfaz de escritorio, y motores Rust propios del autor (Strata / PolyStrata, RustingStrata) y Project Maya. No hay soporte confirmado de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 VAL-APEX MicroPlus | 35B / 3B | no disponible | Apache 2.0 | GGUF mixto | Hugging Face, 0 descargas en la consulta |
| Misma familia, MiniPlus | 35B / 3B | no disponible | Apache 2.0 | GGUF | 25,12 GiB |
| Misma familia, NanoPlus | 35B / 3B | no disponible | Apache 2.0 | GGUF | 22,31 GiB |
| Misma familia, PicoPlus | 35B / 3B | no disponible | Apache 2.0 | GGUF | 19,48 GiB |
| Modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B / 3B | no disponible | Apache 2.0 | pesos originales (formato no disponible) | Hugging Face |

No hay datos de rendimiento publicados para esta cuantizacion ni comparativas frente a modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a Q4_K en embeddings, gates y compuertas atencionales introduce perdida de precision frente al modelo base; no hay estudios publicados de degradacion para esta variante.
- El modelo base es un merge de diez modelos ("10in1") segun su nombre; el modelo resultante hereda los sesgos de sus componentes, no documentados en la informacion disponible.
- Riesgo de alucinacion estandar en modelos generativos; no hay evaluaciones disponibles.
- No hay idiomas documentados en la model card, por lo que el soporte multilingue no puede confirmarse.
- La licencia Apache 2.0 permite uso comercial, pero al ser pesos derivados recomienda revisar las condiciones del modelo base inclusionAI.
- El repositorio se publica el mismo dia de la consulta con cero descargas y sin pruebas de la comunidad; la fiabilidad de los archivos debe verificarse con SHA-256 antes de usar en produccion.
- La cuantizacion fue generada por un tercero (IsValorum) y no por el autor del modelo base; no hay garantia de reproducibilidad del proceso.
- El despliegue depende de motores compatibles con las capas hibridas PLE y SSM; otros motores que solo soporten transformers estandar pueden no cargar estos tensores.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Familia APEX MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Familia APEX NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Familia APEX PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- Mapa de tensores por capa: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF/blob/main/tensor-map.tsv
- Aplicacion V-Agent: https://github.com/IsValorum/V-Agent
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
