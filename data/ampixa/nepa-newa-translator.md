# ampixa/nepa-newa-translator

## Resumen

Nepa Newa Translator es un modelo orientado a traducción de voz y texto entre nepalí (ne), newari o nepal bhasa (new) y tamang (taj), desarrollado por el usuario ampixa y publicado en Hugging Face bajo acceso restringido. El repositorio combina múltiples artefactos (ONNX, safetensors, GGUF, CTranslate2) y se presenta como un sistema de traducción de voz para asistentes conversacionales, con pipeline declarado de reconocimiento automático de voz. Los tags de la model card mencionan componentes basados en Gemma y NLLB, lo que sugiere una arquitectura híbrida que encadena ASR, traducción y síntesis de voz.

El dato más concreto disponible es el recuento de parámetros en safetensors: 7.518.069.290 (aproximadamente 7,5 mil millones), con un tamaño de repositorio de 10,4 GB. No se especifica si ese total corresponde a un único modelo o a la suma de varios componentes empaquetados en el repositorio. La licencia declarada son los términos de uso de Gemma, lo que condiciona el uso comercial y obliga a aceptar las condiciones de acceso en Hugging Face antes de la descarga.

El modelo es relevante por cubrir un par de lenguas de bajos recursos y poca cobertura comercial (newari y tamang), y por ofrecer un pipeline de voz a voz orientado a asistentes. Sin embargo, la información pública es muy escasa: no hay model card detallada, no hay benchmarks y el número de descargas es de 4, por lo que cualquier evaluación en producción debe hacerse con cautela y validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los tags mencionan Gemma y NLLB; se desconoce la composición exacta) |
| Parametros totales | 7.518.069.290 (safetensors) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye artefactos GGUF, ONNX y CTranslate2, pero no se detallan las variantes) |
| Idiomas soportados | nepalí (ne), newari / nepal bhasa (new); tag adicional taj (tamang) |
| Licencia | gemma-terms-of-use (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors, GGUF, ONNX, CTranslate2 |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Los tags del repositorio apuntan a una combinación de componentes: Gemma como base generativa, NLLB como motor de traducción, CTranslate2 para inferencia optimizada, y formatos ONNX y GGUF para despliegue en distintos entornos. El pipeline declarado es automatic-speech-recognition, lo que indica que al menos parte del sistema es un modelo ASR.

La presencia simultánea de artefactos ASR, de traducción y de TTS (el tag voice-assistant sugiere síntesis de voz) apunta a un pipeline encadenado de voz a texto, traducción y texto a voz, más que a un único transformer monolítico. No hay información sobre innovaciones técnicas específicas, como decodificación especulativa o atención lineal, ni sobre la metodología de entrenamiento de cada componente.

## Capacidades

- Reconocimiento automático de voz (ASR) para nepalí y newari, según el pipeline declarado.
- Traducción entre nepalí, newari y, por los tags, tamang.
- Generación de voz (TTS) orientada a asistentes conversacionales, a partir del tag voice-assistant.
- Traducción de voz a voz en un pipeline integrado.
- Soporte de despliegue en múltiples runtimes: ONNX Runtime, llama.cpp u otros motores compatibles con GGUF, y CTranslate2.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües adicionales: no disponibles.

## Casos de uso

- Asistencia sanitaria en zonas rurales de Nepal: un asistente de voz que reconozca newari o nepalí, traduzca al idioma del facultativo y devuelva la respuesta en voz alta, aprovechando el pipeline ASR-traducción-TTS del repositorio.
- Atención al ciudadano en servicios públicos: traducción bidireccional de consultas habladas entre nepalí y newari para ventanillas de atención presencial, con despliegue en local mediante ONNX o CTranslate2 para evitar dependencias de red.
- Subtitulado y transcripción de contenido audiovisual en newari: uso del componente ASR para generar transcripciones y, opcionalmente, traducirlas al nepalí para difusión en medios nacionales.
- Preservación lingüística: generación de corpus paralelos nepalí-newari a partir de grabaciones, útil para investigación en lenguas de bajos recursos y para ampliar datasets de entrenamiento.
- Integración en asistentes de voz embebidos: al disponer de pesos GGUF y ONNX, puede desplegarse en dispositivos con recursos limitados para traducción de voz offline en comunidades con conectividad intermitente.
- Traducción de documentación administrativa y educativa: conversión de materiales escritos entre nepalí y newari, con revisión humana obligatoria dada la ausencia de benchmarks publicados.
- Investigación en traducción de lenguas de bajos recursos: el modelo sirve como línea base para experimentos con tamang y newari, aunque requiere validación propia por la falta de métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16): aproximadamente 15 GB para los 7,5 mil millones de parámetros declarados, si se cargan todos los componentes en memoria a la vez.
- Con cuantización de 8 bits: en torno a 8 GB de VRAM; con 4 bits, alrededor de 4-5 GB, aunque las variantes GGUF concretas no están documentadas.
- GPU recomendadas: A100 o H100 para el pipeline completo en FP16; RTX 4090 (24 GB) para FP16 o cuantización de 8 bits; RTX 3090 o RTX 4080 para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, 3090, 4080 y 4070 Ti con cuantización de 4 u 8 bits; en GPUs de 8 GB solo con cuantización agresiva y posiblemente dividiendo componentes.
- Opciones de despliegue: ONNX Runtime, CTranslate2, llama.cpp u Ollama para los artefactos GGUF, y el runtime de Hugging Face para safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nepa Newa Translator | 7,5 mil millones (safetensors) | no disponible | ne, new, taj | gemma-terms-of-use (acceso restringido) | Hugging Face, gated |
| NLLB-200 | 600 M a 54 B según variante | 512 tokens | 200 idiomas, incluido nepalí | CC-BY-NC 4.0 | Hugging Face, abierto |
| Gemma 2 | 2 B, 9 B, 27 B | 8K tokens (2 B y 9 B), 8K en 27 B | multilingüe, con nepalí limitado | gemma-terms-of-use | Hugging Face, gated |
| Whisper | 39 M a 1,55 B | 30 s de audio por segmento | multilingüe, sin newari específico | MIT | Hugging Face, abierto |

