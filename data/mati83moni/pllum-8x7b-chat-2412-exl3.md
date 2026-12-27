# Mati83moni/PLLuM-8x7B-chat-2412-EXL3

## Resumen

PLLuM-8x7B-chat-2412-EXL3 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo CYFRAGOVPL/PLLuM-8x7B-chat-2412, un LLM conversacional de arquitectura Mixture-of-Experts especializado en polaco y desarrollado por el consorcio PLLuM. La cuantizacion la ha realizado el usuario Mati83moni con exllamav3 v1.7.6 sobre una GPU NVIDIA L4 de 24 GB, comprimiendo los pesos originales de 87,0 GiB en BF16 hasta 20,71 GB (19,29 GiB) a 3,5 bits por peso en el decodificador y 6,0 bits en el cabezal de salida.

El modelo base deriva de Mixtral-8x7B-v0.1 y cuenta con aproximadamente 46,7B parametros totales con 2 expertos activos por token sobre 8 disponibles, 32 capas, dimension de embedding de 4.096 y una ventana de contexto configurada de 32.768 tokens (medida de forma practica hasta 16.384 en esta cuantizacion). Su relevancia actual reside en que permite ejecutar un MoE de casi 47B parametros en una unica GPU de 24 GB, algo inviable con los pesos originales en BF16, manteniendo un SQNR de capa de 28,6 a 33,2 dB en el decodificador y de 46,5 dB en `lm_head`.

La ficha describe unicamente el artefacto cuantizado; los detalles de entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixtralForCausalLM (Mixture of Experts disperso), 32 capas |
| Parametros totales | ~46,7B (8 expertos, 2 activos por token) |
| Parametros activos | ~12,9B (estimado a partir de 2/8 expertos; no declarado en la model card) |
| Longitud de contexto | 32.768 tokens segun config.json; medido hasta 16.384 en esta cuantizacion |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), codebook `mul1`; 3,5 bpw en decodificador y 6,0 bpw en `lm_head` |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 en 3 ficheros safetensors (rama `3.5bpw`, no en `main`) |
| Dimension de embedding | 4.096 |
| Dimension feed-forward | 14.336 por experto |
| Cabezas de atencion / KV (GQA) | 32 cabezas, 8 cabezas KV |
| Vocabulario | 32.003 tokens |
| RoPE theta | 1.000.000 |
| Precipitacion original | BF16 |
| Modelo base | CYFRAGOVPL/PLLuM-8x7B-chat-2412 (derivado de Mixtral-8x7B-v0.1) |
| Tamano del repo | 20,7 GB (19,29 GiB), 3 safetensors |
| Libreria | exllamav3 |
| Herramienta de cuantizacion | exllamav3 v1.7.6 |
| GPU de cuantizacion | NVIDIA L4 24 GB (Google Colab), 3 h 40 min |
| Calibracion | Por defecto (250 filas x 2.048 columnas) |
| SQNR | 28,6-33,2 dB por capa decodificadora; 46,5 dB en `lm_head` |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de tipo Mixtral con 32 capas, 8 expertos por capa y enrutamiento top-2. Cada experto tiene una dimension feed-forward de 14.336 y la atencion usa GQA con 8 cabezas KV sobre 32 cabezas de consulta, con RoPE theta de 1.000.000. El modelo base procede de Mixtral-8x7B-v0.1 y fue adaptado al polaco por el consorcio PLLuM; no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de este artefacto es la cuantizacion EXL3 con codebook `mul1`: las capas de embedding, normas y enrutador de expertos se mantienen sin cuantizar a 16 bpw; las proyecciones de atencion q/k/v/o y los pesos w1/w2/w3 de los expertos se cuantizan uniformemente a 3,5 bpw; y el `lm_head` se conserva a 6,0 bpw para preservar la precision de la distribucion de salida. El resultado son 3 ficheros safetensors que cargan en ExLlamaV3 y TabbyAPI.

## Capacidades

