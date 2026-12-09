# fihriaLab/fihrIA-ASR-1.7B-GGUF

## Resumen

fihrIA-ASR-1.7B-GGUF es la distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla fihrIA-ASR-1.7B, desarrollado por fihriaLab. Esta especializado en dariya, el arabe marroqui dialectal, y esta construido sobre la arquitectura Qwen3-ASR. El modelo resuelve el problema de la transcripcion fiable de habla dialectal marroqui, un dominio historicamente mal cubierto por los sistemas ASR multilingues genericos, y lo hace con salida nativa en escritura arabe y manejo robusto de code-switching con frances e ingles.

La relevancia del modelo reside en su perfil de rendimiento: con 1.591.682.048 parametros declara un 6,1% de SER (semantic error rate) en su conjunto de evaluacion, frente al 8,4% de Voxtral Mini 4B de Mistral y el 11,2% de MoulSot 1.7B, situandose como referencia entre los modelos ASR abiertos para dariya. La version GGUF esta pensada como ruta de ejecucion en CPU mediante el stack multimodal (mtmd) de llama.cpp, con un consumo de aproximadamente 2,6 GB de RAM en cuantizacion Q4_K_M a contexto de 8192.

El repositorio incluye tanto el modelo de lenguaje cuantizado como el proyector de audio (mmproj) necesario para procesar la senal acustica, junto con un clip de muestra y un cliente de referencia para `llama-server`. La licencia Apache 2.0 facilita su adopcion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer multimodal con torre de audio y proyector) |
| Parametros totales | 1.591.682.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card documenta `-c 8192` como ajuste de referencia) |
| Tipos de cuantizacion | Q4_K_M y BF16 (GGUF); mmproj siempre en BF16 |
| Idiomas soportados | ar, ary (dariya); code-switching con frances e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / mtmd) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, un diseno multimodal que combina un codificador de audio con un modelo de lenguaje y un proyector que alinea ambas modalidades. En el repositorio GGUF los componentes se distribuyen por separado: el modelo de lenguaje (`fihria-asr-1.7b-Q4_K_M.gguf` o `fihria-asr-1.7b-BF16.gguf`) y el proyector de audio (`mmproj-fihria-asr-1.7b-BF16.gguf`), que es obligatorio y no intercambiable con el de la variante 0.6B. El entrenamiento se realizo sobre un tokenizer de dariya compartido de 89.000 tokens y se evaluo bajo un protocolo unificado para toda la familia.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el tratamiento explicito del code-switching: el modelo transcribe de forma natural frases en las que se intercalan palabras en frances e ingles dentro de dariya hablado, y produce directamente escritura arabe optimizada para las estructuras linguisticas locales. La evaluacion se realizo con cuatro jueces LLM independientes sobre 508 clips.

## Capacidades

- Transcripcion de voz a texto en dariya con salida nativa en escritura arabe.
- Manejo robusto de code-switching dariya-frances e dariya-ingles en la misma frase.
- Procesamiento de audio mediante el stack multimodal `mtmd` de llama.cpp.
- Ejecucion en CPU con cuantizacion de 4 bits, orientada a portatiles y dispositivos edge.
- Variante de mayor precision (BF16) para maxima calidad en el mismo formato GGUF.
- Cliente de referencia (`transcribe.py`) basado solo en la biblioteca estandar para interactuar con `llama-server`.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes; el modelo es especificamente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en dariya: el modelo convierte audio de conversaciones reales en texto en escritura arabe, con contexto de 8192 tokens que permite procesar segmentos largos sin cortes frecuentes.
- Subtitulado de contenido audiovisual marroqui: integrado en un pipeline que trocee el audio y llame a `llama-server`, genera subtitulos que respetan el code-switching natural entre dariya y frances.
- Atencion al cliente por voz en Marruecos: transcripcion de llamadas para su posterior analisis o enrutamiento, con un consumo de unos 2,6 GB de RAM que permite desplegarlo en servidores modestos o incluso en portatiles.
- Investigacion linguistica sobre arabe dialectal: generacion de corpus transcritos de dariya para estudios de variacion y code-switching, aprovechando la salida en escritura arabe estandarizada.
- Digitalizacion de archivos de audio historicos o entrevistas de campo: el modelo funciona en CPU, lo que facilita el procesamiento por lotes en infraestructura sin GPU.
- Asistentes de voz embebidos en dispositivos edge: la cuantizacion Q4_K_M y el soporte de llama.cpp permiten integrar la transcripcion en equipos con recursos limitados.
- Verificacion y control de calidad de transcripciones: el clip de muestra incluido y el cliente de referencia permiten validar el despliegue antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card para las builds Q4_K_M (menor es mejor en SER y CER; mayor es mejor en throughput):

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Mistral Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio en held-out | 7,1% | 6,1% | 8,4% | 11,2% |
| DarijaCS CER (Prism / Probe, Q4) | 7,98 / 9,84% | 6,54 / 9,23% | 6,68 / 9,69% | 10,27 / 14,93% |
| Throughput en GPU | 255x tiempo real | 243x tiempo real | 34x | 147x |
| CPU de portatil, Q4 | 5,98x tiempo real | no disponible | no disponible | 3,06x |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Los repositorios safetensors reportan CER en BF16 (0.6B: 7,98 / 9,80%; 1.7B: 6,24 / 8,71%). Las cifras de Voxtral para DarijaCS son las publicadas por Mistral; el resto son reejecuciones de fihriaLab sobre los mismos clips. Los numeros held-out son la media de cuatro jueces LLM independientes sobre 508 clips.

