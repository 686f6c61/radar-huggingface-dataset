# mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-GGUF es una colección de cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B-OBLITERATED, publicada por el usuario mradermacher. El modelo original, alojado en el repositorio OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED, es una variante "abliterated" (sin censura) de Muse-Glimmer 1.5 de 30B, orientada a razonamiento y vision-lenguaje, con etiquetas que indican su uso en red-teaming e investigación de seguridad de IA.

El repositorio proporciona cuantizaciones estáticas en formato GGUF (desde Q2_K hasta Q8_0, además de variantes IQ4_XS y ficheros mmproj para el componente multimodal), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. Con 27.854.794.240 parámetros en los metadatos del Hub, el modelo completo en precisión f16 ocupa aproximadamente 55 GB, mientras que las cuantizaciones Q4_K_M reducen el peso a unos 17 GB.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 30B con capacidades de visión y razonamiento en equipos locales, aunque con las advertencias importantes derivadas de su naturaleza "abliterated" y de la ausencia de datos publicados de benchmarks y contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican vision-language y reasoning) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 en la documentación proporcionada. Las etiquetas del repositorio indican que se trata de un modelo de razonamiento y vision-lenguaje, con soporte multimodal confirmado por la presencia de ficheros mmproj (proyección multimodal) en las cuantizaciones. El nombre "30B" y el recuento de parámetros del Hub (~27,85B) sugieren un transformer denso de aproximadamente 30B parámetros, aunque no se confirma explícitamente.

El modelo base ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo o censura), según indican las etiquetas "abliterated", "uncensored" y "obliterated". No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (etiqueta "reasoning"), presumiblemente con modo de pensamiento extendido, aunque no se detalla en la documentación.
- Capacidades vision-lenguaje: el modelo puede procesar imágenes junto con texto, según los ficheros mmproj incluidos.
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para reducir rechazos ante solicitudes sensibles.
- Uso orientado a red-teaming e investigación de seguridad de IA, según las etiquetas.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües limitadas al inglés según el campo language.

## Casos de uso

- Investigación de seguridad de IA y red-teaming: el modelo, al estar "abliterated", permite estudiar respuestas sin filtros de seguridad y evaluar comportamientos en escenarios adversarios, útil para equipos de alineación y evaluación de riesgos.
- Análisis de imágenes en local: gracias al componente mmproj, se puede desplegar en llama.cpp para tareas de descripción de imágenes, extracción de información visual o respuesta a preguntas sobre capturas, sin depender de APIs externas.
- Asistente conversacional sin restricciones en entornos de desarrollo: para prototipos donde se necesita un modelo que no rechace consultas sobre temas sensibles (seguridad, análisis de malware, contenido para adultos), con la advertencia de que requiere supervisión humana.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas, lo que permite a investigadores medir el impacto de la cuantización en calidad (perplejidad) y rendimiento en un modelo de ~28B con visión.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (~17 GB) cabe en una RTX 4090 de 24 GB, permitiendo inferencia local de un modelo de 30B con capacidades multimodales.
- Generación de datos sintéticos para entrenamiento: el modelo puede producir textos e interpretaciones de imágenes en inglés que sirvan como datos de aumento para otros pipelines, aunque sin garantías de calidad por la falta de benchmarks.
- Experimentos de razonamiento en inglés: para tareas de análisis y resolución de problemas donde se acepte que el modelo solo opera en inglés y sin métricas publicadas de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K (~10,8 GB): cabe en GPU de 12 GB.
  - Q3_K_M (~13,8 GB): requiere ~16 GB.
  - Q4_K_S / Q4_K_M (~16,2-17,0 GB): requiere ~20-24 GB.
  - Q5_K_M (~19,9 GB): requiere ~24 GB.
  - Q6_K (~23,0 GB): requiere ~28 GB.
  - Q8_0 (~29,7 GB): requiere ~32 GB o más.
  - Componente multimodal mmproj: añade 2,2 GB (Q8_0) o 3,9 GB (f16).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q8_0 y f16; RTX 3090 (24 GB) equivalente a 4090 en VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 12-16 GB con Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el repositorio también menciona compatibilidad con endpoints (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-GGUF | ~27,85B | no disponible | apache-2.0 | GGUF | Variante abliterated con visión, solo inglés |
| Muse-Glimmer-1.5-30B-OBLITERATED (base) | ~27,85B | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Muse-Glimmer-1.5-30B (no abliterated) | ~27,85B | no disponible | no disponible | no disponible | No se proporciona información sobre la versión sin modificar |
| Otros modelos 30B GGUF (p. ej. Qwen2.5-32B) | ~32B | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas concretas; los datos de rendimiento y contexto de los modelos comparables no están en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated": se han eliminado o reducido los mecanismos de rechazo, lo que implica un mayor riesgo de generar contenido dañino, ofensivo o inseguro. No es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Soporte de idiomas limitado al inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Licencia apache-2.0 en el repositorio de cuantizaciones, pero la licencia del modelo base y las implicaciones de la modificación "abliterated" deben verificarse en el repositorio original OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED.
- El tamaño del repositorio (197,5 GB) implica descargas muy grandes si se quieren todas las cuantizaciones; conviene descargar solo la variante necesaria.
- No se documentan métricas de calidad por cuantización; las notas del autor ("lower quality", "fast, recommended") son orientativas y no sustituyen a una evaluación propia.
- Uso previsto para red-teaming e investigación de seguridad; su empleo en aplicaciones comerciales debe evaluarse con cautela por las implicaciones éticas y legales de un modelo sin censura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-OBLITERATED-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
