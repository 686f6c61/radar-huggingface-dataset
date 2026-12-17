# mradermacher/gemma-4-26b-a4b-no-slop-i1-GGUF

## Resumen

`mradermacher/gemma-4-26b-a4b-no-slop-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con tecnicas de imatrix (etiquetadas como `i1`) a partir del modelo `janekm/gemma-4-26b-a4b-no-slop`, un derivado de la familia Gemma 4 con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones). El nombre sugiere una arquitectura Mixture-of-Experts con unos 4 mil millones de parametros activos (sufijo `a4b`), aunque la model card no detalla la arquitectura de forma explicita. El autor de las cuantizaciones es mradermacher, conocido por publicar versiones GGUF de modelos populares para su uso en llama.cpp y entornos de inferencia local.

El modelo base apunta a un caso de uso conversacional en ingles (etiqueta `language: en`) y la model card indica que se trata de un modelo con capacidad de vision, con ficheros `mmproj` disponibles en el repositorio estatico hermano. El repositorio i1 ofrece un amplio abanico de cuantizaciones desde IQ1_S (8,4 GB) hasta Q6_K (22,7 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con 12-16 GB de VRAM hasta estaciones de trabajo con 24 GB o mas.

La relevancia de esta ficha radica en que permite evaluar rapidamente si esta variante cuantizada de Gemma 4 es adecuada para despliegues locales en produccion o experimentacion, conociendo los compromisos de tamano, calidad y requisitos de hardware antes de descargar el repositorio completo (301 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (probable Mixture-of-Experts segun el sufijo `a4b`; no confirmado en la model card) |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | no disponible (el sufijo `a4b` sugiere ~4 mil millones, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas en variante `i1` con imatrix) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |
| Tamano del repositorio | 301,0 GB |
| Modelo base | `janekm/gemma-4-26b-a4b-no-slop` |
| Descargas | 6.188 |
| Likes | 1 |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base mas alla del nombre (`gemma-4-26b-a4b-no-slop`), que sugiere una variante de Gemma 4 con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos, lo que apunta a un diseno Mixture-of-Experts. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La etiqueta `conversational` en los metadatos del Hub indica que el modelo esta orientado a dialogos.

La innovacion tecnica destacable en este repositorio concreto es el uso de cuantizacion con imatrix (importance matrix), una tecnica que calcula la importancia de cada peso en funcion de su impacto en la perplejidad sobre un corpus de calibracion, permitiendo cuantizaciones mas agresivas con menor perdida de calidad. El autor incluye el fichero `imatrix.gguf` (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones. La model card tambien menciona que se trata de un modelo de vision y que los ficheros `mmproj` (proyeccion multimodal) se encuentran en el repositorio estatico hermano `gemma-4-26b-a4b-no-slop-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el idioma declarado.
- Capacidad de vision: la model card indica explicitamente "This is a vision model" y remite a los ficheros `mmproj` del repositorio estatico para habilitar el procesamiento de imagenes.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse a traves de APIs compatibles con el formato de Hugging Face.

## Casos de uso

- **Asistente conversacional local en ingles**: el modelo puede desplegarse en un equipo con GPU de consumo usando cuantizaciones Q4_K_M (16,9 GB) o IQ4_XS (14,0 GB), ofreciendo un asistente de chat privado sin dependencia de la nube. Es adecuado por su etiqueta `conversational` y su tamano manejable en cuantizacion.
- **Analisis de imagenes en local**: gracias a su capacidad de vision y a los ficheros `mmproj` del repositorio hermano, puede emplearse para describir imagenes, extraer texto de capturas o responder preguntas sobre fotografias en un entorno sin conexion.
- **Prototipado de pipelines con llama.cpp**: la disponibilidad de 24 variantes de cuantizacion permite ajustar el compromiso calidad/memoria en funcion del hardware disponible, lo que resulta util para experimentar con el modelo antes de comprometerse con una version en produccion.
- **Evaluacion de modelos Gemma 4 sin acceso a la version completa**: las cuantizaciones IQ2/IQ3 (9-14 GB) permiten probar el comportamiento del modelo en GPUs modestas (RTX 3060 12 GB, RTX 4070) antes de invertir en hardware mayor.
- **Generacion de codigo y documentacion tecnica en ingles**: aunque no hay benchmarks publicados, el modelo base de 26B parametros es candidato razonable para tareas de generacion de codigo en ingles; se recomienda validar con cuantizaciones Q4_K_M o superiores.
- **Servicio de inferencia via API compatible**: la etiqueta `endpoints_compatible` permite integrar el modelo en servidores tipo vLLM, TGI o llama.cpp server para exponer una API HTTP a aplicaciones internas.
- **Investigacion sobre cuantizacion con imatrix**: el repositorio incluye el fichero `imatrix.gguf` y enlaces a graficas comparativas de perplejidad, lo que lo convierte en un recurso util para estudiar el impacto de distintas cuantizaciones en modelos de ~25B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones con modelos similares.

