# lly0571/Ming-3.0-asr-tiny-FP8

## Resumen

Ming-3.0-asr-tiny-FP8 es una cuantizacion en FP8 del modelo de reconocimiento automatico del habla Ming-3.0-asr-tiny, desarrollado originalmente por el equipo de inclusionAI (Bailing). El modelo base combina el backbone linguistico Ling-tiny-v3 con un codificador de audio para transcribir voz en chino y en ingles, cubriendo tambien dialectos regionales y permitiendo reconocimiento contextual mediante hotwords o dialogo previo. Esta version concreta la publica el usuario lly0571 como build cuantizado en FP8 W8A8.

El modelo resuelve la transcripcion de voz a texto en un unico interfaz, con soporte de reconocimiento consciente del contexto (Context ASR), lo que mejora la precision sobre terminos de dominio especifico al recibir listas de palabras clave o contexto conversacional. Es relevante porque reduce el peso de los expertos MoE del backbone de lenguaje a FP8, manteniendo el codificador de audio y otras capas en BF16, lo que abarata la inferencia sin requerir reentrenamiento.

El checkpoint tiene aproximadamente 9.180 millones de parametros totales, un repositorio de 11,4 GB y esta publicado bajo licencia MIT. La cuantizacion afecta unicamente a las proyecciones de los expertos enrutados del backbone de lenguaje (capas 1 a 23), dejando intactos el codificador de audio, los bloques de atencion, los expertos compartidos, la capa densa 0 y la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de audio + backbone de lenguaje MoE Ling-tiny-v3) |
| Parametros totales | 9.182.405.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (E4M3) en expertos enrutados MoE; resto en BF16 |
| Idiomas soportados | chino (zh), ingles (en); dialectos regionales en evaluacion |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, formato float-quantized) |

## Arquitectura y entrenamiento

El modelo base Ming-3.0-asr-tiny combina el backbone de lenguaje Ling-tiny-v3, de tipo Mixture of Experts, con un codificador de audio. La arquitectura es un transformer multimodal en el que el audio se procesa mediante el codificador y se integra en el backbone de lenguaje para generar la transcripcion. El backbone consta de 24 capas mas una cabeza MTP (multi-token prediction), donde la capa 0 es densa y las capas 1 a 23 contienen los expertos enrutados.

Esta build FP8 cuantiza exclusivamente las proyecciones de los expertos enrutados (`mlp.experts.{i}.{gate_proj,up_proj,down_proj}`) en las capas 1 a 23, en total 8.832 capas lineales de experto. Se emplea un esquema FP8 W8A8 (E4M3) con escalas estaticas por tensor para los pesos y escalas min-max estaticas por tensor para las activaciones, sin grupos ni empaquetado. La calibracion se realizo con 192 clips de chino e ingles de FLEURS (384 ejemplos, batch size 1, semilla 42), activando todos los expertos enrutados para que todos reciban escalas. Se genero con llm-compressor 0.15.0 y compressed-tensors 0.20.1 sobre Transformers 5.21.0, PyTorch 2.14.1 y Python 3.12 en una unica GPU. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en chino e ingles mediante un unico interfaz.
- Reconocimiento de dialectos regionales, evaluado en 15 conjuntos de prueba que incluyen cantonés, minnan y shanghainés.
- Context ASR: acepta hotwords o contexto de dialogo como parte del prompt de transcripcion para mejorar terminos de dominio.
- Transcripcion de voz dificil, evaluada en habla con ruido y en cinco dominios de aplicacion.
- Salida con identificacion de idioma y transcripcion separadas por tabulador.
- Decodificacion greedy con soporte de `no_repeat_ngram_size` y limite configurable de tokens nuevos (256 por defecto).
- Soporte de pistas de idioma (`--language-hint zh` / `--language-hint en`).
- Procesamiento de audio de hasta 60 segundos con seleccion de chunks mel (3000 frames hasta 30 s, 6000 frames por encima).

## Casos de uso

