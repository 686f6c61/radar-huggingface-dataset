# flow3rdown/VenusOCR

## Resumen

VenusOCR 2.0 es un modelo vision-language de aproximadamente 1.190 millones de parametros especializado en reconocimiento de documentos (OCR de alta precision), desarrollado por el autor flow3rdown. Resuelve el problema del parseo de documentos a nivel de region: reconoce texto multi-columna, formulas matematicas en LaTeX y tablas complejas en un unico modelo unificado, sustituyendo la combinacion tradicional de multiples modelos especializados por un solo reconocedor compacto.

El modelo se distribuye como pesos de reconocimiento a nivel de region; el parseo completo de paginas PDF e imagenes (deteccion de layout, recuperacion del orden de lectura y exportacion a Markdown) se delega al SDK complementario VenusOCR. Es relevante porque ofrece una alternativa ligera (clase 1B) disenada para despliegue en una sola GPU, con soporte opcional de decodificacion especulativa paralela PTPv2 para acelerar la generacion sin perdida de calidad, integrable en vLLM.

La arquitectura combina un codificador visual basado en SigLIP2 con un modelo de lenguaje Qwen3, segun los agradecimientos de la model card, y esta publicado bajo licencia Apache 2.0. El repositorio ocupa 3,1 GB e incluye un modulo borrador paralelo (`ptp2/`) para el modo acelerado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador visual SigLIP2 + LLM Qwen3 (segun agradecimientos de la model card); transformer con atencion SDPA |
| Parametros totales | 1.190.049.392 (~1,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ejemplos usan bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

VenusOCR 2.0 es un modelo image-text-to-text que empareja un codificador visual SigLIP2 con un decoder de lenguaje de la familia Qwen3, segun se desprende de los agradecimientos de la model card. El reconocimiento se realiza a nivel de region: el modelo recibe una imagen recortada de una region del documento y un prompt de tarea, y genera la salida correspondiente. Soporta tres tareas mediante prompts explicitos: reconocimiento de texto (`Text Recognition:`), reconocimiento de formulas en LaTeX (`Formula Recognition:`) y reconocimiento de tablas en estructura OTSL (`Table Recognition:`).

La innovacion tecnica destacada es PTPv2, un modulo borrador paralelo opcional que habilita decodificacion especulativa sin perdida (lossless) en el servidor vLLM, acelerando la generacion respecto a la inferencia autorregresiva estandar. El modelo se puede usar tanto en modo autorregresivo (AR) como en modo acelerado PTPv2. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en documentos, con salida en texto plano o Markdown, incluyendo texto multi-columna.
- Reconocimiento de formulas matematicas con salida en LaTeX.
- Reconocimiento de tablas complejas con salida en estructura OTSL.
- Procesamiento de imagenes de region de documento (image-text-to-text) mediante plantilla de chat conversacional.
- Generacion autorregresiva estandar y decodificacion especulativa paralela opcional (PTPv2) para aceleracion sin perdida.
- Soporte multilingue limitado a ingles (en) y chino (zh).
- Integracion con vLLM (version 0.20.0 con parche) y con transformers (version 5.5.4 recomendada).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision general, audio ni modo thinking.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce regiones de texto y las devuelve en Markdown, adecuado para pipelines de ingestion documental que necesitan convertir facturas, contratos o informes a texto estructurado.
- Extraccion de formulas cientificas: investigadores pueden recortar regiones con ecuaciones de articulos y obtener LaTeX directamente, util para reconstruir papers o alimentar editores LaTeX.
- Conversion de tablas a estructura OTSL: permite extraer tablas de informes financieros o datos tecnicos preservando la estructura de filas y columnas para su posterior volcado a bases de datos o hojas de calculo.
- Parseo completo de PDF con el SDK: combinando este modelo con el SDK VenusOCR (deteccion de layout y orden de lectura) se obtiene un pipeline end-to-end de PDF a Markdown, adecuado para construir corpus de entrenamiento o bases de conocimiento.
- Servicio OCR autoalojado en produccion: al ser un modelo de ~1,2 B desplegable en una sola GPU y servible con vLLM en una API compatible con OpenAI, encaja en entornos con requisitos de privacidad donde no se puede enviar documentacion a servicios en la nube.
- Procesamiento de documentos en chino e ingles: util para empresas con documentacion bilingue en estos dos idiomas, aprovechando el soporte nativo de ambos.
- Aceleracion de throughput en lote: activando PTPv2 en vLLM se reduce la latencia de generacion en cargas de reconocimiento masivo de regiones, manteniendo la misma calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~1,19 B de parametros en bfloat16 los pesos ocupan aproximadamente 2,4 GB, a lo que hay que sumar el codificador visual y el overhead de activaciones y cache KV.
- GPU recomendadas: el modelo esta disenado para despliegue en una sola GPU; se menciona `cuda:0` en los ejemplos y `CUDA_VISIBLE_DEVICES` como variable de entorno en vLLM.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano (~1,2 B), aunque la informacion no confirma modelos concretos ni cifras exactas de memoria.
- Opciones de despliegue: transformers (5.5.4 recomendada), vLLM (0.20.0 con parche `patch_vllm_v0_20_ptp2.sh`), servidor OpenAI-compatible via SDK (`venusocr serve`) y modo PTPv2 acelerado.
- Latencia y throughput: no disponibles; se indica que PTPv2 ofrece aceleracion sin perdida respecto al modo autorregresivo, pero sin cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables (por ejemplo, otros OCR basados en VLM) que permitan una comparacion cuantitativa fiable. La model card menciona como comunidades relacionadas SigLIP2, Qwen3, PaddleOCR / PP-DocLayoutV3 y OmniDocBench, pero no ofrece cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VenusOCR 2.0 | ~1,19 B | no disponible | apache-2.0 | OCR de region, formulas y tablas; PTPv2 opcional |
| Alternativas | no disponible | no disponible | no disponible | sin datos en la informacion disponible |

## Limitaciones y advertencias

- El repositorio contiene solo los pesos de reconocimiento a nivel de region; para parseo de pagina completa (layout, orden de lectura, Markdown) es necesario el SDK VenusOCR, que no forma parte de este repositorio.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- No se documentan sesgos conocidos ni tasas de alucinacion; como modelo generativo, existe riesgo de producir texto o LaTeX incorrecto en regiones de baja calidad o ruidosas.
- La longitud de contexto no esta disponible, lo que dificulta planificar el procesamiento de regiones muy densas o tablas extensas.
- El modo acelerado PTPv2 requiere aplicar un parche a vLLM 0.20.0 y usar transformers 5.5.4; versiones distintas pueden no ser compatibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las dependencias (SigLIP2, Qwen3) y el codigo con `trust_remote_code=True`, que ejecuta codigo personalizado del repositorio.
- No hay datos publicados de benchmarks que permitan validar la precision frente a alternativas en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/flow3rdown/VenusOCR
- GitHub (SDK): https://github.com/flow3rdown/VenusOCR
- Paper arXiv: https://arxiv.org/pdf/2611.32617
- arXiv abstract: https://arxiv.org/abs/2611.32617
- Space de demostracion: https://huggingface.co/spaces/flow3rdown/VenusOCR
