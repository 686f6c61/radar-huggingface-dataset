# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht32-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-ht32-HGN es un paquete de pesos experimentales en formato nativo Halogen `.hgn`, derivado por cuantizacion del fine-tune BF16 `bottlecapai/ThinkingCap-Qwen3.8-Flash-Next`, que a su vez es un post-entrenamiento de `Qwen/Qwen3.8-Flash-Next` orientado a reducir el numero de tokens de razonamiento. El autor del paquete es johnlockejrr, que actua como conversor y publicador, no como entrenador del modelo base. La relevancia de esta ficha es acotada y conviene decirlo desde el principio: se trata de un artefacto de conversion, no de un modelo nuevo, y su unico proposito es servir de banco de pruebas para un futuro cargador Halogen HT32.

El perfil HT32 aplica una politica de cuantizacion de 3 bits en capas pares y 2 bits en capas impares sobre los expertos enrutados del trunk, manteniendo los mezcladores de hiper-conexion en Q8G64. El objetivo declarado es reducir el peso residente del trunk por debajo de los ~53,7 GiB de HT43 y los ~60,7 GiB de HT4, de modo que una futura build de Halogen pueda apuntar a maquinas con 64 GB de memoria unificada (Strix Halo) dejando margen para la cache KV. El paquete ocupa unos 88 GiB en disco contando el trunk, la tabla n-gram y la torre de vision.

