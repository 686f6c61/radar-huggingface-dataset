# 446f6e6e79/quantcoder

## Resumen

quantcoder es una coleccion de cuantizaciones post-entrenamiento (GPTQ y AWQ) de tres modelos de la familia Qwen3.5 (4B, 9B y 27B), publicada por el usuario 446f6e6e79 como material del estudio "Towards Local Coding Agents: How Much Precision Does a Small Code LLM Really Need?". El objetivo es medir cuanta precision numerica necesita realmente un modelo pequeno de codigo para funcionar como agente local, comparando pesos de 3, 4 y 8 bits con tamano de grupo 128.

El repositorio no contiene pesos en la rama principal: cada combinacion de modelo base, metodo y numero de bits vive en su propia rama (18 variantes en total). El pipeline declarado es image-text-to-text, coherente con las capacidades multimodales de la familia Qwen3.5, y las cuantizaciones se generaron con las herramientas compressed-tensors y llm-compressor. La licencia es Apache-2.0, heredada de los modelos base.

Es relevante porque ofrece una matriz sistematica y reproducible de cuantizacion para modelos de codigo entre 4B y 27B, un rango en el que la eleccion de bits determina si el modelo cabe en una GPU de consumo o en un portatil, algo critico para agentes de codigo que se ejecutan en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 4B, 9B y 27B segun la variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ y AWQ, en 3, 4 y 8 bits, con group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | compressed-tensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna de los modelos base Qwen3.5-4B, 9B y 27B en la documentacion proporcionada (numero de capas, tipo de atencion, uso de MoE, etc.). Lo que si se documenta es el proceso de cuantizacion: se aplicaron GPTQ y AWQ con llm-compressor y compressed-tensors, con pesos de 3, 4 y 8 bits y tamano de grupo 128, generando 18 variantes (3 modelos base x 2 metodos x 3 precisiones).

El dataset asociado en los metadatos es ise-uiuc/Magicoder-OSS-Instruct-75K, un conjunto de instrucciones de codigo, aunque no se especifica si se uso para calibracion de la cuantizacion o para evaluacion. Tampoco se documenta si hubo ajuste fino posterior a la cuantizacion, ni detalles de RLHF o DPO. La innovacion principal del proyecto es metodologica: una comparativa controlada de precision numerica para agentes de codigo locales.

## Capacidades

- Generacion de texto y codigo, heredada de los modelos base Qwen3.5.
- Capacidades multimodales de entrada (pipeline image-text-to-text declarado), aunque no se detallan tareas concretas de vision.
- Razonamiento y resolucion de problemas de programacion, orientado al estudio de agentes de codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: es el caso de uso central del estudio, pero no se documentan capacidades especificas.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Agentes de codigo locales en portatil: la variante 4B en 4 bits ocupa aproximadamente 2-3 GB de pesos, lo que permite ejecutar un asistente de codigo con tool calling en una GPU de consumo o incluso en CPU con llama.cpp/vLLM, sin enviar codigo a la nube.
- Autocompletado y generacion de codigo en IDE: la variante 9B en 4 u 8 bits ofrece un equilibrio entre calidad y huella de memoria para integracion en extensiones de editor con latencia interactiva.
- Revision de codigo y generacion de tests en CI/CD: la variante 27B en 4 bits (unos 14-16 GB) puede desplegarse en una unica GPU A100 40GB o RTX 4090 24GB para tareas por lotes de analisis estatico asistido.
- Estudio de compromiso precision-calidad: las 18 variantes permiten a investigadores reproducir el analisis de cuanto afecta bajar de 8 a 4 o 3 bits en tareas de codigo, usando el mismo pipeline de evaluacion del repositorio GitHub.
- Despliegue en servidores con vLLM: el comando documentado (`vllm serve 446f6e6e79/quantcoder --revision qwen3.5-9b-gptq-w4-g128`) permite levantar un endpoint compatible con OpenAI para integrar el modelo en herramientas de desarrollo.
- Fine-tuning o destilacion sobre modelos cuantizados: las variantes de 8 bits conservan mas fidelidad respecto al base y sirven como punto de partida para adaptaciones con QLoRA en entornos con VRAM limitada.
- Evaluacion comparativa de metodos de cuantizacion: GPTQ frente a AWQ a igual numero de bits y grupo, util para decidir que metodo usar en produccion segun el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de KV cache):
  - 4B: ~1,5-2 GB en 3 bits, ~2-2,5 GB en 4 bits, ~4-4,5 GB en 8 bits.
  - 9B: ~3,5-4 GB en 3 bits, ~4,5-5,5 GB en 4 bits, ~9-10 GB en 8 bits.
  - 27B: ~10-11 GB en 3 bits, ~13,5-15 GB en 4 bits, ~27-28 GB en 8 bits.
- GPU recomendadas: las variantes 4B y 9B en 3-4 bits caben en RTX 3060 12GB, RTX 4070, RTX 4090; la 27B en 4 bits cabe en RTX 4090 24GB o A100 40GB; la 27B en 8 bits requiere A100 40GB/80GB o H100.
- Cabe en GPU de consumo: si, todas las variantes de 4B y 9B, y la 27B en 3 y 4 bits en GPUs de 16-24 GB.
- Opciones de despliegue: vLLM (documentado en la model card con `--revision`), transformers con compressed-tensors; llama.cpp/Ollama no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quantcoder (Qwen3.5 4B/9B/27B) | 4B, 9B, 27B | no disponible | GPTQ/AWQ 3/4/8 bits, g128 | Apache-2.0 | Hugging Face, 18 ramas |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | BF16/FP16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16/FP16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | BF16/FP16 | Apache-2.0 | Hugging Face |

La comparativa con otros modelos de codigo cuantizados (por ejemplo, familias CodeLlama, DeepSeek-Coder o Qwen2.5-Coder en versiones GPTQ/AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La rama principal del repositorio no contiene pesos: hay que seleccionar explicitamente la rama de la variante deseada con `--revision` o descargandola desde la pestana correspondiente.
- La cuantizacion a 3 y 4 bits puede degradar la calidad en tareas de codigo complejas; el propio estudio existe para medir ese efecto, pero no se publican aqui los resultados.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas; deben asumirse los de los modelos base Qwen3.5.
- La licencia Apache-2.0 permite uso comercial, pero cada rama incluye la licencia de su modelo base; conviene verificar terminos adicionales de Qwen3.5 si los hubiera.
- El pipeline declarado es image-text-to-text, pero no hay documentacion sobre el rendimiento real en tareas de vision tras la cuantizacion.
- El repositorio ocupa 319,9 GB en total por acumular las 18 variantes; descargar solo la rama necesaria.
- No hay informacion sobre contexto maximo, soporte de tool calling ni modo de razonamiento tras la cuantizacion, aspectos criticos para agentes en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/446f6e6e79/quantcoder
- Codigo del estudio: https://github.com/davide-dona/quantcoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