- Generacion de texto conversacional en polaco e ingles con formato de chat.
- Razonamiento de sentido comun y conocimiento general evaluado en benchmarks en polaco (Belebele, ARC-Challenge, Global PIQA, INCLUDE).
- Razonamiento de un solo paso sobre contexto largo: hasta 32.768 tokens en config, 16.384 medidos con cache KV de 8 bits.
- Inferencia eficiente por activacion dispersa: solo 2 de 8 expertos por token, lo que reduce el coste computacional frente a un modelo denso de parametros equivalentes.
- Integracion con servidores compatibles con la API de OpenAI via TabbyAPI y ExLlamaV3.
- Soporte de tool calling / function calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en polaco: el modelo gestiona conversaciones multi-turno de hasta 16.384 tokens con cache KV de 8 bits en una sola GPU de 24 GB, lo que permite desplegar asistencia en idioma polaco sin infraestructura de multiples GPU.
- Generacion de contenido editorial en polaco: redaccion y reescritura de articulos y documentacion corporativa aprovechando el entrenamiento especifico del consorcio PLLuM en ese idioma.
- Clasificacion y respuesta a preguntas sobre documentos extensos: con 32.768 tokens de contexto configurado (16.384 medidos), se puede cargar un informe completo y formular preguntas sobre su contenido.
- Evaluacion academica de cuantizacion: el artefacto sirve como caso de estudio reproducible para medir perdida de calidad de EXL3 frente al modelo BF16 en tareas en polaco (acc 75,67 en Belebele, 73,00 en Global PIQA).
- Investigacion en modelos MoE de bajo coste: permite estudiar el comportamiento de un Mixtral polaco con solo 2 expertos activos por token en tarjetas de 24 GB como la L4, la RTX 4090 o la RTX 3090 Ti.
- Prototipado en local con TabbyAPI: para desarrolladores que quieran exponer la API OpenAI-compatible en una estacion de trabajo con GPU consumer sin depender de servicios en la nube.
- Traduccion y adaptacion de contenidos entre polaco e ingles: el modelo declara soporte bilingue, por lo que puede emplearse en tareas de reformulacion y traduccion asistida en ambos sentidos.

## Benchmarks y rendimiento

Resultados declarados por el autor de la cuantizacion (EXL3 3,5 bpw, ejecutado en NVIDIA L4, lm-eval 0.4.13, 0-shot):

| Benchmark | Configuracion | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Belebele (polaco) | pol_Latn, test | accuracy | 75,67 | No (self-reported) |
| ARC-Challenge (polaco MT) | pl, test | accuracy | 46,16 | No (self-reported) |
| Global PIQA (polaco) | pol_latn, test | accuracy | 73,00 | No (self-reported) |
| INCLUDE (polaco) | Polish, test | accuracy | 57,85 | No (self-reported) |

No se han publicado resultados de benchmarks frente a modelos de la misma categoria en la informacion disponible, ni cifras del modelo original en BF16 para comparar directamente la perdida por cuantizacion.

## Requisitos de hardware