## Requisitos de hardware

- **VRAM estimada para inferencia** (segun tamano de cuantizacion, con overhead tipico de llama.cpp de ~1-2 GB para contexto y KV cache):
  - IQ1_S (8,4 GB): ~10-11 GB de VRAM.
  - IQ2_M (10,5 GB): ~12-13 GB de VRAM.
  - IQ3_M (12,5 GB): ~14-15 GB de VRAM.
  - IQ4_XS (14,0 GB): ~16 GB de VRAM.
  - Q4_K_M (16,9 GB, recomendado por el autor): ~18-19 GB de VRAM.
  - Q5_K_M (19,2 GB): ~21-22 GB de VRAM.
  - Q6_K (22,7 GB): ~24-25 GB de VRAM.
- **GPU recomendadas**:
  - RTX 3060 12 GB / RTX 4070 12 GB: cuantizaciones IQ2 a IQ3.
  - RTX 4080 / RTX 4090 24 GB: cuantizaciones IQ4_XS a Q6_K.
  - A100 40/80 GB, H100 80 GB: cuantizaciones Q5_K_M o Q6_K con contexto amplio y margen para batching.
  - Multi-GPU: el modelo completo en safetensors (25,2B parametros) requiere ~50 GB en FP16, por lo que en precision completa necesitaria al menos dos A100 40 GB o una H100 80 GB.
- **Cabe en consumer GPU**: si, en GPUs de 12 GB con cuantizaciones IQ2/IQ3, y en GPUs de 24 GB con cuantizaciones IQ4_XS a Q6_K.
- **Opciones de despliegue**: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con endpoints. Para el modelo base en safetensors: vLLM, TGI y transformers.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mradermacher/gemma-4-26b-a4b-no-slop-i1-GGUF` | 25,2B | no disponible (~4B segun sufijo) | no disponible | no disponible | GGUF en HF |
| `janekm/gemma-4-26b-a4b-no-slop` (modelo base) | 25,2B | no disponible | no disponible | no disponible | safetensors en HF |
| `mradermacher/gemma-4-26b-a4b-no-slop-GGUF` (cuantizaciones estaticas) | 25,2B | no disponible | no disponible | no disponible | GGUF en HF |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como Mistral, Llama o Qwen de tamano similar.

## Limitaciones y advertencias

- **Idioma**: el modelo esta etiquetado unicamente como ingles (`language: en`); su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- **Licencia no disponible**: la model card no especifica la licencia del modelo base ni de las cuantizaciones. Antes de un uso comercial es imprescindible consultar la licencia del modelo `janekm/gemma-4-26b-a4b-no-slop` y, en su caso, la de la familia Gemma de Google.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto.
- **Cuantizaciones agresivas**: las variantes IQ1_S, IQ1_M y Q2_K_S estan marcadas por el propio autor como "for the desperate", "mostly desperate" o "very low quality"; no son recomendables para produccion.
- **Modelo de vision**: la model card indica que es un modelo de vision, pero los ficheros `mmproj` no estan en este repositorio sino en el estatico; es necesario descargarlos por separado para habilitar la multimodalidad.
- **Arquitectura no documentada**: no se confirma explicitamente si es MoE, cual es la longitud de contexto soportada ni que tecnicas de alineacion se aplicaron; esto limita la planificacion de despliegues en produccion.
- **Repositorio muy grande**: 301 GB en total; descargar el repo completo no es practico, conviene descargar solo el fichero GGUF de la cuantizacion deseada.
- **Fecha de creacion futura**: los metadatos indican creacion el 2026-12-14, lo que puede deberse a un error de marcado temporal; conviene verificar la procedencia del modelo base antes de usarlo.
- **Sin benchmarks**: la ausencia de resultados publicados impide comparar objetivamente su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/gemma-4-26b-a4b-no-slop-i1-GGUF
- Modelo base: https://huggingface.co/janekm/gemma-4-26b-a4b-no-slop
- Repositorio de cuantizaciones estaticas (incluye `mmproj`): https://huggingface.co/mradermacher/gemma-4-26b-a4b-no-slop-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#gemma-4-26b-a4b-no-slop-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador (nethype GmbH): https://www.nethype.de/
