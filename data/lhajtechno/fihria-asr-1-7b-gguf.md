# LhajTechno/fihrIA-ASR-1.7B-GGUF

## Resumen

fihrIA-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos desarrollado por fihrIA Lab y publicado en Hugging Face por el usuario LhajTechno en formato GGUF para su uso con llama.cpp. Está especializado en dariya marroquí (árabe dialectal de Marruecos, código `ary`) y en situaciones de code-switching, es decir, frases en las que se intercalan palabras en francés o inglés dentro de una conversación en dariya. Forma parte de una familia de dos tamaños (0.6B y 1.7B) construida sobre Qwen3-ASR con un tokenizador compartido de 89.000 tokens entrenado para dariya.

La relevancia de este modelo radica en que cubre un nicho poco atendido: la transcripción fiable de habla dialectal marroquí con mezcla de idiomas, un escenario muy común en la vida real pero mal cubierto por los modelos ASR generalistas. Según la model card, el 1.7B alcanza un 6,1 % de SER medio en datos held-out frente al 8,4 % de Voxtral Mini 4B de Mistral y el 11,2 % de MoulSot, y con la cuantización Q4_K_M mantiene el rendimiento mientras reduce el peso en disco a unos 1.000 MB más el proyector de audio `mmproj` en BF16 de 642 MB.

El repositorio contiene únicamente los pesos GGUF (Q4_K_M y BF16) y el proyector de audio, pensados para la ruta de CPU vía llama.cpp con su pila multimodal `mtmd`. Para GPU se recomienda el repositorio de safetensors BF16 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-ASR (modelo de lenguaje + torre de audio multimodal); no se detalla mas en la model card |
| Parametros totales | 1.591.682.048 (aprox. 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M y BF16 para el modelo de lenguaje; el `mmproj` solo en BF16 |
| Idiomas soportados | `ar` (arabe) y `ary` (dariya marroqui), con code-switching frances e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / mtmd) |

## Arquitectura y entrenamiento

La model card indica que fihrIA-ASR esta basado en Qwen3-ASR y entrenado con un tokenizador compartido de 89.000 tokens especifico para dariya. La familia se evalua bajo un protocolo unificado y se ofrece en dos tamanos: un 0.6B orientado a despliegue en borde y un 1.7B concebido como el techo de precision. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

En cuanto a la arquitectura de despliegue, el modelo se empaqueta para la pila multimodal (`mtmd`) de llama.cpp: el reconocimiento de audio requiere dos componentes, el modelo de lenguaje y su proyector de audio `mmproj` correspondiente. La model card advierte que las torres de audio de las variantes 0.6B y 1.7B no son intercambiables y que el `mmproj` debe mantenerse en BF16, ya que su cuantizacion no ha sido validada. Se indica que se necesita llama.cpp build 9199 (`39cf5d619`, 2026-05-17) o posterior; versiones anteriores cargan los ficheros sin error pero producen palabras incorrectas de forma silenciosa.

## Capacidades

- Reconocimiento automatico del habla para dariya marroquí con salida nativa en escritura arabe.
- Code-switching robusto: transcribe frases que mezclan dariya con frances e ingles.
- Formato de salida optimizado para estructuras linguisticas locales.
- Variante 0.6B optimizada para ejecucion en tiempo real en CPU de portatil.
- Variante 1.7B orientada a maxima precision (techo de calidad de la familia).
- Conversacional segun las etiquetas del Hub.
- No se mencionan capacidades de tool calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Transcripcion de atencion al cliente en dariya: el modelo procesa conversaciones telefonicas o de chat de voz en arabe dialectal marroqui con palabras intercaladas en frances, un patron habitual en Marruecos, y devuelve texto en escritura arabe listo para indexar.
- Subtitulado de contenido audiovisual local: permite generar subtitulos de videos, podcasts o programas emitidos en dariya con mezcla de idiomas, aprovechando la ventana de contexto de 8192 tokens para segmentos largos.
- Despliegue en borde y portatil: con el Q4_K_M y el `mmproj` BF16 el modelo ocupa unos 1.000 MB + 642 MB en disco y unos 2,6 GB de RAM a `-c 8192`, lo que permite transcripcion en equipos sin GPU.
- Procesamiento de llamadas y grabaciones internas: integrable en un servidor llama.cpp para transcribir lotes de grabaciones de reuniones o entrevistas en un entorno de empresa marroqui.
- Investigacion linguistica sobre dariya y code-switching: el tokenizador de 89.000 tokens especifico para dariya y la salida en arabe nativo facilitan corpus anotados y estudios de variacion dialectal.
- Pipeline de accesibilidad para servicios publicos: transcripcion en tiempo casi real de interacciones orales en dariya en ventanillas o call centers, con coste de infraestructura bajo al correr sobre CPU.

