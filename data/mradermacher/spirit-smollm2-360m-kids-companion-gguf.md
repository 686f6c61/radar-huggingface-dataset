# mradermacher/Spirit-SmolLM2-360M-Kids-Companion-GGUF

## Resumen

Spirit-SmolLM2-360M-Kids-Companion es un modelo de lenguaje conversacional de 361.822.080 parámetros (aproximadamente 360M) afinado a partir de la familia SmolLM2 de Hugging Face, orientado a interacciones con niños y publicado bajo licencia Apache 2.0. El modelo original fue desarrollado por SohaibBazaz y esta ficha describe la versión cuantizada en formato GGUF generada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

La relevancia de esta variante reside en su tamaño reducido y en la disponibilidad de múltiples cuantizaciones (desde Q2_K hasta f16), lo que permite ejecutar el modelo en CPU, dispositivos de borde y GPUs de consumo con requisitos de memoria mínimos (desde 0,3 GB en Q2_K). El modelo está etiquetado como kids-companion y child-safety, e incorpora etapas de SFT y DPO según los tags de la model card, lo que sugiere un ajuste orientado a conversaciones seguras y apropiadas para menores.

El contexto, la composición exacta del dataset de entrenamiento y los detalles de la arquitectura interna no se detallan en la información proporcionada; se sabe que deriva de SmolLM2, un transformer decoder-only, pero los datos específicos de longitud de contexto y tokens de entrenamiento no están disponibles en la documentación consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2) |
| Parametros totales | 361.822.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base, SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion, es un ajuste de SmolLM2-360M, un transformer decoder-only de la familia SmolLM2 de Hugging Face. Los tags de la model card indican que se aplicaron etapas de SFT (supervised fine-tuning) y DPO (direct preference optimization) para alinear el comportamiento conversacional hacia interacciones seguras con niños. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de alineación.

La versión aquí descrita es una conversión estática a GGUF realizada por mradermacher, con cuantizaciones que van desde Q2_K (0,3 GB) hasta f16 (0,8 GB). La model card menciona que existen cuantizaciones con imatrix en un repositorio separado (Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos con niños.
- Ajuste específico para seguridad infantil (child-safety) mediante SFT y DPO según los tags.
- Despliegue en entornos de borde (edge-ai) y asistentes de voz (voice-assistant) según los tags.
- Compatibilidad con llama.cpp y ecosistema GGUF.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional infantil en dispositivos de borde: el tamaño de 360M y las cuantizaciones de 0,3-0,5 GB permiten ejecutarlo en Raspberry Pi, móviles o routers con llama.cpp, respondiendo a preguntas sencillas y manteniendo conversaciones guiadas.
- Juguetes interactivos y altavoces infantiles: integrado en firmware con llama.cpp, el modelo puede gestionar diálogos de voz de baja latencia en local sin enviar datos a la nube, lo que resulta adecuado por privacidad y por el ajuste child-safety.
- Prototipado de asistentes educativos: sirve como base para experimentar con diálogos de aprendizaje en inglés, con la ventaja de que su reducido tamaño permite iterar rápidamente en portátiles sin GPU.
- Filtrado y moderación de contenido en aplicaciones infantiles: el ajuste DPO hacia seguridad infantil puede emplearse como clasificador o generador de respuestas seguras en pipelines de moderación, aunque requiere validación adicional.
- Demos y pruebas de concepto de asistentes de voz: combinado con un motor STT/TTS ligero, el modelo puede alimentar prototipos de conversación por voz en inglés en entornos con recursos limitados.
- Investigación sobre alineación en modelos pequeños: permite estudiar el efecto de SFT y DPO en modelos de 360M y comparar comportamientos frente a SmolLM2 base en tareas de seguridad y conversación.
- Despliegue en CPU para servicios de bajo coste: con cuantizaciones Q4_K_M o Q5_K_M (0,4 GB) puede servirse en contenedores sin GPU para cargas conversacionales ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en Q2_K, 0,4 GB en Q4_K_M/Q5_K_M, 0,5 GB en Q6_K/Q8_0 y 0,8 GB en f16 (tamaños de archivo; la VRAM real añade overhead del runtime).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en GTX 1050, RTX 3050, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, y herramientas compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera alta velocidad en CPU y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spirit-SmolLM2-360M-Kids-Companion (este) | 361.822.080 | no disponible | apache-2.0 | GGUF / safetensors | Afinado para seguridad infantil con SFT y DPO |
| SmolLM2-360M (base) | ~360M | no disponible | apache-2.0 | safetensors | Modelo generalista de Hugging Face sin ajuste child-safety |
| Qwen2.5-0.5B | ~500M | no disponible | apache-2.0 | safetensors / GGUF | Alternativa generalista algo mayor, multilingüe |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un modelo de 360M, la calidad de razonamiento, coherencia en conversaciones largas y precisión factual son limitadas en comparación con modelos mayores; el riesgo de alucinación es elevado.
- El ajuste child-safety no sustituye una moderación externa: en producción con menores se recomienda supervisión humana y filtros adicionales.
- No se documentan sesgos específicos, pero al derivar de SmolLM2 puede heredar sesgos de sus datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para entornos infantiles reales.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar conversaciones multi-turno largas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Spirit-SmolLM2-360M-Kids-Companion-GGUF
- Modelo base: https://huggingface.co/SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Spirit-SmolLM2-360M-Kids-Companion-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
