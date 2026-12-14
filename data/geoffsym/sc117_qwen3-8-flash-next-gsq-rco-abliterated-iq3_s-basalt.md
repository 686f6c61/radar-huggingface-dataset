# geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt

## Resumen

`geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt` es un paquete de pesos en formato Basalt (no safetensors ni GGUF directo) para servir el modelo Qwen3.8-Flash-Next, una variante MoE multimodal de Qwen, en su version "abliterated" (sin rechazo) y cuantizada a IQ3_S. El autor del empaquetado es `geoffsym`, que parte del GGUF cuantizado por `SC117` (a su vez derivado de la cuantizacion GSQ-RCO de ISTA-DASLab) y reutiliza el proyector de vision, el tokenizador y el drafter MTP del paquete `jesdga/Qwen3.8-Flash-Next-Basalt`.

El modelo resuelve el despliegue de un MoE multimodal de gran tamano (el fichero pesa 81,86 GiB) en una unica GPU de consumo con 16 GB de VRAM, descargando parte del prefill a CPU y usando KV cache en int8, con una ventana de contexto de 262.144 tokens. Es relevante ahora porque el motor Basalt 0.6.0+ permite ejecutar modelos MoE de este calibre en NVIDIA Blackwell (`sm_120`) con decodificacion especulativa MTP, algo que con vLLM o llama.cpp no es viable en ese hardware.

