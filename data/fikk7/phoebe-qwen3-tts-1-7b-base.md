# fikk7/phoebe-qwen3-tts-1.7b-base

## Resumen

Phoebe-Qwen3-TTS-1.7B-Base es un modelo de síntesis de voz (text-to-speech) publicado por el usuario fikk7 en Hugging Face, obtenido mediante ajuste fino (finetune) del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base. Se distribuye con la librería `qwen-tts`, en formato safetensors y bajo licencia Apache 2.0, con un total de 1.916.676.352 parámetros y un repositorio de 4,5 GB.

El modelo resuelve la conversión de texto a audio hablado en inglés, con una arquitectura derivada de la familia Qwen3-TTS de Alibaba (denominación "12Hz" en el nombre del checkpoint base, que sugiere una tasa de frames de 12 Hz en el códec o el decodificador de audio). Al tratarse de un ajuste fino de un modelo base de 1,7B, hereda la arquitectura y el pipeline de inferencia de Qwen3-TTS.

Su relevancia es limitada por el momento: el repositorio registra 0 descargas y 0 likes, el acceso está restringido (gated) y la model card no aporta información sobre datos de entrenamiento, benchmarks ni detalles del ajuste. Es, por tanto, un checkpoint experimental o de nicho más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (familia Qwen3-TTS, variante 12Hz); detalles internos no disponibles |
| Parametros totales | 1.916.676.352 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Libreria | qwen-tts |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Tamano del repositorio | 4,5 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. Por el nombre del checkpoint base (Qwen3-TTS-12Hz-1.7B-Base) y la etiqueta `qwen3_tts`, se trata de un modelo de la familia Qwen3-TTS de Alibaba, orientado a síntesis de voz, con un tamaño de 1,7B parámetros y una configuración de 12 Hz en el componente de audio (probablemente la tasa de frames del códec neuronal o del tokenizador de audio). El modelo es un ajuste fino del checkpoint base Qwen/Qwen3-TTS-12Hz-1.7B-Base, según los metadatos de Hugging Face (`base_model:finetune`).

No hay información disponible sobre el número de tokens de audio utilizados en el ajuste, la composición del dataset, el uso de RLHF/DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta si el ajuste fino fue supervisado (SFT) o si incluyó preferencias humanas.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Generación de audio hablado con la voz o el estilo aprendido durante el ajuste fino (no se especifica si es una voz concreta o un estilo).
- No se documenta soporte de clonación de voz, control de emociones, ni ajuste de prosodia.
- No se documenta soporte de tool calling, function calling ni agentes (no aplica a un modelo TTS).
- Capacidades multilingües: solo inglés según la etiqueta `en`; no se documentan otros idiomas.
- No se documentan capacidades de visión, audio de entrada (ASR) ni modo de razonamiento.

## Casos de uso

- Narración de contenidos en inglés: el modelo puede convertir artículos, guiones o textos largos en audio para podcasts, audiolibros o boletines, siempre que se respete el límite de contexto del modelo base (no documentado) y se trocee el texto en segmentos.
- Asistentes de voz para aplicaciones en inglés: integrado en un pipeline de TTS para leer respuestas de un chatbot o de un asistente virtual, dado que el pipeline `text-to-speech` de Hugging Face permite invocarlo directamente.
- Accesibilidad: generación de audio para personas con discapacidad visual a partir de documentos en inglés, usando el modelo como motor de lectura.
- Prototipado de voces para videojuegos o animación: el ajuste fino sobre una voz concreta permite generar líneas de diálogo en inglés de forma rápida para pruebas de concepto.
- Generación de avisos y locuciones para sistemas de megafonía o IVR en inglés: el modelo puede producir mensajes pregrabados dinámicamente a partir de plantillas de texto.
- Evaluación de técnicas de ajuste fino en TTS: al ser un finetune de Qwen3-TTS-1.7B, sirve como caso de estudio para comparar el efecto del ajuste sobre la voz y la inteligibilidad respecto al modelo base.
- Integración en pipelines de datos sintéticos: generación de audio etiquetado en inglés para entrenar o evaluar modelos de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,7B parámetros en safetensors (aproximadamente 3,8 GB en fp16/bf16, coherente con un repo de 4,5 GB), se estiman unos 4-6 GB de VRAM en precisión completa, más el coste del decodificador de audio (no documentado). En cuantización de 8 bits cabría en torno a 2-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, una RTX 3060/4060 de 8 GB o superior debería ser suficiente en fp16; para producción con concurrencia se recomendarían A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090), aunque no está verificado por el autor.
- Opciones de despliegue: la librería `qwen-tts` es la vía documentada por los metadatos; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (estos motores no cubren habitualmente modelos TTS con decodificador de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fikk7/phoebe-qwen3-tts-1.7b-base | ~1,7B | No disponible | Ingles | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | ~1,7B | No disponible | No disponible | No disponible | Modelo base de referencia |
| Otros modelos TTS open source de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste fino sobre una voz concreta, puede reproducir características del hablante o del dataset de ajuste (acento, timbre, estilo).
- Riesgo de alucinación: en TTS se traduce en errores de pronunciación, omisiones o repeticiones de texto; no hay evaluación publicada.
- Limitaciones de contexto o idioma: solo inglés; la longitud máxima de texto por inferencia no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar también la licencia del modelo base Qwen3-TTS.
- Caveats para producción: 0 descargas y 0 likes, sin model card detallada, sin benchmarks y sin documentación de datos de entrenamiento; no se recomienda su uso en producción sin una evaluación propia de calidad e inteligibilidad.
- No se documenta el soporte de cuantización ni de motores de despliegue estándar, lo que puede complicar la integración.

## Enlaces

- Hugging Face: https://huggingface.co/fikk7/phoebe-qwen3-tts-1.7b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
