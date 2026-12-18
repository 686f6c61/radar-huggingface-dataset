# freococo/Mula_MyanmarSong_v2.0

## Resumen

Mula_MyanmarSong_v2.0 es un modelo de generacion de musica y canciones (text-to-audio) desarrollado por el usuario freococo, especializado en canto en birmano con retencion multilingue. Se trata de un ajuste fino de parametros completos (3.938 millones de parametros en bf16) sobre el modelo base HeartMuLa/HeartMuLa-oss-3B-happy-new-year, y evoluciona directamente desde la version v1.0 del mismo autor. Genera canciones estereo a 48 kHz a partir de etiquetas de estilo (genero, instrumento, genero vocal, estado de animo) y letras estructuradas por secciones.

El modelo resuelve un problema concreto: la generacion de musica cantada en birmano con pronunciacion nativa y control de genero vocal, un idioma con escasa representacion en los sistemas de generacion musical existentes. La version v2.0 amplia el entrenamiento a canciones completas sin cortar (5 veces mas datos curados que v1.0), con etiquetas auditadas de genero, instrumento, tempo y genero vocal, y reduce la perdida de validacion no vista de 9.251 (v1.0) a 9.022.

Es relevante ahora porque demuestra que un ajuste fino de parametros completos sobre un modelo base abierto de 3B puede especializarse en un idioma de bajos recursos manteniendo capacidades multilingues (ingles, chino, japones, coreano y espanol), y porque incluye un flujo de inferencia de bajo consumo de VRAM que funciona en una GPU Colab T4 de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generacion musical basado en HeartMuLa, con codec de audio HeartCodec) |
| Parametros totales | 3.938.113.536 (aproximadamente 3.938B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; el repo ocupa 7.9 GB) |
| Idiomas soportados | Birmano (my), ingles (en), chino (zh), japones (ja), coreano (ko), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que esta construido sobre HeartMuLa/HeartMuLa-oss-3B-happy-new-year y que utiliza HeartCodec-oss-20260123 como codec de audio, con la libreria heartlib como marco de inferencia. El modelo trabaja en un espacio de tokens de audio generados por el codec y condicionados por etiquetas de estilo y letras con estructura de secciones (verse, chorus).

El entrenamiento de v2.0 se realizo como ajuste fino de parametros completos sobre el modelo base, partiendo de v1.0. La principal mejora respecto a v1.0 es el uso de canciones birmanas completas sin cortar, con etiquetas auditadas de genero, instrumento, tempo y genero vocal, lo que representa un conjunto de datos 5 veces mayor. El dataset de referencia es freococo/tayawlay_myanmar_songs_lyrics. La perdida de validacion no vista paso de 9.823 (modelo base de 3B) y 9.251 (v1.0) a 9.022 en v2.0. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de canciones estereo a 48 kHz con calidad de estudio a partir de etiquetas y letras.
- Canto en birmano con pronunciacion nativa y control de genero vocal (voz masculina o femenina).
- Cobertura de generos globales y birmanos: Myanmar Traditional, Bossa Nova, balada orquestal cinematografica, Hard Rock, Swing Jazz, Reggae, 808 Hip-Hop/Rap y Piano Pop.
- Generacion instrumental pura dejando el campo de letras vacio.
- Retencion multilingue en ingles, chino, japones, coreano y espanol.
- Control de estilo mediante etiquetas positivas en orden recomendado: genero, instrumento, genero vocal y estado de animo.
- Parametros de muestreo ajustables (cfg_scale, temperature, topk, seed) y duracion maxima configurable.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio de entrada.

## Casos de uso

