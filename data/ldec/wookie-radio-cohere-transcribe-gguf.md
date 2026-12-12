# LDec/wookie-radio-cohere-transcribe-gguf

## Resumen

Wookie-Radio Cohere Transcribe GGUF es una conversión a formato GGUF y cuantización Q8_0 de dos modelos de reconocimiento automático del habla (ASR) desarrollados por Cohere Labs: Cohere Transcribe 2.0 y Cohere Transcribe 2.0 Nano. La conversión la firma el usuario LDec y está pensada para ejecutar transcripción de audio en local, sin GPU, dentro de la aplicación Wookie-Radio (transcripción de pódcasts en el teléfono). No es una versión oficial de Cohere ni cuenta con su respaldo.

El repositorio incluye dos ficheros GGUF: el modelo completo (2.352.145.536 bytes, unos 2,35 GB) y la variante nano (527.580.960 bytes, unos 527 MB). El modelo completo declara 2.147.302.279 parámetros en sus pesos originales en safetensors. Ambos se cargan con transcribe.cpp 0.6.0 o superior, un runtime de inferencia en CPU.

La relevancia de esta ficha es práctica: permite desplegar un sistema ASR multilingüe (14 idiomas) en dispositivos sin acelerador gráfico, con verificación de integridad mediante SHA-256 y licencia Apache 2.0, lo que facilita su integración en aplicaciones móviles y de escritorio. La información disponible sobre arquitectura interna, entrenamiento y benchmarks es escasa, ya que la model card remite a las fichas originales de Cohere Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de Cohere Labs; detalles en la model card original) |
| Parametros totales | 2.147.302.279 (modelo completo, pesos safetensors originales) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) para ambos ficheros; pesos originales en BF16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors BF16) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base; se limita a indicar que los pesos originales en BF16, la configuración, el tokenizer y el tokenizer de alineación se empaquetaron en un único fichero GGUF mediante el script `convert_nano_gguf.py`, escrito a partir del cargador de transcribe.cpp 0.6.0. La cuantización se realizó con `transcribe-quantize` del mismo runtime, aplicando el preset Q8_0. No se realizó fine-tuning ni se modificó la arquitectura ni el vocabulario.

Al tratarse de una conversión, los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) no se detallan aquí y remiten a las model cards originales de CohereLabs/cohere-transcribe-2.0 y CohereLabs/cohere-transcribe-2.0-nano, que no forman parte de la información proporcionada. La innovación técnica destacable de este repositorio es la propia conversión: empaquetado de pesos, configuración y tokenizers en un solo GGUF y cuantización a 8 bits para inferencia en CPU.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) sobre audio en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción en dispositivo sin GPU, mediante el runtime transcribe.cpp en CPU.
- Dos perfiles de modelo: completo (unos 2,35 GB en Q8_0) y nano (unos 527 MB en Q8_0), para equilibrar calidad y footprint.
- Verificación de integridad de los ficheros mediante SHA-256, pensada para descargas automáticas desde aplicaciones cliente.
- No se documentan en esta ficha capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento; la información disponible no las menciona.

## Casos de uso

- Transcripción de pódcasts en el móvil: es el caso para el que se creó la conversión; la app Wookie-Radio descarga el GGUF, comprueba el SHA-256 y transcribe el audio en local con transcribe.cpp, sin depender de servicios en la nube.
- Subtitulado offline de vídeo y audio: integración del runtime en un pipeline de escritorio que procesa ficheros de audio y genera subtítulos en cualquiera de los 14 idiomas soportados.
- Actas y notas de reuniones: transcripción de grabaciones de voz en equipos sin GPU, usando la variante nano cuando el espacio en disco o la memoria son limitados.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo casi real en dispositivos de gama baja, al no requerir aceleración gráfica.
- Procesamiento por lotes en servidores sin GPU: transcripción masiva de archivos de audio aprovechando que el modelo corre en CPU con transcribe.cpp.
- Prototipado e investigación en ASR multilingüe: uso de los pesos cuantizados para experimentar con 14 idiomas sin necesidad de infraestructura de GPU.
- Archivado y búsqueda de contenido hablado: transcripción de archivos históricos de audio para indexación y búsqueda textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con transcribe.cpp, sin GPU.
- Memoria del sistema: el fichero completo ocupa unos 2,35 GB y el nano unos 527 MB; se recomienda disponer de RAM suficiente para cargar el modelo más el búfer de audio (no se especifica una cifra exacta en la información disponible).
- GPU recomendadas: no disponibles; el runtime indicado es de CPU.
- Compatibilidad con GPU de consumo: no es un requisito; el diseño apunta a ejecución en dispositivo sin acelerador.
- Opciones de despliegue: transcribe.cpp 0.6.0 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Wookie-Radio Cohere Transcribe (este repo) | 2.147.302.279 (completo); nano no disponible | no disponible | 14 | Apache 2.0 | GGUF Q8_0 |
| CohereLabs/cohere-transcribe-2.0 (original) | 2.147.302.279 | no disponible | 14 | Apache 2.0 | safetensors BF16 |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | Apache 2.0 | safetensors BF16 |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada. La diferencia principal entre el repositorio y los originales es el formato (GGUF cuantizado frente a safetensors BF16) y el footprint en disco.

## Limitaciones y advertencias

- No es una versión oficial de Cohere: el repositorio es una copia modificada bajo Apache 2.0 y no está respaldado por Cohere Labs.
- La cuantización Q8_0 puede introducir una pérdida de calidad frente a los pesos originales en BF16; no se han publicado métricas que cuantifiquen esa diferencia.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto o idioma; esos detalles remiten a las fichas originales.
- El runtime requerido es transcribe.cpp 0.6.0 o superior; no se garantiza compatibilidad con otros motores de inferencia GGUF.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar el aviso de copyright de Cohere Labs y el fichero NOTICE.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- La fecha de creación del repositorio (2026-12-11) y la ausencia de benchmarks propios aconsejan evaluar la calidad de transcripción en el dominio concreto antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LDec/wookie-radio-cohere-transcribe-gguf
- Modelo base completo: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
