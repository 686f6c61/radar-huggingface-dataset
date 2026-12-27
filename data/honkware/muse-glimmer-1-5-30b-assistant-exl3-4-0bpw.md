# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw es un modelo drafter de decodificacion especulativa (tipo DFlash-2) cuantizado en formato EXL3 por Honkware a partir de `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo independiente: se carga como `draft_model` junto a un modelo objetivo Muse-Glimmer-1.5-30B (o su variante Unbound) cuantizado en EXL3 para acelerar la generacion mediante decodificacion especulativa.

La pieza ocupa 1.6 GB en disco a 4.0 bits por peso (3.99 efectivos), frente a los 5.2 GB de la version BF16 de referencia, y se construye con la herramienta pack-llama sobre el motor ExLlamaV3. Es relevante para desarrolladores que despliegan modelos Muse-Glimmer-1.5-30B en produccion y buscan reducir la latencia de inferencia sin perdida apreciable de aceptacion: con este drafter se alcanza una media de 4.11 tokens aceptados por paso en modo greedy (99.9 % del BF16) y 3.82 a temperatura 0.6 (100.0 % del BF16).

La ficha se centra en este artefacto cuantizado; los datos del modelo base (Muse-Glimmer-1.5-30B) solo se recogen cuando la informacion del repositorio los proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa; block_size=16, 5 capas) |
| Parametros totales | 853.725.440 (metadatos del Hub para este artefacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; asignacion por tensor: k/v=6, fc/q/o=5, down=4, up/gate=3; objetivo 4.0 bpw (3.99 efectivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (safetensors, libreria exllamav3) |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 (`DFlash2DraftModel`) de 5 capas y `block_size=16`, disenado para emparejarse con un modelo objetivo Muse-Glimmer-1.5-30B cuantizado en EXL3. La cuantizacion se realizo con pack-llama aplicando un metodo de Hessian OAS exacto enmascarado y acoplado al modelo objetivo, junto con `YAQA hout_diag` para el ajuste fino de pesos. Se emplea el codebook `mul1` de EXL3 y una asignacion no uniforme de bits por tensor (k/v=6, fc/q/o=5, down=4, up/gate=3) para mantener la aceptacion del drafter con solo 4.0 bpw.

El repositorio incluye los ficheros `recipe.yaml` y `pack_llama.yaml` para reproducir la cuantizacion, y declara compatibilidad con ExLlamaV3 1.7.5 (uso con `exllamav3 >= 1.7.6` o TabbyAPI). No se proporciona informacion sobre datos de entrenamiento, tokens vistos ni fases de RLHF/DPO del drafter o del modelo base en la documentacion disponible.

## Capacidades

- Decodificacion especulativa como drafter emparejado a Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-Unbound en EXL3.
- Generacion de borradores de hasta `block_size=16` tokens por paso para el modelo objetivo.
- Aceptacion media de 4.11 tokens por paso en modo greedy y 3.82 a temperatura 0.6 sobre un conjunto de 50 prompts multidisciplinar (codigo, matematicas, razonamiento, chat y salida estructurada).
- Integracion con ExLlamaV3 y TabbyAPI como `draft_model`.
- No es un modelo de proposito general: no genera respuestas por si mismo, no soporta tool calling, ni agentes, ni vision, ni audio, ni capacidades multilingues declaradas.
- No se describe ningun modo de razonamiento o etiquetas think en la documentacion disponible.

## Casos de uso

- Despliegue de Muse-Glimmer-1.5-30B en produccion con reduccion de latencia: cargar este drafter como `draft_model` en ExLlamaV3 o TabbyAPI permite aceptar entorno a 4 tokens por paso, acelerando la generacion de texto y de codigo sobre el modelo objetivo sin modificar la arquitectura del servidor.
- Generacion de codigo asistida en IDE: al servir el modelo objetivo con este drafter se reduce la latencia de autocompletado en escenarios de codigo, donde la aceptacion greedy de 4.11 tokens por paso favorece respuestas largas y repetitivas.
- Atencion al cliente y chat multi-turno: usar el drafter junto al modelo objetivo reduce el coste computacional por respuesta en conversaciones de chat; la aceptacion de 3.82 tokens por paso a temperatura 0.6 mantiene la calidad muestral.
- Razonamiento matematico y de multiples pasos: el conjunto de evaluacion del drafter incluye prompts de matematicas y razonamiento, lo que indica que la aceptacion se mantiene en respuestas con cadenas de derivacion.
- Salida estructurada (JSON, SQL) en pipelines de extraccion: al incluirse prompts de salida estructurada en el banco de 50 prompts, el drafter es adecuado para tareas de generacion muy predecible donde la aceptacion suele ser alta.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece variantes de 2.8, 3.0, 4.0, 6.0 y 8.0 bpw con sus metricas de aceptacion, lo que permite elegir el punto de equilibrio entre tamano en disco (1.3-2.8 GB) y rendimiento de decodificacion especulativa.
- Banco de pruebas de decodificacion especulativa: desarrolladores que investigan tecnicas de speculative decoding pueden usar las variantes y `recipe.yaml` para reproducir experimentos de cuantizacion acoplada al objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El repositorio proporciona, sin embargo, datos especificos de aceptacion del drafter (media de tokens aceptados por paso, $\tau$, sobre 50 prompts y 12.800 tokens por modo):

| Variante | Tamano | Greedy tau (% BF16) | t=0.6 tau (% BF16) |
|---|---|---|---|
| 2.8 bpw | 1.3 GB | 4.13 (100.3 %) | 3.74 (97.9 %) |
| 3.0 bpw | 1.3 GB | 4.12 (100.1 %) | 3.79 (99.2 %) |
| 4.0 bpw (este) | 1.6 GB | 4.11 (99.9 %) | 3.82 (100.0 %) |
| 6.0 bpw | 2.2 GB | 4.13 (100.2 %) | 3.84 (100.3 %) |
| 8.0 bpw | 2.8 GB | 4.12 (100.0 %) | 3.83 (100.1 %) |
| BF16 (referencia) | 5.2 GB | 4.12 (100.0 %) | 3.82 (100.0 %) |

Emparejado con `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`.

## Requisitos de hardware

- VRAM adicional para el drafter: 1.6 GB a 4.0 bpw, sumados a la VRAM del modelo objetivo Muse-Glimmer-1.5-30B (el artefacto objetivo no se detalla aqui).
- GPU recomendadas: no disponible de forma especifica; la decodificacion especulativa con ExLlamaV3 exige GPUs NVIDIA con soporte CUDA.
- Cabe en GPU de consumo: si, el drafter en si ocupa 1.6 GB y puede convivir con un objetivo cuantizado en GPUs de 24 GB (RTX 3090/4090) si el objetivo cabe en el resto de VRAM.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.6), TabbyAPI y, para descarga, `huggingface_hub` (`hf download`).
- Latencia y throughput estimados: no disponible; el repositorio solo cuantifica la aceptacion por paso ($\tau$), que es independiente del hardware.

## Comparativa con modelos similares

| Variante | Tamano | Greedy tau | t=0.6 tau | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw | 1.3 GB | 4.13 | 3.74 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw | 1.6 GB | 4.11 | 3.82 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw | 2.8 GB | 4.12 | 3.83 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant (BF16) | 5.2 GB | 4.12 | 3.82 | no disponible en el repo del cuantizador |

No se dispone de otros drafters de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como `draft_model` junto a un objetivo Muse-Glimmer-1.5-30B o Unbound en EXL3; cargado solo no genera respuestas utiles.
- Dependencia de version: el repositorio indica compatibilidad con ExLlamaV3 1.7.5 y requiere `>= 1.7.6` para usarse como drafter; versiones anteriores pueden no funcionar.
- No hay datos de sesgos ni de idiomas soportados del modelo base en esta ficha; el comportamiento etico y multilingue depende del modelo objetivo, no del drafter.
- Riesgo de alucinacion: inherente al modelo objetivo; el drafter solo propone tokens que el objetivo verifica, por lo que el riesgo proviene del objetivo y no del drafter en si.
- La aceptacion depende fuertemente de la coincidencia entre drafter y objetivo; el banco de evaluacion se realizo con `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`, y con otras cuantizaciones del objetivo los valores pueden variar.
- Licencia Apache-2.0 del artefacto; el uso comercial debe revisar tambien la licencia del modelo base y del objetivo, no incluida en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo (Muse-Glimmer-1.5-30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion Unbound: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2.8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Variante 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Variante 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