- Transcripcion de reuniones y llamadas en chino e ingles: el modelo procesa audio de hasta 60 segundos por fragmento y permite concatenar resultados, adecuado para generar actas automaticas con terminologia especifica.
- Subtitulado automatico de contenido audiovisual: la salida con idioma identificado y transcripcion separadas por tabulador facilita la generacion de subtitulos bilingues en pipelines de postproduccion.
- Reconocimiento contextual en dominios especializados: al pasar hotwords (nombres propios, farmacos, terminos tecnicos) en el prompt, mejora la precision sobre vocabulario que un ASR generico confundiria.
- Atencion al cliente por voz: la capacidad de Context ASR permite inyectar el contexto de la conversacion previa para mantener coherencia en nombres de productos y entidades.
- Transcripcion de dialectos regionales: cubre cantonés, minnan y shanghainés, util para servicios de transcripcion en mercados del sur de China.
- Despliegue en produccion con coste reducido: la cuantizacion FP8 de los expertos MoE disminuye el peso y acelera la inferencia en GPUs con soporte FP8, manteniendo el codificador de audio en BF16 para preservar calidad.
- Investigacion en ASR: sirve como base cuantizada para experimentos de reconocimiento contextual y evaluacion de dialectos sobre FLEURS y otros conjuntos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion sobre 15 conjuntos de dialectos, habla con ruido y cinco dominios de aplicacion, pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,4 GB; con pesos FP8 en los expertos y BF16 en el resto, se estima un uso en torno a 12-16 GB de VRAM, aunque no se dispone de cifra oficial.
- GPU recomendadas: GPUs con soporte de FP8 (H100, H200, L40S, A100 con kernels compatibles) para aprovechar la cuantizacion; en GPUs sin FP8 la build puede ejecutarse pero sin la ventaja de velocidad.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) por capacidad de VRAM, aunque el rendimiento FP8 en estas tarjetas es limitado.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (ruta oficial documentada); vLLM es compatible con el formato compressed-tensors, aunque no se confirma soporte explicito para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.12, Linux, CUDA, PyTorch 2.11.0, torchaudio 2.11.0, Transformers 5.12.1, fla-core 0.5.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-3.0-asr-tiny-FP8 | 9,18 B | no disponible | zh, en, dialectos | MIT | Hugging Face |
| Ming-3.0-asr-tiny (base) | 9,18 B | no disponible | zh, en, dialectos | MIT | Hugging Face (inclusionAI) |
| Whisper large-v3 | no disponible en la informacion | no disponible | multilingue | MIT | Hugging Face (OpenAI) |

La comparativa con Whisper se incluye por categoria (ASR multilingue), pero no se dispone de datos de rendimiento comparables en la informacion proporcionada. El modelo base Ming-3.0-asr-tiny es la referencia directa: esta build FP8 solo modifica el formato de los expertos, por lo que la calidad deberia ser proxima a la del original.

## Limitaciones y advertencias

- Solo soporta chino e ingles de forma declarada; otros idiomas no estan cubiertos.
- El reconocimiento de dialectos se limita a los 15 conjuntos evaluados; no se garantiza cobertura de todos los dialectos.
- No se dispone de datos de benchmarks que permitan verificar la perdida de precision introducida por la cuantizacion FP8 frente al modelo base.
- Riesgo de alucinacion inherente a modelos generativos: puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con habla solapada.
- La cuantizacion solo afecta a expertos enrutados; el resto en BF16 implica que el ahorro de memoria es parcial.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que anade superficie de riesgo en produccion.
- La licencia MIT permite uso comercial, pero el autor de la cuantizacion es un tercero (lly0571) y no el equipo original; conviene validar la build antes de desplegarla.
- La model card del repositorio cuantizado no incluye la evaluacion completa del modelo base; los datos de dialectos y dominios provienen de la documentacion de inclusionAI.
- Procesa audio de un solo turno; no esta pensado para flujos de audio continuo de larga duracion sin fragmentacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lly0571/Ming-3.0-asr-tiny-FP8
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-asr-tiny
- Codigo y cookbook: https://github.com/inclusionAI/Ming-3.0-asr
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/google/fleurs
- PyTorch (versiones anteriores): https://pytorch.org/get-started/previous-versions/
