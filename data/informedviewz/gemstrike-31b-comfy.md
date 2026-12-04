# informedviewz/GemStrike-31B-Comfy

## Resumen

GemStrike-31B-Comfy es una conversión de pesos de GemStrike 31B, un ajuste fino mediante LoRA de Gemma 4 31B orientado a escritura creativa y desarrollado por UltimateIntent, empaquetado por informedviewz en formato de un solo archivo para su uso nativo en ComfyUI. El modelo no es un nuevo entrenamiento: se trata de una redistribución de los pesos del GGUF BF16 original en safetensors con la nomenclatura de tensores que esperan los nodos Load CLIP y Generate Text de ComfyUI.

El problema que resuelve es de integración: ComfyUI no carga GGUF de llama.cpp de forma directa en sus nodos de texto, por lo que el autor reconstruye el grafo de nombres de Gemma 4, restaura las normas en F32 a bf16 y recupera las filas de embedding que llama.cpp descarta más allá del vocabulario real. Además, incorpora la torre de visión y el proyector del modelo base google/gemma-4-31B-it-qat-q4_0-unquantized, ya que el LoRA de GemStrike solo entrenó la parte lingüística.

Se publican dos variantes: bf16 (62,6 GB) e int8 con ConvRot (31,4 GB), generada con los valores por defecto de comfy-model-tools. Es relevante para quienes quieran usar un modelo de 31B especializado en prosa dentro de flujos de ComfyUI sin montar un servidor de inferencia aparte, aunque el repositorio tiene cero descargas y cero likes en el momento de la consulta y está probado únicamente con ComfyUI v0.46.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4), con torre de vision y proyector |
| Parametros totales | 31B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e int8 + ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un solo archivo, tokenizer embebido) |

## Arquitectura y entrenamiento

La base es Gemma 4 31B en su variante instruct con cuantización QAT (q4_0 unquantized), un transformer decoder-only de Google con capacidad multimodal gracias a una torre de visión y un proyector. Sobre esa base, UltimateIntent aplicó un LoRA de escritura creativa que, según la model card, afectó únicamente al modelo de lenguaje: la parte de visión del paquete procede íntegramente del modelo base, porque la release GGUF de GemStrike no incluye pesos de visión.

La conversión realizada por informedviewz mapea los nombres de llama.cpp de vuelta a la nomenclatura de Gemma 4 de ComfyUI, restaura las normas en F32 a bf16, recupera las filas de embedding eliminadas por llama.cpp más allá del vocabulario real y compara cada tensor del modelo de lenguaje contra el modelo base, con un informe de conversión incluido en el repositorio. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el ajuste original.

## Capacidades

- Generación de texto y escritura creativa, propósito principal del ajuste fino LoRA de GemStrike.
- Procesamiento multimodal de imagen y texto mediante la torre de visión heredada del modelo base Gemma 4.
- Carga nativa en ComfyUI a través de los nodos Load CLIP y Generate Text, con tokenizer embebido en el safetensors.
- Ejecución en dos precisiones: bf16 para máxima fidelidad e int8 con ConvRot para reducir huella de memoria.
- Capacidades de tool calling, agentes, matemáticas o modo de razonamiento: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Generación de prosa dentro de grafos de ComfyUI: el modelo se conecta directamente al nodo Generate Text y permite encadenar la salida de texto con nodos de imagen, audio u otros pipelines sin salir de la interfaz.
- Escritura creativa asistida por imagen: al conservar la torre de visión del modelo base, puede recibir una imagen como referencia y producir descripciones, relatos o guiones coherentes con ella.
- Prototipado de flujos multimodales: útil para validar rápidamente un grafo que combine visión y generación de texto antes de invertir en infraestructura de servidor dedicada.
- Prellenado de prompts para modelos de difusión: el texto generado puede alimentar nodos de generación de imágenes dentro del mismo grafo de ComfyUI.
- Experimentación con cuantización int8: la variante ConvRot de 31,4 GB permite comparar calidad frente a bf16 en el mismo entorno, con la mitad de huella en disco y memoria.
- Entornos de investigación sin servidor de inferencia: al ser un archivo único con tokenizer embebido, simplifica el despliegue en máquinas donde no se quiere instalar vLLM o TGI.
- Reproducción y auditoría de conversiones: el informe de conversión y el script de prueba permiten verificar la fidelidad de los pesos frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante bf16 ocupa 62,6 GB en disco y requiere al menos esa cantidad de memoria para cargarse completa; la variante int8 de 31,4 GB reduce el requisito aproximadamente a la mitad, aunque el autor no publica cifras de VRAM en ejecución.
- GPU recomendadas: para bf16 se necesita una GPU de 80 GB (A100, H100) o reparto multi-GPU; para int8, una GPU de 40-48 GB (A6000, L40S, A100 40 GB) es el mínimo razonable.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, 3090) en ninguna de las dos variantes publicadas, salvo con estrategias de offload no documentadas.
- Despliegue: exclusivamente ComfyUI mediante los nodos Load CLIP y Generate Text, probado con la versión v0.46.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemStrike-31B-Comfy | 31B | no disponible | safetensors bf16 / int8 | Apache-2.0 | Hugging Face, 0 descargas |
| UltimateIntent/GemStrike-31B-GGUF | 31B | no disponible | GGUF BF16 | Apache-2.0 | Hugging Face (origen del ajuste) |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31B | no disponible | safetensors | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, y solo se ha probado con ComfyUI v0.46.0; la compatibilidad con otras versiones no está garantizada.
- El modelo está empaquetado exclusivamente para ComfyUI: no es directamente utilizable en vLLM, llama.cpp, Ollama u otros runners sin reconversión.
- La torre de visión procede del modelo base y no fue ajustada por el LoRA de GemStrike, por lo que su comportamiento creativo puede diferir del lingüístico.
- El ajuste original está orientado a escritura creativa; no hay evidencia de rendimiento en tareas de código, matemáticas o razonamiento estructurado.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; la model card remite a la ficha original de GemStrike para avisos de contenido y parámetros de muestreo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y del ajuste de UltimateIntent antes de desplegarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño; no se han publicado evaluaciones de fiabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/informedviewz/GemStrike-31B-Comfy
- Modelo base del ajuste (GGUF): https://huggingface.co/UltimateIntent/GemStrike-31B-GGUF
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Herramientas de cuantización de ComfyUI: https://github.com/Comfy-Org/comfy-model-tools
