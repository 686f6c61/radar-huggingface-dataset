# Harsha001/Nex-N2.6-StrixHalo-GGUF

## Resumen

Nex-N2.6-StrixHalo-GGUF es una cuantizacion de 2 bits del modelo multimodal Nex-N2.6, desarrollado por Nex-AGI sobre la base de GLM-5.3-Flash de Z.ai. Se trata de un modelo de mezcla de expertos (MoE) de 321 mil millones de parametros orientado a tareas de agente, uso de ordenador (computer use), codigo y tareas largas con herramientas. Esta build concreta, publicada por el usuario Harsha001, comprime los 318 GiB originales en Q8_0 hasta 96 GiB manteniendo los 288 expertos y el codificador de vision, con el objetivo de que quepa en una maquina AMD Strix Halo con 128 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE de escala frontier en hardware consumer de memoria unificada, aunque a costa de una perdida de calidad medible (perplejidad de 2,64 a 4,02, KL de 0,47 respecto a Q8). Es una publicacion no oficial, pensada para el ecosistema ROCmFPX con Vulkan, y no ha sido probada aun en hardware AMD real segun el autor.

El modelo base es multimodal (image-text-to-text), soporta etiquetas think con niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y esta disponible bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos enrutados, nombre de arquitectura `glm5-next`) con codificador de vision |
| Parametros totales | 320.759.404.382 (~321B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (ampliable con cuidado por limitaciones de memoria) |
| Tipos de cuantizacion | IQ2_XXS (gate y up de expertos), IQ3_XXS (down de expertos), Q8_0 (atencion, experto compartido, capas densas, embeddings), F16 (codificador de vision) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (3 partes, ~103 GB total) + mmproj F16 (1,1 GB) |

## Arquitectura y entrenamiento

El modelo base Nex-N2.6 es un transformer de mezcla de expertos con 288 expertos enrutados, construido por Nex-AGI a partir de GLM-5.3-Flash de Z.ai. Incluye un experto compartido, capas densas, embeddings y un cabezal de prediccion multi-token (bloque 45) que permite una aceleracion opcional de generacion. El codificador de vision esta integrado para tareas image-text-to-text.

Esta build GGUF aplica una receta de cuantizacion mixta: los tensores gate y up de los expertos enrutados se comprimen a IQ2_XXS, los tensores down a IQ3_XXS, y el resto de componentes (atencion, experto compartido, capas densas, embeddings) se mantienen en Q8_0. La matriz de importancia (imatrix) utilizada proviene de Unsloth sobre GLM-5.3-Flash, no de Nex-N2.6, y carece de datos para el bloque 45, por lo que se sustituyo por los del bloque 44. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y niveles de esfuerzo configurables (`low`, `high`, `max`, por defecto `max`).
- Generacion de codigo: verificado con una funcion de Fibonacci iterativa correcta en Python y nota sobre complejidad.
- Aritmetica basica: respondio correctamente 17 x 23 = 391.
- Vision-language: con el archivo mmproj describe correctamente imagenes (figura de zorro, casco de bicicleta).
- Uso de ordenador (computer use) y tareas de agente multi-paso, segun las capacidades declaradas del modelo base.
- Tool calling y function calling (soporte Jinja en llama-server mediante `--jinja`).
- Capacidades multilingues limitadas a ingles y chino.
- Cabezal de prediccion multi-token para aceleracion opcional de generacion.

## Casos de uso

- Agentes de computer use en escritorio: el modelo puede controlar interfaces y ejecutar tareas multi-paso; su naturaleza MoE y el soporte de tool calling lo hacen adecuado para orquestar acciones sobre aplicaciones, aunque el rendimiento agentico no se ha verificado en esta cuantizacion.
- Asistencia de codigo en local: con 16k de contexto y tool calling, puede integrarse en editores o pipelines para autocompletado, refactorizacion y explicacion de codigo en maquinas Strix Halo sin GPU dedicada.
- Procesamiento de documentos con imagenes: el codificador de vision permite extraer informacion de capturas, diagramas y formularios en flujos de digitalizacion, con la salvedad de que solo soporta ingles y chino.
- Razonamiento de largo alcance con herramientas: las tareas de agente con multiples llamadas a herramientas se benefician del modo thinking `max` y de la ventana de contexto, aunque el contexto debe ajustarse segun la memoria disponible.
- Despliegue en estaciones de trabajo con memoria unificada: para equipos AMD Strix Halo de 128 GB que necesiten un modelo de 321B sin infraestructura de centro de datos, usando ROCmFPX con Vulkan.
- Prototipado e investigacion de cuantizacion extrema: sirve como referencia para estudiar el impacto de la compresion 2-bit en modelos MoE de gran escala, con metricas de perplejidad y KL publicadas.
- Automatizacion de soporte tecnico bilingue (en/zh): conversaciones multi-turno con contexto de 16k tokens para consultas tecnicas en ingles y chino.

## Benchmarks y rendimiento

| Metrica | Q8_0 referencia (318 GiB) | Esta build 2-bit (96 GiB) |
|---|---:|---:|
| Perplejidad (wikitext-2) | 2,64 | 4,02 |
| KL divergence respecto a Q8 | — | 0,47 |
| Coincidencia de token top con Q8 | — | 77,2% |

Medicion realizada con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2) en una NVIDIA GB10. La misma receta aplicada a GLM-5.3-Flash dio 4,09 de perplejidad, 0,51 de KL y 76,5% de coincidencia. No se han publicado resultados de benchmarks agenticos (OSWorld u otros) ni de codigo o tool calling en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~96 GiB para los pesos del modelo (3 partes GGUF de 45,6 + 46,0 + 11,7 GB) mas ~1,1 GB del codificador de vision F16.
- Hardware objetivo: maquina AMD Strix Halo con 128 GB de memoria unificada; se recomienda configurar el reparto de memoria del BIOS para que la GPU acceda a unos 110 GiB.
- No cabe en GPUs consumer discretas (RTX 4090 de 24 GB, etc.); requiere memoria unificada o multiples GPU de gran capacidad.
- Despliegue: ROCmFPX compilado con Vulkan; otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`. Comando de ejemplo: `llama-server -m ...-00001-of-00003.gguf --mmproj mmproj-Nex-N2.6-F16.gguf -ngl 99 -c 16384 --jinja`.
- Nota: HIP/ROCm solo asigna memoria dedicada, por lo que un reparto 64/64 es insuficiente; usar Vulkan.
- Latencia y throughput: no disponible (no probado en hardware AMD segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.6-StrixHalo-GGUF (esta ficha) | ~321B MoE | 16k (config. ejemplo) | 2-bit mixta | Apache-2.0 | GGUF, 96 GiB |
| Nex-N2.6 (original, nex-agi) | ~321B MoE | no disponible | FP8 | Apache-2.0 | Pesos originales |
| GLM-5.3-Flash (Z.ai) | no disponible | no disponible | FP8 / GGUF | no disponible | Hugging Face |
| GLM-5.3-Flash-GGUF (Unsloth) | no disponible | no disponible | GGUF variadas | no disponible | GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada mas alla de las metricas de perplejidad y KL indicadas.

## Limitaciones y advertencias

- Perdida de calidad significativa: la compresion de 318 GiB a 96 GiB eleva la perplejidad de 2,64 a 4,02 y solo coincide en el 77,2% de tokens top con Q8.
- No probado en hardware AMD real; solo se ha validado con ROCmFPX, y otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`.
- La imatrix proviene de GLM-5.3-Flash (Unsloth), no de Nex-N2.6, y el bloque 45 (cabezal de prediccion multi-token) uso datos del bloque 44 como sustituto, lo que podria afectar a la aceleracion multi-token.
- Las metricas de calidad se midieron sobre texto general en ingles; no dicen nada directo sobre computer use, codigo, tool calls ni chino.
- No se han probado benchmarks agenticos (OSWorld y otros) en esta cuantizacion.
- Solo soporta ingles y chino; sin capacidades en castellano.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta build.
- Espacio de memoria muy ajustado: el contexto debe empezar pequeno y ampliarse con cuidado; 16k es la configuracion de ejemplo.
- Publicacion no oficial: los creditos del modelo corresponden a Nex-AGI y Z.ai; usar en produccion requiere validacion propia.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de la imatrix de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Nex-N2.6-StrixHalo-GGUF
- Modelo base Nex-N2.6: https://huggingface.co/nex-agi/Nex-N2.6
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Imatrix Unsloth GLM-5.3-Flash-GGUF: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- ROCmFPX (repositorio de inferencia): https://github.com/HarshaVardhan3002/ROCmFPX
