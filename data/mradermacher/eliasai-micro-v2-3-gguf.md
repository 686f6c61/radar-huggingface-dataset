# mradermacher/EliasAI-Micro-v2.3-GGUF

## Resumen

EliasAI-Micro-v2.3-GGUF es la versión cuantizada en formato GGUF del modelo EliasAI-Micro-v2.3, desarrollado originalmente por ETME-TECH y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje compacto de aproximadamente 1.006 millones de parámetros (1B), orientado a conversación y razonamiento en alemán, construido sobre una arquitectura derivada de la familia Qwen3.5 según las etiquetas del autor. Su reducido tamaño lo hace apto para inferencia en hardware de consumo.

El modelo resuelve el caso de uso de asistentes conversacionales y tareas de razonamiento en lengua alemana con un coste computacional muy bajo. La versión aquí documentada es una reedición comunitaria que ofrece múltiples niveles de cuantización (desde Q2_K hasta f16) para adaptarse a distintos presupuestos de memoria y requisitos de calidad, lo que facilita su despliegue en CPU, GPUs modestas y entornos embebidos mediante llama.cpp u Ollama.

La relevancia actual de esta ficha radica en que permite evaluar rápidamente un modelo pequeño y especializado en alemán con licencia Apache 2.0, sin necesidad de entrenar ni convertir pesos. No obstante, la información pública disponible es escasa: no se han publicado detalles sobre el dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, según etiquetas del autor) |
| Parámetros totales | 1.006.672.704 (≈1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es ETME-TECH/EliasAI-Micro-v2.3 y que las etiquetas del autor lo asocian a la familia Qwen3.5, lo que sugiere una arquitectura transformer decoder-only con atención estándar, aunque no se confirman detalles como el número de capas, dimensiones ocultas, cabezas de atención ni el uso de atención lineal o decodificación especulativa. El tamaño de 1.006 millones de parámetros es coherente con un modelo denso de escala 1B.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se detalla el proceso de cuantización más allá de las variantes estáticas ofrecidas por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), y se menciona que existen cuantizaciones con imatrix en un repositorio separado (EliasAI-Micro-v2.3-i1-GGUF).

## Capacidades

- Generación de texto conversacional en alemán, con orientación a diálogo multi-turno.
- Razonamiento (etiqueta "reasoning" del autor), presumiblemente con soporte de etiquetas think, aunque no se detalla su funcionamiento.
- Capacidades multilingües limitadas al alemán según la metadata (language: de).
- No se confirma soporte de tool calling ni function calling en la información disponible.
- No se confirma soporte de agentes ni razonamiento multi-paso más allá de la etiqueta genérica de razonamiento.
- No se confirman capacidades de visión, audio ni otras modalidades.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Asistente conversacional en alemán para atención al cliente: el modelo puede gestionar diálogos multi-turno en alemán con un coste de inferencia muy bajo, adecuado para respuestas frecuentes en entornos con recursos limitados.
- Despliegue en local para prototipado: gracias a sus cuantizaciones de 0,6 a 1,2 GB, permite probar un asistente en alemán en portátiles sin GPU dedicada mediante llama.cpp u Ollama.
- Generación de texto en aplicaciones de escritorio o móviles: el tamaño reducido y el formato GGUF facilitan la integración en apps offline que requieran respuestas en alemán.
- Filtrado y clasificación de texto en alemán: puede emplearse para tareas de etiquetado o resumen de documentos cortos en alemán en pipelines de bajo coste.
- Educación y tutores automáticos en alemán: un modelo 1B puede servir para ejercicios de práctica conversacional o corrección básica, siempre con supervisión humana por el riesgo de alucinación.
- Investigación en eficiencia de modelos: útil como baseline para estudiar el rendimiento de modelos 1B cuantizados frente a alternativas mayores en tareas de razonamiento en alemán.
- Entornos embebidos y edge computing: la variante Q4_K_M (0,8 GB) permite inferencia en dispositivos con poca memoria, aunque con calidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB según cuantización (Q2_K ≈0,6 GB, Q4_K_M ≈0,8 GB, Q8_0 ≈1,2 GB, f16 ≈2,1 GB).
- GPU recomendadas: cualquier GPU consumer con ≥2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (1B) se espera una latencia baja en GPU consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EliasAI-Micro-v2.3 (este) | ≈1B | no disponible | Alemán | Apache 2.0 | GGUF / safetensors |
| Qwen2.5-1.5B | 1,5B | 32K (típico en la familia) | Multilingüe | Apache 2.0 | safetensors / GGUF |
| Llama 3.2 1B | 1,2B | 128K (según model card oficial) | Multilingüe | Llama 3.2 Community License | safetensors / GGUF |
| Gemma 2 2B | 2,6B | 8K (según model card oficial) | Multilingüe | Gemma Terms of Use | safetensors / GGUF |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la información proporcionada; verifíquense en sus respectivas model cards. No se dispone de benchmarks del modelo EliasAI para una comparación cuantitativa.

## Limitaciones y advertencias

- Información pública muy escasa: no se detallan dataset, contexto, benchmarks ni proceso de alineación, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación elevado por su tamaño (1B) y por la falta de datos sobre alineación.
- Soporte limitado al alemán según la metadata; el rendimiento en otros idiomas, incluido el castellano, no está garantizado.
- Longitud de contexto desconocida: no se debe asumir una ventana amplia para documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor original no ofrece garantías ni documentación técnica detallada.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso real.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin validación previa.
- Al ser una cuantización comunitaria, la fidelidad respecto al modelo base depende del proceso de mradermacher; para máxima calidad, usar el modelo original en transformers.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EliasAI-Micro-v2.3-GGUF
- Modelo base: https://huggingface.co/ETME-TECH/EliasAI-Micro-v2.3
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/EliasAI-Micro-v2.3-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#EliasAI-Micro-v2.3-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