La ficha se apoya exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos de arquitectura interna, datos de entrenamiento y benchmarks estandar (MMLU, HumanEval, etc.) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) sobre Qwen3.8-Flash-Next; incluye proyector de vision y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo; `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen), empaquetado en formato Basalt con KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (el modelo base Qwen/Qwen3.8-Flash-Next queda bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt (fichero unico `.basalt`); origen GGUF IQ3_S en dos shards |
| Tamano del paquete | 87.891.346.515 bytes (81,86 GiB) |
| SHA-256 | `6a956c02abc4edf7162dbb8d1bd1da2b0f7d6313fa35e11d0abccc87102b42fc` |
| Motor requerido | Basalt 0.6.0+ sobre NVIDIA Blackwell (`sm_120`) |
| Pipeline | image-text-to-text |
| Descargas / likes | 63.698 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, una arquitectura MoE de Qwen con capacidad multimodal (entrada de imagen y texto). El paquete Basalt anade tres secciones copiadas del paquete `jesdga/Qwen3.8-Flash-Next-Basalt` mediante `--sections-from`: el proyector de vision, el tokenizador y el drafter MTP (multi-token prediction) usado para decodificacion especulativa. La cuantizacion de los pesos proviene de una cadena de conversiones: Qwen3.8-Flash-Next original, cuantizacion GSQ-RCO de ISTA-DASLab, GGUF IQ3_S de SC117 con modificacion "abliterated" (eliminacion de direcciones de rechazo) y, finalmente, conversion a Basalt con `tools/convert/convert.py`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La unica innovacion tecnica documentada en esta ficha es el uso de decodificacion especulativa con el drafter MTP (76,1 % de aceptacion de borradores en la medicion publicada) y la descarga parcial del prefill a CPU (`--prefill-cpu-share 0.55`) para encajar el modelo en 16 GB de VRAM.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano, con ventana de contexto de hasta 262.144 tokens.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con proyector de vision copiado del paquete Basalt de referencia.
- Decodificacion especulativa mediante drafter MTP, con 76,1 % de aceptacion de borradores en la configuracion medida.
- Variante "abliterated": el autor indica que se han eliminado las direcciones de rechazo del modelo base, lo que reduce las negativas a responder peticiones.
- KV cache en int8 (`--kv int8`) para reducir huella de memoria en contextos largos.
- Vision en modo dinamico (`--vision dynamic`), que ajusta la carga del proyector de vision segun la peticion.
- No hay informacion publicada sobre soporte de tool calling, function calling, agentes o modo "thinking" en esta ficha.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo admite hasta 262.144 tokens de contexto y entrada de imagen, por lo que puede procesar informes extensos con figuras o capturas integradas en una sola pasada, sin trocear el documento.
- Asistencia de codigo en local: al ejecutarse en una RTX 5060 Ti de 16 GB con 47,8 t/s de decodificacion, es viable como asistente de programacion en estacion de trabajo sin depender de la nube, siempre que el usuario acepte la variante abliterated.
- Procesamiento de capturas de pantalla y UI: el pipeline image-text-to-text permite describir o extraer informacion de interfaces, diagramas y graficos en flujos automatizados de documentacion.
- Investigacion sobre alineacion y seguridad: la variante abliterated es un objeto de estudio util para comparar el comportamiento del modelo con y sin direcciones de rechazo, midiendo tasas de cumplimiento en prompts sensibles.
- Evaluacion de motores de inferencia: el paquete incluye configuracion de serving y cifras de prefill/decode, lo que lo convierte en un banco de pruebas reproducible para comparar Basalt con otros motores (vLLM, llama.cpp) en GPUs Blackwell.
- Prototipado de asistentes multimodales en entornos con VRAM limitada: la combinacion de KV int8, prefill parcial en CPU y vision dinamica permite servir un MoE de 81,86 GiB en 16 GB de VRAM con 52,55 GiB de RAM del sistema.
- Analisis de imagenes medicas o tecnicas en entornos aislados: al ser un paquete local con licencia Apache 2.0 para el empaquetado, puede desplegarse en infraestructura sin conexion externa, aunque las limitaciones de licencia del modelo base deben revisarse.

## Benchmarks y rendimiento

Medicion publicada por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.6.2.271.g695c8ab7f`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 457,7 | 47,8 | 76,1 % | 14,04 | 52,55 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,04 GiB medidos con contexto de 262.144 tokens, KV int8 y `--prefill-cpu-share 0.55` en una RTX 5060 Ti de 16 GB.
- RAM del sistema: 52,55 GiB medidos en la misma configuracion; se recomienda al menos 64 GB de DDR4.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) es requisito del motor Basalt 0.6.0+; la medicion se hizo en RTX 5060 Ti 16 GB. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB (y presumiblemente en otras Blackwell de 16 GB o mas), siempre que se disponga de 64 GB de RAM y se use el reparto de prefill a CPU.
- Opciones de despliegue: Basalt 0.6.0+ (`basalt-inference serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato `.basalt`.
- Latencia y throughput: 457,7 t/s de prefill y 47,8 t/s de decode a 262.144 tokens de contexto y 2.048 de profundidad de prompt, con 76,1 % de aceptacion de borradores MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt` | no disponible (MoE) | 262.144 | Basalt | Apache 2.0 (empaquetado); Qwen Community License 1.0 (base) | Requiere Basalt 0.6.0+ y GPU Blackwell |
| `SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF` | no disponible (MoE) | no disponible | GGUF IQ3_S (2 shards) | Apache 2.0 | Origen del empaquetado; ejecutable con motores GGUF |
| `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF` | no disponible (MoE) | no disponible | GGUF GSQ-RCO | no disponible | Cuantizacion de referencia sin modificacion abliterated |
| `jesdga/Qwen3.8-Flash-Next-Basalt` | no disponible (MoE) | no disponible | Basalt | no disponible | Paquete Basalt de referencia; fuente de vision, tokenizer y MTP |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparados mas alla de lo indicado, por lo que la comparativa es estructural y no de rendimiento.

## Limitaciones y advertencias

- La variante "abliterated" elimina direcciones de rechazo del modelo base; el comportamiento en prompts sensibles puede ser inapropiado para productos orientados al publico general y requiere filtros externos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados de fidelidad, matematicas ni codigo para esta cuantizacion IQ3_S.
- La cuantizacion IQ3_S (3 bits) degrada la calidad respecto al modelo original; no se han publicado evaluaciones de la perdida de rendimiento frente a pesos de mayor precision.
- El modelo base Qwen/Qwen3.8-Flash-Next esta bajo Qwen Community License 1.0, con restricciones adicionales respecto a Apache 2.0; el uso comercial del paquete debe revisar ambas licencias.
- Requiere NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; no es ejecutable en GPUs anteriores (Ampere, Ada) ni en motores GGUF estandar sin reconversion.
- El formato `.basalt` no es portable a vLLM, llama.cpp, Ollama ni TGI; el despliegue queda ligado al motor Basalt.
- La configuracion medida depende de 64 GB de RAM y de descargar el 55 % del prefill a CPU; en maquinas con menos RAM el rendimiento caera o el modelo no cargara.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- El paquete tiene 81,86 GiB y un unico fichero; la descarga y el almacenamiento requieren espacio considerable.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt
- Modelo base GGUF: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
