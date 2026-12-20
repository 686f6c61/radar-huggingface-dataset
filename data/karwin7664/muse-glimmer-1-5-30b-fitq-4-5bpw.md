# karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-4.5bpw es un checkpoint cuantizado de 30.000 millones de parametros derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `karwin7664`. El modelo base es multimodal de tipo image-text-to-text y esta orientado a tareas conversacionales, segun los metadatos del repositorio. La cuantizacion emplea el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), con un presupuesto efectivo de 4,50 bits por peso y un tamano de 18,81 GB.

La relevancia del checkpoint radica en su objetivo de portabilidad de hardware: segun la model card, el mismo archivo `.fitq` se ejecuta sin reconversion especifica en runtimes CUDA `sm_70+`/`sm_80+` (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal. El presupuesto de VRAM declarado es de 24 GiB con contexto objetivo de 128k y KV cache en `q8`, tomando como referencia una NVIDIA GeForce RTX 3090 (`sm_86`).

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y el repositorio ocupa 18,8 GB. No se han publicado datos de evaluacion, idiomas soportados ni detalles de arquitectura del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada) |
| Parametros totales | 30.000 millones (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (contexto objetivo declarado en la model card) |
| Tipos de cuantizacion | FITQ 1.0, 4,50 bpw efectivos (trellis quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0); libreria `fitq` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Los metadatos indican que es un modelo multimodal con pipeline `image-text-to-text`, es decir, capaz de procesar imagenes y texto de entrada para generar texto. No se especifica si emplea un transformer denso, MoE o una arquitectura hibrida, ni se documentan datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO.

El proceso de cuantizacion si esta documentado: FITQ 1.0 (Fewest-Instruction Trellis Quantization) es un formato deterministico y neutral respecto al hardware. La conversion se realizo en la "EPYC2 FITQ Model Factory" usando un fork publico de Volta (`wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq`, Apache 2.0) sobre hasta 6 Tesla V100-SXM2 (`sm_70`) en modo de autoescalado elastico. El checkpoint se verifico con `fitq verify PASS` y se publica un archivo `SHA256SUMS.txt` con la huella SHA-256. La asignacion de cuantizacion se determina unicamente por el presupuesto de VRAM (24 GiB), el contexto (128k) y el dtype de KV cache (`q8`), no por la arquitectura de GPU destino.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en los metadatos).
- Procesamiento de entrada multimodal imagen-texto (`image-text-to-text`), con generacion de texto a partir de imagenes y texto combinados.
- Contexto largo de hasta 128.000 tokens, segun el objetivo declarado de la conversion.
- Ejecucion portable sin reconversion entre CUDA `sm_70+`/`sm_80+` y Apple Metal.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades de audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con instrucciones textuales y generar descripciones o extracciones, aprovechando el pipeline image-text-to-text y el contexto de 128k tokens para documentos extensos.
- Asistencia conversacional multimodal en local: despliegue en una estacion de trabajo con RTX 3090 (24 GB) para mantener conversaciones multi-turno con imagenes adjuntas, sin depender de APIs externas.
- Procesamiento por lotes de imagenes en servidores Volta/Ampere: el formato FITQ permite reutilizar el mismo checkpoint en flotas heterogeneas de V100, A100 o RTX 3090 sin reconvertir, lo que simplifica la gestion de artefactos en produccion.
- Prototipado de aplicaciones de vision y lenguaje: investigadores que necesitan un modelo de 30B multimodal ejecutable en una unica GPU consumer pueden usar este checkpoint para experimentar con prompts y evaluar calidad antes de escalar.
- Extraccion de informacion de paneles o graficos: el modelo puede recibir una imagen de un grafico y una pregunta en texto para generar una respuesta, integrado en un pipeline de automatizacion documental.
- Evaluacion de calidad de cuantizacion: al ser una conversion automatica verificada con `--quality fast`, sirve como referencia para medir el impacto de 4,50 bpw frente al modelo base en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB, segun el presupuesto declarado en la model card (pesos de 18,81 GB a 4,50 bpw mas KV cache en `q8` para contexto de 128k).
- GPU de referencia: NVIDIA GeForce RTX 3090 24 GB (`sm_86`).
- GPUs compatibles segun el formato: CUDA `sm_70` (V100), `sm_80` (A100), `sm_86` (RTX 30), `sm_89` (RTX 40), `sm_90` (H100), `sm_100`/`sm_120` (Blackwell) y Apple Metal.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB; no se indica compatibilidad con GPUs de menos VRAM.
- Opciones de despliegue: runtime FITQ (libreria `fitq`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos verificables del checkpoint frente al modelo base del que deriva.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-4.5bpw | 30B | 128k | `.fitq`, 4,50 bpw | Apache 2.0 | Hugging Face (`karwin7664`) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | Apache 2.0 | Hugging Face (`meta-models`) |

Alternativas de la misma categoria (modelos multimodales de ~30B): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad ni comparativas frente al modelo base; el impacto de la cuantizacion a 4,50 bpw con `--quality fast` es desconocido.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones por idioma.
- Los idiomas soportados no estan declarados, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- El formato `.fitq` requiere el runtime `fitq`; no hay evidencia de soporte en ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la integracion en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador del modelo base; conviene verificar la integridad con `SHA256SUMS.txt` antes de su uso.
- La licencia Apache 2.0 heredada permite uso comercial, pero debe revisarse el archivo `LICENSE` del repositorio y los terminos del modelo base.
- El presupuesto de 24 GiB asume KV cache en `q8` y contexto de 128k; contextos menores o mayor precision de KV reducirian o aumentarian el consumo respectivamente, sin datos concretos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
