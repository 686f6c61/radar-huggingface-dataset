# ByoungChull/gguf

## Resumen

`ByoungChull/gguf` no es un modelo único, sino un repositorio de colección privada que agrupa 32 archivos GGUF cuantizados para inferencia local con llama.cpp, LM Studio y herramientas compatibles. El autor, ByoungChull, lo publica como un contenedor de modelos de terceros (EXAONE, Qwen, Gemma, Phi, HyperCLOVAX, PaddleOCR-VL, entre otros) en distintos niveles de cuantización (Q4_K_M, Q5_K_M, Q8_0, BF16, F16, UD-Q4_K_XL). El tamaño total del repositorio es de aproximadamente 137 GB.

El dato de parámetros totales reportado en safetensors (2.667.471.400) no es representativo del conjunto: corresponde a un único componente y no al repositorio completo, que mezcla modelos desde 272 M hasta 35 B de parámetros. El valor práctico de esta colección es servir como espejo de pesos ya cuantizados para despliegue en local, no como un modelo entrenado por el autor.

No hay información sobre licencia, idiomas, pipeline ni model card técnica detallada más allá del listado de archivos. Cualquier uso en producción requiere verificar la licencia del modelo original subyacente de cada archivo GGUF antes de redistribuirlo o integrarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (contenedor de múltiples modelos de terceros) |
| Parámetros totales | no disponible para el conjunto; 2.667.471.400 reportado en safetensors (no representativo del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo subyacente de cada archivo) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0, Q4_K, UD-Q4_K_XL, BF16, F16, mmproj-BF16, mmproj-Q8_0 |
| Idiomas soportados | no disponible (depende del modelo subyacente) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con archivos mmproj separados para modelos multimodales) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios: es una colección de conversiones a GGUF de modelos ya existentes. Entre los modelos incluidos figuran EXAONE 3.5 (2.4B y 7.8B Instruct) y EXAONE 4.0 (1.2B BF16), Qwen3-Coder-30B-A3B-Instruct, Qwen3.5-4B y Qwen3.6-35B-A3B (estos dos últimos con archivos mmproj para visión), Gemma 3 4B IT, Gemma 4 12B IT QAT y Gemma 4 26B A4B, Phi-4-mini-Instruct, HyperCLOVAX-SEED-Vision-Instruct-3B, PaddleOCR-VL-1.6, m2m100-418M, llama-3.2-Korean-Bllossom-3B y kanana-1.5-2.1b-base, entre otros.

La innovación técnica del repositorio es la cuantización y el empaquetado: se ofrecen variantes Q4_K_M y Q5_K_M para modelos pequeños, UD-Q4_K_XL (Unsloth Dynamic) para los Qwen grandes, y archivos `mmproj` separados en BF16 o Q8_0 para los modelos que incorporan proyector visual. No se documentan tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, ya que eso corresponde a cada modelo original.

## Capacidades

- Generación de texto conversacional en los modelos tipo instruct incluidos (EXAONE, Qwen, Gemma, Phi).
- Generación de código en los archivos Qwen3-Coder-30B-A3B y qwen2.5-coder-3b.
- Razonamiento y matemáticas en los modelos Qwen3.5/3.6 y Gemma 4.
- Capacidades de visión en los archivos con `mmproj` (Qwen3.5-4B, Qwen3.6-35B-A3B, Gemma 4 12B/26B, HyperCLOVAX-SEED-Vision, PaddleOCR-VL).
- OCR y extracción de documentos con PaddleOCR-VL-1.6.
- Traducción con m2m100-418M y los modelos translategemma (4B y 12B).
- Soporte específico de coreano en los archivos `ko`, `koen`, `Korean-Bllossom` y `kanana`.
- Compatibilidad con endpoints OpenAI-like a través de llama.cpp y LM Studio.
- Tool calling y agentes: no disponible de forma explícita; depende del modelo subyacente.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU dedicada: los archivos Q4_K_M de 1-3 GB (EXAONE 1.2B, Phi-4-mini, Gemma 3 4B, Qwen2.5-Coder-3B) permiten ejecutar asistentes conversacionales en CPU con llama.cpp.
- OCR y digitalización de documentos: PaddleOCR-VL-1.6 (893 MB más mmproj de 841 MB) sirve para pipelines de extracción de texto en imágenes y PDF escaneados.
- Traducción automática en local: m2m100-418M (272 MB) y translategemma-4b/12b ofrecen traducción multilingüe sin dependencia de API externa.
- Generación de código asistida: Qwen3-Coder-30B-A3B en UD-Q4_K_XL (17 GB) es adecuado para autocompletado y refactorización en entornos con una GPU de 24 GB.
- Procesamiento multimodal de documentos: Gemma 4 26B A4B con mmproj BF16 permite responder preguntas sobre imágenes y capturas en flujos de atención al cliente.
- Asistentes en coreano: los archivos EXAONE ko, llama-3.2-Korean-Bllossom-3B y kanana-1.5-2.1b cubren casos de atención y generación en ese idioma.
- Prototipado rápido con LM Studio: la variedad de tamaños y cuantizaciones permite comparar modelos en la misma máquina sin reconvertir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1 GB para m2m100-418M Q4_K hasta ~21 GB para Qwen3.6-35B-A3B UD-Q4_K_XL; los archivos de 7-12B Q4_K_M rondan 5-7 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para modelos de hasta 12B en Q4; RTX 4090 24 GB o A100 40 GB para los 26B-35B en Q4_K_XL.
- Cabe en GPU de consumo: sí, la mayoría de archivos Q4_K_M de hasta 12B; los de 26B-35B requieren 24 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (importando el GGUF), servidores compatibles con endpoints OpenAI.
- Latencia y throughput: no disponibles; dependen del modelo subyacente y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ByoungChull/gguf (colección) | múltiples (272 M - 35 B) | no disponible | no disponible | GGUF | Hugging Face |
| TheBloke (colección GGUF histórica) | múltiples | según modelo | según modelo | GGUF | Hugging Face |
| unsloth (colección GGUF dinámica) | múltiples | según modelo | según modelo | GGUF | Hugging Face |
| bartowski (colección GGUF) | múltiples | según modelo | según modelo | GGUF | Hugging Face |

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor: los sesgos y limitaciones son los de cada modelo subyacente, no documentados aquí.
- Riesgo de alucinación: inherente a los modelos de lenguaje incluidos, sin evaluación publicada en este repo.
- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia de cada modelo original (EXAONE, Qwen, Gemma, Phi, etc. tienen términos distintos).
- Idiomas: no hay declaración global; el soporte depende del archivo concreto.
- Contexto: no se especifica por archivo; hay que consultar la model card del modelo original.
- El dato de parámetros en safetensors (2.667.471.400) no representa el conjunto y puede inducir a error.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni garantía de integridad de los pesos.
- Tamaño del repo (137 GB) implica descargas parciales obligatorias; no conviene clonar completo sin filtrar archivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ByoungChull/gguf