## Requisitos de hardware

- RAM estimada en CPU: aproximadamente 2,6 GB con Q4_K_M a `-c 8192` (incluye unos 900 MB de cache KV); aproximadamente 4,7 GB con BF16 GGUF al mismo contexto.
- Ficheros en disco: 1.000 MB (modelo Q4_K_M) + 642 MB (mmproj BF16); o 3.188 MB (BF16 GGUF) + 642 MB (mmproj).
- GPU: para maxima precision y throughput se recomienda usar la version BF16 safetensors con el backend `qwen-asr` o vLLM; las builds GGUF son la ruta de CPU.
- Cabe en CPU de portatil estandar; no se documentan requisitos de VRAM para la ruta GPU en esta model card.
- Despliegue: llama.cpp con `llama-server` o `llama-mtmd-cli`, build 9199 (`39cf5d619`, 2026-05-17) o posterior. Builds anteriores cargan los ficheros sin error pero producen salida fluida con palabras silenciosamente incorrectas.
- Throughput declarado: 243x tiempo real en GPU para el 1.7B; la variante 0.6B alcanza 255x en GPU y 5,98x en CPU de portatil a 4 bits.
- El mmproj debe mantenerse en BF16; cuantizarlo ahorra poco y no esta validado para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fihrIA-ASR-1.7B | 1,59B | no disponible | 6,1% | Apache 2.0 | safetensors y GGUF |
| fihrIA-ASR-0.6B | no disponible | no disponible | 7,1% | Apache 2.0 | safetensors y GGUF |
| Mistral Voxtral Mini 4B | 4B | no disponible | 8,4% | no disponible | no disponible |
| MoulSot 1.7B | 1,7B | no disponible | 11,2% | no disponible | no disponible |

El 1.7B de fihriaLab obtiene el mejor SER de la comparativa con menos parametros que Voxtral Mini 4B y un throughput en GPU notablemente superior (243x frente a 34x tiempo real). La variante 0.6B sacrifica algo de precision (7,1% SER) a cambio de una huella mucho menor y velocidad en CPU.

## Limitaciones y advertencias

- Especifico de dariya: no esta disenado para arabe estandar ni para otros dialectos; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion y de palabras silenciosamente incorrectas si se usa una build de llama.cpp anterior a la 9199; es imprescindible verificar la version.
- El mmproj del 1.7B no es intercambiable con el del 0.6B; emparejar componentes incorrectos invalida los resultados.
- No se documentan sesgos especificos ni el impacto de la calidad del audio en la transcripcion; la evaluacion se realizo sobre 508 clips, una muestra limitada.
- La model card no detalla el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de acentos, ruido de fondo o dominios especializados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-ASR.
- La cuantizacion del codificador de audio no esta validada; mantener el mmproj en BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Modelo base en safetensors (1.7B): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Variante 0.6B en safetensors: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Variante 0.6B en GGUF: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
