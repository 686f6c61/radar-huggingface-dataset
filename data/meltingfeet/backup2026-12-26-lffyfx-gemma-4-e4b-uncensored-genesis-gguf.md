# meltingfeet/Backup2026-12-26-LffyFx-Gemma-4-E4B-Uncensored-Genesis-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de un ajuste fino del modelo google/gemma-4-e4b-it, alojado por el usuario meltingfeet bajo la denominacion "Gemma-4-E4B-Uncensored-Genesis". El modelo deriva de la familia Gemma 4 en su variante E4B, con arquitectura multimodal que acepta imagen, texto y audio como entrada (pipeline image-text-to-text) e incorpora las etiquetas think mencionadas en la model card.

Se trata de una version "uncensored", lo que implica que el ajuste elimina o relaja los filtros de seguridad del modelo base, algo relevante para evaluar riesgos antes de cualquier uso en produccion. El repositorio se publico el 26 de diciembre de 2026 y tiene cero descargas y cero likes, por lo que su provenance y calidad de cuantizacion no estan contrastados por terceros.

La relevancia practica es limitada por ahora: el acceso esta restringido (gated), la licencia Gemma impone obligaciones especificas y el numero de parametros reportado (7,518,069,290) sugiere una discrepancia con el nombre "E4B" del ajuste, probablemente porque los metadatos corresponden al checkpoint heredado del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-e4b-it; multimodal image-text-to-text) |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub; posible herencia del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante "Genesis", con imatrix segun metadatos) |
| Idiomas soportados | en, multilingual |
| Licencia | gemma |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de la model card detallada. Los metadatos indican que el modelo deriva de google/gemma-4-e4b-it, un modelo multimodal de la familia Gemma 4 de Google, con capacidad de entrada de imagen, texto y audio (pipeline image-text-to-text) y soporte de razonamiento mediante etiquetas think.

El ajuste "Uncensored" procede de un fine-tuning no documentado sobre el checkpoint instruct de Google; no se publican datos sobre composicion del dataset, tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF/DPO. El tag imatrix indica que las cuantizaciones se generaron con un calibration set de importancia por matrices para reducir perdida de calidad en baja precision. No hay informacion verificable sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue.
- Procesamiento de imagenes y texto en un mismo prompt (image-text-to-text).
- Entrada de audio segun los tags del repositorio.
- Modo de razonamiento con etiquetas think.
- Capacidad de ajuste para reducir rechazos (comportamiento "uncensored").
- Tool calling / function calling: no disponible en la informacion.
- Agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Clasificacion y descripcion de imagenes en pipelines internos: el pipeline image-text-to-text permite etiquetar conjuntos visuales y generar descripciones automatizadas, aunque el ajuste uncensored desaconseja su uso sobre contenido de dominio publico.
- Analisis de conversaciones con entrada de audio: el soporte multimodal permite transcribir o resumir contenido audiovisual en entornos controlados.
- Investigacion sobre comportamientos de refusals y filtros de seguridad: util para estudios de alineacion comparando el modelo base con el ajuste.
- Generacion de texto creativo sin restricciones editoriales en entornos internos con revision humana posterior.
- Prototipado de asistentes conversacionales multilingues en local con llama.cpp u Ollama gracias al formato GGUF.
- Evaluacion de cuantizaciones GGUF con imatrix: el repositorio sirve para medir la degradacion de calidad a distintos niveles de cuantizacion sobre un checkpoint multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 7,5 mm de parametros, las cuantizaciones GGUF Q4 rondarian 4-5 GB y Q8 unos 8 GB, valores estimados por tamano y no verificados.
- GPU recomendadas: no disponibles para este ajuste; el base Gemma 4 E4B esta disenado para inferencia permitida en GPUs consumer.
- Cabe en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) si se usa cuantizacion 4-8 bits, segun el tamano estimado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y vLLM (via GGUF no soportado nativamente); el tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meltingfeet/Gemma-4-E4B-Uncensored-Genesis-GGUF | 7,5 mm (metadatos) | no disponible | gemma | gated |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | gemma | disponible en Hugging Face |
| Otros ajustes uncensored de Gemma 4 (p. ej. community GGUF) | no disponible | no disponible | gemma | no verificado |

## Limitaciones y advertencias

- Al ser un ajuste "uncensored", puede generar contenido sensible, ofensivo o inseguro sin filtros; no apto para aplicaciones publicas sin moderacion posterior.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados.
- El acceso esta restringido (gated); requiere aceptar condiciones en Hugging Face.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de produccion.
- Los metadatos de parametros (7,5 mm) entran en conflicto con el sufijo E4B del ajuste; hay incertidumbre sobre el checkpoint exacto exportado.
- Cero descargas y likes: sin evidencia de uso o validacion de la comunidad.
- Idiomas: el tag multilingual sin especificacion limita la fiabilidad esperada en idiomas distintos del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-26-LffyFx-Gemma-4-E4B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Referencia arXiv citada en tags: arxiv:2605.29843 (no verificada)
