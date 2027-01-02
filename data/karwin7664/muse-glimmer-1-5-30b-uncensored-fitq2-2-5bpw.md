# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw es un checkpoint cuantizado del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 en Hugging Face. Emplea el formato de cuantizacion trellis FITQ 2.0 (v2.0.1) a 2,50 bits por peso (bpw), lo que reduce un modelo originalmente de gran tamano a aproximadamente 11,7 GB en repositorio, con 9,53 GiB dedicados al motor de texto y 1,35 GiB al codificador visual fq6 (10,88 GiB de pesos en GPU).

El objetivo principal es ofrecer un modelo multimodal image-text-to-text ejecutable en GPU de 12 GB de VRAM, dejando margen para cache KV de 32k tokens y activaciones. La cuantizacion incluye un proceso de "healing" de escalas por fila con +0 B adicionales que, segun el autor, redujo la KL de validacion un 9,95 % (macro -10,82 %) frente al modelo BF16 original.

La licencia Apache-2.0 del modelo base se conserva verbatim. Los datos publicados no detallan la arquitectura interna, el numero de parametros activos ni la composicion del dataset de entrenamiento, por lo que varios campos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; metadatos limitados) |
| Parametros totales | 3.931.761.808 (metadatos del Hub; el checkpoint es cuantizado a 2,50 bpw) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; el autor indica margen para cache KV de 32k+ tokens en GPU de 12 GB |
| Tipos de cuantizacion | FITQ 2.0 (v2.0.1) trellis, 2,50 bpw; redondeo trellis de dos lados H_out; encoders fq6 para la parte visual |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (trellis) |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que se distribuye como modelo multimodal de tipo image-text-to-text. La cuantizacion se realizo con la herramienta Morrowmake/fitq v2.0.1 (codigo Apache-2.0). El proceso aplica un redondeo trellis de dos lados sobre la salida H_out y una comprobacion de "healing" de escalas por fila con 0 bytes extra (--heal), evaluada directamente contra el modelo BF16 original mediante fitq eval. Segun el autor, esa fase redujo la KL de validacion un 9,95 % (macro -10,82 %).

El checkpoint esta orientado a maximizar la calidad en texto puro dentro de una GPU de 12 GB: 9,53 GiB de pesos de texto y 1,35 GiB de codificador visual fq6, sumando 10,88 GiB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto multimodal: entrada de imagen y texto con salida en texto (pipeline image-text-to-text).
- Conversacion multi-turno: etiquetado como conversational en el pipeline del Hub.
- Razonamiento y generacion de lenguaje general en el modelo base, aunque no se documentan benchmarks especificos.
- Modo "uncensored": el modelo base esta destilado para reducir restricciones de contenido; se advierte que esto implica mayor riesgo de respuestas inapropiadas.
- Compatible con motores de inferencia CUDAXceed (v1.1.0) para ejecucion nativa en Tensor Cores; tambien con forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- No se documentan capacidades de tool calling, function calling, agentes o modo thinking en la ficha.

## Casos de uso
- Despliegue en GPU de 12 GB: el checkpoint cabe en una RTX 3060 12 GB, RTX 4070 12 GB o RTX 3080 12 GB con margen para cache KV de 32k tokens, lo que permite servir un VLM en hardware de consumo.
- Descripcion de imagenes y generacion de texto a partir de imagenes: util en pipelines de accesibilidad, catalogacion de productos o moderacion visual.
- Analisis de documentos con imagenes: el margen de contexto permite manejar conversaciones extensas o paginas escaneadas con preguntas encadenadas.
- Prototipado de asistentes conversacionales multimodales en local, sin depender de API externas, gracias a la licencia Apache-2.0.
- Investigacion sobre cuantizacion trellis a 2,5 bpw: el repositorio sirve como referencia empirica del impacto de FITQ 2.0 en KL frente a BF16.
- Uso en entornos con restricciones de contenido: el modelo base "uncensored" puede emplearse en investigacion creativa o analisis de contenido sensible, asumiendo los riesgos que ello conlleva.
- Evaluacion comparativa de motores CUDAXceed en distintas arquitecturas (sm_70 a sm_121a) para medir rendimiento de VLM cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona una evaluacion KL de validacion frente a BF16 con una reduccion del 9,95 % (macro -10,82 %) tras el healing de escalas, pero no se proporcionan tablas de MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware
- VRAM estimada para inferencia: 10,88 GiB de pesos en GPU (9,53 GiB texto + 1,35 GiB vision) mas cache KV y activaciones. El autor indica que el modelo cabe en GPU de 12 GB con margen para cache KV de 32k+ tokens.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 3080 12 GB, RTX 4070 Ti 12 GB; tambien compatible con A100, H100 y GPUs Hopper/Blackwell mediante los forks CUDAXceed.
- Cabe en GPU de consumo: si, en cualquier GPU NVIDIA con 12 GB o mas de VRAM.
- Opciones de despliegue: CUDAXceed v1.1.0 (hub principal) y forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se documenta compatibilidad con vLLM, llama.cpp, Ollama u TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw | 3.931.761.808 (metadatos; bitaje reducido a 2,50 bpw) | FITQ 2.0 trellis | No disponible (soporta 32k+ KV en 12 GB) | Apache-2.0 | Hugging Face, 2.808 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | BF16 (original) | No disponible | Apache-2.0 | Hugging Face |
| Otros VLM cuantizados trellis | No disponible | trellis | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo base esta marcado como "uncensored", lo que implica una reduccion deliberada de filtros de seguridad y un mayor riesgo de generar contenido inapropiado, sesgado o danino.
- La cuantizacion a 2,50 bpw puede introducir degradacion de calidad frente al BF16 original; el autor reporta una reduccion de KL del 9,95 %, pero no se han publicado evaluaciones de tareas aguas abajo.
- No se documentan los idiomas soportados ni el tamano efectivo de contexto, por lo que el uso multilingue debe validarse empiricamente.
- Riesgo de alucinacion inherente a los modelos generativos; mayor incertidumbre al estar cuantizado.
- La licencia Apache-2.0 permite uso comercial, pero el caracter "uncensored" del modelo base puede generar responsabilidades legales o reputacionales en produccion.
- La ejecucion depende de la cadena de herramientas CUDAXceed (v1.1.0) y sus forks; no se documenta compatibilidad con ecosistemas de inferencia estandar (vLLM, llama.cpp, TGI).
- La tarjeta del modelo contiene enlaces de afiliado (Vast.ai, RunPod) y banners promocionales; no afectan a la validez tecnica pero conviene tenerlos en cuenta al evaluar la independencia del contenido.
- Los metadatos indican 3.931.761.808 parametros totales, lo que no encaja con el nombre "30B"; el dato debe tratarse con cautela y verificarse antes de planificar despliegues.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Herramienta de cuantizacion fitq: https://github.com/Morrowmake/fitq
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
