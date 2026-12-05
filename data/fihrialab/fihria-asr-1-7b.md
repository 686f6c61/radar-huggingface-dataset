# fihriaLab/fihrIA-ASR-1.7B

## Resumen

fihrIA-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) especializado en dariya, el árabe dialectal marroquí. Lo desarrolla fihriaLab, un laboratorio de investigación e IA centrado en modelos fundacionales de voz y lenguaje para dariya, y se distribuye como un ajuste fino (fine-tune) del modelo Qwen3-ASR-1.7B de Alibaba. El modelo resuelve un problema concreto y poco cubierto por los sistemas ASR comerciales: la transcripción fiable de habla dariya con cambio de código (code-switching) natural hacia francés e inglés, algo habitual en el habla real de Marruecos.

La arquitectura es la de Qwen3-ASR (encoder de audio, proyector multimodal y modelo de lenguaje) con 1.909.159.552 parámetros totales en precisión BF16, y se apoya en un tokenizador compartido de 89.000 tokens específico para dariya. El repositorio contiene los pesos sin cuantizar en safetensors (3,82 GB), pensados para despliegue en GPU NVIDIA; para CPU existe una build GGUF separada.

Su relevancia actual radica en que, según la model card, establece un nuevo estado del arte entre los modelos ASR de dariya con pesos abiertos: alcanza un 6,1 % de SER medio en retención, frente al 8,4 % de Voxtral Mini 4B de Mistral y el 11,2 % de MoulSot 1.7B, y funciona a 243 veces tiempo real en una H100. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (encoder de audio + proyector multimodal + modelo de lenguaje), registrada en transformers como `qwen3_asr` |
| Parametros totales | 1.909.159.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); Q4_K_M en la build GGUF |
| Idiomas soportados | ar, ary (dariya); con cambio de código a francés e inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-1.7B y conserva su arquitectura de tres componentes: un encoder de audio que convierte la señal en representaciones, un proyector multimodal que las alinea con el espacio del modelo de lenguaje y un modelo de lenguaje que genera la transcripción. La innovación principal del ajuste es un tokenizador compartido de 89.000 tokens diseñado para dariya, que cubre las particularidades ortográficas y léxicas del dialecto y permite una salida nativa en escritura árabe optimizada para las estructuras lingüísticas locales.

El entrenamiento se orientó explícitamente al cambio de código: el modelo transcribe frases mixtas en las que aparecen palabras en francés e inglés insertadas en dariya hablada. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. La familia incluye dos tamaños (0.6B y 1.7B) entrenados bajo un protocolo de evaluación unificado, y el 1.7B se presenta como el techo de precisión de la familia.

## Capacidades

- Reconocimiento automático del habla en dariya con salida directa en escritura árabe.
- Manejo robusto de cambio de código: transcribe frases mixtas con palabras en francés e inglés embebidas en dariya.
- Transcripción y formateo nativo en árabe, optimizado para las estructuras lingüísticas locales.
- Inferencia por lotes (batching) mediante el backend vLLM para alto rendimiento.
- Despliegue en CPU mediante la build GGUF con llama.cpp (cuantización Q4_K_M).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en dariya: el modelo convierte audio de conversaciones reales en texto en escritura árabe, gestionando las mezclas de francés e inglés que aparecen de forma natural en el habla marroquí.
- Subtitulado y accesibilidad para medios marroquíes: permite generar subtítulos de vídeo y audio en dariya, un contenido que los sistemas ASR genéricos transcriben con alta tasa de error.
- Atención al cliente por voz: integrado en un pipeline de ASR, transcribe las llamadas de usuarios que hablan dariya con términos técnicos o comerciales en francés, facilitando el análisis y el enrutamiento posterior.
- Documentación clínica y administrativa dictada: transcripción de notas dictadas por profesionales que alternan dariya y francés, con salida en árabe que puede revisarse y archivarse.
- Investigación lingüística y sociolingüística: generación de corpus transcritos de habla dariya para estudios de cambio de código, con la ventaja de un tokenizador específico de 89k tokens.
- Procesamiento por lotes a gran escala: gracias al backend vLLM y a su throughput de 243 veces tiempo real en una H100, es adecuado para transcribir archivos de audio masivos en servidores con GPU.
- Despliegue en entornos sin GPU: la build GGUF Q4 permite transcripción en CPU de portátil, útil para aplicaciones de campo o edge donde no hay acelerador disponible.

