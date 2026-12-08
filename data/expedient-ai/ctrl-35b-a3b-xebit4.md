# expedient-ai/CTRL-35B-A3B-XeBit4

## Resumen

CTRL-35B-A3B-XeBit4 es una cuantización de 4 bits del modelo CTRL-35B-A3B, un mixture of experts (MoE) vision-lenguaje desarrollado por expedient-ai a partir de Qwen4-35B-A3B. El modelo base ha sido post-entrenado para responder preguntas sobre historia documentada a partir de registros fechados. Este checkpoint concreto empaqueta los pesos en el formato XeBit4 de Sergio Barrientos, diseñado específicamente para ejecutarse en GPUs Intel Arc Pro (arquitectura Xe2) mediante el motor xe-serve.

La relevancia de esta ficha radica en que es una de las pocas distribuciones de un modelo MoE de gran tamaño optimizada para hardware Intel Arc, un ecosistema tradicionalmente menos cubierto que NVIDIA o AMD. El modelo declara 35B parámetros totales con 3B activos por token y una ventana de contexto de 1M tokens, aunque el recuento real de safetensors del repositorio es de 6.374.827.171 parámetros, una discrepancia que conviene tener en cuenta al planificar el despliegue.

El repositorio incluye el decodificador cuantizado, la cabeza MTP (multi-token prediction) para decodificación especulativa nativa y una tabla n-gram PLE en INT8 de 20,8 GB. La licencia es Apache-2.0, lo que facilita el uso comercial, aunque el autor advierte que el modelo aún no se ha ejecutado en hardware Intel real, por lo que las cifras de velocidad y calidad en Arc están pendientes de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con atención lineal y atención completa, basada en Qwen4-35B-A3B |
| Parametros totales | 35B declarados por el autor; 6.374.827.171 según safetensors del repositorio |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens (declarado) |
| Tipos de cuantizacion | XeBit4: 4 bits grupo-16 en todas las proyecciones y expertos (~4,3 bits por peso); tabla n-gram en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (XeBit4, empaquetado para motores matriciales Xe2) |

## Arquitectura y entrenamiento

El modelo base CTRL-35B-A3B es un MoE derivado de Qwen4-35B-A3B, con una combinación de capas de atención lineal y atención completa, expertos enrutados y un experto compartido. Según la model card, el post-entrenamiento de CTRL se realizó mediante un merge de adaptadores: el checkpoint de release corresponde al adaptador de época 1 fusionado a una fuerza de 0,75×. El merge afecta a 250 proyecciones densas: las `in_proj_qkv`, `in_proj_z` y `out_proj` de la atención lineal (30 capas), las `q/k/v/o_proj` de la atención completa (10 capas) y las `gate/up/down_proj` del experto compartido (40 capas). Los expertos enrutados, el router, las hyper-connections, la cabeza MTP, la cabeza draft y la tabla n-gram no se modifican respecto al modelo base.

Esta build XeBit4 parte del checkpoint XeBit4 publicado por Sergio Barrientos para Qwen4-35B-A3B y re-cuantiza únicamente esas 250 proyecciones densas a partir de los pesos de CTRL-35B-A3B, usando el mismo ancho de bits, bloque Hadamard de 128 y semilla de signo 101. El resto de tensores se copian byte a byte. Una diferencia relevante: las proyecciones densas originales de Sergio se resolvieron con GPTQ sobre texto de calibración, mientras que las 250 re-cuantizadas usan la búsqueda de escalas propia del formato sin calibración; el coste de esta decisión no está medido. El autor declara verificaciones de ida y vuelta: los tensores empaquetados decodifican a los pesos base con coseno 0,996 y los módulos re-cuantizados decodifican a los pesos de CTRL.

## Capacidades

