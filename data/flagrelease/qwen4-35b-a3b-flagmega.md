# FlagRelease/Qwen4-35B-A3B-FlagMega

## Resumen

Qwen4-35B-A3B-FlagMega es un repositorio de artefactos precompilados de FlagMega para el modelo Qwen4-35B-A3B, publicado por la organizacion FlagRelease. No se trata de un modelo entrenado por FlagRelease, sino de una distribucion empaquetada en formato "branch-per-variant" (branches separadas por variante) que contiene unicamente los ficheros necesarios en tiempo de ejecucion, con los pesos del checkpoint original que no se referencian eliminados del repo. El tamaño total del repositorio es de 141,6 GB.

El repositorio organiza las variantes por hardware objetivo: una build para NVIDIA RTX 5060 Ti (objetivo nvidia-sm120, cuantizacion nvfp4), una para SpacemiT K3 (objetivo spacemit-k3, cuantizacion q4_k_m) y una para Qualcomm Snapdragon X2 Elite Extreme (objetivo hexagon-v81, cuantizacion q4_k_m, context de 2.048 tokens). La variedad de objetivos —GPU de consumo, SoC RISC-V y NPU ARM— indica que el interes principal es el despliegue en hardware heterogeneo y de borde.

El nombre del modelo sugiere una arquitectura Qwen4 de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos (nomenclatura A3B), pero la informacion disponible no confirma arquitectura, contexto ni licencia del modelo base. La relevancia actual reside en que el repositorio se creo el 22 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 35.000 millones segun nomenclatura del nombre; no confirmado en la informacion |
| Parametros activos | 3.000 millones segun nomenclatura del nombre (A3B); no confirmado |
| Longitud de contexto | 2.048 tokens para la build de Qualcomm; no disponible para el resto |
| Tipos de cuantizacion | nvfp4 (NVIDIA), q4_k_m (SpacemiT y Qualcomm) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF para Q4_K_M; formato nativo FlagMega en branches; no existe bloque safetensors referenciado |
| Tamaño del repositorio | 141,6 GB |
| Organizacion | branch-per-variant (`flagmega.hub-index/v1`), branches por objetivo |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen4-35B-A3B ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). La informacion proviene de la model card del repositorio FlagRelease, que solo describe el empaquetado de artefactos precompilados y no el modelo subyacente.

La innovacion destacable del repositorio es su sistema de distribucion: cada variante vive en una branch independiente con un indice `flagmega.hub-index/v1`, y se sirve con el comando `flagmega serve https://huggingface.co/FlagRelease/Qwen4-35B-A3B-FlagMega` (opcionalmente anadiendo `:nvfp4` o `:q4_k_m`). Los pesos sin referenciar se eliminan del repositorio, una tecnica similar a los repositorios GGUF con multiples ficheros pero gestionada mediante branches en lugar de carpetas. La build de Qualcomm para Hexagon v81 NPU usa una firma de prueba ("test signature") para maquinas de desarrollo, lo que implica que no esta firmada para produccion en Windows 11 ARM64.

## Capacidades

- No hay informacion disponible sobre las capacidades del modelo base en la model card suministrada.
- El repositorio es un artefacto de empaquetado y despliegue, no una documentacion funcional: no describe tool calling, razonamiento, generacion de codigo ni capacidades multilingues.
- La unica capacidad funcional implicita es la inferencia del modelo Qwen4-35B-A3B a traves del runtime `flagmega serve`.
- La build de Qualcomm limita la ventana de contexto a 2.048 tokens.
- No se mencionan modos de pensamiento ni etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo: la variante `nvidia-rtx5060ti-nvfp4` permite servir el modelo en una RTX 5060 Ti con cuantizacion NVFP4, util para desarrollo local e investigacion con hardware de gama media.
- Inferencia en SoC RISC-V: la variante `spacemit-k3-q4-k-m` esta preparada para la plataforma SpacemiT K3, adecuada para edge computing y prototipado en dispositivos con CPU RISC-V.
- Ejecucion en NPU de portatiles ARM: la variante `qualcomm-x2-elite-extreme-q4-k-m` apunta a portatiles Snapdragon X2 Elite Extreme con NPU Hexagon v81, apropiada para demos en Windows 11 ARM64.
- Comparacion de cuantizaciones: al disponer de nvfp4 y q4_k_m en el mismo repositorio, permite evaluar el tradeoff precision/memoria entre ambos formatos sobre el mismo modelo base.
- Pipeline de empaquetado reproducible: el esquema branch-per-variant con indice sirve como referencia para distribuir artefactos de inferencia en multiples objetivos desde un solo repo.
- Servicio ligero de pruebas: con el comando `flagmega serve`, un equipo puede levantar un endpoint de inferencia sin gestionar manualmente weights ni scripts de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo (141,6 GB) es el agregado de todas las branches, no el footprint de una sola variante.
- GPU objetivo declarada: NVIDIA RTX 5060 Ti (arquitectura nvidia-sm120, cuantizacion nvfp4).
- SoC objetivo: SpacemiT K3 con q4_k_m.
- NPU objetivo: Qualcomm Hexagon v81 en Snapdragon X2 Elite Extreme, con GGUF Q4_K_M y contexto de 2.048 tokens, sobre Windows 11 ARM64.
- Despliegue: runtime `flagmega serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Advertencia: la libreria NPU de Qualcomm usa una firma de prueba para maquinas de desarrollo, por lo que el despliegue productivo en esa plataforma no esta garantizado.

## Comparativa con modelos similares

No disponible. La informacion suministrada no incluye datos sobre modelos comparables ni resultados de rendimiento que permitan una comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FlagMega | 35B/3B segun nomenclatura (no confirmado) | 2.048 en Qualcomm; no disponible en el resto | no disponible | HF, branches por objetivo |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion disponible no describe el modelo base, por lo que no se pueden evaluar sesgos, riesgo de alucinacion ni limitaciones idiomaticas.
- La licencia no esta declarada en la informacion; antes de uso comercial debe verificarse la licencia del modelo Qwen4 subyacente.
- La build de Qualcomm incluye una firma de prueba para maquinas de desarrollo, no apta para produccion sin firmar.
- La ventana de contexto de la variante Qualcomm es de solo 2.048 tokens, insuficiente para aplicaciones que requieran contexto largo.
- El repositorio pesa 141,6 GB en total y el esquema branch-per-variant puede complicar el descubrimiento de la variante correcta si no se usa `flagmega serve`.
- No hay garantias de que los pesos sin referenciar eliminados permitan reconvertir a otros formatos; el repo esta orientado a inferencia, no a fine-tuning.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-FlagMega
- Branch nvidia-rtx5060ti-nvfp4: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-FlagMega/tree/nvidia-rtx5060ti-nvfp4
- Branch spacemit-k3-q4-k-m: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-FlagMega/tree/spacemit-k3-q4-k-m
- Branch qualcomm-x2-elite-extreme-q4-k-m: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-FlagMega/tree/qualcomm-x2-elite-extreme-q4-k-m
- Repositorio FlagMega (build Qualcomm): https://github.com/kevinzs2048/FlagMega/tree/a0c6a1243677b43068399fccf22f7d4989ba02ec/examples/04-qwen4-35b-a3b/qualcomm-x2-elite-extreme-q4_k_m
- Repositorio FlagMega (raiz): https://github.com/kevinzs2048/FlagMega