## Benchmarks y rendimiento

Los datos publicados corresponden a las builds Q4_K_M de la familia y comparan con Mistral Voxtral Mini 4B y MoulSot 1.7B. Las cifras de SER se obtienen como media de cuatro jueces LLM independientes sobre 508 clips held-out; las de Voxtral en DarijaCS son las publicadas por Mistral.

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio held-out (menor mejor) | 7,1 % | 6,1 % | 8,4 % | 11,2 % |
| CER DarijaCS Prism / Probe, Q4 (menor mejor) | 7,98 / 9,84 % | 6,54 / 9,23 % | 6,68 / 9,69 % | 10,27 / 14,93 % |
| Throughput GPU (mayor mejor) | 255x tiempo real | 243x tiempo real | 34x | 147x |
| CPU portatil, Q4 (mayor mejor) | 5,98x | no disponible | no disponible | 3,06x |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Los repositorios de safetensors reportan CER en BF16: 7,98 / 9,80 % para el 0.6B y 6,24 / 8,71 % para el 1.7B. La model card no publica MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al tratarse de un modelo ASR.

## Requisitos de hardware

- RAM/VRAM estimada para el 1.7B Q4_K_M: unos 2,6 GB de RAM a `-c 8192`, incluyendo aproximadamente 900 MB de cache KV; bajar `-c` reduce el consumo.
- RAM estimada para el 1.7B BF16 GGUF: unos 4,7 GB a `-c 8192`.
- CPU portatil o borde: el 1.7B Q4_K_M es la configuracion publicada para evaluacion en CPU; no se reporta factor de tiempo real en portatil para el 1.7B (si para el 0.6B: 5,98x a 4 bits).
- GPU: la model card indica usar el repositorio BF16 safetensors con `qwen-asr` / transformers, o con vLLM para batching de alto throughput; no detalla GPU concretas (A100, H100, RTX 4090) ni VRAM para GPU.
- Despliegue: llama.cpp con pila `mtmd` (build 9199 o superior) para GGUF; vLLM y transformers para safetensors.
- Throughput en GPU citado para la familia Q4: 243x tiempo real para el 1.7B y 255x para el 0.6B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER held-out | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| fihrIA-ASR 1.7B (este) | 1,7B | 8192 tokens | 6,1 % | apache-2.0 | GGUF + safetensors |
| fihrIA-ASR 0.6B | 0,6B | 8192 tokens | 7,1 % | apache-2.0 | GGUF + safetensors |
| Mistral Voxtral Mini 4B | 4B | no disponible | 8,4 % | no disponible | no disponible |
| MoulSot 1.7B | 1,7B | no disponible | 11,2 % | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar especializado en dariya marroqui, su cobertura fuera de ese dialecto o de arabe moderno estandar no esta garantizada.
- Riesgo de alucinacion: la model card advierte que versiones antiguas de llama.cpp (anteriores al build 9199) cargan los pesos sin error pero generan palabras incorrectas de forma silenciosa.
- Compatibilidad de componentes: el `mmproj` 1.7B no es intercambiable con el 0.6B; el `mmproj` debe usarse en BF16 porque su cuantizacion no ha sido validada.
- Contexto e idioma: la configuracion evaluada usa `-c 8192`; reducir o exceder ese tamano afecta a la precision segun la propia documentacion.
- Licencia apache-2.0, permisiva para uso comercial, siempre que se cumplan sus condiciones de atribucion.
- El repositorio GGUF es la ruta CPU; para produccion en GPU la model card remite a los safetensors BF16.
- Las cifras de SER y CER son autoreportadas por fihrIA Lab y se basan en jueces LLM sobre 508 clips held-out; no se han incluido resultados de benchmarks generales de lenguaje.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/LhajTechno/fihrIA-ASR-1.7B-GGUF
- Modelo base (safetensors BF16, 1.7B): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Variante 0.6B (safetensors): https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Variante 0.6B (GGUF): https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Variante 1.7B (GGUF): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