La advertencia critica es que estos pesos no cargan en las builds actuales de `halogen-flash-server`, ni en Transformers, vLLM ni llama.cpp. El propio autor indica que no deben montarse como checkpoint de produccion y que se conserven para experimentos de conversion hasta que exista soporte oficial de HT32. La licencia heredada es la Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con trunk enrutado, mezcladores de hiper-conexion y modulo MTP embebido; derivado de Qwen3.8-Flash-Next |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no publica el reparto total/activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Perfil HT32 propietario de Halogen: expertos enrutados HT3 en capas pares y HT2 en capas impares (variante de almacen `0x1204`), mezcladores Q8G64; politica `bf16-hgn-ht32-rtn-nf4-signed-rms-trellis-v1` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-license-1.0`) |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors, GGUF ni otros formatos estandar) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos. La model card no detalla el numero de capas, la dimension oculta, el numero de expertos ni el reparto de parametros activos; solo confirma la naturaleza MoE mediante las etiquetas y describe el tratamiento por capas de los expertos enrutados. El trunk incluye un modulo MTP (multi-token prediction) embebido en `model.hgn`, sin fichero `mtp.hgn` separado, y se acompana de una tabla n-gram obligatoria y de una torre de vision opcional.

El entrenamiento original corresponde a BottleCap AI sobre Qwen3.8-Flash-Next. Segun los datos citados en la model card, el post-entrenamiento de ThinkingCap reduce los tokens de razonamiento en torno a un 38,5 % de media (rango de 22 a 51 % segun benchmark) con una precision de aproximadamente 88,8 % frente al 89,8 % del base. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Este paquete concreto no es un re-entrenamiento: es una recuantizacion BF16 a HGN realizada con la herramienta `bf16-to-hgn` 0.1.0, perfil `ht32`, con semilla 0, beam de 128 y backends CUDA para HT, I4R y Q4CP. La unica innovacion tecnica propia es el esquema de cuantizacion por capas asimetrico (3/2 bits) que reduce el residente del trunk respecto a HT43 y HT4.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento acortado, heredado del post-entrenamiento ThinkingCap.
- Razonamiento multi-paso con ahorro de tokens: el modelo base declara entre un 22 y un 51 % menos de tokens de pensamiento segun benchmark.
- Procesamiento de vision a traves de la torre opcional `qwen38-flash-next-vision.hgn` (0,84 GiB).
- Prediccion multi-token (MTP) integrada en el trunk, orientada a decodificacion especulativa.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este paquete.
- Capacidades de agente y razonamiento multi-paso: plausibles por herencia del base, pero no documentadas explicitamente en la model card.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think: heredado del modelo base, aunque la model card de este paquete no lo detalla.

## Casos de uso

- Banco de pruebas para el cargador HT32: el uso principal y realista hoy es validar la conversion y el manifiesto (`conversion-manifest.json`, `sha256.txt`) contra futuras builds de Halogen que acepten la identidad `qwen3.8-flash-next-ht32` y los payloads de expertos HT2.
- Desarrollo de conversores: sirve como referencia para ingenieros que trabajen en `bf16-to-hgn` y necesiten un caso con perfil HT32, variante de almacen `0x1204` y mezcla HT3/HT2.
- Planificacion de despliegue en 64 GB: permite estimar el margen de memoria disponible para cache KV en equipos Strix Halo una vez exista soporte, comparando el trunk de 39,60 GiB con los de HT43 y HT4.
- Evaluacion de perdida por cuantizacion: al existir packs hermanos v2, HT43 y HT4 del mismo origen, se puede medir la degradacion de precision al bajar de 4 a 3 y 2 bits en los expertos.
- Pruebas de vision en hardware de memoria unificada: la torre de 0,84 GiB permite experimentar con entrada multimodal en el mismo entorno una vez cargado el trunk.
- Investigacion sobre eficiencia de razonamiento: combinando el ahorro de tokens de ThinkingCap con un trunk mas pequeno, es un banco de pruebas para estudiar el equilibrio entre calidad y coste de inferencia en equipos de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este paquete. Los unicos datos numericos citados corresponden al modelo base ThinkingCap y son agregados, no por benchmark:

| Metrica | ThinkingCap (base) | Qwen3.8-Flash-Next (base) |
|---|---|---|
| Precision media reportada | ~88,8 % | ~89,8 % |
| Tokens de pensamiento | ~38,5 % menos de media (22-51 % por benchmark) | referencia |

No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput para la conversion HT32.

## Requisitos de hardware

- VRAM/memoria estimada: el trunk `model.hgn` ocupa 39,60 GiB y requiere ademas la tabla n-gram de 47,68 GiB; en total unos 88 GiB en disco. El perfil esta disenado para memoria unificada de 64 GB, con el trunk residente y margen para cache KV, aunque el espacio conjunto de trunk y n-gram excede esos 64 GB y habria que gestionar el mapeo de la tabla.
- GPU recomendadas: el perfil apunta explicitamente a equipos con 64 GB de memoria unificada tipo Strix Halo (AMD). No se mencionan A100, H100 ni RTX 4090 como objetivos; el trunk de 39,60 GiB no cabe en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: no en el sentido habitual; solo en plataformas de memoria unificada de 64 GB o superiores.
- Opciones de despliegue: exclusivamente Halogen, y unicamente con una futura build `halogen-flash-server` con soporte HT32. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparacion relevante es con los packs hermanos del mismo autor y mismo origen BF16, ya que no hay modelos de terceros en formato Halogen comparables en la informacion disponible.

| Pack | Expertos enrutados | Mezcladores | Tamano del trunk | Carga en flash-server actual |
|---|---|---|---|---|
| v2 (I4R) | I4R | Q6G64 | ~62 GiB | Si |
| HT43 | HT4 par / HT3 impar | Q8G64 | ~53,7 GiB | Si |
| HT4 | HT4 en todas las capas | Q8G64 | ~60,7 GiB | Si |
| HT32 (este pack) | HT3 par / HT2 impar | Q8G64 | 39,60 GiB | No |

Frente a modelos de otros ecosistemas (Qwen3.8-Flash-Next en BF16, o alternativas MoE de rango similar), no hay datos de parametros, contexto ni benchmarks en la informacion disponible que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No carga en las builds actuales de `halogen-flash-server`: el autor advierte explicitamente de que no debe montarse como checkpoint de produccion.
- Incompatible con Transformers, vLLM, llama.cpp y cualquier runtime estandar; el formato `.hgn` es propietario de Halogen.
- Perfil experimental: la variante de almacen `0x1204` para HT2 es un identificador provisional del fork del conversor y puede renombrarse cuando se publique un identificador oficial.
- No es un re-entrenamiento ni una version abliterated ni calibrada; la calidad de la cuantizacion usa la politica por defecto, sin calibracion.
- La tabla n-gram es obligatoria junto al checkpoint, lo que incrementa el requisito de almacenamiento y complica el despliegue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al heredar el comportamiento de Qwen3.8-Flash-Next, arrastra los sesgos del modelo base.
- Idiomas soportados no declarados en la model card de este paquete.
- Licencia Qwen Community License 1.0: conviene revisar sus condiciones antes de cualquier uso comercial, incluso si el artefacto solo se emplea en experimentacion.
- El ahorro de tokens de razonamiento del modelo base viene con una perdida de precision de aproximadamente un punto porcentual (88,8 % frente a 89,8 %), que la cuantizacion HT32 podria ampliar; no hay mediciones que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht32-HGN
- Modelo base (BF16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack hermano v2 (I4R): https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Pack hermano HT43: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht43-HGN
- Pack hermano HT4: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-ht4-HGN
- Pack calibrado RCO (v2): https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-rco-HGN
- Pack abliterated (v2): https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-abliterated-HGN
- Blog de BottleCap AI sobre ThinkingCap: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Web de BottleCap AI: https://www.bottlecapai.com/
