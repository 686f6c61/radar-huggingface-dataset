# Kultegin/Kultegin-Bilge-gemma3-27b-translate-GGUF

## Resumen

Kultegin-Bilge-gemma3-27b-translate-GGUF es una conversión no oficial a formato GGUF del modelo BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del gobierno turco). Se trata de un modelo especializado en traducción bidireccional turco-inglés construido sobre la arquitectura Gemma 3 de Google, con 27.009.346.304 parámetros totales (aproximadamente 27B). El repositorio lo mantiene el usuario independiente Kultegin y su propósito es facilitar la ejecución local del modelo mediante llama.cpp, LM Studio u Ollama, ofreciendo cuatro niveles de cuantización.

El modelo base está afinado específicamente para traducción turco-inglés, incluyendo la preservación de referencias culturales y expresiones idiomáticas, un aspecto en el que los modelos generalistas suelen fallar. Según los datos de la model card, supera a alternativas como translategemma-27b-it, gemma-3-27b-it y qwen3.5-27b-it en las métricas COMET-DA (WMT18) y M-ETA (Sapienza Entity-Aware) para la dirección EN-TR.

La relevancia de esta ficha radica en que combina un modelo de traducción especializado de origen institucional con el ecosistema de inferencia local de llama.cpp, lo que permite desplegar traducción de alta calidad en hardware de consumo (a partir de 24 GB de VRAM con Q4_K_M). No obstante, la licencia es restrictiva (Gemma Terms of Use más términos adicionales de Bilge) y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Gemma 3 (modelo derivado de Gemma) |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (mencionado en la model card para la recomendación de hardware del Q4_K_M) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | gemma-terms-of-use-and-bilge-additional-terms (other) |
| Formato de pesos | GGUF (convertido desde safetensors bf16 del modelo base) |

## Arquitectura y entrenamiento

El modelo base Bilge-gemma3-27b-translate se construye sobre la arquitectura Gemma 3 de Google, un transformer decoder-only de aproximadamente 27B parámetros. Según la model card, ha sido entrenado con datos de traducción bilingües con prioridad al turco, orientados a la traducción bidireccional turco-inglés y a la preservación de referencias culturales y expresiones idiomáticas. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

La conversión a GGUF realizada por Kultegin se ha llevado a cabo con las herramientas estándar de llama.cpp (`convert_hf_to_gguf.py` y `llama-quantize`), exclusivamente como modelo de texto, sin fine-tuning ni modificaciones adicionales sobre los pesos originales. La model card advierte explícitamente que estos archivos no son una versión oficial de TÜBİTAK BİLGEM ni de Google. El template de chat de Gemma 3 está embebido en los archivos GGUF y se recomienda usar temperature 0 para la traducción.

## Capacidades

- Traducción bidireccional turco-inglés (EN-TR y TR-EN) con instrucciones de prompt específicas.
- Preservación de referencias culturales y expresiones idiomáticas en la traducción, según la model card del modelo base.
- Generación de texto conversacional mediante el template de chat de Gemma 3 embebido en los GGUF.
- Ejecución local en llama.cpp, LM Studio y Ollama gracias al formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Capacidades multilingües limitadas a turco e inglés según los metadatos del repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Traducción de documentación técnica EN-TR: el modelo acepta instrucciones del tipo "Translate the following segment into Turkish, without additional explanation" y devuelve solo la traducción, lo que facilita su integración en pipelines automatizados de localización de documentación.
- Localización de software y aplicaciones: con 32K tokens de contexto y temperature 0, puede procesar bloques de cadenas de interfaz o archivos de recursos completos manteniendo consistencia terminológica dentro de cada bloque.
- Traducción de contenido editorial con carga cultural: su especialización en referencias culturales y modismos lo hace adecuado para artículos, guiones o textos literarios donde una traducción literal resultaría inadecuada.
- Atención al cliente bilingüe para el mercado turco: puede integrarse en sistemas conversacionales que reciban consultas en turco o inglés y responder en el otro idioma, ejecutándose en local para cumplir requisitos de soberanía de datos.
- Subtitulado y transcripción traducida: combinado con un sistema ASR, permite generar subtítulos EN-TR o TR-EN en local con hardware de 24 GB de VRAM (Q4_K_M), sin depender de APIs externas.
- Investigación en traducción automática: sirve como modelo de referencia para experimentos académicos sobre traducción turco-inglés, comparando sus resultados COMET-DA y M-ETA con otros sistemas.
- Procesamiento de correspondencia oficial o legal bilingüe: la ejecución local evita enviar documentos sensibles a servicios en la nube, un factor relevante en entornos institucionales.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo base (tarea EN-TR):

