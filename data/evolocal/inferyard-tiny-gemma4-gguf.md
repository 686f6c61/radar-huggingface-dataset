# evolocal/inferyard-tiny-gemma4-GGUF

## Resumen

El modelo `evolocal/inferyard-tiny-gemma4-GGUF` es una versión cuantizada en GGUF de un modelo especialista de arquitectura Gemma4-MoE con 40,15 millones de parámetros, desarrollado por el usuario `evolocal` para validación end-to-end en vivo de InferYard sobre PolyStrata (`strata-poly`). Se trata de un modelo de tamaño extremadamente reducido (43,63 MB en Q8_0) pensado como pieza de pruebas de infraestructura más que como modelo de propósito general.

La arquitectura combina un MLP denso en paralelo con una MoE de 4 expertos con enrutado top-2, atención híbrida entre ventana deslizante (patrón `(1,1,0,1,1,0)`) y atención completa, y un vocabulario de 24.576 tokens basado en el BPE de Qwen3 optimizado para chino. El contexto máximo declarado es de 8192 tokens y la ventana deslizante de 512.

Es relevante como caso de estudio de modelos ultrapequeños con MoE y cadena de herramientas GGUF/PolyStrata completamente autocontenida, con pesos BF16 en PyTorch y pesos cuantizados en GGUF publicados de forma paralela (78,92 MiB y 42,65 MiB respectivamente).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4-MoE (transformer con MLP denso paralelo + MoE de 4 expertos top-2, atención híbrida SWA + atención completa) |
| Parámetros totales | 40.146.238 |
| Parámetros activos | No disponible (MoE de 4 expertos con top-2, `moe_intermediate_size=512`) |
| Longitud de contexto | 8192 tokens (`sliding_window=512`) |
| Tipos de cuantización | Q8_0 (fichero GGUF `inferyard-tiny-gemma4-q8_0.gguf`, 41.609 MiB / 43,63 MB) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors BF16 en repositorio hermano |

Dimensiones internas: `hidden_size=512`, `num_hidden_layers=6`, `num_attention_heads=8`, `num_key_value_heads=2`, `head_dim=64`, `intermediate_size=512`, `num_experts=4`, `num_experts_per_tok=2`, `moe_intermediate_size=512`. Atención sin escalado (`scale=1.0`), `logit_softcap=30.0`, embeddings atados y vocabulario de 24.576 tokens (BPE estilo Qwen3, `pre=qwen2`, 24.294 merges) con tokens especiales `<|im_start|>`, `<|im_end|>`, etiquetas think y `<tool_call>`/`</tool_call>`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `gemma4` en formato GGUF según los metadatos del autor. Combina un MLP denso en paralelo con una capa MoE de 4 expertos con top-2, atención híbrida entre ventana deslizante (patrón de capas `(1,1,0,1,1,0)`) y atención completa, y atención sin escalado con `scale=1.0`. Los embeddings están atados a la capa de salida y se aplica `logit_softcap=30.0`. La ventana deslizante es de 512 tokens sobre un contexto máximo de 8192.

El entrenamiento se realizó en una GPU Tesla T4 en `fp16` con `GradScaler`, inicializando los embeddings mediante `SVD warm-start` a partir de `Qwen/Qwen3-0.6B`. El proceso tiene dos etapas: base pretraining con 11.894.784 tokens (loss final 5,5054, aux_loss 1,0019) y SFT especializado en protocolo con 43.000 ejemplos sintéticos sin contaminación (incluidos 1.000 prompts de SVG animado corto sin envoltorio), 3 épocas, loss de entrenamiento final 0,0759 y losses de validación `[1.0283, 1.0328, 1.0844]`. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés y chino con vocabulario BPE optimizado para chino.
- Clasificación de texto en chino (categoría `zh_classify` con 5/5 en evaluación).
- Formateo y estructuración de texto en chino (`zh_format`, 2/5).
- Pregunta-respuesta en chino (`zh_qa`, 3/5).
- Generación de SVG animado corto sin envoltorio (`svg_bare`, 5/5) y SVG con plantilla (`svg`, 3/5).
- Finalización rápida con detección de EOS (categoría `fast_stop`, 4/5; tasa EOS global 57/57).
- Soporte declarado de etiquetas think (categoría `thinking_pair`, 2/6) y de tool calling con `<tool_call>` (categoría `tool_call`, 1/6).
- Capacidad MoE con enrutado top-2 sobre 4 expertos (utilización mínima reportada por experto: 0,1164).

## Casos de uso

