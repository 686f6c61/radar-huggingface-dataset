# Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA

## Resumen

Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA es una cuantizacion W8 del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) publicada por el autor Avifenesh bajo el formato propietario `drinkme-affine-text-v1`. No es un modelo listo para inferencia generativa: el checkpoint contiene un backbone de texto congelado, sin cabeza de lenguaje, sin torre de vision y sin pesos MTP, disenado especificamente como base para entrenar clasificadores de texto mediante QLoRA (adaptadores PEFT de rango 16 y una cabeza nueva de 18 clases).

El pack almacena codigos W8 con escala y offset FP16 por cada 64 pesos en los 10.240 expertos enrutados, mientras el resto de proyecciones permanece en BF16. El repositorio ocupa 79,8 GB (74,35 GiB de descarga) y los pesos en dispositivo consumen 35,24 GiB, lo que permite entrenar con una A100 de 40 GB. La relevancia actual es metodologica: documenta con mediciones reproducibles como comprimir un MoE grande a W8 manteniendo alta fidelidad respecto al BF16 original (0,02566 nats de KL, 92,12% de acuerdo top-1), aunque el pipeline depende de la libreria myron y no de herramientas estandar.

La etiqueta `text-classification` y una licencia Apache 2.0 que hereda del modelo base completan el perfil de una publicacion de investigacion orientada a experimentos de adaptacion eficiente en parametros, no a despliegue de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y atencion estandar; backbone de texto congelado |
| Parametros totales | 35.000 millones (nominativos: Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (nominativos: A3B) |
| Longitud de contexto | No disponible (los experimentos de entrenamiento usan 512, 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | W8 affine (codigos W8 con escala y offset FP16 por cada 64 pesos en los 10.240 expertos enrutados); resto de proyecciones en BF16; tambien existe un layout W4 separado |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propio `drinkme-affine-text-v1`, requiere loader dedicado; no compatible con AutoModel, bitsandbytes ni EXL3) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un MoE de 35B con 3B activos y combinacion de atencion y capas DeltaNet. La modificacion de Avifenesh convierte exclusivamente la parte de texto en un checkpoint `drinkme-affine-text-v1`: los 10.240 expertos enrutados se almacenan en W8 con cuantizacion affine por grupos de 64 pesos, y las proyecciones restantes se dejan en BF16. El checkpoint no incluye cabeza de lenguaje, torre de vision ni pesos MTP, por lo que no sirve para generacion de texto directa.

El entrenamiento previsto es QLoRA con adaptadores PEFT de rango 16 y una cabeza nueva de 18 clases; los gradientes atraviesan los expertos congelados y las puntuaciones de enrutamiento hasta los adaptadores situados en las proyecciones de atencion y DeltaNet. En una A100-SXM4 de 40 GB el pack alcanza 36,22 GiB de pico con lote 1 x 512 tokens (73 tokens/s), 36,94 GiB con 1 x 1.024 (97 tokens/s) y 38,58 GiB con 1 x 2.048 (172 tokens/s), con checkpointing de activaciones y computo BF16. La tabla BF16 de n-gramas original (38,15 GiB) permanece mapeada en el host, por lo que se requiere SSD local y memoria de sistema disponible. El pack no cabe en una L4; el layout W4 separado si entrena en L4 a 512 y 1.024 tokens pero agota memoria a 2.048.

## Capacidades

- Backbone de extraccion de representaciones textuales congelado, orientado a entrenar clasificadores de texto de 18 clases.
- Adaptacion eficiente mediante QLoRA (rango 16) sobre proyecciones de atencion y DeltaNet.
- Propagacion de gradientes a traves de expertos congelados y puntuaciones de enrutamiento hasta los adaptadores.
- Entrada de datos en JSONL con texto crudo y etiquetas enteras (`{"text":"...","label":3}`).
- No dispone de generacion de texto, razonamiento autoregresivo, codigo, matematicas, vision, audio ni tool calling, porque carece de cabeza de lenguaje y de torre de vision.
- No dispone de modo thinking ni de capacidades de agente.
- Capacidades multilingues: no disponibles (no se documentan idiomas).

## Casos de uso

- Clasificacion de texto en 18 clases sobre corpus moderados: entrenamiento de una cabeza nueva sobre el backbone congelado usando los adaptadores LoRA, adecuado cuando ya se dispone de un pipeline de anotacion con etiquetas enteras.
- Investigacion en cuantizacion de MoE: el pack permite reproducir las mediciones de fidelidad W8 frente a BF16 (KL, acuerdo top-1 y solapamiento top-k) sobre un MoE de 35B sin necesidad de cargar el modelo completo en precision nativa.
- Experimentos de QLoRA sobre modelos de mas de 30B en una unica A100 de 40 GB: los 35,24 GiB en dispositivo y los picos de 36,22 a 38,58 GiB permiten ajustar adaptadores en una sola GPU de gama profesional.
- Analisis de sensibilidad de expertos enrutados: al mantener BF16 fuera de los expertos y W8 dentro, se pueden estudiar efectos del ruido de cuantizacion por experto en tareas de clasificacion.
- Desarrollo de herramientas de cuantizacion: sirve como caso de prueba para validar loaders dedicados del formato `drinkme-affine-text-v1` frente a los resultados de referencia publicados.
- Formacion de modelos en entornos educativos o de laboratorio: la receta completa (Colab, comando `myron train-style`) y los registros de benchmarks permiten reproducir un flujo de cuantizacion y adaptacion con verificacion de gradientes y logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de fidelidad de la cuantizacion sobre 36 extractos de Gutenberg (18.432 posiciones), no de precision aguas abajo:

| Metrica | W8 affine | W4 | Control W8 min/max |
|---|---:|---:|---:|
| KL(BF16‖W8) en nats | 0,02566 | 0,08291 | Ligeramente peor que affine |
| Acuerdo top-1 | 92,12% | No disponible | Mejor que affine |
| Solapamiento top-5 / top-10 / top-128 | 91,54% / 91,63% / 91,77% | No disponible | Peor que affine |
| Coseno de media-pooled | 0,999704 | No disponible | No disponible |

Ademas, una sonda de centroide mas cercano sobre caracteristicas congeladas igualo las 36 predicciones BF16 (21 correctas). Estas cifras miden los pesos almacenados en una RTX 5090 Laptop, no la precision de una tarea final.

## Requisitos de hardware

- VRAM estimada: 35,24 GiB de pesos en dispositivo; pico de 36,22 GiB a 1 x 512 tokens, 36,94 GiB a 1 x 1.024 y 38,58 GiB a 1 x 2.048 con checkpointing de activaciones.
- GPU recomendada: A100-SXM4 de 40 GB (configuracion de referencia del autor). No cabe en una L4 con esta configuracion; el layout W4 separado si entrena en L4 hasta 1.024 tokens.
- GPU de consumo: no disponible; el autor no documenta ejecucion en tarjetas consumer, y el pack no se ha probado en ellas.
- Memoria de host y almacenamiento: la tabla BF16 de n-gramas de 38,15 GiB permanece mapeada en el host; con el layout W4 se necesitaron unos 51 GiB de memoria de sistema. Se recomienda SSD local.
- Opciones de despliegue: exclusivamente la libreria myron (`myron train-style`, extra `quant`, Python 3.11 o superior) con su loader dedicado. No es compatible con vLLM, llama.cpp, Ollama, TGI, AutoModel, bitsandbytes ni lectores EXL3.
- Latencia y throughput: medidos en entrenamiento, no en inferencia. 73 tokens/s a 512, 97 tokens/s a 1.024 y 172 tokens/s a 2.048, con lote 1, tres pasos de optimizador tras dos de calentamiento en una A100-SXM4 de 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA | 35B totales / 3B activos | No disponible | safetensors, `drinkme-affine-text-v1` | Apache 2.0 | Backbone congelado para clasificacion; sin cabeza LM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | safetensors BF16 | Apache 2.0 | Modelo completo con cabeza LM y vision |
| Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA | 27B (no se detalla si MoE) | No disponible | safetensors, mismo formato | No disponible en la informacion | Mas rapido que este pack en la misma prueba en A100 |
| Avifenesh/Qwen4-35B-A3B W4 (layout separado) | 35B totales / 3B activos | No disponible | safetensors | Apache 2.0 | KL de 0,08291; entrena en L4 hasta 1.024 tokens |

## Limitaciones y advertencias

- El checkpoint no es un modelo generativo utilizable: no contiene cabeza de lenguaje, torre de vision ni pesos MTP, y el autor lo indica explicitamente.
- No incluye ningun clasificador entrenado; es necesario entrenar adaptadores y cabeza con datos propios.
- La cuantizacion W8 introduce deriva medible frente a BF16 (0,02566 nats de KL, 7,88% de desacuerdo top-1), que puede afectar a tareas sensibles.
- Dependencia critica de la libreria myron y de su loader dedicado; no funciona con AutoModel, bitsandbytes, EXL3, vLLM ni llama.cpp, lo que limita su integracion en pilas estandar.
- Requisitos de memoria poco habituales: 38,15 GiB de tabla de n-gramas mapeada en host y unos 51 GiB de RAM en el layout W4; el rendimiento depende de la cache de pagina y del disco.
- El repositorio original de drinkme esta archivado en modo solo lectura; la cuantizacion se ha trasladado a `myron.quant`.
- No hay datos de idiomas soportados ni de sesgos; al no haberse entrenado tareas aguas abajo, no se puede evaluar alucinacion ni calidad linguistica.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario y la ausencia de cabeza LM restringen los escenarios reales de producto.
- Las mediciones publicadas se hicieron en una RTX 5090 Laptop y en una A100-SXM4 de 40 GB; no hay garantia de comportamiento en otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-drinkme-W8-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Receta de entrenamiento (GitHub): https://github.com/avifenesh/myron/tree/main/experiments/qwen_style
- Notebook de Colab: https://colab.research.google.com/github/avifenesh/myron/blob/main/experiments/qwen_style/colab.ipynb
- Documentacion del formato `drinkme-affine-text-v1`: https://github.com/avifenesh/myron/blob/main/docs/quant/qwen-affine.md
- Manifiesto de pesos: ./drinkme.json (relativo al repositorio)
- Registros del run de entrenamiento: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100-local-encode.jsonl
- Verificacion de huella en A100: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100-fingerprint.jsonl
- Mediciones de fidelidad W8: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100.json
- Mediciones W4: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-l4.json
- Control W8 min/max: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-a100-minmax.json
- Prueba de layout W4 en L4 a 2.048 tokens: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q4-l4-layout-l4-2048.jsonl
- Verificacion de migracion de cuantizacion: https://github.com/avifenesh/myron/tree/main/benchmarks/receipts/quant/merge-gate-a100
- Modelo comparable W8: https://huggingface.co/Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA
- Licencia: ./LICENSE (Apache 2.0)
