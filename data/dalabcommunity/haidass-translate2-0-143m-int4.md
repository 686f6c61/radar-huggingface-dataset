# DALabCommunity/Haidass-Translate2.0-143M-INT4

## Resumen

Haidass-Translate2.0-143M-INT4 es la versión cuantizada a INT4 mixto del modelo de traducción automática Haidass-Translate2.0-143M, desarrollado por DALabCommunity. Se trata de un modelo especializado en traducción bidireccional chino-inglés (en→zh y zh→en) que emplea una arquitectura propietaria denominada Haidass, con 31 capas de tipo Transformer y un total de 92.568.658 parámetros reales en pesos safetensors (el autor lo comercializa como "143M"). La cuantización reduce el archivo `model.safetensors` de 560,38 MiB a 94,35 MiB, una compresión de 5,94×, manteniendo el modelo por debajo de los 100 MiB.

El modelo resuelve el problema de desplegar traducción de calidad en entornos con recursos muy limitados: cabe en CPU, CUDA, Apple Silicon MPS y Ascend NPU sin librerías externas de cuantización, ya que el código de cuantización está implementado nativamente en `modeling_haidass.py`. A pesar de sus 94 MiB, supera en BLEU a modelos mucho mayores como Qwen3-0.6B (600M) y Qwen2.5-0.5B-Instruct (500M) en el conjunto FLORES+ devtest completo, en ambas direcciones.

