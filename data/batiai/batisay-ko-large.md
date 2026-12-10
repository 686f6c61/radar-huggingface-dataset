# batiai/batisay-ko-large

## Resumen

batisay-ko-large es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla openai/whisper-large-v3, publicado por el usuario batiai en Hugging Face. El modelo está especializado en transcripción de audio en coreano (ko) e inglés (en), y se distribuye principalmente en formato GGUF/GGML para su uso con whisper.cpp, además de pesos en safetensors. Con 1.543.490.560 parámetros, hereda la arquitectura encoder-decoder transformer propia de la familia Whisper large-v3.

El modelo resuelve el problema de la transcripción de voz a texto en coreano con mayor fidelidad que el Whisper large-v3 original, un idioma que suele quedar por detrás del inglés en los modelos ASR multilingües. Al estar empaquetado en GGUF, está pensado para inferencia local eficiente, incluso en hardware de consumo, mediante whisper.cpp.

Su relevancia actual radica en la combinación de un modelo base robusto y ampliamente validado (Whisper large-v3) con un ajuste específico para coreano y una distribución optimizada para despliegue local. El acceso está restringido (gated) y la licencia es propia (batisai-community-v2), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | GGUF/GGML (cuantizaciones de whisper.cpp); pesos safetensors en precision original |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | batiai-community-v2 |
| Formato de pesos | safetensors, GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder entrenado originalmente por OpenAI para reconocimiento automático del habla y traducción de voz. Whisper procesa el audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, que el encoder transforma en representaciones y el decoder convierte en tokens de texto de forma autorregresiva.

batisay-ko-large es un ajuste fino sobre esa base orientado a coreano e inglés. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación principal respecto al original es la especialización lingüística y el empaquetado en GGUF para whisper.cpp, que permite inferencia local eficiente.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano e inglés.
- Transcripción de audio a texto con marcas de tiempo a nivel de segmento (propias de Whisper).
- Manejo de audio de hasta 30 segundos por ventana, con procesamiento por segmentos para audios más largos.
- Soporte de inferencia local mediante whisper.cpp en formato GGUF.
- Compatibilidad con la API y el ecosistema de Whisper (transformers, whisper.cpp).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.

## Casos de uso

- Transcripción de reuniones y entrevistas en coreano: el modelo convierte grabaciones de voz en texto con marcas de tiempo, adecuado para generar actas o subtítulos en entornos empresariales coreanos.
- Generación de subtítulos para vídeo: a partir de un audio coreano o inglés, se obtienen segmentos con timestamps que se pueden exportar a formatos SRT para plataformas de contenido.
- Atención al cliente basada en voz: transcripción de llamadas en coreano para su posterior análisis, indexación o alimentación de sistemas de soporte.
- Investigación lingüística y corpus: creación de transcripciones de material oral en coreano para estudios académicos o construcción de datasets.
- Despliegue local y privado: al estar en GGUF y ejecutarse con whisper.cpp, permite transcripción sin enviar audio a servicios en la nube, útil por privacidad.
- Accesibilidad: subtitulado automático de contenido audiovisual para personas con discapacidad auditiva en comunidades de habla coreana.
- Archivado y búsqueda de audio: transcripción masiva de archivos de audio para hacerlos buscables por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizaciones GGUF de whisper.cpp, el modelo puede ejecutarse con un consumo de memoria moderado; las variantes cuantizadas reducen notablemente el requisito frente a los pesos en precisión completa (repo de 19,6 GB).
- GPU recomendadas: para precisión completa, GPU con al menos 16-24 GB de VRAM (A100, RTX 4090, RTX A5000). Para cuantizaciones GGUF, es viable en GPU de consumo con 6-8 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, especialmente con cuantizaciones GGUF mediante whisper.cpp.
- Opciones de despliegue: whisper.cpp (formato nativo GGUF), y potencialmente transformers para los pesos safetensors. No se documenta soporte explícito de vLLM o TGI (no aplicables a Whisper de forma estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto audio |
|---|---|---|---|---|---|
| batisay-ko-large | 1.543.490.560 | ko, en | safetensors, GGUF | batiai-community-v2 | 30 s por ventana |
| openai/whisper-large-v3 | 1.550 M aprox. | multilingüe | safetensors | MIT (Apache-2.0 en variantes) | 30 s por ventana |
| openai/whisper-large-v3-turbo | ~809 M | multilingüe | safetensors | MIT | 30 s por ventana |

batisay-ko-large se diferencia del Whisper large-v3 original por su especialización en coreano e inglés y por el empaquetado GGUF para uso local. Frente a large-v3-turbo, ofrece presumiblemente mayor precisión a costa de un mayor tamaño. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia batiai-community-v2: es una licencia propia, no estándar; conviene revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones.
- Especialización limitada: solo cubre coreano e inglés; no es un modelo multilingüe general.
- Ventana de audio de 30 segundos por segmento, propia de Whisper; audios largos requieren segmentación.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o solapamiento de hablantes.
- El modelo base Whisper puede presentar sesgos heredados de sus datos de entrenamiento.
- No se dispone de información sobre el dataset de ajuste fino, lo que limita la evaluación de su robustez en dominios específicos.
- Verificar el rendimiento real en el dominio objetivo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/batiai/batisay-ko-large
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
