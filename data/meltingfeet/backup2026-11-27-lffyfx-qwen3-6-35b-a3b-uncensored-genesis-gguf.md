# meltingfeet/Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una cuantización en formato GGUF de un modelo derivado de la familia Qwen 3.6, publicada por el usuario meltingfeet en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 34.660 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, según indica su nombre (35B-A3B). El modelo es multimodal, con pipeline image-text-to-text, e incorpora una variante "uncensored" que elimina los filtros de alineación del modelo original.

El modelo base es HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, una versión sin censura de un modelo Qwen 3.6 de 35B con 3B activos. Esta ficha corresponde a una copia de seguridad (backup) con cuantización GGUF generada mediante imatrix, lo que sugiere un proceso de cuantización optimizado para preservar la calidad en precisión reducida. El repositorio ocupa 58,4 GB y está bajo acceso restringido (gated), requiriendo aceptar condiciones en Hugging Face.

La relevancia de este modelo radica en su combinación de eficiencia MoE (solo 3B activos), capacidades multimodales y ausencia de censura, lo que lo hace atractivo para investigadores que necesitan un modelo sin restricciones de alineación para experimentación, aunque con las advertencias éticas y legales que ello conlleva. La licencia Apache 2.0 permite uso comercial, pero el acceso gated y la naturaleza uncensored limitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal |
| Parametros totales | 34.660.610.688 (≈34,7B) |
| Parametros activos | ≈3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantización con imatrix; niveles específicos no disponibles) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 58,4 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con aproximadamente 34,7B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación elevada. La componente multimodal (pipeline image-text-to-text) indica que procesa tanto texto como imágenes, probablemente mediante un encoder visual acoplado al transformer de lenguaje. El modelo base es una variante "uncensored" de Qwen 3.6, lo que implica que se ha realizado un proceso de fine-tuning o abliteration para eliminar los mecanismos de rechazo y alineación del modelo original.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en esta variante concreta. La cuantización GGUF con imatrix sugiere que se ha utilizado una matriz de importancia para preservar los pesos más relevantes durante la reducción de precisión, una técnica habitual para mantener la calidad en modelos MoE cuantizados. No se han publicado detalles sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y multilíngüe (inglés, chino y otros idiomas).
- Procesamiento multimodal image-text-to-text: interpretación de imágenes junto con texto.
- Razonamiento y generación de código, heredados de la familia Qwen 3.6.
- Capacidad de tool calling / function calling (presumiblemente heredada del modelo base Qwen, aunque no confirmada explícitamente).
- Soporte de agentes y razonamiento multi-paso (no confirmado en la información disponible).
- Modo "uncensored": ausencia de filtros de alineación, lo que permite generar contenido que el modelo original rechazaría.
- Capacidades multilingües limitadas a los idiomas declarados (en, zh, multilingual).

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de censura, comparando respuestas con la versión alineada para analizar sesgos y mecanismos de rechazo.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativas que aborden temas sensibles sin los bloqueos típicos de modelos alineados, útil en entornos controlados de creación literaria.
- Análisis de imágenes con descripción detallada: al ser image-text-to-text, puede emplearse para generar descripciones densas de imágenes en tareas de accesibilidad o catalogación, con la ventaja de no autocensurar descripciones.
- Experimentación con arquitecturas MoE: investigadores pueden estudiar el comportamiento de un MoE de 35B con 3B activos en tareas de razonamiento, evaluando el trade-off eficiencia/calidad.
- Desarrollo de asistentes conversacionales especializados: en dominios donde los filtros de alineación resultan contraproducentes (por ejemplo, simulación de personajes o roleplay), el modelo ofrece respuestas más naturales.
- Pruebas de robustez y red teaming: útil para generar ataques adversariales o prompts maliciosos en evaluaciones de seguridad de otros sistemas, al no rechazar instrucciones dañinas.
- Fine-tuning posterior: al estar en GGUF y con licencia Apache 2.0, puede servir como base para experimentos de cuantización o adaptación en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un MoE de 34,7B en GGUF, los requisitos dependen de la cuantización. Para Q4_K_M se estiman ~20-22 GB; para Q8_0 ~35-37 GB; para FP16 ~70 GB.
- GPU recomendadas: para cuantizaciones bajas (Q4), una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ser suficientes; para cuantizaciones medias-altas se recomienda A100 40GB/80GB o H100.
- Cabe en consumer GPU: sí, en cuantizaciones Q4 o inferiores en GPUs de 24 GB; en configuraciones con offloading a CPU puede ejecutarse en equipos con menos VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). Para vLLM o TGI se requeriría el formato original (safetensors), no disponible en este repo.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, la latencia por token debería ser comparable a un modelo denso de ~3B, aunque la carga completa de pesos en memoria condiciona el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Multimodal |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3.6-35B-A3B Uncensored Genesis GGUF) | 34,7B | ~3B | no disponible | Apache 2.0 | GGUF | Sí |
| Qwen3-30B-A3B (original) | 30B | 3B | 128K (típico) | Apache 2.0 | safetensors/GGUF | No (texto) |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors/GGUF | No |
| Llama 3.1 8B | 8B | 8B | 128K | Llama 3.1 | safetensors/GGUF | No |

La comparativa es aproximada: no se dispone de datos de contexto ni benchmarks para este modelo concreto. Frente a Qwen3-30B-A3B, este modelo añade multimodalidad y ausencia de censura, pero carece de información verificable sobre contexto y rendimiento. Frente a Mixtral 8x7B, ofrece menos parámetros activos (3B vs 12,9B) y multimodalidad, aunque con menor número de parámetros totales.

## Limitaciones y advertencias

- Modelo uncensored: no aplica filtros de alineación, por lo que puede generar contenido ofensivo, ilegal o dañino. No apto para producción sin supervisión.
- Riesgo de alucinación: inherente a los LLM, especialmente en un modelo sin alineación que puede inventar datos con mayor confianza.
- Sesgos conocidos: al derivar de Qwen, hereda sesgos de los datos de entrenamiento originales, agravados por la ausencia de ajuste por RLHF.
- Limitaciones de contexto e idioma: no se dispone de información sobre la ventana de contexto; los idiomas declarados son en, zh y multilingual, con cobertura incierta en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y la naturaleza uncensored pueden implicar responsabilidades legales según jurisdicción.
- Repositorio de backup: nombre y autor sugieren un artefacto no oficial, sin garantías de mantenimiento, documentación o soporte.
- Formato GGUF únicamente: no permite despliegue directo en vLLM o TGI sin convertir a safetensors, y la cuantización puede degradar la calidad frente al modelo original.
- Sin benchmarks publicados: imposible evaluar su rendimiento real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-11-27-Lffyfx-Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
