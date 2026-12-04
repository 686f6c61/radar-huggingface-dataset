# aiohow/ERNIE-5.5-Flash-Preview-GGUF-MTP

## Resumen

ERNIE-5.5-Flash-Preview-GGUF-MTP es una cuantización en formato GGUF del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el usuario aiohow. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) de aproximadamente 280.000 millones de parámetros totales con unos 14.000 millones activos, según se desprende de las mediciones de rendimiento recogidas en la model card. La particularidad de esta release es que incluye la cabeza de borrador MTP/DSpark necesaria para decodificación especulativa, lo que la convierte en la primera publicación GGUF de ERNIE 5.5 cargable en llama.cpp con dicha cabeza operativa.

El modelo base resuelve generación de texto y conversación en inglés y chino, orientado a cargas de trabajo agénticas. Esta conversión resulta relevante porque permite ejecutar un modelo de escala frontera en hardware con memoria unificada grande (el autor reporta pruebas en un Apple M5 Ultra con 256 GB), algo imposible con el checkpoint BF16 original. El repositorio ocupa 184,8 GB y distribuye dos ficheros: el tronco cuantizado en Q3_K_M con el bloque NextN incluido y un sidecar de borrador en f16.

La ficha describe exclusivamente lo que la model card del autor y los metadatos de Hugging Face documentan; los datos del modelo base que no aparecen en esa información se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con bloque NextN para decodificacion especulativa; segun la model card, ~280B parametros totales y ~14B activos |
| Parametros totales | 21.615.999.079 (dato reportado en safetensors del repo; la model card menciona ~280B, discrepancia no aclarada) |
| Parametros activos | ~14B (segun mediciones de rendimiento de la model card) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion (`-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q3_K_M (3,96 BPW) para el tronco, con 106 tensores sensibles forzados a q8_0; sidecar de borrador en f16; se descarto IQ2_XXS |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con chat template en jinja y parches en el repo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de escala grande: la model card de esta conversion indica ~280B parametros totales con ~14B activos por token, lo que explica que un modelo de ese tamano pueda sostener mas de 40 tok/s en hardware de memoria unificada. Incluye un bloque NextN (`nextn_predict_layers=1`) que actua como cabeza de prediccion multi-token, y el ecosistema de Baidu anade una cabeza DSpark exportada como sidecar para decodificacion especulativa. La conversion a GGUF se hizo desde el checkpoint oficial BF16 mediante la ruta de conversion del PR #31925 de llama.cpp, con paso intermedio en F16 y cuantizacion posterior.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica destacable de esta release es el empaquetado de la cabeza de borrador MTP/DSpark en un fichero sidecar que llama.cpp puede cargar con `--spec-type draft-dspark`, con una tasa de aceptacion reportada de 0,652 en cargas agénticas y aceleraciones de decodificacion del +39 % en prosa y del +47–88 % en codigo frente a ejecuciones solo con tronco.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y tareas agénticas de varios pasos: la model card reporta 299/300 en una suite agéntica de cinco tareas reejecutada de forma independiente.
- Generacion de codigo: las pruebas controladas muestran las mayores aceleraciones con decodificacion especulativa en cargas de codigo (+47–88 %).
- Decodificacion especulativa con borrador MTP/DSpark: requiere el sidecar y los parches incluidos.
- Soporte de tool calling: la model card advierte que la plantilla de chat es una reconstruccion propia y los formatos de llamada a herramientas pueden requerir ajuste segun el framework del agente.
- Capacidades multimodales, de audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en local: el modelo sostiene las mayores aceleraciones de decodificacion en tareas de codigo (+47–88 % con borrador DSpark), por lo que encaja en entornos de autocompletado y generacion de parches sobre hardware con memoria unificada amplia.
- Agentes autonomos de varios pasos: la suite agéntica reportada (299/300) y la tasa de aceptacion del borrador (0,652) indican un comportamiento estable en bucles de razonamiento con llamadas a herramientas, siempre que se ajuste la plantilla de tool calling.
- Procesamiento de documentos largos en chino e ingles: con 32.768 tokens de contexto configurados en el ejemplo de ejecucion, permite resumir y extraer informacion de contratos o informes bilingues.
- Atencion al cliente bilingue: conversaciones multi-turno en ingles y chino con contexto amplio, desplegables en un servidor llama-server con API compatible con endpoints.
- Investigacion sobre decodificacion especulativa: el repositorio incluye el script de exportacion y los parches del runtime, lo que lo convierte en una base reproducible para estudiar el rendimiento de cabezas MTP/DSpark en MoE.
- Despliegue en estaciones de trabajo con memoria unificada: el autor valida la ejecucion en Apple M5 Ultra con 256 GB; en equipos menores, `--n-cpu-moe` descarga expertos a RAM del sistema.
- Evaluacion comparativa de cuantizaciones: la release documenta el descarte de IQ2_XXS y las decisiones de cuantizacion (q8_0 forzado en 106 tensores sensibles), util como referencia para pipelines de cuantizacion de MoE.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Ultra (256 GB de memoria unificada), Metal, llama-server desde el PR #31925 con parches, `--temp 0`, contexto de 8 K:

| Metrica | Valor |
|---|---|
| Decodificacion con borrador (22 tareas agénticas) | mediana 43,9 tok/s, rango 27,0–58,7 |
| Prefill con prompts grandes | mediana 538 tok/s, pico 589 |
| Aceptacion del borrador en cargas agénticas | 0,652 global |
| Aceleracion frente a solo tronco (bench controlado) | +39 % prosa, +47–88 % codigo |
| Suite agéntica de 5 tareas (reejecutada de forma independiente) | 299/300 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: los dos ficheros suman ~185 GB; el tronco Q3_K_M ocupa 141,56 GB y el sidecar f16 43,27 GB.
- GPU recomendadas: el autor valida Apple M5 Ultra con 256 GB de memoria unificada; para GPU discretas se necesitan configuraciones multi-GPU o descarga de expertos a RAM con `--n-cpu-moe`.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB ni en configuraciones tipicas de 48 GB sin descarga agresiva de expertos a RAM del sistema, lo que degrada fuertemente el rendimiento.
- Opciones de despliegue: llama.cpp (llama-server) con el build del PR #31925 (commit `7d9d5c35`) y los tres parches del repositorio; sin parches funciona solo el tronco sin decodificacion especulativa. vLLM, TGI u Ollama no estan documentados para esta arquitectura.
- Latencia y throughput: decodificacion mediana de 43,9 tok/s y prefill mediano de 538 tok/s en el hardware de referencia; en equipos con expertos en RAM se espera un rendimiento notablemente inferior, sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoria y escala, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Depende de un PR no fusionado de llama.cpp (#31925, commit `7d9d5c35` a fecha 2026-12-03); si la fusion upstream cambia el layout de tensores, puede requerirse una reexportacion.
- La plantilla de chat es una reconstruccion propia a partir de `encoding_ernie.py`, no un fichero oficial; los formatos de tool calling pueden necesitar ajuste para cada framework de agentes.
- Es un checkpoint de vista previa: Baidu puede revisar el modelo base y dejar obsoleta esta conversion.
- Discrepancia de parametros: los metadatos del repo reportan 21.615.999.079 parametros totales, mientras la model card describe el modelo como MoE de ~280B con ~14B activos; conviene verificar la cifra antes de dimensionar infraestructura.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a modelos de este tipo; requiere evaluacion propia antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero la atribucion a Baidu y el aviso de copyright deben conservarse; el codigo de conversion deriva de llama.cpp (MIT).
- El rendimiento reportado se midio en un unico tipo de hardware (Apple M5 Ultra); no hay cifras para GPU discretas.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/aiohow/ERNIE-5.5-Flash-Preview-GGUF-MTP
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Licencia del modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/blob/main/LICENSE
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
