# KonoyoBC/TWNM

## Resumen

TWNM (The World is Not Mono) es una familia de checkpoints publicados por KonoyoBC como reproduccion open source del trabajo homonimo de la Universidad de Pekin (You, Wei y Qu, 2026), orientado a dotar de comprension espacial a los grandes modelos de audio-lenguaje. El modelo procesa audio espacial en formato de ambisonicos de primer orden (first-order ambisonics, FOA) de cuatro canales en lugar de audio mono, y genera texto mediante un pipeline `audio-text-to-text`.

El repositorio, de aproximadamente 1,0 GB, no contiene un unico modelo empaquetado, sino ocho checkpoints `.pt` correspondientes a cuatro etapas de entrenamiento: codificadores espaciales de cuatro canales FOA y lineas base (EINV2, Sp-ACCDOA) en la etapa 1, un proyector hibrido espacial-semantico en la etapa 2, ajuste supervisado (SFT) FOA completo frente a un control monoaural de canal W en la etapa 3, y una etapa final SAPO FOA completa en la etapa 4. La inferencia requiere combinarlos con el decodificador `AF3-Qwen2.5-7B` y el codificador semantico nativo AF3 Whisper, segun la guia del repositorio de codigo.

Su relevancia radica en que la mayoria de los audio-language models actuales asumen entrada mono y pierden informacion direccional; TWNM propone una arquitectura que preserva la geometria de la escena sonora. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se publico el 16 de diciembre de 2026 bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model con codificador espacial FOA de 4 canales (etapa 1) y proyector hibrido espacial-semantico (etapa 2) acoplado a decodificador AF3-Qwen2.5-7B |
| Parametros totales | no disponible (el decodificador base AF3-Qwen2.5-7B implica ~7B, pero el repo no desglosa parametros) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt` de PyTorch) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro etapas documentadas en el repositorio. La etapa 1 entrena codificadores espaciales sobre audio FOA de cuatro canales, con dos fases (fase I sintetica y fase II de adaptacion a STARSS23), ademas de dos lineas base de referencia (`stage1_einv2_v2_phase2` y `stage1_sp_accdoa_v2_phase2`). La etapa 2 entrena un proyector hibrido espacial-semantico que conecta la representacion espacial con el espacio del codificador semantico nativo AF3 Whisper. La etapa 3 aplica SFT con dos configuraciones: un control monoaural sobre el canal W (`stage3_w_only_sft`) y el ajuste FOA completo con proyector y LoRA (`stage3_full_foa_sft`). La etapa 4 aplica SAPO sobre FOA completo, tambien con proyector y LoRA (`stage4_sapo_full`).

El decodificador de lenguaje es `AF3-Qwen2.5-7B`, y el codificador semantico es el AF3 Whisper nativo; ambos se combinan con los checkpoints publicados segun la guia de inferencia y entrenamiento del repositorio `github.com/Konoyo-014/TWNM`. La composicion exacta del dataset de entrenamiento, el numero de tokens y el uso de RLHF o DPO no se detallan en la informacion disponible.

## Capacidades

- Comprension de audio espacial en formato first-order ambisonics (FOA) de cuatro canales, frente a modelos de audio que asumen entrada monoaural.
- Generacion de texto condicionada por audio (`pipeline_tag: audio-text-to-text`).
- Capacidad de describir escenas sonoras con informacion direccional y de localizacion, segun el objetivo declarado del trabajo.
- Comparacion interna entre variantes FOA completo y control monoaural de canal W, lo que permite analisis controlados del efecto de la informacion espacial.
- Lineas base EINV2 y Sp-ACCDOA incluidas para evaluacion comparativa de la etapa 1.
- Idiomas: ingles.
- Soporte de tool calling, agentes, vision, thinking mode y audio generativo: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de escenas sonoras en produccion audiovisual: el modelo puede recibir grabaciones FOA de cuatro canales y generar descripciones textuales que incluyan donde ocurre cada sonido, algo imposible con un modelo monoaural.
- Indexado semantico de bibliotecas de audio espacial: generar metadatos textuales direccionales para archivos FOA almacenados y habilitar busqueda por contenido y posicion.
- Investigacion en percepcion auditiva y psicoacustica: usar las variantes FOA completo y control W para aislar experimentalmente la contribucion de las pistas espaciales.
- Evaluacion de modelos con el benchmark acompanante `KonoyoBC/TWNM-FOA-Benchmark` y el evaluador online `KonoyoBC/TWNM-FOA-Evaluator`, como referencia reproducible para nuevos modelos de audio espacial.
- Robotica y agentes que operan en entornos con microfonos ambisonicos: interpretar eventos sonoros con direccion para complementar la percepcion visual.
- Reproduccion academica: servir como base para laboratorios que quieran reproducir o extender el trabajo de la Universidad de Pekin, dado que el codigo y los checkpoints estan publicados bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,0 GB en disco y el decodificador base es AF3-Qwen2.5-7B (~7B parametros), lo que situa la inferencia en el rango habitual de modelos de 7B, aunque el repo no publica cifras de memoria.
- GPU recomendadas: no disponible; al depender de un decodificador de ~7B, las clases de GPU habituales para ese tamano (A100, H100, RTX 4090) son compatibles siempre que el stack de AF3 soporte el dispositivo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: los checkpoints se distribuyen como `.pt` de PyTorch y la guia de inferencia esta en `github.com/Konoyo-014/TWNM`; no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada espacial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TWNM (KonoyoBC) | decodificador AF3-Qwen2.5-7B incluido, total no disponible | no disponible | FOA 4 canales | Apache 2.0 | 8 checkpoints en HF, repo de codigo en GitHub |
| Modelos audio-language monoaurales (categoria general) | no disponible | no disponible | Mono | no disponible | no disponible |
| EINV2 y Sp-ACCDOA (lineas base incluidas en el repo) | no disponible | no disponible | FOA 4 canales | no disponible | incluidas como checkpoints de etapa 1 |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente (16 de diciembre de 2026) sin validacion independiente conocida.
- Los checkpoints corresponden a una reproduccion open source del trabajo original, no a los pesos oficiales de la Universidad de Pekin; los resultados pueden diferir de los del paper.
- No se publican resultados de benchmarks ni metricas de evaluacion en la informacion disponible, por lo que el rendimiento real es desconocido.
- Requiere obligatoriamente el decodificador AF3-Qwen2.5-7B y el codificador AF3 Whisper nativo para funcionar; los `.pt` no son autocontenidos.
- Solo soporta ingles segun la metadata del modelo.
- No se indica si los checkpoints SAPO tienen restricciones adicionales mas alla de Apache 2.0; conviene revisar la licencia del decodificador base AF3-Qwen2.5-7B antes de uso comercial.
- El pipeline de inferencia no esta integrado en servidores estandar (vLLM, TGI, Ollama), lo que anade coste de ingenieria para llevarlo a produccion.
- No se detalla la longitud de contexto, lo que impide evaluar su idoneidad para conversaciones o audios de larga duracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KonoyoBC/TWNM
- Paper (arXiv 2601.02954): https://huggingface.co/papers/2601.02954
- Repositorio de codigo: https://github.com/Konoyo-014/TWNM
- Benchmark FOA: https://huggingface.co/datasets/KonoyoBC/TWNM-FOA-Benchmark
- Evaluador online: https://huggingface.co/spaces/KonoyoBC/TWNM-FOA-Evaluator
