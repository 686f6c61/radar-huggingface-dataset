# ayunabe/ZUIHO_Nano_45M

## Resumen

ZUIHO_Nano_45M es un modelo de lenguaje causal en japonés desarrollado por el usuario ayunabe, publicado bajo licencia Apache 2.0 y orientado a inferencia en el borde (edge-LLM) con un consumo de VRAM de aproximadamente 0,28 GB. Se presenta como una compresión extrema de un modelo mayor (ZUIHO v4.1, de 0,813B de parámetros equivalentes) mediante una técnica propietaria denominada Smooth Hyperbolic Super-Cell, que empaqueta 16 pesos de 4 bits en celdas de tipo int64 y códigos PQ-16 de memoria en disco de Poincaré.

El modelo declara 45,50 millones de parámetros aparentes (0,046B) en un archivo de 278,3 MB, aunque el autor aclara que la capacidad efectiva de representación al desplegar equivale a 0,813B, incluyendo 24 capas completas y una memoria dual de 63,13B de slots (393.216 Wide-Engram y 1.048.576 PKM-1M). Está construido sobre el modelo base ayunabe/ZUIHO_0.5B_1.2B_V2 y entrenado con corpus japoneses como llm-jp-corpus-v4, fineweb-2-edu-japanese y varios datasets de instrucciones en japonés.

Su relevancia radica en que, según los datos declarados por el autor, iguala o supera ligeramente a modelos mucho mayores como Qwen2.5-0.5B en pruebas de sentido común en japonés (Macro byte_norm de 52,42 frente a 49,74 de la versión Base), con un coste de almacenamiento y memoria muy inferior. No obstante, se trata de un modelo de investigación con benchmarks no verificados y capacidades de diálogo no garantizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA, activación ReLU al cuadrado, Smooth Hyperbolic Super-Cell (int64), Product-Key Memory (PKM-1M) y Wide-Span Engram; código personalizado (custom_code) |
| Parámetros totales | 45.504.000 (0,046B aparentes); capacidad efectiva declarada equivalente a 0,813B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos de 4 bits empaquetados en celdas int64 (16 pesos por celda); códigos PQ-16 de memoria hiperbólica; inferencia en FP32 según el ejemplo de la model card |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atención de consultas agrupadas (GQA), activación ReLU al cuadrado y una innovación central denominada Smooth Hyperbolic Super-Cell: cada celda de 64 bits almacena 16 pesos de 4 bits como planos de bits ortogonales dentro de un disco de Poincaré con curvatura beta=1,85. El autor afirma que este esquema mantiene una similitud coseno de reconstrucción de 0,9936-0,9944 incluso con factor 16, frente al límite teórico de Johnson-Lindenstrauss (0,2499) que se obtendría con superposición lineal tipo Engram. El empaquetado se realiza sin reentrenamiento en unos 4 segundos.

El modelo incorpora además memoria paramétrica tipo RAG con Product-Key Memory de 1.048.576 slots, una memoria Wide-Span Engram de 393.216 slots y una caché KV multirresolución. El entrenamiento parte del modelo base ZUIHO_0.5B_1.2B_V2 y utiliza corpus japoneses como llm-jp-corpus-v4 (wiki, kaken, manufacturing, sip_comprehensive_pdf), fineweb-2 y fineweb-2-edu-japanese, wiki40b-ja y Wikipedia, junto con datasets de ajuste supervisado como magpie-sft-v1.0, Japanese_wikipedia_conversation_100K, databricks-dolly-15k-ja, japanese_alpaca_data, llm-japanese-dataset y japanese-math-synthetic-108k. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en japonés con modo conversacional declarado en las etiquetas del modelo.
- Razonamiento de sentido común en japonés, evaluado en JCommonsenseQA y XWinograd-JA.
- Razonamiento matemático básico, con datos sintéticos de matemáticas japonesas en el entrenamiento.
- Memoria paramétrica de largo alcance mediante Product-Key Memory y Wide-Span Engram, que actúan como RAG paramétrico.
- Caché KV multirresolución para gestionar contextos extensos con menor coste de memoria.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta capacidad de visión ni audio.
- No se documenta modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Procesamiento de texto japonés en dispositivos de borde: con 0,28 GB de VRAM, el modelo cabe en GPUs integradas, Raspberry Pi con acelerador o móviles de gama alta, lo que permite corrección ortográfica, resumen y generación de texto sin conexión.
- Clasificación y respuesta a preguntas de opción múltiple en japonés: sus resultados en JCommonsenseQA (52,90 byte_norm) lo hacen utilizable para triaje de consultas o sistemas de preguntas frecuentes con opciones predefinidas.
- Filtrado y enriquecimiento de corpus japoneses: puede puntuar o completar documentos en pipelines de curación de datos donde el coste por token es crítico.
- Prototipado rápido de asistentes conversacionales en japonés: su tamaño permite iterar en una sola GPU consumer y desplegar varias instancias en paralelo.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar técnicas de empaquetado de pesos, memoria hiperbólica y Product-Key Memory en modelos pequeños.
- Generación de texto asistida en entornos con restricciones de memoria: aplicaciones de escritura, autocompletado o generación de descripciones de producto en japonés donde no es viable un modelo de 0,5B o superior.
- Educación y demostraciones: al ejecutarse en hardware modesto, es adecuado para talleres y cursos sobre LLMs sin necesidad de clústeres.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, según el model-index):