- Generación de texto y respuesta conversacional multi-turno.
- Razonamiento sobre historia documentada a partir de registros fechados (objetivo principal del post-entrenamiento).
- Capacidades de visión-lenguaje heredadas del modelo base Qwen4-35B-A3B.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa nativa mediante cabeza MTP (`--mtp-k 1` en xe-serve).
- Soporte de tabla n-gram PLE para mejora de la generación, con opción de residencia en NVMe.
- Servidor compatible con la API de OpenAI en xe-serve (modo `serve`).
- Soporte de tensor parallelism (`--tp 2`) para repartir el modelo entre dos GPUs.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Consulta histórica documental: el modelo está post-entrenado para responder preguntas sobre historia a partir de registros fechados, por lo que encaja en asistentes de investigación histórica que necesitan citar cronologías y eventos concretos con contexto de hasta 1M tokens para ingerir archivos completos.
- Procesamiento de corpus largos en Intel Arc: con 1M tokens de contexto y un formato optimizado para Xe2, permite analizar libros, informes o expedientes completos en una sola pasada sobre GPUs Arc Pro B50/B60/B65/B70, sin depender de NVIDIA.
- Despliegue en infraestructura Intel existente: organizaciones con clústeres basados en Arc Pro pueden servir el modelo con xe-serve y API compatible con OpenAI, aprovechando la decodificación especulativa MTP para reducir latencia.
- Asistente conversacional con memoria extendida: la ventana de 1M tokens permite mantener conversaciones de muchas horas con historial completo, útil en atención al cliente especializada o tutoría.
- Generación aumentada por recuperación (RAG) sobre archivos históricos: la tabla n-gram PLE y el contexto largo facilitan combinar recuperación de documentos con generación fundamentada.
- Investigación en cuantización para hardware Intel: el repositorio sirve como referencia reproducible del formato XeBit4 (bloque Hadamard 128, grupo-16) y de las herramientas de empaquetado públicas, útil para estudiar el impacto de la cuantización sin calibración.
- Prototipado con presupuesto de VRAM ajustado: al usar ~4,3 bits por peso y poder transmitir la tabla n-gram desde NVMe en hosts con 8-16 GB de RAM, permite probar un MoE grande en equipos modestos con GPU Arc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este checkpoint en la información disponible. Los únicos datos de rendimiento declarados son del modelo base XeBit4 de Sergio Barrientos, no de esta build de CTRL:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL (WikiText-2) vs BF16 | 0,0708 | Medido por Sergio Barrientos sobre el modelo base |
| Throughput | 186,1 tok/s | Una Arc Pro B70 con MTP-1, xe-serve v0.3.1, modelo base |
| Coseno de reconstrucción de pesos empaquetados | 0,996 | Verificación del autor antes de escribir |
| Coste de la cuantización sin calibración en las 250 proyecciones | no medido | Advertencia explícita del autor |

El autor indica que la velocidad y la calidad en hardware Arc de esta build están pendientes de validación, ya que no se ha ejecutado en hardware Intel real.

## Requisitos de hardware

- VRAM estimada: el decodificador XeBit4 ocupa 21,6 GB en disco; la tabla n-gram INT8 ocupa 20,8 GB adicionales, aunque puede transmitirse desde NVMe en hosts con 8-16 GB de RAM (`--ngram-residency auto`). La tabla reducida de 4 bits de Sergio Barrientos (9,5 GB) es compatible vía `--ngram-path`.
- GPU soportadas: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2), a través de xe-serve v0.3.1 o posterior.
- Cabe en GPU de consumo: no disponible; el formato XeBit4 está diseñado para motores matriciales Xe2 de Arc Pro, no para GPUs de consumo convencionales.
- Opciones de despliegue: xe-serve (CLI y servidor compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Multi-GPU: soporte de tensor parallelism con `--tp 2` y `--max-concurrent 8`.
- Latencia y throughput: 186,1 tok/s en una Arc Pro B70 con MTP-1 medido sobre el modelo base, no sobre esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit4 (esta ficha) | 35B declarados / 6,37B en safetensors | 1M | XeBit4 (safetensors) | Apache-2.0 | Intel Arc Pro Xe2 |
| Qwen4-35B-A3B-XeBit4 (SergiioB) | 35B declarados | 1M | XeBit4 | Apache-2.0 | Intel Arc Pro Xe2 |
| CTRL-35B-A3B (BF16) | 35B declarados | 1M | safetensors BF16 | Apache-2.0 | GPU genéricas |
| CTRL-35B-A3B-GGUF | 35B declarados | 1M | GGUF | Apache-2.0 | CPU/GPU genéricas (llama.cpp) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- El autor no ha ejecutado esta build en hardware Intel real: velocidad y calidad en Arc están pendientes de validación.
- Las 250 proyecciones densas re-cuantizadas no usan calibración GPTQ, a diferencia de las del modelo base de Sergio Barrientos; el impacto en calidad no está medido.
- Discrepancia entre los 35B parámetros declarados y los 6.374.827.171 parámetros reales de los safetensors del repositorio; conviene verificar antes de dimensionar infraestructura.
- Modelo especializado en historia documentada: su rendimiento fuera de ese dominio puede degradarse respecto al modelo base Qwen4.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en preguntas históricas con datos ambiguos o controvertidos.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Dependencia de un motor específico (xe-serve) y de hardware Intel Arc Pro Xe2; no es portable a otras plataformas sin reconversión.
- El formato XeBit4 requiere herramientas concretas (vllm-hf-int4-g16-xpu, `format.py`) y no es compatible con ecosistemas estándar como llama.cpp o vLLM genérico.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias del modelo base Qwen4-35B-A3B y de los checkpoints de Sergio Barrientos por posibles condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint XeBit4 de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4
- Tabla n-gram 4-bit reducida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Herramientas de empaquetado XeBit: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Variante XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Variante XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