La relevancia actual radica en su relación calidad/tamaño: ofrece una alternativa de traducción especializada, con licencia Apache 2.0 y pesos en safetensors, pensada para inferencia directa con `transformers` (verificado con las versiones 4.57+ y 5.2+). El contexto máximo práctico está limitado a 2048 tokens según el ejemplo de uso de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Haidass (Transformer de 31 capas con convoluciones Canon, head gates, value residuals y tabla N-gram) |
| Parametros totales | 92.568.658 (pesos safetensors reales; el autor lo denomina 143M/146M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (límite usado en el ejemplo de generación de la model card) |
| Tipos de cuantizacion | INT4 mixto: W4 simétrico por grupos (`group_size=64`, empaquetado 2×4-bit en `uint8`) en las proyecciones lineales; INT8 por fila en embeddings atados y tabla N-gram; FP32/INT64 en norms, convoluciones Canon, head gates, value residuals y claves N-gram |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` para la arquitectura Haidass) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Haidass, una variante de Transformer de 31 capas que incorpora componentes específicos: convoluciones Canon, head gates, value residuals y una tabla N-gram. La versión INT4 mantiene en FP32 o INT64 los elementos sensibles a la cuantización (norms, convoluciones Canon, head gates, value residuals y claves N-gram) y aplica cuantización INT4 simétrica por grupos de tamaño 64 a las proyecciones lineales, con INT8 por fila en los embeddings atados y en la tabla N-gram. El resultado es un archivo de 94,35 MiB que funciona sin librerías externas de cuantización en CPU, CUDA, MPS y Ascend NPU.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona un modelo de control llamado Drafter-143M, con idéntica configuración, datos y receta de entrenamiento que Haidass-Translate-143M (1.0) pero entrenado desde inicialización aleatoria, lo que sugiere que el preentrenamiento del modelo base aporta una contribución sustancial al rendimiento final. La decodificación recomendada es greedy (`do_sample=False`, `num_beams=1`, `use_cache=False`).

## Capacidades

- Traducción automática bidireccional inglés-chino (en→zh y zh→en) con prompts específicos por dirección.
- Generación de texto conversacional mediante plantilla de chat (`apply_chat_template`).
- Inferencia puramente en PyTorch con `transformers`, sin dependencias de cuantización externas.
- Ejecución en CPU, CUDA, Apple Silicon MPS y Ascend NPU.
- Cuantización nativa en el propio código del modelo (`modeling_haidass.py`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Traducción de documentación técnica en inglés a chino simplificado: el modelo acepta prompts del tipo "Translate the following text from English to Simplified Chinese" y genera traducciones con calidad competitiva (33,18 BLEU en FLORES+ en→zh), adecuado para localizar manuales y guías en pipelines automatizados.
- Traducción inversa de contenido chino a inglés: con el prompt "请将以下简体中文翻译成英文", útil para publicar contenidos de origen chino en mercados internacionales, con 19,89 BLEU en zh→en.
- Despliegue en dispositivos de borde: al ocupar menos de 100 MiB, puede ejecutarse en CPU sin GPU, lo que lo hace viable en routers, Raspberry Pi o entornos embebidos con presupuesto de memoria reducido.
- Preprocesamiento multilingüe en pipelines de datos: traducir lotes de textos cortos (frases, titulares, mensajes) antes de indexarlos en motores de búsqueda o sistemas de análisis, aprovechando la inferencia greedy determinista.
- Traducción en aplicaciones de mensajería o chat: integrado mediante la plantilla de chat, puede traducir mensajes de usuario en conversaciones multi-turno, aunque limitado a 2048 tokens de contexto.
- Prototipado rápido de sistemas de traducción: al instalarse solo con `torch` y `transformers` y no requerir librerías de cuantización, sirve para validar flujos de traducción en entornos de investigación con recursos escasos.
- Evaluación comparativa de cuantización: útil como referencia para estudiar la degradación de calidad entre FP32, INT8 e INT4 en tareas de traducción, dado que la model card publica ablaciones detalladas.

## Benchmarks y rendimiento

Resultados en FLORES+ devtest completo (1.012 en→zh + 1.012 zh→en), decodificación greedy, SacreBLEU 2.6.0:

| Modelo | Parametros | Arquitectura | en→zh BLEU | en→zh chrF++ | zh→en BLEU | zh→en chrF++ |
|---|---:|---|---:|---:|---:|---:|
| HY-MT1.5-1.8B | 1800M | LLM | 37,36 | 26,08 | 20,33 | 51,48 |
| Haidass-Translate2.0-143M-INT8 | 146M | Haidass | 33,83 | 24,19 | 21,10 | 50,47 |
| Haidass-Translate2.0-143M | 146M | Haidass | 33,69 | 24,10 | 21,21 | 50,55 |
| **Haidass-Translate2.0-143M-INT4** | **146M** | **Haidass** | **33,18** | **23,74** | **19,89** | **49,55** |
| Qwen3-0.6B | 600M | LLM | 31,76 | 21,48 | 19,66 | 48,14 |
| Haidass-Translate-143M (1.0) | 143M | LLM | 30,32 | 20,63 | 16,02 | 44,53 |
| Qwen2.5-0.5B-Instruct | 500M | LLM | 29,32 | 19,95 | 18,04 | 46,00 |
| M2M-100-418M | 418M | Seq2Seq | 28,29 | 20,60 | 19,52 | 47,87 |
| NLLB-200-distilled-600M | 600M | Seq2Seq | 23,07 | 16,94 | 24,30 | 51,48 |
| Drafter-143M (control) | 143M | LLM | 10,93 | 9,00 | 5,82 | 26,83 |

Ablación de cuantización sobre subconjunto de 200 filas (100 en→zh + 100 zh→en):

| Variante | Tamaño | Compresión | en→zh BLEU | zh→en BLEU | Exacto vs FP32 (en→zh / zh→en) |
|---|---:|---:|---:|---:|---:|
| FP32 (original) | 560,38 MiB | 1,00× | 35,43 | 20,63 | 100,0% / 100,0% |
| BF16 | 282,64 MiB | 1,98× | 35,62 | 20,72 | 93,0% / 87,0% |
| INT8 (W8) | 144,65 MiB | 3,87× | 35,75 | 21,30 | 74,0% / 78,0% |
| INT4 mixto (W4 g=64 + W8 Emb/N-gram) | 94,35 MiB | 5,94× | 34,78 | 19,24 | 9,0% / 12,0% |
| INT4 mixto (W4 g=128 + W8 Emb/N-gram) | 92,69 MiB | 6,05× | 34,96 | 18,54 | 10,0% / 11,0% |
| INT4 total (W4 g=64) | 78,69 MiB | 7,12× | 34,74 | 18,10 | 8,0% / 12,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la práctica; el archivo de pesos ocupa 94,35 MiB, por lo que cabe holgadamente en cualquier GPU consumer, incluso integradas.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU con CUDA (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo sin problemas de memoria.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: `transformers` (verificado con 4.57+ y 5.2+) mediante `AutoModelForCausalLM` con `trust_remote_code=True`; compatible con CPU, CUDA, Apple Silicon MPS y Ascend NPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | en→zh BLEU | zh→en BLEU | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Haidass-Translate2.0-143M-INT4 | 92,6M reales (146M nominales) | 2048 | 33,18 | 19,89 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B | 600M | no disponible | 31,76 | 19,66 | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | 29,32 | 18,04 | no disponible | Hugging Face |
| NLLB-200-distilled-600M | 600M | no disponible | 23,07 | 24,30 | no disponible | Hugging Face |
| M2M-100-418M | 418M | no disponible | 28,29 | 19,52 | no disponible | Hugging Face |

El modelo INT4 supera a Qwen3-0.6B, Qwen2.5-0.5B-Instruct y M2M-100-418M en ambas direcciones, y a NLLB-200-distilled-600M en en→zh, aunque NLLB obtiene mejor BLEU en zh→en (24,30 frente a 19,89). Frente a su propia versión FP32, la INT4 pierde 0,51 BLEU en en→zh y 1,32 BLEU en zh→en.

## Limitaciones y advertencias

- Párrafos largos de varias frases y transcripciones de voz extensas: la model card advierte de limitaciones en este tipo de entradas (texto truncado en la información disponible).
- Riesgo de alucinación y de traducciones inexactas en textos fuera de dominio, dado el tamaño reducido del modelo.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos sin segmentación previa.
- Solo soporta inglés y chino; no cubre otros idiomas.
- La cuantización INT4 reduce la coincidencia exacta con la salida FP32 a un 9-12 % en el subconjunto de ablación, lo que implica variabilidad en las traducciones respecto al original.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar `modeling_haidass.py` antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica un modelo recién publicado y con poca validación comunitaria.
- No se documentan resultados de benchmarks más allá de FLORES+ devtest; no hay datos de MMLU, HumanEval ni GSM8K.

## Enlaces

- Hugging Face (INT4): https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT4
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Versión INT8: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- README en chino: README_zh.md (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
