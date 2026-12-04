# Lucas989/reax-g2-w2sq3

## Resumen

`Lucas989/reax-g2-w2sq3` es un modelo de lenguaje publicado en Hugging Face por el usuario Lucas989, con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) almacenados en formato safetensors. El repositorio ocupa 62,6 GB, lo que sugiere pesos en precisión de 16 bits (bf16/fp16) sin cuantizar. La etiqueta `gemma4` indica que se trata de un derivado o ajuste sobre la familia Gemma 4 de Google, mientras que `reax` parece ser el nombre del proyecto o método de ajuste aplicado por el autor.

El modelo está liberado bajo licencia Apache 2.0, lo que en principio permite uso comercial y modificación, aunque el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. Con solo 10 descargas y 0 likes en el momento de la consulta, se trata de un artefacto muy reciente y con escasa validación comunitaria, publicado el 28 de noviembre de 2026.

La relevancia de esta ficha es limitada por la ausencia de model card, pipeline declarado, idiomas soportados y resultados de benchmarks. Aun así, el tamaño (31B) y la base Gemma 4 lo sitúan en la categoría de modelos densos de gran escala aptos para razonamiento, código y despliegue en infraestructura multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, según tag `gemma4`); detalles no disponibles |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que el modelo es un transformer derivado de la familia Gemma 4 (tag `gemma4`) y que el autor aplica algún tipo de ajuste bajo la etiqueta `reax`. No se especifica si se trata de un fine-tuning supervisado, DPO, RLHF u otra técnica, ni se documenta el número de tokens de entrenamiento, la composición del dataset o si hubo etapas de alineación.

Tampoco se detalla ninguna innovación técnica (atención lineal, decodificación especulativa, mezcla de expertos, etc.). El tamaño del repositorio (62,6 GB para 31,3B parámetros) es consistente con pesos en 16 bits sin cuantización adicional ni pesos duplicados en otros formatos.

## Capacidades

- Generación de texto y razonamiento: capacidad esperable por herencia de la base Gemma 4, aunque no documentada en la información disponible.
- Generación de código y matemáticas: no confirmado explícitamente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiquetas think: no se mencionan en la información proporcionada.

## Casos de uso

- Fine-tuning específico de dominio: al ser un modelo de 31B con licencia Apache 2.0, puede servir como base para ajuste supervisado en sectores como legal, sanitario o financiero, siempre que se valide su calidad previa.
- Generación de código asistida en entornos controlados: su tamaño permite integraciones en IDE o pipelines internos, aunque sin benchmarks publicados conviene evaluar HumanEval/MBPP antes de producción.
- Investigación sobre métodos de ajuste: la etiqueta `reax` sugiere una técnica propia del autor, útil para estudios comparativos de fine-tuning sobre Gemma 4.
- Despliegue on-premise con requisitos de soberanía de datos: la licencia permisiva y el formato safetensors facilitan su ejecución en infraestructura propia sin dependencia de APIs externas.
- Destilación hacia modelos más pequeños: un modelo de 31B puede emplearse como profesor para generar datos sintéticos y entrenar variantes de 7B-13B.
- Evaluación comparativa de bases Gemma 4: útil en laboratorios que ya trabajan con la familia Gemma y quieren contrastar variantes ajustadas.
- Prototipado de asistentes conversacionales de contexto largo: condicionado a confirmar la longitud de contexto real, no documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~62,6 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se requieren 2× A100 80GB, 2× H100 80GB o 4× RTX 4090 (24 GB) con tensor parallelism.
- Cuantización a 8 bits: ~31-33 GB, viable en una A100 40GB o en 2× RTX 4090.
- Cuantización a 4 bits (GGUF/AWQ/GPTQ): ~16-18 GB, cabe en una RTX 4090 24GB o RTX 3090 24GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para despliegue en precisión completa; RTX 4090/3090 para cuantizado.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión), SGLang. No se dispone de pesos GGUF en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lucas989/reax-g2-w2sq3 | 31,3B | no disponible | Apache 2.0 | Gated en HF | Sin benchmarks ni model card |
| Gemma 2 27B (Google) | 27B | 8K | Gemma Terms | Abierto en HF | Base oficial con benchmarks publicados |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 (mayoría variantes) | Abierto en HF | Amplia documentación y evaluación |
| Mistral Small 24B | 24B | 128K | Apache 2.0 | Abierto en HF | Buen equilibrio tamaño/contexto |

La comparación es orientativa: al no existir benchmarks del modelo de Lucas989, no es posible establecer una comparación de rendimiento rigurosa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación.
- Riesgo elevado de alucinación y comportamientos no alineados al no documentarse etapas de RLHF/DPO.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Idiomas soportados no declarados; no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con documentos largos.
- Escasa validación comunitaria (10 descargas, 0 likes) y autor sin historial verificable en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar que la base Gemma 4 no imponga restricciones adicionales derivadas de su licencia original.
- No se ofrecen pesos cuantizados oficiales; cualquier GGUF/AWQ debe generarse por el usuario y validarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucas989/reax-g2-w2sq3
- Perfil del autor: https://huggingface.co/Lucas989
- Familia Gemma (Google DeepMind): https://ai.google.dev/gemma
- Documentación de Gemma en Hugging Face: https://huggingface.co/google
- Repositorio de transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggerganov/llama.cpp
