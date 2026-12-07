# AMAImedia/NOESIS-Whisper3-1.6B-Large-Turbo-Darwin-99LANG-ONNX-INT8

## Resumen

NOESIS-Whisper3-1.6B-Large-Turbo-Darwin-99LANG-ONNX-INT8 es una variante de despliegue en ONNX con cuantizacion INT8 de un modelo de reconocimiento automatico del habla (ASR) derivado de OpenAI Whisper. Lo publica AMAImedia, organizacion dirigida por Ilia Bolotnikov, dentro de su plataforma NOESIS de automatizacion de doblaje multilingue y bajo el marco interno DHCF-FNO. El modelo parte de una fusion por promediado de codificadores de `openai/whisper-large-v3` y `openai/whisper-large-v3-turbo`, conservando el decodificador de la version large-v3, y expone el resultado como dos grafos ONNX separados (codificador y decodificador) con tensores en formato external-data.

La relevancia practica esta en el empaquetado: alrededor de 1,543 millones de parametros comprimidos a INT8 en un repositorio de 1,845 GB, ejecutable con onnxruntime en CPU, CUDA o DirectML. Eso permite desplegar ASR multilingue de clase Whisper Large en entornos sin GPU dedicada o con VRAM muy limitada, algo que el modelo original en BF16 no facilita. El autor lo posiciona explicitamente como componente auxiliar de identificacion de idioma, marcas de tiempo a nivel de palabra y transcripcion de respaldo en 99 idiomas, subordinado a su modelo principal de produccion omniASR-CTC-7B.

