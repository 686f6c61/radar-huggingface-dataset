# changh95/Qwen4-35B-A3-p150-images

## Resumen

Qwen4-35B-A3-p150-images es un repositorio de pesos convertidos del modelo Qwen4-35B-A3B de Qwen (Alibaba Cloud), empaquetados en los formatos de coma flotante por bloques (block floating-point) nativos del chip Tenstorrent Blackhole y distribuidos como imagenes de DRAM exactas para las ocho canales de memoria de una tarjeta p150. No se trata de un modelo nuevo ni de un ajuste fino: es una conversion de terceros, realizada por el usuario changh95, que traduce las matrices del checkpoint original a BFP8, BFP4 y BF16 para que el servidor `tt-lab-qwen4` pueda cargarlas directamente en el hardware sin ejecutar la conversion en la maquina del usuario (un proceso que de otro modo llevaria entre 25 y 45 minutos).

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, disenado para generacion de texto, razonamiento, codigo y matematicas. Este repositorio concreto no contiene los pesos en safetensors ni GGUF, sino tres conjuntos de imagenes de dispositivo (`default`, `long` y `fast`) que ocupan entre 19,56 y 29,14 GiB cada uno y que solo son utiles junto con el paquete de servidor mencionado.

La relevancia de esta publicacion es de nicho pero significativa: demuestra la viabilidad de servir un MoE de 35B en una unica tarjeta Tenstorrent p150 mediante cuantizacion agresiva con redondeo consciente de calibracion (GPTQ adaptado a bloques de exponente compartido), y documenta con detalle la divergencia KL frente a una referencia en float32. Es material de interes para ingenieros que trabajan con aceleradores Tenstorrent y quieren evaluar la perdida de fidelidad de distintas configuraciones de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion Gated DeltaNet y hyper-connections |
| Parametros totales | 35 mil millones (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3 mil millones (heredados de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8, BFP4 (con redondeo consciente de calibracion) y BF16, segun la parte del modelo |
| Idiomas soportados | no disponible en la informacion proporcionada (la calibracion uso coreano, ingles, codigo, chino/japones y matematicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Imagenes binarias de DRAM por canal (`ch0.bin` a `ch7.bin`) con `manifest.json`, `SHA256SUMS` y `rounding_errors.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, un experto compartido y proyecciones densas que incluyen atencion, capas Gated DeltaNet y mezcladores de hyper-connection. Este repositorio no aporta informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF o DPO); la model card remite explicitamente a la model card de Qwen para esos detalles. Lo que si documenta es el proceso de conversion: las matrices se reescriben en formatos de exponente compartido del chip Blackhole, donde BFP8 comparte un exponente entre 16 valores con magnitudes de 7 bits y BFP4 hace lo mismo con magnitudes de 3 bits.

La innovacion tecnica destacable es el redondeo consciente de calibracion, una adaptacion de GPTQ a bloques de exponente compartido: el exponente de cada bloque se mantiene fijado al de los pesos originales y las mantisas se redondean columna a columna con retroalimentacion de error a traves del factor de Cholesky de la covarianza inversa de entrada (damping 0,01, sin shrinkage, en FP64 y determinista). Las covarianzas provienen de 24 conversaciones de calibracion escritas para la ocasion (coreano, ingles, codigo, chino/japones y matematicas, sin prompts de evaluacion) mas hasta 700 tokens greedy cada una (17.552 tokens) y 10 pasajes de texto plano adicionales (10.240 tokens), sumando 27.792 tokens. Ademas, se seleccionan los expertos con mayor error de redondeo ponderado por uso para mantenerlos en BFP8: 13.390 de las 20.480 matrices de experto en el perfil `default` y 8.589 en el perfil `long`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque este repositorio no las documenta de forma independiente.
- Generacion de codigo y matematicas: el conjunto de calibracion incluye codigo y matematicas, lo que sugiere que estos dominios se tuvieron en cuenta al preservar la fidelidad.
- Capacidades multilingues: la calibracion cubre coreano, ingles, chino y japones, pero no se especifica la lista oficial de idiomas soportados.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: el perfil `default` y `fast` incluyen una cabeza de borrador MTP (multi-token prediction) para decodificacion especulativa, segun la clave de layout `mtp`.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en hardware Tenstorrent: el caso principal es servir Qwen4-35B-A3B en una unica tarjeta p150 usando el paquete `changh95/Qwen4-35B-A3-p150` y el servidor `tt-lab-qwen4`, descargando el conjunto de imagenes correspondiente al perfil de servicio que se vaya a arrancar.
- Evaluacion de precision en aceleradores: investigadores que comparan la fidelidad de BFP8, BFP4 y BF16 en hardware Blackhole pueden usar los tres conjuntos y las tablas de divergencia KL para decidir que compromiso de precision y memoria les conviene.
- Servicio con contexto largo: el perfil `long` (24,87 GiB, cache KV de 4 bits) esta pensado para cargas donde la ventana de contexto es prioritaria y se acepta una divergencia KL algo mayor (0,0760 en el conjunto de evaluacion de 16.384 posiciones).
- Servicio de baja latencia: el perfil `fast` (19,56 GiB, sin expertos en BFP8, cabeza LM en BFP4) reduce el uso de DRAM a costa de un aumento de perplejidad del 3,61 %, adecuado para tareas donde la velocidad prima sobre la fidelidad exacta.
- Reproducibilidad de conversiones: el repositorio incluye `SHA256SUMS`, `manifest.json` y `rounding_errors.json`, lo que permite verificar la integridad de las imagenes y auditar el error relativo por capa de experto en produccion.
- Investigacion sobre cuantizacion de MoE: el metodo de redondeo consciente de calibracion y la seleccion de expertos por error ponderado por uso son un caso de estudio replicable para quienes trabajan en compresion de modelos dispersos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye metricas de fidelidad frente a una referencia en float32:

| Configuracion | KL media [IC 95 %] | Mismo top-1 | Conjunto top-5 igual | Mismos 8 expertos enrutados |
|---|---|---|---|---|
| Conjunto `default`, KV en BFP8 | 0,0219 [0,0114; 0,0324] | 96,7 % | 64,2 % | 68,7 % |
| Conjunto `long`, KV de 4 bits | 0,0360 [0,0144; 0,0577] | 96,1 % | 59,3 % | 64,7 % |
| Conjunto `fast`, KV en BFP8 | 0,0714 [0,0353; 0,1076] | 93,3 % | 45,5 % | 53,6 % |
| Todos los expertos en BFP4, redondeo plano | 0,0784 [0,0369; 0,1198] | 93,6 % | 45,8 % | 50,5 % |
| Todos los expertos en BFP8 (emulacion CPU) | 0,0152 [0,0074; 0,0229] | 97,2 % | 69,0 % | 72,8 % |

En el conjunto de evaluacion de 16.384 posiciones de texto humano (prosa, prosa nueva, codigo, ciencia y razonamiento):

| Configuracion | KL media [IC 95 %] | Mismo top-1 [IC 95 %] | Cambio de perplejidad [IC 95 %] |
|---|---|---|---|
| Conjunto `default`, KV en BFP8 | 0,0504 [0,0437; 0,0574] | 93,8 % [93,2; 94,3] | +0,16 % [-0,47; +0,82] |
| Conjunto `long`, KV de 4 bits | 0,0760 [0,0652; 0,0867] | 92,2 % [91,6; 92,9] | +0,72 % [-0,01; +1,54] |
| Conjunto `fast`, KV en BFP8 | 0,1291 [0,1131; 0,1465] | 88,0 % [87,1; 88,9] | +3,61 % [+2,47; +4,76] |

## Requisitos de hardware

- VRAM/DRAM: cada conjunto de imagenes ocupa un espacio fijo en los ocho canales de DRAM de la p150: 29,14 GiB (`default`), 24,87 GiB (`long`) y 19,56 GiB (`fast`). Solo se descarga un conjunto.
- GPU/acelerador recomendado: una unica tarjeta Tenstorrent p150 con chip Blackhole. No hay soporte indicado para GPU convencionales (NVIDIA, AMD) ni para CPU.
- Cabe en GPU de consumo: no, el formato es especifico del hardware Blackhole y las imagenes estan mapeadas a las canales DRAM de la p150.
- Opciones de despliegue: el servidor `tt-lab-qwen4` del paquete `changh95/Qwen4-35B-A3-p150` (commit de motor `6c5c44952593`), que descarga el conjunto del perfil arrancado, lo verifica contra `SHA256SUMS` y lo carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 79,0 GB, aunque solo se necesita descargar el conjunto del perfil elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3-p150-images (este) | 35B totales / 3B activos | no disponible | Imagenes DRAM para Blackhole p150 | Apache 2.0 | Hugging Face, requiere hardware Tenstorrent |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face, GPU convencionales |
| Qwen4-35B-A3-p150 (paquete de servidor) | 35B totales / 3B activos | no disponible | Pesos + servidor `tt-lab-qwen4` | Apache 2.0 | Hugging Face, hardware Tenstorrent |

La comparativa con alternativas de la misma categoria (otros MoE de ~35B con ~3B activos) no esta disponible en la informacion proporcionada, ya que la model card no menciona modelos competidores ni sus resultados.

## Limitaciones y advertencias

- El repositorio no contiene pesos utilizables de forma autonoma: sin el servidor `tt-lab-qwen4` del paquete `changh95/Qwen4-35B-A3-p150`, las imagenes son inutiles.
- Es una conversion de terceros, no afiliada ni respaldada por el equipo de Qwen ni por Alibaba Cloud; los detalles de entrenamiento y los benchmarks oficiales deben consultarse en la model card original.
- La cuantizacion introduce divergencia medible: incluso el perfil `default` presenta una KL media de 0,0504 y un 6,2 % de posiciones con top-1 distinto en el conjunto de 16.384 posiciones; el perfil `fast` eleva la perplejidad un 3,61 %.
- El perfil `fast` reduce la cabeza LM a BFP4 con redondeo al mas cercano y no mantiene ningun experto en BFP8, lo que degrada la coherencia en tareas sensibles a la precision.
- Las estadisticas de calibracion no se distribuyen con el repositorio, lo que limita la auditoria completa del proceso de redondeo.
- La lista de idiomas soportados no se especifica; la calibracion cubre coreano, ingles, codigo, chino/japones y matematicas, pero eso no garantiza un rendimiento uniforme en otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversion de terceros conviene verificar la cadena de atribucion (`ATTRIBUTION.md`) antes de redistribuir.
- El hardware objetivo es especifico (Tenstorrent Blackhole p150); no hay soporte indicado para otros aceleradores.

## Enlaces

- Repositorio de imagenes: https://huggingface.co/changh95/Qwen4-35B-A3-p150-images
- Paquete de servidor asociado: https://huggingface.co/changh95/Qwen4-35B-A3-p150
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base referenciado: `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Commit del motor del servidor: `6c5c44952593`