- Produccion musical independiente en birmano: un compositor puede generar maquetas cantadas completas a 48 kHz con letras propias y etiquetas de estilo, usando cfg_scale=1.65, temperature=1.05 y topk=65 para melodias naturales, sin necesidad de sesion de estudio.
- Creacion de contenido para redes sociales: generacion rapida de fragmentos de 30 a 60 segundos en generos concretos (reggae, bossa nova, piano pop) para acompanar videos, aprovechando la salida estereo de 48 kHz.
- Preservacion de musica tradicional birmana: el modelo soporta el estilo Myanmar Traditional con ajustes especificos (cfg_scale=2.5, temperature=1.0, topk=50), util para archivar o experimentar con arreglos folk con voz femenina.
- Prototipado de bandas sonoras: la etiqueta de balada orquestal cinematografica con cuerdas permite generar demos emocionales para cine, teatro o videojuegos antes de la produccion real.
- Investigacion en generacion musical multilingue: el modelo sirve como caso de estudio de ajuste fino de parametros completos sobre un base de 3B para un idioma de bajos recursos, con metricas de perdida de validacion publicadas (9.022).
- Educacion y demostraciones: el notebook de Colab y el espacio ZeroGPU permiten ejecutar el modelo en una T4 gratuita de 16 GB, adecuado para talleres o pruebas de concepto sin infraestructura propia.
- Generacion de fondos instrumentales: dejando las letras vacias y usando etiquetas como "instrumental, acoustic guitar, piano, warm, peaceful" se obtienen pistas sin voz para podcast o ambientacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida de validacion no vista:

| Metrica | Base-3B | v1.0 | v2.0 |
|---|---|---|---|
| Perdida de validacion no vista | 9.823 | 9.251 | 9.022 |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el script infer.py de bajo consumo funciona en una GPU Colab T4 de 16 GB; los pesos en bf16 ocupan aproximadamente 7.9 GB, por lo que se requiere margen adicional para el codec de audio y las activaciones.
- GPU recomendadas: NVIDIA T4 (16 GB) como minimo documentado; GPU con 24 GB o mas (RTX 4090, A100, H100) ofrecen margen holgado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM como la T4; no hay datos para tarjetas de 8 o 12 GB.
- Opciones de despliegue: inferencia via CLI con la libreria heartlib y el script infer.py; notebook de Google Colab (Mula_MyanmarSong_v2_0.ipynb); espacio ZeroGPU en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion se controla con el parametro max_sec (por ejemplo, 60 segundos de audio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mula_MyanmarSong_v2.0 | 3.938B | No disponible | Perdida de validacion 9.022 | Apache 2.0 | Hugging Face, Space ZeroGPU, Colab |
| HeartMuLa/HeartMuLa-oss-3B-happy-new-year | Aproximadamente 3B | No disponible | Perdida de validacion 9.823 | No disponible en la informacion | Hugging Face |
| freococo/Mula_MyanmarSong_v1.0 | No disponible | No disponible | Perdida de validacion 9.251 | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos de generacion musical comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al estar entrenado principalmente con canciones birmanas, el sesgo de dominio hacia ese idioma y sus generos es esperable.
- Riesgo de alucinacion: no se documenta; en generacion musical se traduce en posibles errores de pronunciacion o letras mal ajustadas al ritmo, aunque el autor recomienda lineas cortas con espacios y puntuacion "..." para mejorar la diccion.
- Limitaciones de contexto: la longitud de contexto no esta disponible; la duracion de audio se controla con max_sec.
- Las etiquetas son solo positivas: no se deben usar etiquetas negativas como "no acoustic guitar".
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base HeartMuLa y del codec HeartCodec, cuya licencia no aparece en la informacion disponible.
- El modelo depende de la libreria heartlib, con una instalacion no estandar que incluye un parche manual del archivo __init__.py y versiones fijadas de transformers, tokenizers, huggingface-hub, torchtune y torchao.
- El modelo tiene un uso limitado en la comunidad (112 descargas y 1 like en el momento de la consulta), por lo que la validacion externa es escasa.
- La fecha de creacion del repositorio es 2026-12-15, posterior a la fecha habitual de consulta; conviene verificar la vigencia de los enlaces y versiones de dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freococo/Mula_MyanmarSong_v2.0
- Demo ZeroGPU: https://huggingface.co/spaces/freococo/Mula_MyanmarSong_v2.0
- Notebook de Colab: https://huggingface.co/freococo/Mula_MyanmarSong_v2.0/blob/main/Mula_MyanmarSong_v2_0.ipynb
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B-happy-new-year
- Codec de audio: https://huggingface.co/HeartMuLa/HeartCodec-oss-20260123
- Dataset de letras: https://huggingface.co/datasets/freococo/tayawlay_myanmar_songs_lyrics
- Version anterior: https://huggingface.co/freococo/Mula_MyanmarSong_v1.0
- Repositorio heartlib: https://github.com/HeartMuLa/heartlib