| Modelo | Parámetros aparentes | VRAM / tamaño | XWinograd-JA byte_norm (raw) | JCommonsenseQA byte_norm (raw) | Macro byte_norm |
|---|---:|---:|---:|---:|---:|
| ayunabe/ZUIHO-0.5B-base-1.2B | 0,515B | 1,03 GB | 52,03% (51,82%) | 43,88% (52,64%) | 47,96% |
| Qwen2.5-0.5B Base | 0,494B | ~1,0 GB | 53,81% (58,19%) | 45,67% (48,61%) | 49,74% |
| Qwen2.5-0.5B-Instruct | 0,494B | ~1,0 GB | 54,22% (57,77%) | 48,35% (50,31%) | 51,29% |
| ZUIHO_Nano_45M (este modelo) | 0,046B | 278 MB / 0,28 GB | 51,93% (51,62%) | 52,90% (57,82%) | 52,42% |
| ZUIHO v4.1 (profesor sin comprimir) | 0,813B | 2,44 GB / 2,32 GB | 52,55% (52,76%) | 52,64% (58,53%) | 52,60% |
| ayunabe/ZUIHO_0.5B_1.2B_V2 | 0,515B | 2,06 GB / ~2,1 GB | 52,76% (53,49%) | 52,64% (56,30%) | 52,70% |

El autor declara además una perplejidad de 23,677 en Wikipedia-40 no vista, frente a 22,240 del profesor de 0,813B. Todas las cifras proceden de la model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,28 GB en FP32 según el autor; el archivo de pesos ocupa 278,3 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo está pensado para edge y GPUs integradas, aunque funciona en A100, H100 o RTX 4090 sin aprovechar su capacidad.
- Cabe en GPUs consumer: sí, en RTX 3060, RTX 4060, GTX 1650 y similares, así como en aceleradores integrados y dispositivos de borde.
- Opciones de despliegue: transformers con trust_remote_code=True y dtype float32; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el código personalizado probablemente limita su uso en estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro byte_norm (JCommonsenseQA + XWinograd-JA) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ZUIHO_Nano_45M | 0,046B (45,50M) | No disponible | 52,42% | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B Base | 0,494B | No disponible en la información | 49,74% | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,494B | No disponible en la información | 51,29% | Apache 2.0 | Hugging Face |
| ZUIHO v4.1 (profesor) | 0,813B | No disponible | 52,60% | Apache 2.0 (según modelo base) | Hugging Face |

La comparación se limita a los datos declarados por el autor; no hay mediciones independientes que confirmen estas cifras.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo de investigación y que su funcionamiento no está completamente garantizado.
- Los benchmarks son de opción múltiple y no evalúan la calidad conversacional; el autor advierte que la capacidad de diálogo no está garantizada.
- Los resultados del model-index figuran como no verificados y proceden del propio autor.
- El modelo solo soporta japonés; no se documenta cobertura multilingüe.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar aplicaciones con documentos largos.
- Requiere trust_remote_code=True y código personalizado, lo que implica riesgos de seguridad y compatibilidad con herramientas estándar.
- La diferencia entre parámetros aparentes (0,046B) y capacidad efectiva declarada (0,813B) puede generar confusión al estimar costes o comparar con otros modelos.
- Riesgo de alucinación inherente a modelos pequeños, agravado por el tamaño aparente reducido.
- No se documentan sesgos específicos, pero al entrenarse principalmente con corpus japoneses puede reflejar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero la falta de garantías del autor y la ausencia de validación independiente desaconsejan producción crítica sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/ayunabe/ZUIHO_Nano_45M
- Modelo base: https://huggingface.co/ayunabe/ZUIHO_0.5B_1.2B_V2
- Dataset llm-jp-corpus-v4: https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_wiki
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset Japanese_wikipedia_conversation_100K: https://huggingface.co/datasets/shi3z/Japanese_wikipedia_conversation_100K
- Dataset databricks-dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset japanese_alpaca_data: https://huggingface.co/datasets/fujiki/japanese_alpaca_data
- Dataset llm-japanese-dataset: https://huggingface.co/datasets/izumi-lab/llm-japanese-dataset
- Dataset japanese-math-synthetic-108k: https://huggingface.co/datasets/yamaTK/japanese-math-synthetic-108k
- Dataset XWinograd: https://huggingface.co/datasets/Muennighoff/xwinograd
- JGLUE: https://github.com/yahoojapan/JGLUE
