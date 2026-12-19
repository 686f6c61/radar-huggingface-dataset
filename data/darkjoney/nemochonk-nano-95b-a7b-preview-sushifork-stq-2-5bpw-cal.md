# DarkJoney/NemoChonk-Nano-95B-A7B-Preview-SushiFork-STQ-2.5bpw-cal

## Resumen

NemoChonk-Nano-95B-A7B-Preview-SushiFork-STQ-2.5bpw-cal es una cuantizacion derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95,2 mil millones de parametros totales y 6,7 mil millones activos. La ficha la publica el usuario DarkJoney como un paquete para la rama fork `DarkJoney/sushi@feat/mistral-5-nemochonk` de la implementacion independiente Sushi, orientada a Apple Silicon con Metal.

El pack aplica cuantizacion STQ (Sushi Tensor Quantization) calibrada a unos 2,5 bits por peso sobre los expertos enrutados, manteniendo el resto de componentes en MXFP8, BF16 o f32 segun el caso. El resultado ocupa 40 GB en disco y esta pensado para ejecutarse en Apple Silicon con 64 GB o mas de memoria unificada, con los expertos residentes. Es relevante porque demuestra una via practica de comprimir un MoE de ~95B a un tamano manejable en hardware de consumo de gama alta, con una perdida de calidad medida (KLD medio de 0,037 nats frente al modelo oficial).

El modelo acepta entrada de texto e imagenes. No es cargable por la version publicada de Sushi: requiere la rama fork mencionada, con `model_type = "nemochonk"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, `model_type = "nemochonk"` en Sushi fork; base Mistral 5 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ K2.5 calibrada (~2,5 bpw) en expertos enrutados; MXFP4 en expertos de la cabeza MTP; MXFP8 en proyecciones qscaled; BF16 en el resto; f32 en parametros de routing/mixing |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (atribucion: 2026 - Mistral) |
| Formato de pesos | safetensors (libreria `sushi`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B de parametros totales y 6,7B activos por token, identificado en la model card como Mistral 5 Nano Preview. Incluye una cabeza MTP (multi-token prediction) con expertos propios, que en este pack se mantienen en MXFP4. La arquitectura se ejecuta en Sushi con `model_type = "nemochonk"`.

La cuantizacion STQ K2.5 se aplico sobre los expertos enrutados (w12: gate+up / down) y se calibro con 32.768 tokens capturados de entrada a expertos, mitad prosa y mitad codigo. El resto de pesos se conserva en MXFP8 para las proyecciones qscaled (sin perdida frente a los pesos oficiales en rejilla FP8), BF16 en el resto y f32 en los parametros de routing y mixing. La evaluacion de calidad se hizo contra un port CPU en PyTorch del forward oficial (codigo vLLM de `mistral/Mistral5-NemoChonk-Preview`: expertos MXFP4 exactos, BF16 qscaled ajustado a FP8 y cache de atencion dispersa FP8). Para referencia, la version sin cuantizar servida por Sushi obtiene KLD medio de 0,00084 y top-1 de 191/192 frente al mismo profesor. No se dispone de datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala con solo 6,7B de parametros activos por token.
- Entrada multimodal: la model card indica entrada de texto e imagenes.
- Prediccion multi-token (cabeza MTP) integrada en la arquitectura.
- Capacidades de codigo: la calibracion de la cuantizacion incluye un 50 % de tokens de codigo, lo que sugiere uso previsto en tareas de programacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think), audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el pack esta disenado para ejecutarse en Macs con 64 GB o mas de memoria unificada con los expertos residentes, lo que permite usar un MoE de 95,2B en un portatil o sobremesa sin GPU dedicada.
- Desarrollo y depuracion de la implementacion Sushi: sirve como pack de referencia para validar la rama `feat/mistral-5-nemochonk` y el formato de paquetes STQ calibrados.
- Asistencia de programacion en local: la calibracion con un 50 % de tokens de codigo y la naturaleza MoE (6,7B activos) lo hacen adecuado para autocompletado y generacion de codigo en entornos sin conexion.
- Analisis de documentos e imagenes: al aceptar entrada de imagenes, puede usarse para tareas de comprension de capturas, diagramas o documentos escaneados en flujos locales.
- Evaluacion de calidad de cuantizacion: el pack incluye metricas reproducibles (KLD 0,037 nats, top-1 182/192) que permiten comparar variantes de cuantizacion sobre el mismo modelo base.
- Prototipado de investigacion sobre MoE cuantizados: util para estudiar el impacto de STQ a 2,5 bpw en expertos enrutados frente a alternativas como MXFP4 o MXFP8.
- Servicio interno de bajo volumen: aunque la licencia restringe el uso como Model-as-a-Service, puede desplegarse internamente en organizaciones por debajo del umbral de facturacion indicado.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| KLD medio vs. profesor oficial | 0,037 nats | Version sin cuantizar en Sushi: 0,00084 nats |
| Top-1 (4 prompts x 48 tokens = 192) | 182/192 | Version sin cuantizar en Sushi: 191/192 |
| Tamano en disco | 40 GB | Repo: 42,5 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son las de fidelidad de cuantizacion frente al forward oficial descritas arriba.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 64 GB o mas en Apple Silicon, con los expertos residentes; el pack ocupa 40 GB en disco.
- GPU recomendadas: Apple Silicon con Metal (requisito explicito de la model card). No se indica soporte para GPU NVIDIA u otras.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 64 GB o mas de memoria unificada. No hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: unicamente Sushi en la rama fork `DarkJoney/sushi@feat/mistral-5-nemochonk` (Zig 0.17.1, build con `scripts/build-mlx.sh`). No es cargable por la version publicada de Sushi ni se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-SushiFork-STQ-2.5bpw-cal | 95,2B | 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight | HF, requiere Sushi fork |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight | HF, servido por Sushi |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base sin cuantizar: este pack reduce el tamano a 40 GB a cambio de un KLD medio de 0,037 nats y 182/192 de top-1 frente a 0,00084 nats y 191/192 del original. No se dispone de datos sobre modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es cargable por la version publicada de Sushi: requiere la rama fork `feat/mistral-5-nemochonk` con `model_type = "nemochonk"` y un layout de paquete distinto.
- La cuantizacion a ~2,5 bpw introduce degradacion medible: KLD medio de 0,037 nats frente a 0,00084 del modelo sin cuantizar, y 10 tokens de diferencia en top-1 sobre 192.
- Licencia restrictiva: operar un negocio de Model-as-a-Service o el uso por organizaciones con ingresos anuales superiores a 1.000 millones de dolares requiere un acuerdo separado con Mistral.
- Requiere atribucion: 2026 - Mistral.
- Hardware muy especifico: solo Apple Silicon con Metal y 64 GB o mas de memoria unificada; sin soporte documentado para CUDA.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificarlo.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser un derivado cuantizado de un modelo preview, conviene validar en produccion.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de 95,2B/6,7B provienen de la model card.
- Modelo preview: la version base es una preview, por lo que puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/DarkJoney/NemoChonk-Nano-95B-A7B-Preview-SushiFork-STQ-2.5bpw-cal
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Rama fork de Sushi: https://github.com/DarkJoney/sushi/tree/feat/mistral-5-nemochonk
- Repositorio Sushi: https://github.com/DarkJoney/sushi
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
