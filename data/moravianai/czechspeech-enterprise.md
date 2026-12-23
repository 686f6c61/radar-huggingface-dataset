# moravianai/CzechSpeech-Enterprise

## Resumen

CzechSpeech-Enterprise es un modelo de reconocimiento automático del habla (ASR) desarrollado por moravianai, especializado en checo y con soporte adicional para eslovaco e inglés. Se distribuye en formato GGUF para su uso con whisper.cpp y ggml, lo que permite inferencia en dispositivo (on-device) sin depender de infraestructura en la nube. El modelo cuenta con 124.439.808 parámetros y deriva de un ajuste fino (finetune) sobre el modelo base moravianai/CzechSpeech.

La relevancia de este modelo radica en su enfoque en el checo, un idioma con menos recursos que el inglés, y en su orientación a despliegues empresariales con transcripción y dictado en local. Su formato GGUF y la integración con whisper.cpp lo hacen adecuado para aplicaciones de escritorio, dispositivos embebidos y entornos con requisitos de privacidad, donde el audio no debe salir del dispositivo.

El acceso al modelo está restringido (gated) en Hugging Face y requiere aceptar las condiciones de la licencia moravian-ai-commercial, lo que condiciona su uso a términos comerciales específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Whisper, segun los tags whisper y whisper.cpp) |
| Parametros totales | 124.439.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; los niveles concretos no se detallan) |
| Idiomas soportados | checo (cs), eslovaco (sk), ingles (en) |
| Licencia | moravian-ai-commercial (acceso restringido, requiere aceptacion) |
| Formato de pesos | GGUF (ggml), compatible con whisper.cpp |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Whisper, dado que los tags incluyen whisper, whisper.cpp y ggml, y la pipeline es automatic-speech-recognition. No se detallan en la informacion proporcionada la arquitectura interna exacta (encoder-decoder transformer), el numero de capas, la dimension de los estados ocultos ni la longitud de contexto de audio.

El modelo es un ajuste fino de moravianai/CzechSpeech. Los datasets referenciados en los metadatos incluyen ufal/parczech4speech-unsegmented y NaiveNeuron/SloPalSpeech para checo y eslovaco, asi como espnet/yodas-granary, espnet/yodas, google/fleurs, facebook/voxpopuli y openslr/librispeech_asr para datos multilingues. No se especifica el numero total de tokens de audio ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en ASR). Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en checo, eslovaco e ingles.
- Transcripcion de audio a texto, orientada a dictado y transcripcion de reuniones.
- Inferencia en dispositivo (on-device) mediante whisper.cpp y ggml.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de cuantizacion en formato GGUF para reducir requisitos de memoria.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso, al tratarse de un modelo ASR.

## Casos de uso

- Dictado en escritorio para usuarios checos y eslovacos: el modelo puede transcribir voz a texto en local mediante whisper.cpp, sin enviar audio a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Transcripcion de reuniones y llamadas en empresas checas: al soportar checo y eslovaco, permite generar actas automaticas de reuniones internas sin depender de APIs de terceros.
- Subtitulado de contenido audiovisual en checo: el modelo puede generar subtitulos para videos, podcasts o cursos en linea, aprovechando su formato GGUF para ejecutarse en servidores modestos.
- Atencion al cliente con transcripcion de llamadas: en centros de contacto, permite convertir grabaciones de llamadas en checo a texto para analisis de calidad y cumplimiento normativo.
- Aplicaciones moviles y embebidas de accesibilidad: al ejecutarse on-device con ggml, puede integrarse en dispositivos con recursos limitados para asistir a personas con discapacidad auditiva mediante transcripcion en tiempo real.
- Procesamiento por lotes de archivos de audio en servidores: la compatibilidad con endpoints y GGUF facilita el despliegue en pipelines de transcripcion masiva de archivos en checo, eslovaco e ingles.
- Investigacion en ASR de bajos recursos: el modelo sirve como base para experimentos con idiomas eslavos occidentales, dado que deriva de un modelo base y emplea datasets publicos como FLEURS y VoxPopuli.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 124,4 millones de parametros, la huella en memoria es reducida (del orden de cientos de MB en FP16 y menos con cuantizacion GGUF), aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamano del modelo, es probable que funcione en GPU consumer, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible de forma explicita; el formato GGUF y el tamano del repositorio (0,6 GB) sugieren que si, pero no se confirma.
- Opciones de despliegue: whisper.cpp y ggml (segun los tags); compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CzechSpeech-Enterprise | 124.439.808 | no disponible | cs, sk, en | moravian-ai-commercial | Gated en Hugging Face |
| Whisper (OpenAI) | no disponible en la informacion | no disponible | multilingue | MIT (segun conocimiento general, no en la informacion) | Publico |
| Modelos ASR checos de Ufal | no disponible en la informacion | no disponible | cs | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con alternativas concretas. Los modelos de la familia Whisper de OpenAI son el referente mas cercano por arquitectura y formato, pero no se incluyen sus cifras en la informacion disponible.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia moravian-ai-commercial: el uso comercial esta sujeto a terminos especificos que deben revisarse antes de desplegar en produccion.
- Cobertura linguistica limitada a checo, eslovaco e ingles; no se garantiza rendimiento en otros idiomas.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o vocabulario tecnico, comun en modelos ASR; no se documentan tasas de error (WER/CER).
- No se detallan sesgos conocidos ni el comportamiento en dominios especializados (medico, legal, tecnico).
- La ausencia de benchmarks publicados en la informacion disponible impide validar el rendimiento frente a alternativas.
- El modelo es un ajuste fino de CzechSpeech; hereda las limitaciones del modelo base, que no se detallan.
- No se especifican los niveles de cuantizacion GGUF disponibles ni su impacto en la precision.

## Enlaces

- Hugging Face: https://huggingface.co/moravianai/CzechSpeech-Enterprise
- Modelo base: https://huggingface.co/moravianai/CzechSpeech
- Dataset ufal/parczech4speech-unsegmented: https://huggingface.co/datasets/ufal/parczech4speech-unsegmented
- Dataset NaiveNeuron/SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Dataset espnet/yodas-granary: https://huggingface.co/datasets/espnet/yodas-granary
- Dataset espnet/yodas: https://huggingface.co/datasets/espnet/yodas
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset facebook/voxpopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
- Paper arXiv:2509.06675: https://arxiv.org/abs/2509.06675
- Paper arXiv:2509.19270: https://arxiv.org/abs/2509.19270
- Paper arXiv:2205.12446: https://arxiv.org/abs/2205.12446
- Paper arXiv:1510.08484: https://arxiv.org/abs/1510.08484
- Paper arXiv:2010.00475: https://arxiv.org/abs/2010.00475