La comparación es aproximada: no hay datos públicos de rendimiento del modelo de ampixa, y NLLB, Gemma y Whisper son componentes genéricos que no cubren necesariamente newari o tamang con calidad verificada. La ventaja diferencial del modelo es la cobertura declarada de estas lenguas y la integración de voz, no unas métricas superiores demostradas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card detallada: no es posible verificar la calidad de traducción ni de ASR sin una evaluación propia.
- Acceso restringido: es necesario aceptar los términos de uso de Gemma en Hugging Face, lo que puede limitar la automatización de descargas en CI/CD.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de integrarlo en un producto.
- Riesgo de alucinación y de errores de traducción en lenguas de bajos recursos, especialmente en tamang, para el que no se documenta el nivel de soporte real.
- Idiomas cubiertos muy limitados (ne, new y presumiblemente taj); no es un modelo multilingüe general.
- Número de descargas muy bajo (4) y ausencia de comunidad: no hay evidencia de uso en producción ni de validación externa.
- El recuento de parámetros podría corresponder a la suma de varios componentes del pipeline, no a un único modelo; el consumo real de memoria debe medirse en el entorno objetivo.
- No se documentan sesgos conocidos, pero al entrenarse sobre lenguas con pocos recursos es probable que herede sesgos de los corpus disponibles y una cobertura desigual entre dominios.
- No se especifican limitaciones de longitud de contexto ni de duración de audio; conviene probar con muestras representativas antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/nepa-newa-translator
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- NLLB-200 (Meta): https://huggingface.co/facebook/nllb-200-distilled-600M
- Gemma (Google): https://huggingface.co/google/gemma-2-9b
- Whisper (OpenAI): https://huggingface.co/openai/whisper-large-v3
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- ONNX Runtime: https://onnxruntime.ai
- llama.cpp: https://github.com/ggerganov/llama.cpp
