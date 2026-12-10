# Momolio/whisper-large-v3-turbo-swissgerman-ggml

## Resumen

Whisper large-v3-turbo Swiss German es una adaptación del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo` de OpenAI, publicada por el usuario Momolio. El modelo transcribe habla en alemán suizo (código ISO `gsw`) y la convierte a texto en alemán estándar, lo que resuelve un problema clásico: los dialectos suizos apenas están cubiertos por los modelos ASR multilingües genéricos, y su transcripción directa produce tasas de error elevadas.

La adaptación se realizó mediante un LoRA (r=32, aplicado a las capas de atención y MLP) entrenado durante una época sobre el split de entrenamiento del corpus SPC_R, aproximadamente 525 horas de discursos del parlamento suizo. Los pesos fusionados se han cuantizado a formato GGML q5_0 (574 MB) para su uso directo con `whisper.cpp`, lo que facilita el despliegue en CPU y en entornos con recursos limitados.

La relevancia del modelo es doble: por un lado, mejora de forma sustancial el WER respecto al modelo base en datos del dominio (del 22,1 % al 12,6 % en 40 clips de test), superando también a una alternativa específica para alemán suizo de mayor tamaño; por otro lado, su licencia MIT y su formato GGML lo hacen inmediatamente utilizable en producción sin dependencias de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptador LoRA fusionado |
| Parametros totales | no disponible (modelo base whisper-large-v3-turbo; pesos cuantizados de 574 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | q5_0 (GGML); el modelo base admite otras cuantizaciones GGML/GGUF en whisper.cpp |
| Idiomas soportados | aleman (`de`), aleman suizo (`gsw`) |
| Licencia | MIT |
| Formato de pesos | GGML (`.bin`), optimizado para whisper.cpp |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con atención estándar y alrededor de 809 millones de parámetros en su versión turbo (frente a los 1.550 millones de large-v3), diseñado para reducir la latencia de decodificación manteniendo una calidad cercana al modelo grande. Sobre esta base se aplicó un LoRA con rango 32 sobre las proyecciones de atención y las capas MLP, entrenado durante una sola época.

Los datos de entrenamiento provienen del corpus SPC_R (`i4ds/spc_r`), que contiene aproximadamente 525 horas de discursos parlamentarios suizos con transcripciones en alemán estándar, publicadas bajo licencia CC BY 4.0 por FHNW i4ds. Tras el entrenamiento, el adaptador LoRA se fusionó con los pesos base y el resultado se cuantizó a q5_0, generando un único fichero de 574 MB listo para `whisper.cpp`. No se documentan en la información disponible técnicas adicionales como decodificación especulativa ni ajustes por RLHF.

## Capacidades

- Transcripción de voz a texto en alemán suizo con salida en alemán estándar.
- Reconocimiento de habla en alemán estándar (idioma `de`).
- Funcionamiento offline mediante `whisper.cpp`, sin necesidad de GPU.
- Inferencia en CPU con un único fichero de 574 MB.
- Segmentación automática del audio en ventanas de 30 segundos, propia del pipeline de Whisper.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de debates parlamentarios: el modelo se ha entrenado específicamente sobre el corpus SPC_R, por lo que es adecuado para digitalizar actas de parlamentos cantonales y federales con un WER esperado en torno al 12 % en ese dominio.
- Subtitulado de contenido audiovisual en alemán suizo: permite generar subtítulos en alemán estándar para vídeos, entrevistas o programas regionales, usando `whisper.cpp` en servidores sin GPU.
- Actas de reuniones internas en empresas suizas: al ejecutarse en CPU, puede desplegarse en infraestructura local cumpliendo requisitos de residencia de datos sin enviar audio a servicios en la nube.
- Archivística y patrimonio oral: digitalización de grabaciones históricas o entrevistas en dialecto suizo para su indexación y búsqueda textual.
- Atención al cliente en centros de contacto suizos: transcripción de llamadas para análisis de calidad y generación de resúmenes, con la ventaja de procesar dialectos que los modelos genéricos transcriben mal.
- Investigación lingüística: generación de transcripciones normalizadas a alemán estándar a partir de corpus dialectales, útil para estudios de variación y para construir datasets alineados.
- Despliegue en dispositivos de borde: al ocupar 574 MB en q5_0, puede ejecutarse en mini-PC, Raspberry Pi de gama alta o portátiles sin GPU dedicada para transcripción en tiempo casi real de audio corto.

## Benchmarks y rendimiento

| Modelo (q5_0) | WER en 40 clips de test SPC_R | Tamano |
|---|---|---|
| whisper-large-v3-turbo | 22,1 % | 574 MB |
| Flix-AI/flix-swissgerman-full | 17,2 % | 1,08 GB |
| Este modelo | 12,6 % | 574 MB |

Adicionalmente, sobre 200 chunks de test de SPC_R evaluados con transformers antes de la cuantización, el WER pasa del 17,9 % al 11,8 %. El autor advierte que los datos de test son del mismo dominio (debates parlamentarios), por lo que la mejora esperada en otros tipos de habla será menor. No se han publicado resultados en benchmarks estándar como Common Voice, FLEURS o MLS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero q5_0 de 574 MB cabe holgadamente en memoria RAM.
- GPU recomendadas: no imprescindibles; cualquier GPU con soporte CUDA acelera la inferencia en whisper.cpp, pero el modelo está pensado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM libre (GTX 1050, RTX 3060, etc.), aunque el uso principal es CPU.
- Opciones de despliegue: `whisper.cpp` (formato nativo GGML), con el binario `whisper-cli`; también puede convertirse a otros formatos si se dispone de los pesos originales, aunque en el repositorio solo se publica el `.bin` GGML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER SPC_R (40 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (q5_0) | base turbo (~809 M) | 30 s por segmento | 12,6 % | MIT | Hugging Face, GGML |
| whisper-large-v3-turbo | ~809 M | 30 s por segmento | 22,1 % | MIT | Hugging Face, OpenAI |
| Flix-AI/flix-swissgerman-full | no disponible | 30 s por segmento | 17,2 % | no disponible | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de información sobre otros modelos específicos para alemán suizo ni sobre sus licencias y condiciones de uso.

## Limitaciones y advertencias

- El entrenamiento se realizó únicamente sobre discursos parlamentarios (SPC_R); el rendimiento en conversación espontánea, ruido de fondo o dialectos distintos puede degradarse notablemente.
- El autor advierte explícitamente de que la mejora medida es en dominio y que en otros tipos de habla la ganancia será menor.
- Riesgo de alucinación propio de Whisper: en segmentos con silencio, ruido o audio musical puede generar texto inventado; se recomienda aplicar detección de actividad de voz (VAD) antes de la transcripción.
- Solo se publica el fichero cuantizado q5_0; no se ofrecen pesos en safetensors ni otras cuantizaciones, lo que limita el ajuste fino posterior.
- El modelo transcribe a alemán estándar, no a dialecto; si se necesita la forma dialectal literal, este modelo no es adecuado.
- Aunque la licencia es MIT, el corpus de entrenamiento SPC_R es CC BY 4.0 y el modelo base es de OpenAI; conviene revisar las condiciones de atribución en usos comerciales.
- No se documentan evaluaciones fuera de SPC_R, por lo que la generalización a otros acentos o variedades del alemán suizo no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Momolio/whisper-large-v3-turbo-swissgerman-ggml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Dataset SPC_R: https://huggingface.co/datasets/i4ds/spc_r
- Modelo comparado Flix-AI/flix-swissgerman-full: https://huggingface.co/Flix-AI/flix-swissgerman-full
