# hym-ai/hym-kokoro-82m-fa

## Resumen

hym-kokoro-82m-fa es un modelo de síntesis de voz (text-to-speech) en persa (farsi) publicado por hym-ai en Hugging Face. Se trata de una adaptación del modelo Kokoro de 82 millones de parámetros, orientada a la generación de audio speech a partir de texto en idioma persa, con soporte multi-hablante y distribución en formato ONNX para inferencia optimizada.

El modelo resuelve la necesidad de TTS ligero y desplegable en entornos con recursos limitados para el idioma persa, un idioma con cobertura comparativamente escasa en el ecosistema de modelos de voz abiertos. Su tamaño reducido (82M de parámetros) lo hace apto para inferencia en CPU o GPU de gama baja, y el formato ONNX facilita su integración en pipelines de producción sin depender de frameworks pesados.

La relevancia actual radica en que el ecosistema de TTS persa de código abierto sigue siendo pequeño, y una variante de Kokoro ofrece una base conocida y eficiente para aplicaciones de lectura de texto, asistentes y doblaje. No obstante, el acceso al repositorio está restringido (gated) y la ficha pública no detalla la licencia ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (según etiquetas del repositorio), base Kokoro |
| Parametros totales | 82M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | Persa (fa) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2 asociada a la familia Kokoro, un TTS ligero de 82 millones de parámetros que emplea componentes de estilo y decodificación neuronal para generar formas de onda a partir de texto. Las etiquetas del repositorio indican explícitamente "styletts2", "kokoro" y "multi-speaker", lo que sugiere una adaptación multi-hablante del checkpoint base de Kokoro al persa.

No se dispone de información sobre el número de tokens o horas de audio utilizadas en el entrenamiento, la composición del dataset persa, ni si se aplicaron técnicas de ajuste fino supervisado, destilación o alineación. Tampoco hay datos sobre innovaciones técnicas específicas de esta variante más allá de lo heredado de Kokoro y StyleTTS2.

## Capacidades

- Síntesis de voz en idioma persa (farsi) a partir de texto.
- Soporte multi-hablante (según etiquetas del repositorio).
- Generación de audio mediante inferencia en formato ONNX.
- Integración en pipelines de text-to-speech (pipeline declarada: text-to-speech).
- No se documentan capacidades de clonación de voz, traducción, tool calling, agentes, visión u otros modos.

## Casos de uso

- Lectura de artículos y noticias en persa: integración en aplicaciones web o móviles para convertir texto en audio con voces multi-hablante, aprovechando el tamaño reducido para despliegue en servidor o cliente.
- Asistentes de voz en persa: el modelo puede alimentar la capa de síntesis de un asistente conversacional ligero, con latencia baja al ejecutarse en ONNX y en hardware modesto.
- Accesibilidad para personas con discapacidad visual: conversión de contenido digital en persa a audio en tiempo casi real mediante lotes de texto.
- Sistemas de navegación o avisos por voz: generación de prompts de audio predefinidos o dinámicos en persa para dispositivos embebidos.
- Doblaje y locución de vídeo de bajo presupuesto: generación de pistas de voz multi-hablante para contenidos en persa, con control de diferentes voces según la etiqueta del hablante.
- Prototipado de interfaces de voz: uso en entornos de desarrollo para evaluar UX de audio en persa sin depender de APIs comerciales.
- Generación de audiolibros en persa: síntesis por lotes de capítulos largos, segmentando el texto en fragmentos compatibles con la longitud de entrada del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 82M de parámetros en precisión fp32, aproximadamente 0,3-0,5 GB de pesos; en ONNX con cuantización int8, del orden de 0,1-0,2 GB (estimación orientativa, no confirmada por el autor).
- Cabe en GPU de consumo: cualquier GPU con 1-2 GB de VRAM libre (RTX 3050, RTX 2060, RTX 4090) e incluso en CPU moderna para inferencia en tiempo real o casi real.
- GPU recomendadas para producción: no requiere GPU dedicada; T4, L4 o A10 son suficientes para lotes concurrentes; A100/H100 no son necesarias para este tamaño.
- Opciones de despliegue: inferencia directa con ONNX Runtime; integración mediante frameworks de TTS como Kokoro o StyleTTS2; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI (son orientados a LLM y no aplican a TTS).
- Latencia y throughput: no disponibles; en un modelo de 82M se espera inferencia en tiempo real en CPU moderna y muy por debajo del tiempo real en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hym-ai/hym-kokoro-82m-fa | 82M | no disponible | Persa (fa) | no disponible | Gated en Hugging Face |
| Kokoro (hexgrad/Kokoro-82M) | 82M | no disponible | Múltiples (inglés, entre otros) | Apache 2.0 (según el proyecto original) | Público en Hugging Face |
| StyleTTS2 (original) | variable | no disponible | Inglés principalmente | MIT (según el proyecto original) | Público en GitHub |
| Otros TTS persa (p. ej. Piper fa) | no disponible | no disponible | Persa | no disponible | no disponible |

Nota: los datos del modelo original Kokoro y StyleTTS2 corresponden a información pública de sus proyectos, no a este repositorio; conviene verificarlos antes de usarlos como comparación directa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; hay que revisar las condiciones del acceso gated antes de usar en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción operativa y puede limitar el despliegue automatizado.
- Solo persa: no hay soporte documentado para otros idiomas, por lo que no es sustituible por un TTS multilingüe genérico.
- Sin datos de entrenamiento ni benchmarks publicados: no se puede evaluar objetivamente la calidad, naturalidad ni inteligibilidad frente a alternativas.
- Riesgo de alucinación de audio y errores de prosodia en texto ambiguo o fuera de dominio, habitual en TTS basados en StyleTTS2.
- Sin información sobre sesgos vocales, cobertura de acentos dialectales del persa ni equilibrio de género de las voces.
- El tamaño del repositorio (8,7 GB) es desproporcionado para un modelo de 82M; probablemente incluye artefactos y variantes no documentadas, lo que conviene auditar antes de descargar.
- No se documenta la longitud máxima de entrada de texto; textos largos requerirán segmentación manual.

## Enlaces

- Hugging Face: https://huggingface.co/hym-ai/hym-kokoro-82m-fa
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repositorio o demo) asociados a este modelo.
