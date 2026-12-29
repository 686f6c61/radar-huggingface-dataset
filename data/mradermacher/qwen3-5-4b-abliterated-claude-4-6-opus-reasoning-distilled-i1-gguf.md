# mradermacher/Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled-i1-GGUF

## Resumen

Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo Abiray/Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled. Se trata de un modelo derivado de la familia Qwen3.5 de 4B de parametros (4.205.751.296 parametros segun los metadatos del Hub) que ha sido sometido a un proceso de "abliteration" o "de-censoring" para reducir los rechazos del modelo y que incorpora capacidades de razonamiento por destilacion a partir de trazas de razonamiento de Claude 4.6 Opus, segun indica el nombre del modelo.

El modelo resuelve un problema concreto para desarrolladores que necesitan ejecutar localmente un LLM de ~4B con capacidades de razonamiento, sin filtros de rechazo tan restrictivos como los del modelo original, y en un formato consumible por llama.cpp, Ollama y otros runners compatibles con GGUF. La relevancia actual radica en que permite desplegar un modelo de razonamiento en GPU de consumo con cuantizaciones que van desde 1,3 GB (IQ1_S) hasta aproximadamente 2,6 GB (Q4), con variantes de imatrix que buscan preservar la calidad en bits muy bajos.

La ficha se centra en los datos disponibles: arquitectura y contexto no estan documentados en la informacion proporcionada, por lo que se marcan como no disponibles. El repo tiene 51,8 GB de tamano total, 3.611 descargas y 5 likes en el momento de la consulta, con licencia "other" e idioma declarado en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; detalles no documentados en la informacion) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL (y otras variantes de la tabla de quants) |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | other |
| Formato de pesos | GGUF (imatrix/i1 quants de mradermacher); el modelo base esta en formato Hugging Face/transformers |
| Tamano del repo | 51,8 GB (incluye todas las cuantizaciones) |
| Tamano de cuantizacion | desde 1,3 GB (IQ1_S) hasta ~2,6 GB (IQ4) |
| Modelo base | Abiray/Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled |
| Cuantizador | mradermacher |
| Descargas / likes | 3.611 / 5 |

## Arquitectura y entrenamiento

No se dispone de documentacion tecnica detallada en la informacion proporcionada. El modelo base se identifica como Qwen3.5-4B, lo que sugiere una arquitectura transformer de la familia Qwen3.5, pero no se han documentado ni el numero de capas, ni las dimensiones de atencion, ni la longitud de contexto, ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO).

El nombre del modelo indica dos transformaciones aplicadas sobre el base: por un lado, "abliterated"/"de-censored", que habitualmente se consigue mediante modificacion de pesos o direcciones de activacion para suprimir las direcciones de rechazo; por otro, "Reasoning-Distilled", que indica que el modelo se ha ajustado para emitir trazas de razonamiento (etiquetas think) destiladas de un modelo profesor identificado como Claude 4.6 Opus. No hay informacion sobre el procedimiento exacto de destilacion ni sobre los datos utilizados.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en los metadatos).
- Razonamiento: el modelo esta entrenado/destilado para producir trazas de razonamiento (etiquetas think).
- Destilacion de razonamiento a partir de Claude 4.6 Opus, segun el nombre y los tags.
- Soporte de tool calling / function calling: no disponible (no hay evidencia en la informacion).
- Soporte de agentes y multi-step reasoning: no disponible (no hay evidencia en la informacion).
- Capacidades multilingues: limitadas a ingles ("en").
- Vision, audio u otras modalidades: no disponible.
- Comportamiento "de-censored/abliterated": reduce los rechazos del modelo original segun los tags.

## Casos de uso

- Ejecucion local de un LLM de razonamiento en equipos de consumo: las cuantizaciones i1 entre 1,3 GB y 2,6 GB permiten ejecutar el modelo con llama.cpp u Ollama en portatiles y desktops con 4-8 GB de RAM/VRAM, lo que resulta adecuado para desarrollo offline y prototipado.
- Investigacion sobre ablacion y comportamiento de modelos de razonamiento: el modelo parte de una variante abliterated, por lo que es util para estudiar como cambian las tasas de rechazo y la calidad de razonamiento tras la ablacion.
- Evaluacion de tecnicas de destilacion de razonamiento: el nombre indica destilacion desde trazas de Claude 4.6 Opus; sirve como objeto de estudio comparativo frente a modelos entrenados con metodos de razonamiento alternativos.
- Generacion de codigo asistida en local: los modelos Qwen de 4B suelen rendir de forma razonable en tareas de programacion; sin embargo, no hay benchmarks publicados en la informacion que confirmen el rendimiento concreto de esta variante.
- Chat conversacional en ingles en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en prototipos que requieren procesar texto sensible sin enviar a APIs externas.
- Comparativas de cuantizacion: el repositorio ofrece numerosas variantes de cuantizacion (de IQ1 a Q4) con imatrix, lo que facilita estudiar la relacion tamano/calidad en un modelo de 4B.
- Educacion y experimentacion: el modelo pequeno y las cuantizaciones ligeras permiten a desarrolladores aprender a desplegar GGUF con llama.cpp sin necesidad de hardware dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K u otros en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-2,6 GB de pesos segun cuantizacion (desde i1-IQ1_S de 1,3 GB hasta i1-IQ4 de ~2,6 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM es suficiente para las cuantizaciones bajas; para Q4 alcanza con GPUs de 6-8 GB. No es necesario hardware de datacenter (A100/H100) en principio.
- Cabe en GPU de consumo: si, en cualquiera con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), segun cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF (el propio autor sugiere consultar los README de TheBloke para concatenar partes). El modelo base esta en transformers/Hugging Face.
- Latencia y throughput estimados: no disponible (no hay datos publicados en la informacion).
- RAM recomendada: 4-8 GB para las cuantizaciones bajas; el repositorio completo ocupa 51,8 GB pero solo se descarga la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (i1-GGUF) | 4,2B | no disponible | no disponible | other | GGUF en HF |
| Qwen3.5-4B base (familia) | ~4B | no disponible | no disponible | no disponible | HF |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de documentacion de las alternativas en la informacion proporcionada para realizar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (no hay analisis publicado en la informacion).
- Riesgo de alucinacion: presente, como en cualquier LLM; las modificaciones de abliteration pueden alterar la calibracion y la calidad del razonamiento respecto al modelo original.
- La ablacion/de-censoring puede incrementar la generacion de contenido problematico o inapropiado; deben aplicarse filtros aguas arriba en produccion.
- Limitaciones de contexto o idioma: solo ingles ("en"); el contexto maximo no esta documentado.
- Restricciones de licencia: licencia "other"; no se detallan las condiciones para uso comercial, por lo que conviene revisar los terminos del modelo base antes de usarlo en produccion. Ademas, el origen del ajuste (destilacion a partir de razonamiento de Claude 4.6 Opus) puede implicar restricciones adicionales de los terminos del profesor.
- Caveat para produccion: el modelo es un derivado de terceros (destilacion + abliteration), sin benchmarks publicados, por lo que no se recomienda para tareas de alta responsabilidad sin evaluacion propia.
- Las cuantizaciones mas bajas (IQ1, Q2) tienen perdidas de calidad significativas segun las notas del propio cuantizador ("for the desperate", "very low quality").
- No se ha verificado el soporte de tool calling ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled-i1-GGUF
- Modelo base: https://huggingface.co/Abiray/Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled
- Quants estaticos: https://huggingface.co/mradermacher/Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Lista de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-4B-Abliterated-Claude-4.6-Opus-Reasoning-Distilled-i1-GGUF
