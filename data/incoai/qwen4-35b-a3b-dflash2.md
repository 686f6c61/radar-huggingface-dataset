# incoai/Qwen4-35B-A3B-DFlash2

## Resumen

Qwen4-35B-A3B-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por Inco AI y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificacion especulativa junto al modelo objetivo Qwen4-35B-A3B, y su funcion es proponer bloques de tokens que el modelo grande verifica. Su relevancia radica en que acelera la inferencia del modelo objetivo sin alterar la salida, ya que la decodificacion es sin perdida (lossless): la generacion greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribucion.

Tecnicamente implementa DFlash 2, un drafter de difusion por bloques (block diffusion) que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posicion; un selector ligero traza despues una ruta coherente entre ellos. La columna vertebral incorpora convoluciones dinamicas de dos tomas (two-tap dynamic convolutions) para evitar la degradacion del borrador hacia el final del bloque. El modelo se ha afinado sobre datos de contexto largo a partir de RadixArk/Qwen4-35B-A3B-Dflash2.

El repositorio contiene 395.158.784 parametros en safetensors (aproximadamente 0,8 GB), lo que corresponde al borrador y no al modelo objetivo de 35B. Esta pensado para integrarse en SGLang con la compilacion de Qwen4 y el algoritmo especulativo DFLASH, con un tamano de bloque de 8 por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con difusion por bloques (block diffusion) para borrador especulativo; convoluciones dinamicas de dos tomas en el backbone |
| Parametros totales | 395.158.784 (borrador) |
| Parametros activos | no disponible (no se especifica si es MoE; el nombre A3B del modelo objetivo sugiere MoE en este, pero el borrador no detalla) |
| Longitud de contexto | no disponible (afinado sobre datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | no disponible; la cache KV del borrador debe servirse en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusion por bloques disenado para decodificacion especulativa. En lugar de generar tokens de uno en uno, predice un bloque completo en una sola pasada y mantiene los mejores candidatos en cada posicion del bloque; un selector ligero escoge despues una trayectoria coherente a traves de esos candidatos. Para evitar que la calidad del borrador decaiga hacia el final del bloque, el backbone emplea convoluciones dinamicas de dos tomas. La decodificacion resultante es sin perdida: con greedy la salida coincide exactamente con la del modelo objetivo y con muestreo se preserva la distribucion del objetivo.

El modelo es un fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2, realizado por Inco AI sobre datos de contexto largo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base de la familia, DFlash, se presento en el articulo "DFlash: Block Diffusion for Flash Speculative Decoding" (ICML 2026), y DFlash 2 se describe en el blog de Inco AI "DFlash 2: Keep Drafting Parallel". El repositorio declara `inference: false`, lo que confirma que no esta pensado para inferencia directa como modelo generativo.

## Capacidades

- Borrador especulativo: propone bloques de tokens en paralelo para que el modelo objetivo Qwen4-35B-A3B los verifique.
- Decodificacion sin perdida: la salida greedy es identica a la del modelo objetivo y el muestreo conserva su distribucion.
- Prediccion por bloques con seleccion de trayectoria: mantiene los mejores candidatos por posicion y traza una ruta coherente.
- Integracion con SGLang: soporta el algoritmo DFLASH con tamano de bloque configurable (8 por defecto).
- Verificacion por bloques: compatible con `--speculative-use-block-verification`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento por si mismo; hereda las capacidades del modelo objetivo al que acelera.
- Capacidades multilingues: no disponibles (no declaradas).

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Qwen4-35B-A3B con SGLang y este borrador para reducir la latencia por token manteniendo la salida identica al modelo objetivo, apto para APIs de generacion de texto.
- Servicio de chat de alto throughput: al proponer bloques de tokens en una pasada, aumenta el numero de tokens aceptados por paso de verificacion, lo que mejora el rendimiento agregado en cargas concurrentes.
- Generacion sobre contextos largos: el borrador esta afinado sobre datos de contexto largo, por lo que resulta adecuado para tareas de resumen, analisis de documentos o QA sobre entradas extensas servidas con el modelo objetivo.
- Pipelines sensibles a la fidelidad de salida: al ser decodificacion sin perdida, encaja en escenarios donde no se tolera desviacion respecto a la salida del modelo objetivo, como evaluacion reproducible o generacion determinista con greedy.
- Despliegue con cuantizacion del objetivo: funciona junto a variantes cuantizadas del objetivo como RadixArk/Qwen4-35B-A3B-NVFP4, con la precaucion de servir la cache KV del borrador en bf16.
- Experimentacion en investigacion sobre decodificacion especulativa: sirve como referencia reproducible para comparar estrategias de drafting por difusion de bloques frente a drafters autorregresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,8 GB en bf16 segun el tamano del repo (395 M de parametros); el consumo real depende del servidor de decodificacion especulativa y de la cache KV.
- VRAM total: la determinan el modelo objetivo Qwen4-35B-A3B y su configuracion (por ejemplo, la variante NVFP4), no el borrador.
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue se documenta para SGLang con la compilacion de Qwen4.
- GPU de consumo: el borrador por si solo cabe en cualquier GPU de consumo moderna por su tamano, pero el sistema completo requiere los recursos del modelo objetivo de 35B.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-draft-model-path` apuntando a este repositorio y `--speculative-dflash-block-size 8`.
- Precaucion de despliegue: mantener `--speculative-draft-kv-cache-dtype bf16`; con la cache KV FP4 por defecto del objetivo, el borrador falla durante la captura de CUDA graph.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de otros drafters comparables (por ejemplo, variantes de EAGLE o Medusa) que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un servidor de decodificacion especulativa y el modelo objetivo Qwen4-35B-A3B; no puede usarse para generacion directa.
- Dependencia de la version de SGLang: necesita la compilacion de Qwen4 indicada en las notas de servicio de RadixArk; otras versiones pueden no ser compatibles.
- Restriccion de cache KV: con la cache FP4 por defecto del objetivo el borrador falla en la captura de CUDA graph; debe usarse bf16 para la cache del borrador.
- Idiomas soportados no declarados: el comportamiento multilingue depende del modelo objetivo.
- Sesgos y alucinacion: no documentados en la informacion disponible; al ser sin perdida, la fidelidad respecto al objetivo esta garantizada, pero los sesgos del objetivo se heredan.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del modelo base RadixArk del que deriva.
- Modelo con muy poca adopcion publica (0 descargas, 1 like en el momento de la consulta) y publicado recientemente; su madurez en produccion no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada del objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- Notas de servicio con SGLang: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2#serving-with-sglang
