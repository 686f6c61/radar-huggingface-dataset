# local-inference-lab/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un paquete de inferencia multimodal publicado por local-inference-lab, basado en la receta del modelo Mistral 5 Flash y empaquetado en el formato propietario FLARE (runtime nativo en Rust). El modelo combina 422,1 mil millones de parametros totales con 24,1 mil millones activos (arquitectura Mixture of Experts), una ventana de contexto de 1 millon de tokens y vision del tipo Pixtral, con soporte de tool calling y razonamiento.

Su relevancia es poco habitual: el repositorio no distribuye pesos estandar (safetensors, GGUF), sino revisiones preparadas para hardware concreto, con kernels precompilados, grafos de ejecucion capturados y metadatos firmados. Las dos revisiones publicadas (`gb202` y `gb300`) apuntan a 4x RTX PRO 6000 Blackwell (TP=4) y a 1x NVIDIA GB300 (TP=1), respectivamente, con nombres de kernel que remiten a las arquitecturas SM120 y SM103.

El proyecto incluye datos de rendimiento verificados por el autor (hasta 429,1 tok/s con decodificacion especulativa MTP-7 en GB202 y 386,6 tok/s en GB300) y una cualificacion declarada del 100% de coincidencia exacta en pruebas de consistencia numerica. El estado es "Preview": se creo el 18 de diciembre de 2026, con 0 descargas y 3 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts multimodal con vision Pixtral (familia Mistral 5 Flash) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (declarado); cache KV en GPU de 13.991.936 tokens en `gb202` y 3.352.256 tokens en `gb300` |
| Tipos de cuantizacion | Paquetes preparados con MXFP4 (variante MXFP4 indicada en la cabecera del paquete); tags adicionales: MXFP8, FP8, BF16, BF12, CSF, DCP4 |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other`, referencia `LICENSE.md`) |
| Formato de pesos | Paquete FLARE propietario (pesos preparados, kernels precompilados, grafos capturados y `publisher.json` firmado); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

Datos adicionales de despliegue publicados por el autor:

| Revision | Hardware objetivo | Cache KV en GPU | Velocidad declarada | Prefill | Tamano del paquete |
|---|---|---|---|---|---|
| `gb202` | 4x RTX PRO 6000 Blackwell (96 GB, SM120, TP=4, DCP=4) | 13.991.936 tokens | 429,1 tok/s (MTP-7, 609,8 pk), 3.381 tok/s con C=48 | 22,2K tok/s a 8K; 19,6K tok/s a 128K | 228,92 GiB |
| `gb300` | 1x NVIDIA GB300 (256 GB HBM3e, SM103, TP=1, ARM64) | 3.352.256 tokens | 386,6 tok/s (Tetris, 562,1 pk); 416,3 tok/s (Math); 1.871 tok/s con C=16 | 35,2K tok/s | 220,16 GiB |

## Arquitectura y entrenamiento

El paquete se identifica como "Mistral 5 Flash (MXFP4)" sobre la receta `recipe-mistral5-flash`. Segun los datos mostrados, se trata de una arquitectura de mezcla de expertos de 422,1B parametros totales con 24,1B activos, con torre de vision de tipo Pixtral que permite entrada de imagen y texto (`pipeline_tag: image-text-to-text`). La model card cita soporte de "Mistral tool calling & reasoning", ademas de decodificacion especulativa MTP-7 (multi-token prediction con 7 tokens por paso) y un esquema "Tetris" en la ruta de ejecucion para GB300.

Los tags del repositorio indican tecnicas de cuantizacion y distribucion: MXFP4, MXFP8, FP8, BF16 y BF12, junto con CSF, DCP4 y la metodologia FLARE/HyperFlare. El tag DCP4 se corresponde con la cache KV particionada en la configuracion TP=4 de `gb202` (cache de 13,99M tokens con 1.292 instantaneas y 0 bytes de offload). El tag `sm120`/`sm103` describe las arquitecturas de GPU NVIDIA Blackwell objetivo.

No se han publicado detalles del entrenamiento en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset, si hubo RLHF, DPO o ajuste por refuerzo, ni el proceso de cuantizacion concreto mas alla de la etiqueta MXFP4. Tampoco se describe el mecanismo de atencion ni si el modelo emplea atencion lineal o hibrida.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento y tool calling citados por el autor.
- Capacidad multimodal de entrada: imagenes y texto (`image-text-to-text`), con torre de vision Pixtral.
- Razonamiento matematico y tareas de tipo Tetris: el autor reporta velocidades especificas para ambas tareas en GB300 (416,3 tok/s en Math), lo que sugiere evaluacion de cargas de razonamiento estructurado.
- Ventana de contexto de 1M tokens, con cache KV persistente en GPU muy alta (hasta 13,99M tokens en la configuracion de 4 GPUs).
- Decodificacion especulativa MTP-7 para reducir latencia autoregresiva.
- Servidor OpenAI-compatible expuesto en `/v1` con endpoint de salud en `/health`.
- Capacidades multilingues: no disponible (no se enumeran idiomas).

## Casos de uso

- Atencion al cliente automatizada de multiples turnos: la ventana de 1M tokens y la cache KV de 13,99M tokens en `gb202` permiten mantener conversaciones largas con historial extenso y adjuntos de imagenes (capturas, facturas) sin recurrir a resumenes.
- Analisis documental con imagenes: para tareas de extraccion de datos de capturas, diagramas o formularios, el pipeline `image-text-to-text` con torre Pixtral permite conversaciones directamente sobre imagenes, sin un pipeline OCR separado.
- Agente de soporte a operaciones con tool calling: el modelo puede invocar funciones en multiples pasos; integrarlo en un orquestador mediante el endpoint `/v1` del runtime FLARE para flujos de diagnostico o recuperacion.
- Procesamiento masivo de repositorios de codigo o logs largos: el contexto de 1M tokens y el prefill medido (19,6K tok/s a 128K en `gb202`) lo hacen adecuado para tareas de analisis estatico o resumen de conjuntos de archivos completos en una sola pasada.
- Razonamiento matematico y verificacion simbolica en lote: el autor reporta 416,3 tok/s en tareas Math sobre GB300, con lo que se pueden evaluar pipelines de razonamiento en produccion.
- Generacion offline en carga alta con decodificacion especulativa: con 3.381 tok/s a concurrencia C=48 en `gb202`, es viable atender docenas de peticiones simultaneas con baja latencia por token.
- Investigacion sobre cuantizacion y despliegue Blackwell: el repositorio sirve como banco de pruebas para comparar MXFP4 frente a otras rutas de cuantizacion (MXFP8, FP8, BF16) bajo el runtime FLARE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Si se exponen metricas de rendimiento operativo verificadas por el autor:

| Metrica | `gb202` (4x RTX PRO 6000) | `gb300` (1x GB300) |
|---|---|---|
| Throughput de decodificacion | 429,1 tok/s (MTP-7, 609,8 pk) | 386,6 tok/s (Tetris, 562,1 pk) |
| Throughput concurrente | 3.381 tok/s (C=48) | 1.871 tok/s (C=16) |
| Prefill | 22,2K tok/s (8K); 19,6K tok/s (128K) | 35,2K tok/s |
| Cache KV en GPU | 13.991.936 tokens | 3.352.256 tokens |
| Cualificacion | 16/16 + 4/4 GB202 | 540/540 GB300 |
| Coincidencia numerica | 100% exacta | 100% exacta |

## Requisitos de hardware

- El paquete preparado ocupa 228,92 GiB (`gb202`) y 220,16 GiB (`gb300`). La memoria recomendada es, por tanto, la correspondiente a los nodos objetivo: 4 x 96 GB en RTX PRO 6000 Blackwell o una GB300 de 256 GB HBM3e.
- Configuraciones ampliamente soportadas: la `gb202` requiere 4 GPUs SM120 con TP=4 y DCP=4 (cache KV particionada); la `gb300` funciona en una sola GPU SM103 con TP=1 en ARM64.
- No cabe en GPU de consumo. No se indican modelos compatibles (RTX 4090, 5090 ni similares) porque la arquitectura objetivo y el runtime no estan publicados para esos productos.
- Opciones de despliegue: exclusivamente el runtime FLARE v0.7.8+ (Rust nativo), con API OpenAI-compatible en `/v1` y `/health`. Transformers, vLLM, SGLang, TGI, llama.cpp y Ollama no pueden cargar el formato.
- Latencia y throughput: decodificacion 429,1 tok/s (gb202) y 386,6 tok/s (gb300); prefill 22,2K y 35,2K tok/s respectivamente; la decodificacion especulativa MTP-7 apunta a 609,8 tokens por paso en el pico reportado.
- La `gb300` permite extender la cache via NVLink-C2C, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview | 422,1B | 24,1B | 1M | Si (Pixtral) | `mistral-5-ecosystem-open-weight-license` | FLARE sobre 4x RTX PRO 6000 Blackwell o 1x GB300 |
| Mistral 5 Flash (receta base) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras variantes de Mistral 5 | no disponible | no disponible | no disponible | no disponible | `mistral-5-ecosystem-open-weight-license` (segun etiqueta) | no disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada: no se han encontrado descripciones, benchmarks ni enlaces a modelos comparables fuera de la mencion "Mistral 5 Flash".

## Limitaciones y advertencias

- Compatibilidad restringida: el formato FLARE es propietario. Transformers, vLLM, SGLang y llama.cpp no pueden cargar los pesos, lo que impide integrarlo en la mayoria de los ecosistemas de inferencia actuales.
- Hardware muy concreto: solo hay revisiones para 4x RTX PRO 6000 Blackwell (SM120) o 1x GB300 (SM103, ARM64). No hay rutas de despliegue publicadas para otras GPU, incluidas H100, A100 o consolas de consumo.
- Estado preview: el repositorio se creo el 18 de diciembre de 2026 y en el momento de la consulta tiene 0 descargas y 3 likes. Los datos de rendimiento proceden del autor.
- Licencia no estandar: `mistral-5-ecosystem-open-weight-license` se registra como `license: other`. Las condiciones para uso comercial deben consultarse en `LICENSE.md`; no se describen en la informacion disponible.
- Idiomas no especificados: no hay lista publicada de idiomas soportados, por lo que no puede asumirse cobertura multilingue.
- Alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion.
- Integridad del paquete: la model card indica que cada revision contiene metadatos firmados (`publisher.json`), pero no se detalla el esquema de verificacion ni la politica de actualizaciones de los paquetes.
- Dependencia de la cache KV en GPU: en `gb202` se necesita DCP=4 y una configuracion TP=4 especifica; cargas con contextos extremadamente largos pueden agotar esa cache si se superan los 13,99M tokens acumulados.
- No se ha publicado la receta de entrenamiento ni datos sobre RLHF, DPO o alineacion, lo que limita la evaluacion de riesgos en conversaciones sensibles.
- El nombre "NemoChonk" y la etiqueta de licencia de Mistral son indicios de una receta derivada, pero no se documenta oficialmente la procedencia de los pesos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview
- Guia de configuracion gb202: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview/blob/gb202/README.md
- Guia de configuracion gb300: https://huggingface.co/local-inference-lab/NemoChonk-Flash-422B-A24B-Preview/blob/gb300/README.md
- FLARE Launchpad (receta): https://flare.local-inference-lab.ai/?model=recipe-mistral5-flash
- Notas de version de FLARE: https://flare.local-inference-lab.ai/releases
- Runtime FLARE (GitHub): https://github.com/NVIDIA/flare-local-inference
- Comunidad (Discord): https://discord.com/invite/localinferencelab
- Licencia: `LICENSE.md` en la rama principal del repositorio
