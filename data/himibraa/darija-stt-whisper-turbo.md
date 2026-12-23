# himibraa/darija-stt-whisper-turbo

## Resumen

`himibraa/darija-stt-whisper-turbo` es un modelo de reconocimiento automatico del habla (ASR) especializado en darija, la variante magrebi del arabe hablada en Argelia, con soporte explicito de code-switching entre arabe argelino y frances. Se trata de un fine-tuning de `openai/whisper-large-v3-turbo` publicado por el usuario himibraa y distribuido en formato CTranslate2, lo que permite servirlo con la libreria `faster-whisper` para inferencia de baja latencia.

El modelo resuelve un problema concreto: los ASR genericos entrenados mayoritariamente en arabe estandar (MSA) y frances rinden mal sobre habla dialectal magrebi y sobre enunciados que mezclan ambos idiomas en la misma frase, algo habitual en conversaciones cotidianas en Argelia. Al partir de Whisper large-v3-turbo, hereda la arquitectura encoder-decoder transformer de Whisper y su capacidad multilingue, y anade adaptacion al dominio mediante el dataset `FatimahEmadEldin/cafe-algerian-codeswitch-speech`.

Es relevante ahora porque el ecosistema de ASR abierto carece de modelos especializados en darija con code-switching y empaquetado listo para produccion (CTranslate2). El repositorio ocupa 0,8 GB y tiene acceso restringido (gated), por lo que requiere aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible (modelo base: whisper-large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en CTranslate2; el formato admite int8/float16, pero no se detalla en la ficha) |
| Idiomas soportados | ar, arq (arabe argelino), fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder disenado para transcripcion de audio con una ventana de 30 segundos por segmento. Whisper large-v3-turbo reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia a costa de una ligera perdida de precision, manteniendo el encoder completo. El resultado se exporta a CTranslate2, un runtime optimizado que aplica cuantizacion y kernels eficientes para CPU y GPU.

No se dispone de informacion detallada sobre el proceso de entrenamiento: no se especifica el numero de tokens o horas de audio utilizados, la composicion exacta del dataset ni si se aplicaron tecnicas como RLHF o DPO (no aplicables de forma habitual en ASR). El unico dato de entrenamiento es el dataset referenciado en las etiquetas, `FatimahEmadEldin/cafe-algerian-codeswitch-speech`, orientado a habla con code-switching arabe-frances. El paper asociado (`arxiv:2411.13424`) aparece en las etiquetas del repositorio, pero no se detalla su contenido en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto (ASR) en arabe argelino (darija) y frances.
- Manejo de code-switching arabe-frances dentro de un mismo enunciado, el caso de uso principal del modelo.
- Salida en texto en alfabeto arabe y latino segun el idioma detectado (comportamiento heredado de Whisper; no se detalla en la ficha).
- Deteccion de idioma y transcripcion multilingue (etiquetas ar, arq, fr).
- Inferencia optimizada mediante CTranslate2 y faster-whisper.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de conversaciones de atencion al cliente en Argelia: el modelo puede procesar llamadas donde el cliente alterna darija y frances, un patron habitual en soporte telefonico, y generar transcripciones utilizables para analisis de calidad.
- Subtitulado de contenido audiovisual magrebi: series, videos de YouTube o podcasts en darija con expresiones francesas intercaladas, donde los ASR genericos fallan o producen texto incoherente.
- Actas y notas de reuniones en entornos bilingues: empresas argelinas que trabajan en frances pero cuyos empleados hablan darija en reuniones internas.
- Sistemas de voz a texto para aplicaciones moviles locales: integracion con faster-whisper para dictado en apps de mensajeria o notas, con inferencia en CPU o GPU de gama media.
- Analisis de encuestas y entrevistas cualitativas: transcripcion masiva de grabaciones de campo en ciencias sociales o estudios de mercado en Argelia.
- Generacion de datos etiquetados para entrenar otros modelos: transcripciones de audio darija que sirvan como corpus para fine-tuning de modelos de lenguaje o de traduccion.
- Accesibilidad: subtitulado automatico de videos institucionales o educativos dirigidos a hablantes de darija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,8 GB en CTranslate2, por lo que la huella en memoria es inferior a 1 GB en float16 y aun menor con cuantizacion int8. No se especifica el tipo de cuantizacion exacto de los pesos publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se recomienda RTX 3060 o superior para transcripcion en tiempo real de audio largo. En entornos de servidor, A100, H100 o L4 permiten procesar lotes grandes con faster-whisper.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU con cuantizacion int8.
- Opciones de despliegue: faster-whisper (recomendado, dado el formato CTranslate2), servidores compatibles con CTranslate2, y despliegue en contenedores con CPU o GPU. No se indica compatibilidad directa con vLLM, Ollama o TGI, que no soportan CTranslate2 de forma nativa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| himibraa/darija-stt-whisper-turbo | no disponible (base: whisper-large-v3-turbo) | 30 s por segmento (Whisper) | ar, arq, fr | cc-by-4.0 | Gated en Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M (turbo) | 30 s por segmento | multilingue (99 idiomas) | MIT (modelo base de OpenAI) | Publico |
| openai/whisper-large-v3 | ~1,55 B | 30 s por segmento | multilingue (99 idiomas) | MIT | Publico |
| Modelos ASR arabes especializados (p. ej. fine-tunes de Whisper en MSA) | variable | 30 s por segmento | ar, arq | variable segun autor | Publico en Hugging Face |

La ventaja diferencial de este modelo frente a Whisper large-v3-turbo generico es la adaptacion a darija y al code-switching con frances, que los modelos base no cubren bien. Su desventaja es la ausencia de benchmarks publicados y el acceso restringido, que complica la evaluacion y el uso en produccion sin aceptar condiciones previas.

## Limitaciones y advertencias

- No hay benchmarks publicados que permitan verificar la calidad real de la transcripcion en darija ni compararla con alternativas.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear pipelines automatizados.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base (Whisper) y del dataset de entrenamiento antes de desplegar en produccion.
- Riesgo de alucinacion propio de Whisper en segmentos de audio con ruido, silencios largos o musica de fondo; no se documenta ninguna mitigacion especifica en la ficha.
- La cobertura linguistica se limita a arabe argelino y frances; otras variantes de darija (marroqui, tunecina) u otros idiomas no estan garantizados.
- Whisper procesa el audio en ventanas de 30 segundos, por lo que audios muy largos requieren segmentacion y pueden perder coherencia entre fragmentos.
- El repositorio tiene muy pocas descargas (2) y ningun like, lo que sugiere un modelo reciente y sin validacion comunitaria amplia.
- No se detalla el tipo de cuantizacion de los pesos CTranslate2 publicados, lo que dificulta estimar con precision la latencia y la calidad numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/himibraa/darija-stt-whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/FatimahEmadEldin/cafe-algerian-codeswitch-speech
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2411.13424
- Libreria faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Runtime CTranslate2: https://github.com/OpenNMT/CTranslate2
