# aybarsayan/Aybars-Bilge-27B-Translate-GGUF

## Resumen

Aybars-Bilge-27B-Translate-GGUF es una conversión no oficial a formato GGUF del modelo de traducción Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM (el centro de investigación y desarrollo de tecnologías de la información del consejo científico y tecnológico de Turquía). El modelo original se construye sobre Google Gemma 3 y está especializado en traducción bidireccional entre turco e inglés. Esta conversión, publicada por el usuario independiente aybarsayan, permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, sin necesidad de GPUs de datacenter.

El modelo cuenta con aproximadamente 27.000 millones de parámetros (27.009.346.304 según los metadatos del Hub) y está pensado exclusivamente para tareas de traducción, no como modelo generalista. La conversión incluye dos cuantizaciones: Q8_0 (28,7 GB) y Q4_K_M (16,6 GB), esta última diseñada para caber en GPUs de 24 GB de VRAM. El repositorio ocupa 45,3 GB en total.

La relevancia de esta ficha reside en que ofrece una vía práctica para desplegar un modelo de traducción turco-inglés de gran tamaño en entornos locales, algo poco habitual dada la escasez de modelos especializados de alta calidad para ese par de idiomas. No obstante, conviene subrayar que se trata de una conversión de terceros, no avalada ni soportada por TÜBİTAK BİLGEM ni por Google, y que la licencia impone restricciones de uso adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3; detalles de la arquitectura base no disponibles) |
| Parametros totales | 27.009.346.304 (~27B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (8 bit, 28,7 GB) y Q4_K_M (4 bit, 16,6 GB) |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | gemma-terms-of-use-and-bilge-additional-terms (Gemma Terms of Use + Gemma Prohibited Use Policy + TÜBİTAK Bilge Additional Terms) |
| Formato de pesos | GGUF (llama.cpp); el modelo base original está en safetensors bf16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Bilge-gemma3-27b-translate más allá de que deriva de Google Gemma 3, un transformer decoder-only. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico para traducción. El modelo base fue desarrollado por TÜBİTAK BİLGEM y está especializado en traducción turco-inglés.

En cuanto a esta conversión concreta, los pesos originales en bf16 safetensors (descargados el 11 de diciembre de 2026) se convirtieron con `convert_hf_to_gguf.py` de llama.cpp (build 13043, commit `6606b17dd`) y se cuantizaron con `llama-quantize`. Solo se convirtió el modelo de texto. No se realizó ningún fine-tuning ni modificación adicional de los pesos; la única alteración es el cambio de formato y la cuantización. El tokenizador es el de Gemma 3 y la plantilla de chat (formato Gemma 3) está embebida en el archivo GGUF.

## Capacidades

- Traducción bidireccional turco-inglés (EN→TR y TR→EN) mediante un prompt de instrucción explícito.
- Generación de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Traducción de cadenas de interfaz de producto, correos electrónicos, reseñas y expresiones idiomáticas (según el conjunto de prueba del autor de la conversión).
- Funciona con llama.cpp estándar sin necesidad de parches, y por tanto con herramientas compatibles como LM Studio u Ollama.
- Compatible con endpoints estilo OpenAI (`/v1/chat/completions`) a través de `llama-server`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidad multilingüe limitada a turco e inglés.

## Casos de uso

- Traducción de documentación técnica EN→TR: el modelo acepta párrafos completos con la instrucción "Translate the following segment into Turkish, without additional explanation" y devuelve solo la traducción, lo que facilita su integración en pipelines de localización automatizados.
- Localización de interfaces de producto: el autor de la conversión validó el modelo con cadenas de UI de producto, un escenario donde la coherencia terminológica y la brevedad de las salidas son críticas.
- Traducción de correos electrónicos y comunicaciones corporativas TR↔EN: con decodificación greedy (temperatura 0) el modelo produce salidas deterministas y estables, adecuadas para flujos de revisión humana posteriores.
- Traducción de reseñas y contenido generado por usuarios: el conjunto de prueba del autor incluye reseñas, lo que sugiere un rendimiento funcional en texto informal y coloquial.
- Traducción de expresiones idiomáticas y modismos: el modelo maneja modismos como "Break a leg!" → "Başarılar!", útil en subtitulado o adaptación de contenido cultural.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: la cuantización Q4_K_M (16,6 GB) permite ejecutar el modelo en una RTX 4090 o similar, sin depender de servicios en la nube, lo que resulta relevante para datos sensibles que no deben salir de la organización.
- Glosarios técnicos especializados: existe un dataset complementario (Makhendis-Bilge-Imalat-Ceviri-Seti) con 809 términos EN→TR de manufactura (defectos de moldeo por inyección, defectos de pintura, componentes de moldes) diseñado para este modelo, lo que permite construir flujos de traducción técnica con terminología controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la conversión realizó únicamente una comprobación funcional (sanity check): ejecutó el archivo Q8_0 en llama.cpp sobre 60 frases EN↔TR de su propio conjunto de prueba (cadenas de UI de producto, correos, reseñas e idiomas) y obtuvo 0 salidas vacías o corruptas. El propio autor advierte que esto no es un benchmark de calidad, sino solo una verificación de que la conversión funciona. Para resultados de calidad remite a la model card del modelo original.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere 28,7 GB (32 GB o más de VRAM, o descarga parcial a CPU); Q4_K_M requiere 16,6 GB y cabe en una GPU de 24 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB; para Q8_0, A100 40 GB, H100 o GPUs de 32 GB o más.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M en GPUs de 24 GB (RTX 3090, RTX 4090); la Q8_0 no cabe íntegra en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y cualquier herramienta compatible con GGUF. El ejemplo del autor usa `llama-server -m ... -ngl 99 -c 8192 --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría (traducción turco-inglés de ~27B). Se indica "no disponible". Como referencia contextual, el modelo base Bilge-gemma3-27b-translate (safetensors bf16) sería la alternativa directa en formato no cuantizado, pero no se dispone de sus métricas de rendimiento en esta información.

## Limitaciones y advertencias

- Conversión no oficial: no está creada, aprobada, probada, certificada ni soportada por TÜBİTAK, TÜBİTAK BİLGEM ni Google. El autor lo declara explícitamente.
- Especialización estrecha: el modelo está diseñado para traducción turco-inglés; no debe esperarse un comportamiento generalista ni capacidades de razonamiento, código o matemáticas.
- Idiomas limitados a tr y en; no se documenta soporte para otras lenguas.
- Riesgo de alucinación y de traducciones incorrectas no cuantificado: el sanity check del autor solo verifica que no hay salidas vacías o corruptas, no la calidad de las traducciones.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al derivar de Gemma 3 hereda los sesgos del modelo base, no evaluados aquí.
- Restricciones de licencia: se aplican la Sección 3.2 de los Gemma Terms of Use (incluida la Gemma Prohibited Use Policy) y las restricciones de uso aceptable de la Sección 3 de los TÜBİTAK Bilge Additional Terms. Cualquier redistribución debe transmitir estas restricciones a los destinatarios.
- Longitud de contexto no documentada: el ejemplo de despliegue usa 8192 tokens, pero no se confirma el máximo soportado.
- Marcas registradas: Gemma es una marca de Google LLC; el uso del nombre no implica endorsement.
- En producción, conviene validar la calidad de traducción con un conjunto propio antes de sustituir un sistema existente, dado que no hay benchmarks publicados.

## Enlaces

- Repositorio Hugging Face (esta conversión): https://huggingface.co/aybarsayan/Aybars-Bilge-27B-Translate-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset complementario de glosario EN→TR de manufactura: https://huggingface.co/datasets/makhendis/Makhendis-Bilge-Imalat-Ceviri-Seti
- Perfil del autor del dataset: https://huggingface.co/makhendis
- llama.cpp (herramienta de conversión y ejecución): no se proporciona URL en la información disponible; el proyecto es de código abierto en GitHub.