- VRAM minima practica: 19,29 GiB de pesos en la rama 3,5 bpw; con contexto corto el consumo total ronda los 20 GiB.
- Consumos medidos en NVIDIA L4 (22,0 GiB utilizables por CUDA), ExLlamaV3 1.7.6, batch size 1: 2.048 tokens y KV FP16 -> 19,81 GiB tras carga y 20,39 GiB de pico; 4.096 tokens -> 20,07 / 20,62 GiB; 8.192 tokens -> 20,55 / 21,13 GiB; 16.384 tokens con KV de 8 bits -> 20,62 / 21,21 GiB.
- 16.384 tokens con KV FP16 y 32.768 tokens (FP16 o 8 bits) fallan por memoria en la L4; el autor indica que el fallo en 16K FP16 fue por un margen pequeno (asignacion de 112 MiB con 89 MiB libres) y que otras GPUs de 24 GB pueden comportarse distinto, sin mediciones adicionales.
- GPUs recomendadas: NVIDIA L4, RTX 4090, RTX 3090/3090 Ti y tarjetas profesionales de 24 GB. Cabe en consumer GPU de 24 GB sin problemas hasta 8K de contexto en FP16 y hasta 16K con cache KV de 8 bits.
- Coste de cache KV: 128 KiB por token en FP16 (32 capas x 8 cabezas KV x 128 dimensiones x 2 x FP16); aproximadamente la mitad en 8 bits.
- Opciones de despliegue: ExLlamaV3 (libreria exllamav3) y TabbyAPI como servidor compatible con la API de OpenAI. No es compatible con llama.cpp, Ollama, vLLM o TGI, que no soportan EXL3.
- Latencia y throughput: no disponible (solo se midio VRAM con batch size 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento en polaco |
|---|---|---|---|---|---|---|
| PLLuM-8x7B-chat-2412-EXL3 (este) | ~46,7B (MoE, 2 activos) | 32.768 config / 16.384 medido | pl, en | Apache 2.0 | EXL3 3,5 bpw | Belebele 75,67; ARC-Ch 46,16; Global PIQA 73,00; INCLUDE 57,85 |
| CYFRAGOVPL/PLLuM-8x7B-chat-2412 (base) | ~46,7B (MoE) | 32.768 | pl, en | Apache 2.0 | BF16 (87,0 GiB) | No disponible en la informacion |
| Mixtral-8x7B-v0.1 (origen arquitectonico) | ~46,7B (MoE) | 32.768 | en, fr, it, de, es | Apache 2.0 | safetensors | No disponible en la informacion |
| Otros modelos PLLuM (p. ej. PLLuM-12B-chat-2512-EXL3) | 12B | no disponible | pl, en | Apache 2.0 | EXL3 | No disponible en la informacion |

## Limitaciones y advertencias

- Pesos alojados en la rama `3.5bpw`, no en `main`: si se descarga la rama por defecto no se obtienen los ficheros EXL3.
- Cuantizacion de 3,5 bpw: hay perdida de precision respecto al modelo base en BF16 (SQNR 28,6-33,2 dB en el decodificador), por lo que tareas sensibles al matiz pueden degradarse.
- Contexto maximo practico medido de 16.384 tokens con KV de 8 bits; 32.768 tokens y 16K con KV FP16 provocan OOM en GPU de 22 GiB utiles. En GPUs de 24 GB reales puede ser viable pero no esta medido.
- Solo se han ejecutado benchmarks declarados por el autor sin verificacion externa (campo `verified: false`); los datos de comparacion con el modelo original en BF16 no estan disponibles.
- Idiomas limitados a polaco e ingles: el rendimiento en espanol u otros idiomas no esta documentado y no debe asumirse.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasa de alucinacion.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado, por lo que no debe asumirse en produccion sin pruebas.
- La model card del modelo base realiza afirmaciones sobre el consorcio PLLuM y su entrenamiento que no pueden verificarse con la informacion disponible; se recomienda consultar arXiv:2511.03823 para obtener los detalles originales.
- Licencia Apache 2.0: permite uso comercial segun los terminos del modelo base, pero la cuantizacion no anade garantias adicionales ni exenciones de responsabilidad.
- Sin soporte en ecosistemas distintos de ExLlamaV3/TabbyAPI: no hay versiones GGUF ni integrales con vLLM, lo que limita el despliegue en infraestructura basada en esos servidores.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Mati83moni/PLLuM-8x7B-chat-2412-EXL3
- Rama de pesos 3,5 bpw: https://huggingface.co/Mati83moni/PLLuM-8x7B-chat-2412-EXL3/tree/3.5bpw
- Modelo base: https://huggingface.co/CYFRAGOVPL/PLLuM-8x7B-chat-2412
- Discusion de la comunidad que origino la cuantizacion: https://huggingface.co/CYFRAGOVPL/PLLuM-8x7B-chat-2412/discussions/1
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Paper asociado (arXiv:2511.03823): https://arxiv.org/abs/2511.03823
- Modelo original de arquitectura: https://huggingface.co/mistralai/Mixtral-8x7B-v0.1
