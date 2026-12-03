# mradermacher/OCC-4B-GGUF

## Resumen

OCC-4B es un modelo de lenguaje de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) desarrollado por occ-ai, distribuido originalmente en Hugging Face y cuantizado a formato GGUF por mradermacher. La ficha que nos ocupa corresponde al repositorio de cuantizaciones estáticas de mradermacher (OCC-4B-GGUF), que ofrece el modelo base en múltiples niveles de compresión para su uso con llama.cpp y herramientas compatibles. El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La información disponible sobre el modelo base original es muy limitada: la model card del repositorio cuantizado no incluye detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. Los metadatos indican que el modelo es de tipo conversacional, está etiquetado para inglés y que dispone de un complemento multimodal (mmproj) en el repositorio GGUF, lo que sugiere capacidades de visión, aunque no se especifica su alcance.

La relevancia de esta ficha reside en que permite a desarrolladores evaluar rápidamente la disponibilidad de cuantizaciones listas para usar en entornos con recursos limitados. El rango de cuantizaciones va desde 2,1 GB (Q2_K) hasta 8,8 GB (f16), lo que permite desplegar el modelo en GPUs de consumo con 4-8 GB de VRAM. No obstante, la ausencia de datos técnicos del modelo base obliga a marcar numerosos campos como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.326.350.848 (≈4,3 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, además de mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original presumiblemente en safetensors, no confirmado en la información disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base occ-ai/OCC-4B en los datos proporcionados. Los metadatos de Hugging Face lo etiquetan como "transformers", lo que indica compatibilidad con la librería, pero no confirman si se trata de un transformer denso, un modelo híbrido o una arquitectura con atención lineal. El recuento de parámetros (4,3 mil millones) es el único dato estructural concreto disponible.

Tampoco se han publicado en la información disponible detalles sobre el corpus de entrenamiento (número de tokens, composición del dataset), el proceso de alineación (RLHF, DPO u otros) ni innovaciones técnicas como decodificación especulativa o modos de razonamiento. La presencia de archivos mmproj en el repositorio GGUF sugiere que el modelo incorpora un codificador visual, pero no se especifica qué arquitectura de visión utiliza ni cómo se integra con el decodificador de texto. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" en Hugging Face, lo que indica que está ajustado para mantener diálogos multi-turno.
- Procesamiento multimodal: la presencia de archivos mmproj (Q8_0 y f16) en el repositorio GGUF indica soporte para entrada de imágenes, aunque no se detalla la resolución, el tipo de tareas visuales ni la calidad esperada.
- Idiomas: soporte declarado únicamente para inglés; no se indica cobertura multilingüe.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en local para entornos con GPU de consumo: con cuantizaciones Q4_K_M (2,9 GB) el modelo cabe en GPUs de 6-8 GB de VRAM, lo que permite desplegar un chatbot conversacional en inglés sin depender de servicios en la nube.
- Procesamiento de documentos con imágenes en estaciones de trabajo: el componente mmproj permite pasar imágenes junto al texto, útil para tareas de descripción o extracción de información visual en flujos internos, siempre que se valide la calidad del modelo base.
- Prototipado rápido de aplicaciones de IA generativa: al estar disponible en GGUF, se puede integrar con llama.cpp u Ollama en pocos minutos, lo que acelera la validación de ideas antes de invertir en modelos mayores.
- Inferencia en dispositivos de borde (edge computing): la cuantización Q2_K (2,1 GB) permite ejecutar el modelo en hardware con recursos muy limitados, como mini-PCs o sistemas embebidos con 4 GB de RAM, para tareas de generación de texto simple.
- Experimentación académica con modelos pequeños: investigadores que necesiten un modelo de ~4B parámetros con licencia permisiva para estudiar comportamiento conversacional o evaluación de cuantizaciones pueden usar este repositorio como base.
- Generación de texto en pipelines por lotes: con Q8_0 (4,7 GB) o f16 (8,8 GB) se puede ejecutar inferencia de mayor fidelidad en GPUs de 12-16 GB para tareas de resumen o clasificación de textos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_M: ~2,5 GB
  - IQ4_XS: ~2,7 GB
  - Q4_K_M: ~2,9 GB
  - Q5_K_M: ~3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - Componente mmproj adicional: ~0,5 GB (Q8_0) o ~0,8 GB (f16)
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4; para f16 se recomienda 12 GB o más.
- ¿Cabe en GPU de consumo? Sí. Las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 4-6 GB (GTX 1650, RTX 3050, RTX 4060). Q8_0 requiere ~6-8 GB (RTX 3060, RTX 4060 Ti). f16 requiere ~10-12 GB (RTX 3080, RTX 4070).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para el componente multimodal se requiere un runtime con soporte mmproj (llama.cpp con soporte de visión).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF disponible |
|---|---|---|---|---|
| OCC-4B (este) | 4,3B | no disponible | Apache 2.0 | Sí (mradermacher) |
| Qwen2.5-3B | 3,1B | 32K (típico) | Apache 2.0 | Sí (múltiples repositorios) |
| Llama-3.2-3B | 3,2B | 128K (típico) | Llama 3.2 Community License | Sí |
| Phi-3.5-mini | 3,8B | 128K (típico) | MIT | Sí |

Nota: los datos de contexto y licencia de los modelos comparables son de conocimiento general; no se han verificado contra fuentes en esta sesión. No se dispone de benchmarks del OCC-4B para comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia de documentación técnica: la model card del repositorio cuantizado no incluye información sobre arquitectura, entrenamiento, contexto ni alineación, lo que dificulta evaluar su idoneidad para producción.
- Idiomas: solo se declara soporte para inglés; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación de seguridad publicada, se desconoce la tasa de alucinación y el comportamiento en dominios especializados.
- Sesgos: no documentados. Al no conocer la composición del dataset de entrenamiento, no se pueden evaluar sesgos de género, raza u otros.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero se recomienda verificar el archivo LICENSE del modelo base original (enlace en la model card) por si hubiera condiciones adicionales.
- Componente multimodal: la calidad y el alcance del soporte de visión no están documentados; no se debe asumir un rendimiento equiparable a modelos multimodales dedicados.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones extensas.
- Repositorio con 0 likes y 847 descargas: la adopción es muy baja, lo que reduce la probabilidad de encontrar soporte comunitario o soluciones a problemas conocidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OCC-4B-GGUF
- Modelo base original: https://huggingface.co/occ-ai/OCC-4B
- Licencia del modelo base: https://huggingface.co/occ-ai/OCC-4B/blob/main/LICENSE
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/OCC-4B-i1-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#OCC-4B-GGUF
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