- Verificación end-to-end de InferYard sobre PolyStrata (`strata-poly`): el tamaño del repositorio (42,65 MiB) y el formato GGUF permiten ejecutar pipelines de descarga, tokenización PolyStrata, cuantización y evaluación en entornos de CI sin dependencias pesadas.
- Generación de gráficos SVG animados embebidos en páginas web: la categoría `svg_bare` alcanza 5/5 en la evaluación del autor, por lo que puede usarse en un generador de miniaturas o gráficos procedimentales de pequeño tamaño en producción.
- Clasificación rápida de consultas en chino: la categoría `zh_classify` obtiene 5/5 y el modelo cabe en CPU o GPU modesta, lo que lo hace apto para tareas de etiquetado dentro de un flujo mayor.
- Pruebas unitarias de toolchains de inferencia: sirve para validar parsers de `<tool_call>`, etiquetas think y detección de EOS en frameworks propios o en vLLM/llama.cpp antes de subir a modelos mayores.
- Prototipado de agentes multi-paso en entornos de juguete: aunque el rendimiento en `tool_call` es bajo (1/6), su coste computacional permite iterar rápido en ciclos de depuración de prompts sin gastar GPU.
- Benchmarking comparativo de motores de inferencia: mide la latencia, throughput y sobrecarga de cuantización Q8_0 con un modelo tan reducido que el cuello de botella es el propio motor y no la memoria.
- Docencia sobre arquitecturas MoE: al tener dimensiones explícitas de expertos (`num_experts=4`, `num_experts_per_tok=2`, `moe_intermediate_size=512`) resulta útil como material didáctico en laboratorios.

## Benchmarks y rendimiento

Evaluación greedy con pesos Q8_0 de-cuantizados sobre 57 muestras disjuntas:

| Conjunto | Aprobados | Tasa | Tasa EOS |
|---|---:|---:|---:|
| `fast_stop` | 4/5 | 80,0% | 100,0% |
| `json_extract` | 0/5 | 0,0% | 100,0% |
| `json_schema` | 0/5 | 0,0% | 100,0% |
| `svg` | 3/5 | 60,0% | 100,0% |
| `svg_bare` | 5/5 | 100,0% | 100,0% |
| `thinking_pair` | 2/6 | 33,3% | 100,0% |
| `tool_call` | 1/6 | 16,7% | 100,0% |
| `zh_classify` | 5/5 | 100,0% | 100,0% |
| `zh_format` | 2/5 | 40,0% | 100,0% |
| `zh_math` | 0/5 | 0,0% | 100,0% |
| `zh_qa` | 3/5 | 60,0% | 100,0% |
| **Total** | **25/57** | **43,9%** | **100,0%** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 pesa 41,609 MiB (43,63 MB), por lo que la carga de pesos cabe en menos de 1 GB de VRAM; la memoria adicional para KV cache con 8192 tokens y 6 capas (`num_kv_heads=2`, `head_dim=64`) es marginal (decenas de MiB).
- GPU recomendadas: el autores entrenó en una Tesla T4 (`fp16+GradScaler`); para inferencia sirve cualquier GPU con soporte CUDA posterior a Turing, desde una RTX 2060.
- Cabe en GPU de consumo (GTX 1650, RTX 3050, RTX 4060, incluso iGPU con soporte Vulkan/ROCm) y en CPU.
- Opciones de despliegue: GGUF portable con llama.cpp, Ollama, llama-cpp-python, vLLM (backend GGUF), TGI y motores compatibles con `endpoints_compatible` según los tags. El repositorio incluye el tokenizador PolyStrata.
- Latencia y throughput: no disponible. No se han publicado medidas de `tokens/s` ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---:|---:|---|---|---|
| `evolocal/inferyard-tiny-gemma4-GGUF` | 40,15 M | 8192 | apache-2.0 | GGUF Q8_0 | 25/57 (43,9%) en evaluación propia de protocolo |
| `Qwen/Qwen3-0.6B` | ~600 M | no disponible en esta ficha | no disponible en esta ficha | safetensors | no disponible en esta ficha |
| Gemma modelos pequeños oficiales | mayor que 40 M en todos los casos evaluados | no disponible | no disponible | no disponible | no disponible |

Comparativas adicionales: no disponibles. Se trata de un modelo cuyo objetivo explícito es la validación de infraestructura, no competir en rankings de calidad, y no se encontraron datos de terceros que permitan compararlos en las mismas condiciones.

## Limitaciones y advertencias

- Modelo de 40,15 millones de parámetros: la calidad en tareas complejas es limitada, con 0/5 en `json_extract`, `json_schema` y `zh_math`, y 1/6 en `tool_call`.
- Riesgo alto de alucinación en conocimiento factual y en razonamiento numérico; no debe usarse en producción para respuestas abiertas.
- Sesgo de idioma: soporta zh y en; el vocabulario está optimizado para chino (24.576 tokens, BPE de Qwen3) y puede degradarse en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia, pero el autor no ofrece garantías de rendimiento.
- Etiquetas think y tool calling declarados en el vocabulario, pero las tasas de acierto en `thinking_pair` (33,3%) y `tool_call` (16,7%) indican que el modelo no está afinado para uso agéntico real.
- Enrutado MoE con utilización mínima por experto de 0,1164: existe desequilibrio entre expertos que puede acentuarse con prompts fuera del dominio de entrenamiento.
- El tamaño del repositorio declarado en "0.0 GB" en los metadatos del Hub contradice el texto del README (42,65 MiB); el fichero Q8_0 listado ocupa 41,609 MiB.
- Etiquetas think: aunque el modelo las soporta, su baja tasa de acierto sugiere que no conviene confiarse en ellas en cadenas de razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/evolocal/inferyard-tiny-gemma4-GGUF
- Repositorio BF16 PyTorch: https://huggingface.co/evolocal/inferyard-tiny-gemma4
- Proyecto InferYard / PolyStrata: no disponible (no se proporcionan URL en la información)
- Modelo base del warm-start de embeddings: https://huggingface.co/Qwen/Qwen3-0.6B