| Modelo | COMET-DA (WMT18) | M-ETA (Sapienza Entity-Aware) |
|---|---|---|
| translategemma-27b-it | 0.901537 | 36.44 (501/1375) |
| gemma-3-27b-it | 0.896676 | 33.89 (466/1375) |
| qwen3.5-27b-it | 0.896386 | 31.35 (431/1375) |
| Bilge-gemma3-27b-translate | 0.901840 | 43.93 (604/1375) |

No se han publicado en la información disponible resultados de benchmarks para la dirección TR-EN ni métricas adicionales (MMLU, HumanEval, GSM8K u otras). Tampoco se documentan mediciones de latencia o throughput para las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada según cuantización (datos de la model card):
  - Q4_K_M (~16,6 GB): 24 GB de VRAM, con contexto de 32K.
  - Q5_K_M (~19,3 GB): 24 GB de VRAM; se recomienda Flash Attention y KV cache Q8_0.
  - Q6_K (~22,2 GB): 24 GB de VRAM con contexto reducido, o 32 GB o más.
  - Q8_0 (~28,7 GB): 32 GB o más de VRAM; calidad más próxima al original.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por capacidad de memoria encajan GPUs de 24 GB (por ejemplo, RTX 4090 o A10G) para Q4_K_M y Q5_K_M, y GPUs de 32 GB o más (por ejemplo, A100 40 GB, H100, RTX 5090) para Q8_0.
- Cabe en GPU de consumo: sí, con Q4_K_M o Q5_K_M en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama; también es compatible con endpoints según los tags de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | COMET-DA EN-TR (WMT18) | M-ETA EN-TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate (base de este GGUF) | ~27B | 32K (según model card) | 0.901840 | 43.93 (604/1375) | Gemma Terms + términos adicionales Bilge | Pesos en HF (base y GGUF no oficial) |
| translategemma-27b-it | ~27B | no disponible | 0.901537 | 36.44 (501/1375) | no disponible | no disponible |
| gemma-3-27b-it | ~27B | no disponible | 0.896676 | 33.89 (466/1375) | Gemma Terms of Use | Pesos en HF |
| qwen3.5-27b-it | ~27B | no disponible | 0.896386 | 31.35 (431/1375) | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: los archivos GGUF no son una versión oficial de TÜBİTAK BİLGEM ni de Google; el mantenimiento depende de un usuario independiente.
- Solo texto: la conversión se ha realizado exclusivamente como modelo de texto, por lo que no se incluyen capacidades multimodales aunque el modelo base derive de Gemma 3.
- Idiomas limitados: el repositorio declara únicamente turco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Licencia restrictiva: se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy y los términos adicionales de TÜBİTAK Bilge (https://bilge.gov.tr/license); es necesario revisarlos antes de cualquier uso comercial.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad fuera del dominio de traducción; el modelo puede generar contenido no presente en el texto original.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Sin benchmarks TR-EN: las métricas publicadas solo cubren EN-TR, por lo que el rendimiento en la dirección inversa es desconocido.
- Sin métricas de inferencia: no hay datos de latencia ni throughput para las cuantizaciones GGUF, lo que dificulta planificar despliegues en producción.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria de la conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Kultegin/Kultegin-Bilge-gemma3-27b-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
