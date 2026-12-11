# aybarsayan/Aybars-Bilge-27B-Translate-GGUF

## Resumen

Aybars-Bilge-27B-Translate-GGUF es una conversión no oficial a formato GGUF del modelo de traducción BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM (Turquía) sobre la base de Google Gemma 3. El modelo original está especializado en traducción bidireccional entre turco (tr) e inglés (en) y se distribuye aquí en dos cuantizaciones listas para usar con llama.cpp y herramientas compatibles. La conversión la firma el usuario independiente aybarsayan y no cuenta con el respaldo, aprobación ni soporte de TÜBİTAK, BİLGEM ni Google.

El interés de esta ficha radica en que permite ejecutar un modelo de traducción de aproximadamente 27 mil millones de parámetros en hardware de consumo o en servidores modestos, gracias a la cuantización Q4_K_M (16,6 GB, cabe en una GPU de 24 GB) y Q8_0 (28,7 GB). Al estar basado en Gemma 3, hereda su tokenizador y su plantilla de chat, lo que facilita la integración con el ecosistema llama.cpp sin necesidad de parches.

Se trata de un modelo puramente de traducción, no de propósito general: la model card recomienda decodificación greedy (temperatura 0) y un prompt específico. La relevancia actual está en ofrecer una alternativa local y cuantizada para pipelines de traducción EN↔TR, un par de idiomas con menor cobertura en modelos abiertos que el inglés o el español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3; detalles del original no disponibles en la información proporcionada) |
| Parámetros totales | Aproximadamente 27B (según el nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantización | Q8_0 (8 bits) y Q4_K_M (4 bits) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Gemma Terms of Use + TÜBİTAK Bilge Additional Terms (license: other) |
| Formato de pesos | GGUF (safetensors bf16 en el modelo original) |

## Arquitectura y entrenamiento

El modelo original, Bilge-gemma3-27b-translate, se construye sobre Google Gemma 3, por lo que emplea una arquitectura transformer con el tokenizador de Gemma 3. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; esa información correspondería a la model card del modelo base y no está incluida en la documentación proporcionada.

La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp (build 13043, commit `6606b17dd`) a partir de los safetensors bf16 descargados el 11 de diciembre de 2026, y posteriormente se cuantizó con `llama-quantize`. Solo se convirtió el modelo de texto. No se aplicó fine-tuning ni ninguna otra modificación sobre los pesos: únicamente cambio de formato y cuantización. La plantilla de chat en formato Gemma 3 está incrustada en el propio archivo GGUF.

## Capacidades

- Traducción bidireccional inglés ↔ turco mediante un prompt explícito ("Translate the following segment into Turkish/English, without additional explanation").
- Generación de texto condicionada por la plantilla de chat de Gemma 3.
- Funcionamiento con llama.cpp estándar sin parches, incluido `llama-server` con API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de decodificación greedy (temperatura 0) recomendada para maximizar la fidelidad de la traducción.
- Manejo de expresiones idiomáticas y lenguaje coloquial (la sanity check incluye modismos como "Break a leg" y "ipin ucu kaçmak").
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Traducción de cadenas de interfaz de producto (UI): la sanity check del autor incluyó cadenas de UI de producto, lo que indica que el modelo está pensado para localización de software entre EN y TR con salidas limpias y sin explicaciones adicionales.
- Localización de correos electrónicos y comunicaciones corporativas: el prompt sin explicación adicional y la temperatura 0 producen traducciones directas adecuadas para borradores de e-mails EN↔TR.
- Traducción de reseñas y contenido generado por usuarios: el modelo maneja lenguaje coloquial e idiomático, útil para moderación o análisis de opiniones en turco.
- Servicio de traducción autoalojado: con `llama-server` se expone un endpoint compatible con OpenAI que puede integrarse en aplicaciones internas sin depender de APIs externas.
- Procesamiento por lotes en pipelines de datos: la cuantización Q4_K_M (16,6 GB) permite ejecutar el modelo en una GPU de 24 GB y traducir corpus EN↔TR de forma local.
- Traducción asistida en entornos con requisitos de privacidad: al ejecutarse en hardware propio, los textos no salen de la infraestructura del usuario, lo que encaja en sectores con datos sensibles.
- Prototipado e investigación en traducción automática: sirve como base cuantizada para experimentos con llama.cpp y comparación de cuantizaciones (Q4_K_M frente a Q8_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es una sanity check funcional: el archivo Q8_0 se ejecutó en llama.cpp sobre 60 frases EN↔TR de un conjunto de prueba propio (cadenas de UI, correos, reseñas e idiomas) y produjo 0 salidas vacías o corruptas. El autor indica explícitamente que esta prueba no constituye un benchmark de calidad y remite a la model card del modelo original para resultados de calidad.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 16,6 GB y está pensado para caber en una GPU de 24 GB; Q8_0 ocupa 28,7 GB y requiere más de 24 GB de VRAM o descarga parcial a CPU.
- GPU recomendadas: para Q4_K_M, tarjetas de 24 GB como RTX 3090, RTX 4090 o A10G; para Q8_0, A100 40 GB, H100 o configuraciones multi-GPU.
- GPU de consumo: sí, Q4_K_M cabe en RTX 3090/4090 (24 GB); en tarjetas de 16 GB o menos sería necesario descargar capas a CPU (`-ngl` parcial).
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), y por extensión herramientas compatibles con GGUF como Ollama o LM Studio (no verificadas explícitamente en la model card).
- Ejemplo de arranque documentado: `llama-server -m Aybars-Bilge-27B-Translate-Q4_K_M.gguf -ngl 99 -c 8192 --jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Aybars-Bilge-27B-Translate-GGUF | ~27B | No disponible | tr, en | Gemma Terms + Bilge Additional Terms | GGUF |
| BILGEM-AI/Bilge-gemma3-27b-translate (original) | ~27B | No disponible | tr, en | Gemma Terms + Bilge Additional Terms | safetensors bf16 |
| Gemma 3 (base de Google) | Variable según variante | No disponible en la información | Multilingüe | Gemma Terms of Use | safetensors, GGUF |

La comparativa con otros modelos de traducción EN↔TR de tamaño similar no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato (GGUF cuantizado frente a safetensors bf16) y el hecho de que esta conversión es no oficial.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, aprobada, probada, certificada ni soportada por TÜBİTAK, TÜBİTAK BİLGEM ni Google.
- Licencia restrictiva: se aplican las Gemma Terms of Use (incluida la sección 3.2 y la Gemma Prohibited Use Policy) y las restricciones de uso aceptable de la sección 3 de los TÜBİTAK Bilge Additional Terms; cualquier redistribución debe transmitir estas restricciones a los destinatarios.
- Solo cubre turco e inglés; no está pensado para otros pares de idiomas.
- Es un modelo de traducción, no de propósito general: el prompt y la temperatura 0 son parte del uso previsto, y desviarse de ellos puede degradar la calidad.
- La sanity check de 60 frases no es una evaluación de calidad; no hay benchmarks publicados en esta ficha.
- Riesgo de alucinación y de sesgos: no documentado en la información proporcionada, pero aplicable a cualquier modelo derivado de Gemma 3.
- Solo se convirtió el modelo de texto; no se incluyen componentes multimodales aunque el modelo base pudiera tenerlos.
- Los archivos GGUF dependen de la build de llama.cpp empleada en la conversión; versiones muy antiguas podrían no cargarlos correctamente.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/aybarsayan/Aybars-Bilge-27B-Translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- llama.cpp: https://github.com/ggml-org/llama.cpp