## Benchmarks y rendimiento

Datos publicados en la model card (SER y CER: menor es mejor; throughput: mayor es mejor):

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| SER medio en retención (↓) | 7,1 % | 6,1 % | 8,4 % | 11,2 % |
| DarijaCS CER Prism / Probe, BF16 (↓) | 7,98 / 9,80 % | 6,24 / 8,71 % | 6,68 / 9,69 % | 10,27 / 14,93 % |
| Throughput en H100 (↑) | 255× tiempo real | 243× tiempo real | 34× | 147× |
| CPU de portátil, Q4 (↑) | 5,98× | no disponible | no disponible | 3,06× |
| Huella BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | no disponible | no disponible |

Las cifras de retención son la media de cuatro jueces LLM independientes sobre 508 clips. Los valores CER de la build Q4 GGUF también se publican (0.6B: 7,98 / 9,84 %; 1.7B: 6,54 / 9,23 %). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para BF16 (3,82 GB de pesos más caché KV y activaciones).
- GPU recomendadas: NVIDIA con soporte CUDA; el rendimiento medido en la model card se obtuvo en una H100.
- GPU de consumo: no se documenta explícitamente, pero con ~8 GB de VRAM en BF16 cabe en tarjetas de consumo de gama alta con 8 GB o más; para menos VRAM, usar la build GGUF Q4.
- Despliegue: `qwen-asr==0.0.6` con backend transformers o `qwen-asr[vllm]==0.0.6` para alto rendimiento; en CPU, llama.cpp con la build GGUF.
- Latencia y throughput: 243 veces tiempo real en una H100 (BF16); en CPU de portátil con Q4, la variante 0.6B alcanza 5,98 veces tiempo real. La inferencia BF16 en CPU es impracticable según la model card.
- Disco: unos 6 GB para el entorno virtual de `qwen-asr`, que arrastra las ruedas CUDA de PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | SER medio (↓) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fihrIA-ASR-1.7B | 1,9 B | ASR dariya, fine-tune de Qwen3-ASR | 6,1 % | Apache 2.0 | Pesos abiertos (safetensors y GGUF) |
| fihrIA-ASR-0.6B | no disponible | ASR dariya, misma familia | 7,1 % | Apache 2.0 | Pesos abiertos (safetensors y GGUF) |
| Mistral Voxtral Mini 4B | 4 B (aproximado) | ASR multilingüe generalista | 8,4 % | no disponible en la información | Pesos abiertos |
| MoulSot 1.7B | 1,7 B | ASR dariya | 11,2 % | no disponible en la información | Pesos abiertos |

La comparativa se limita a las métricas de la model card; no se dispone de datos de contexto ni de otros benchmarks para el resto de modelos.

## Limitaciones y advertencias

- Sesgos: al estar especializado en dariya, puede tener un rendimiento inferior en otras variedades de árabe o en habla con acentos muy alejados del corpus de entrenamiento; la model card no documenta sesgos específicos.
- Alucinación: como todo modelo generativo de transcripción, puede producir texto plausible que no corresponde al audio, especialmente con ruido de fondo o solapamiento de hablantes.
- Limitaciones de idioma: cubre ar y ary con cambio de código a francés e inglés; no se garantiza su comportamiento en otros idiomas.
- Longitud de contexto: no se especifica en la información disponible, lo que limita la planificación de transcripciones de audio largo sin segmentar.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-ASR del que deriva.
- Producción: la inferencia BF16 en CPU no es viable; es obligatorio usar GPU o la build GGUF. El entorno `qwen-asr` exige Python 3.10–3.12 y drivers CUDA compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- Build GGUF del 1.7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- Modelo 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Build GGUF del 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- Demo en vivo (Space): https://huggingface.co/spaces/fihria/fihrIA-ASR-Demo
- Repositorio de inferencia qwen-asr: https://github.com/QwenLM/Qwen3-ASR
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Web del laboratorio: https://fihria.ma/
- Publicaciones: https://fihria.ma/papers/
- Estadísticas del modelo: https://openmodelstats.com/models/fihrialab/fihria-asr-1.7b-gguf
