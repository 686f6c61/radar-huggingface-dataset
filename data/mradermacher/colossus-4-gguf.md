# mradermacher/Colossus-4-GGUF

## Resumen

Colossus-4 es un modelo multimodal y orientado a código desarrollado por KSTRLAI, publicado bajo licencia Apache 2.0. Esta ficha corresponde a la versión cuantizada en formato GGUF que mantiene el usuario mradermacher en Hugging Face, pensada para facilitar su despliegue en entornos locales mediante llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 4.326 millones de parámetros (4,33 B) según los metadatos del Hub, lo que lo sitúa en la gama de modelos pequeños-medianos aptos para GPU de consumo.

La relevancia de esta versión radica en la disponibilidad de cuantizaciones estáticas que van desde Q2_K (2,1 GB) hasta f16 (8,8 GB), además de dos suplementos multimodales (mmproj) en Q8_0 y f16 que habilitan el procesamiento de visión. Esto permite ejecutar un modelo multimodal en hardware modesto, algo poco habitual en modelos de esta categoría.

La información pública disponible es limitada: la model card se centra en los detalles de cuantización y no incluye datos sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks. Por tanto, varios apartados de esta ficha indican explícitamente "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal según etiquetas del Hub) |
| Parámetros totales | 4.326.350.848 (≈4,33 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base KSTRLAI/Colossus-4. Las etiquetas del Hub indican que es un modelo multimodal (probablemente con codificador visual y proyector, dado que la versión GGUF incluye ficheros `mmproj` separados) y orientado a código, con capacidad conversacional. Los metadatos de parámetros (4,33 B) sugieren un transformer denso de tamaño moderado, aunque no se confirma si emplea técnicas como MoE, atención lineal o decodificación especulativa.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La cuantización realizada por mradermacher es de tipo estático (convert_type: hf, quantize_version: 2) y no incluye, según la model card, cuantizaciones ponderadas/imatrix en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Generación y asistencia en código (etiqueta `code`).
- Procesamiento multimodal: la presencia de ficheros `mmproj` (Q8_0 y f16) indica soporte de entrada de imágenes junto con texto.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integración con APIs de inferencia estándar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo gracias a las cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB), ofreciendo autocompletado y explicación de código sin depender de la nube.
- Análisis de capturas de pantalla y diagramas: con los suplementos mmproj, el modelo puede recibir imágenes (por ejemplo, capturas de errores o diagramas de arquitectura) y responder preguntas sobre ellas en un flujo de depuración.
- Prototipado de aplicaciones multimodales: al ser un modelo de 4,33 B con licencia Apache 2.0, es adecuado para integrar en prototipos de asistentes que combinen texto e imagen sin costes de licencia.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (2,1 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, útil para pruebas y demos.
- Integración en pipelines de CI/CD para revisión de código: mediante endpoints compatibles, puede conectarse a servidores de inferencia (por ejemplo, llama.cpp server) y realizar tareas de resumen o detección de errores en diffs.
- Educación y experimentación: investigadores pueden estudiar el comportamiento de un modelo multimodal pequeño cuantizado en distintos niveles de precisión (de Q2_K a f16) para analizar la degradación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ≈2,1 GB de pesos; con overhead de contexto, aproximadamente 2,5-3 GB.
  - Q4_K_M: ≈2,9 GB de pesos; aproximadamente 3,5-4 GB con contexto.
  - Q8_0: ≈4,7 GB de pesos; aproximadamente 5,5-6 GB con contexto.
  - f16: ≈8,8 GB de pesos; aproximadamente 10 GB con contexto.
  - Añadir ≈0,5-0,8 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para versiones de mayor precisión. Las cuantizaciones Q2_K y Q3 pueden ejecutarse en CPU con RAM suficiente.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama.cpp server); la etiqueta `endpoints_compatible` sugiere compatibilidad con APIs estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia cualitativa, modelos multimodales pequeños de tamaño similar (en el rango de 3-5 B) incluyen variantes de Qwen2-VL o Phi-3.5-vision, pero no se dispone de datos verificados en la información proporcionada para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Colossus-4 (GGUF) | ≈4,33 B | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en inglés, puede presentar sesgos lingüísticos y culturales propios de ese idioma.
- Riesgo de alucinación: no se han publicado evaluaciones; en modelos de 4 B el riesgo de alucinación en tareas factuales es generalmente elevado.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; no se conoce la longitud de contexto máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el reconocimiento al modelo base KSTRLAI/Colossus-4.
- Caveats para producción: la model card no documenta la arquitectura, el contexto ni los datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción. Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior. Los ficheros mmproj son necesarios para el modo multimodal y deben descargarse por separado. No hay cuantizaciones imatrix/ponderadas disponibles en el momento de la publicación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Colossus-4-GGUF
- Modelo base: https://huggingface.co/KSTRLAI/Colossus-4
- Página de descargas del cuantizador: https://hf.tst.eu/model#Colossus-4-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización (mradermacher): https://huggingface.co/mradermacher/model_requests