No obstante, conviene leer la ficha con cautela: la model card esta redactada en un tono promocional, incluye llamadas a donaciones y no aporta resultados de evaluacion. La ficha que sigue separa lo verificable en la informacion disponible de lo que es simplemente afirmacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder con fusion por promediado de codificadores (Darwin encoder-averaged merge) |
| Parametros totales | 1.543.490.560 (~1,543B) en el modelo fuente; el repo ONNX no expone metadatos de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s por segmento, no declarada en la model card) |
| Tipos de cuantizacion | INT8 per-channel en ONNX; el autor menciona una fuente BF16 y quants GGUF/MoE en su linea de trabajo, pero no se incluyen en este repositorio |
| Idiomas soportados | 99 (los 99 de Whisper); la model card lista 30 en el campo `language` y el tag declara 99 |
| Licencia | MIT (atribucion a OpenAI Whisper y a NOESIS) |
| Formato de pesos | ONNX con external-data (`.onnx` + `.data`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusion de pesos. El codificador de 32 capas se obtiene promediando tensor a tensor los codificadores de whisper-large-v3 (peso 0,55) y whisper-large-v3-turbo (peso 0,45); el decodificador de 32 capas se conserva intacto del large-v3. La dimension del modelo es 1280 y el vocabulario 51.866 tokens, coherente con la familia Whisper Large. El resultado es un encoder-decoder clasico con atencion completa, sin atencion lineal, SSM ni decodificacion especulativa.

No hay informacion sobre el volumen de datos de entrenamiento ni sobre fases de RLHF o DPO, porque no hubo entrenamiento: la model card solo declara el dataset `openai/whisper-multilingual` como referencia de origen. La innovacion declarada es el propio esquema de fusion (codificador promediado con pesos fijos) y el empaquetado INT8 con grafos ONNX separados y tensores external-data, que reduce el peso a aproximadamente 1,6 veces menos que la fuente BF16. La cuantizacion es per-channel, lo que suele preservar mejor la precision que la per-tensor en modelos de audio, aunque no se aportan mediciones de degradacion.

## Capacidades

- Transcripcion automatica de voz multilingue en los 99 idiomas de Whisper, con 30 idiomas listados de forma explicita en los metadatos (ingles, ruso, chino, japones, coreano, espanol, frances, aleman, portugues, italiano, arabe, hindi, bengali, turco, vietnamita, tailandes, indonesio, neerlandes, polaco, ucraniano, persa, rumano, griego, sueco, hebreo, checo, hungaro, finlandes, noruego y danes).
- Identificacion de idioma (language ID) como tarea auxiliar declarada por el autor.
- Marcas de tiempo a nivel de palabra, segun la model card.
- Transcripcion de respaldo (fallback) en pipelines donde el modelo principal no cubre un idioma o falla.
- Ejecucion en CPU mediante onnxruntime, con backend CUDA o DirectML opcional.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Subtitulado y doblaje multilingue: el modelo encaja como primer paso del pipeline NOESIS para transcribir material audiovisual en cualquiera de los 99 idiomas y generar marcas de tiempo por palabra que alimenten la sincronizacion labial.
- Servicio de transcripcion en servidores sin GPU: al pesar 1,845 GB en INT8 y ejecutarse en onnxruntime CPU, permite montar un endpoint de ASR en una maquina modesta, sin depender de CUDA.
- Deteccion de idioma previa al enrutado: usar la salida de language ID para decidir a que modelo o cola enviar cada audio en un sistema con varios motores especializados.
- Transcripcion de respaldo en produccion: cuando el modelo principal (omniASR-CTC-7B en el ecosistema del autor) no cubre un idioma o devuelve baja confianza, este Whisper fusionado actua como segunda opinion.
- Procesamiento por lotes de archivos historicos: indexacion de archivos de audio y video de una organizacion para busqueda por texto, aprovechando el bajo coste de inferencia en CPU.
- Prototipado y evaluacion local: investigadores que quieran comparar el efecto del promediado de codificadores v3/turbo sin montar infraestructura GPU, gracias a que el formato ONNX es portable entre sistemas.
- Integracion en aplicaciones de escritorio: el backend DirectML permite embeber ASR en aplicaciones Windows sin requerir una GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, CER, MMLU ni ninguna otra metrica, ni comparaciones cuantitativas con whisper-large-v3 o whisper-large-v3-turbo. Tampoco se documenta la perdida de precision introducida por la cuantizacion INT8 respecto a la fuente BF16.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,845 GB decimal (1,718 GiB); en inferencia hay que sumar activaciones y el grafo, por lo que un presupuesto de 2 a 3 GB de memoria es razonable, aunque el autor no lo especifica.
- GPU recomendadas: no declaradas. Cualquier GPU con 4 GB o mas deberia alojar el modelo en INT8; el autor menciona CUDA y DirectML como backends.
- GPU de consumo: si, cabe en tarjetas de gama media y en portatiles; el propio autor cita una RTX 3060 Laptop de 6 GB como equipo de trabajo para cuantizaciones de esta clase.
- Despliegue: onnxruntime (CPU, CUDA, DirectML). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. No se aportan mediciones de RTF (real-time factor) ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NOESIS-Whisper3-1.6B ONNX INT8 | ~1,543B | no disponible (30 s por segmento, estandar Whisper) | 99 | MIT | ONNX INT8 |
| openai/whisper-large-v3 | ~1,55B | 30 s por segmento | 99 | MIT | safetensors, PyTorch |
| openai/whisper-large-v3-turbo | ~809M | 30 s por segmento | 99 | MIT | safetensors, PyTorch |
| openai/whisper-medium | ~769M | 30 s por segmento | 99 | MIT | safetensors, PyTorch |

La comparacion de rendimiento no es posible: no hay datos de WER publicados para este modelo. La ventaja diferencial frente a los originales de OpenAI es el tamano de despliegue y la portabilidad del formato ONNX INT8; la desventaja es la ausencia de evaluacion independiente y el hecho de ser una fusion no validada por terceros.

## Limitaciones y advertencias

- No hay ninguna evaluacion publicada: se desconoce si el promediado de codificadores mejora, iguala o degrada el WER respecto a whisper-large-v3 original. La fusion con pesos 0,55/0,45 parece elegida de forma empirica y no documentada.
- La cuantizacion INT8 puede degradar la precision en acentos, audio con ruido o idiomas de bajos recursos; no se cuantifica esa perdida.
- La model card es promocional, incluye solicitudes de donacion y enlaces a plataformas de pago, y contiene etiquetas internas (`vendored-internal`, `r-never-delete-without-explicit-consent`) que no aportan informacion tecnica verificable.
- El autor lo declara componente auxiliar y subordinado a omniASR-CTC-7B; no esta pensado como motor ASR principal de produccion segun sus propias notas.
- La lista de idiomas es inconsistente entre el campo `language` (30 idiomas) y el tag/README (99); conviene verificar el comportamiento real por idioma antes de confiar en los menos frecuentes.
- Riesgo de alucinacion tipico de Whisper: repeticiones en bucles, texto inventado en silencios o musica y traduccion no solicitada cuando se usa la tarea de traduccion.
- Los ficheros `.data` externos son obligatorios; si se copian solo los `.onnx`, el modelo no carga. Esto complica el empaquetado en contenedores y CDN.
- Licencia MIT, por lo que el uso comercial esta permitido, pero se debe conservar la atribucion a OpenAI y a NOESIS.
- El numero de descargas (67) y de likes (0) indica una adopcion muy baja: no hay comunidad que haya reportado fallos ni validado el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImedia/NOESIS-Whisper3-1.6B-Large-Turbo-Darwin-99LANG-ONNX-INT8
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de referencia: https://huggingface.co/datasets/openai/whisper-multilingual
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
