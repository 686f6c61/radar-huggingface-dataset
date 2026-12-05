# mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX

## Resumen

Qwen4-35B-A3B-REAP192-6bit-MLX es una cuantización comunitaria en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04. Se trata de una variante podada mediante REAP (Router-weighted Expert Activation Pruning) que retiene 192 de los 256 expertos por capa (75% de retención) y posteriormente cuantizada a 6 bits con cuantización afín por grupos. El resultado es un modelo de arquitectura MoE multimodal (image-text-to-text) con 27.425.871.763 parámetros reales en safetensors, pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar un MoE multimodal de gran tamano en un equipo de consumo: el autor verifica la ejecución extremo a extremo en un Mac mini M4 de 24 GiB de RAM, con un cargador de expertos de memoria acotada (`run_bounded.py`) que mantiene los pesos PLE en almacenamiento mmap y limita la caché a 8 GiB. El repositorio ocupa 40.8 GB en disco pero solo 21.24 GiB residentes en memoria, gracias a la combinación de poda REAP, cuantización 6-bit y almacenamiento PLE mapeado en memoria.

Al estar construido sobre Qwen4-35B-A3B y conservar la licencia Apache-2.0, el modelo es apto para uso comercial, aunque su naturaleza de cuantización comunitaria y su escaso historial de descargas (0 descargas, 0 likes en el momento de la consulta) aconsejan validación adicional antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), con torre de visión |
| Parametros totales | 27.425.871.763 (safetensors reales) |
| Parametros activos | no disponible (el modelo base declara 3B activos en su nombre, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín (group_size=64) en lineales y switch_mlp; 8-bit afín (group_size=64) en router gates; 6-bit afín (group_size=32) en PLE mmap; bfloat16 sin cuantizar en torre de visión, normas, biases y conv1d |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con almacén PLE mmap (`ple-store.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales image-text-to-text, según declara el pipeline tag del repositorio. Esta variante concreta aplica una poda REAP por capas: se calcula una puntuación de saliencia por experto mediante `s_j = mean_x(g_j(x) * ||E_j(x)||_2)` sobre 96 muestras multidominio, y se retienen 192 de los 256 expertos por capa (75% de retención), manteniendo `num_experts_per_tok=8`. Los índices exactos de expertos retenidos se documentan en `reap_manifest.json`, lo que permite reproducibilidad.

Sobre el modelo podado se aplica una receta de cuantización mixta: 6 bits afín con group_size=64 en capas lineales y switch_mlp, 8 bits afín con group_size=64 en las compuertas del router (para preservar la fidelidad de enrutamiento), 6 bits afín con group_size=32 en el almacén PLE mapeado en memoria (`ple-store.json`, 16.69 GiB) y bfloat16 sin cuantizar en la torre de visión, normas, biases y conv1d. Los bits efectivos resultantes son 6.651 residentes y 6.800 totales, con 21.24 GiB residentes y 37.97 GiB en disco. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card no los detalla.

## Capacidades

- Generación de texto multimodal: el pipeline image-text-to-text indica soporte de entrada de imagen junto con texto.
- Razonamiento y respuesta a preguntas: la evaluación held-out reporta 9/10 en QA de texto y 4/4 en QA de visión.
- Procesamiento de imágenes: torre de visión conservada en bfloat16 sin cuantizar, lo que preserva la calidad de la representación visual.
- Generación de código y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está poblado.
- Capacidades especiales: poda REAP con manifiesto reproducible, cargador de expertos de memoria acotada (`run_bounded.py`), almacenamiento PLE mmap y cuantización mixta con router en 8 bits.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está diseñado para ejecutarse en Macs con MLX; el autor lo verifica en un Mac mini M4 de 24 GiB con caché acotada de 8 GiB, lo que lo hace adecuado para desarrollo y prototipado en escritorio sin GPU dedicada.
- Asistente multimodal de escritorio: al aceptar image-text-to-text, puede emplearse para describir capturas, responder preguntas sobre diagramas o extraer información de imágenes en flujos locales, con la torre de visión intacta en bfloat16.
- Evaluación de técnicas de compresión: el repositorio incluye `reap_manifest.json`, `quantize_report.json`, `parity_summary.json` y `release_matrix.json`, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan poda REAP frente a otras estrategias de pruning en MoE.
- Despliegue con memoria limitada: el cargador `run_bounded.py` con `--cache-gib` permite ajustar el presupuesto de memoria, útil en entornos donde la RAM es el recurso crítico y se prefiere latencia mayor a fallos por OOM.
- Pruebas de regresión de calidad tras cuantización: la perplexity held-out de 3.3252 y los resultados de QA permiten usar el modelo como referencia para validar pipelines de cuantización propios.
- Prototipado de aplicaciones image-text-to-text en local: para equipos que necesitan un modelo multimodal sin enviar datos a la nube, la licencia Apache-2.0 y el formato MLX facilitan la integración en herramientas de escritorio.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac mini M4 de 24 GiB con `qwen4_mlx.bench --bounded-cache-gib 8.0` (3 repeticiones por contexto, 64 tokens de salida, 0 errores):

| Contexto | Prompt tok/s (mediana) | Decode tok/s (mediana) | Memoria Metal pico | Errores |
|---|---|---|---|---|
| 128 | 4.57 (4.55–4.57) | 2.65 (2.63–2.67) | 7.55 GiB | 0 |
| 1024 | 19.65 (19.63–19.70) | 2.23 (2.21–2.24) | 8.16 GiB | 0 |
| 4096 | 34.86 (34.79–34.93) | 2.54 (2.51–2.55) | 8.96 GiB | 0 |

Métricas de calidad held-out reportadas:

| Métrica | Resultado |
|---|---|
| Perplexity (543 tokens) | 3.3252 (mean_nll = 1.2015) |
| QA de texto | 9/10 (90%) |
| QA de visión | 4/4 (100%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 21.24 GiB residentes y 37.97 GiB totales en disco; el autor reporta un pico de memoria Metal de 7.55–8.96 GiB con caché acotada de 8 GiB en contexto de 128 a 4096 tokens.
- GPU recomendadas: Apple Silicon (verificado en Mac mini M4 de 24 GiB). Para GPU NVIDIA/AMD no hay soporte MLX nativo; sería necesario reconvertir a otro formato.
- Cabe en consumer hardware: sí, en Apple Silicon con al menos 24 GiB de RAM unificada según la verificación del autor.
- Opciones de despliegue: MLX con `mlx-vlm` (commit fijado `f7fcdbe3...`), `mlx==0.32.5`, `transformers==5.26.0`, `huggingface_hub==2.5.0`, más `tiktoken`, `xgrammar`, `torchvision` y `pillow`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 2.23–2.65 tok/s y prompt de 4.57–34.86 tok/s según contexto, medidos en M4 de 24 GiB. El throughput es bajo para producción interactiva, pero adecuado para uso local y evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP192-6bit-MLX (este) | 27.43B (safetensors) | no disponible | Apache-2.0 | MLX, Apple Silicon | Poda REAP 75%, 6-bit, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (A3B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo original sin poda ni cuantización comunitaria |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 (presumible) | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales de tamano similar) sin inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; la QA held-out de 9/10 en texto y 4/4 en visión se basa en conjuntos muy pequenos y no permite extrapolar tasas de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto no está declarada y los idiomas soportados no están poblados; el uso multilingüe no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una cuantización comunitaria conviene conservar los avisos de licencia del modelo base y verificar la cadena de atribución.
- Caveats para producción: throughput de decode de ~2.2–2.7 tok/s en M4 es bajo para aplicaciones interactivas; el modelo está atado a MLX y Apple Silicon; el repositorio tiene 0 descargas y 0 likes, sin validación externa; la poda REAP al 75% puede degradar capacidades no evaluadas (código, matemáticas, agentes); el cargador `run_bounded.py` requiere versiones fijadas de dependencias, lo que complica la reproducibilidad a largo plazo.
- Naturaleza de la cuantización: los bits efectivos (6.651 residentes) implican pérdida de precisión frente al base en bfloat16; la perplexity de 3.3252 no es directamente comparable con la del modelo original sin una medición equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm/tree/f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
