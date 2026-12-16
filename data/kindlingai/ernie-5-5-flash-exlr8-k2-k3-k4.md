# kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4

## Resumen

`kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4` es una cuantizacion multi-anchura del modelo MoE `baidu/ERNIE-5.5-Flash-Preview-BF16` en el formato trellis **exlr8** con el codebook `mul1`. El autor, kindlingai, publica los 21.546 slots de expertos (42 capas MoE x 513 expertos: 512 enrutados + 1 compartido) almacenados simultaneamente en tres anchuras trellis (K2, K3 y K4), de modo que el ancho de servicio se selecciona en tiempo de carga mediante un manifiesto.

La arquitectura subyacente es un transformer hibrido de 43 capas con atencion y MoE latente: capa L0 con MLP denso (intermedio 14.336) y capas L1-L42 con 512 expertos enrutados con top-10 mas un experto compartido. Los expertos enrutados operan en un espacio latente de 2048 dimensiones y el compartido en el espacio completo de 4096. Las matrices densas no-expertas se almacenan en MXFP8 nativo (E4M3 con escalas E8M0 por bloque de 32), mientras que routers, embeddings, `lm_head`, normas y pesos de hyper-connection se conservan en BF16/F32.

Su relevancia practica es doble: permite desplegar un modelo MoE de gran tamano en hardware con memoria limitada eligiendo la relacion calidad/tamano en carga, y aporta una auditoria matematica completa de fidelidad de pesos (21.546/21.546 piezas verificadas contra la referencia BF16). El repositorio ocupa 334,8 GB y acumula 13.908 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y MoE latente (`Ernie5_5_MoeForCausalLM`), 43 capas |
| Parametros totales | no disponible (no se indica el recuento total; 21.546 slots de expertos en 42 capas) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis exlr8 en anchuras K2/K3/K4 (codebook `mul1`, `0x83DCD12D`), redondeo FP8 E4M3; matrices densas en OCP MXFP8 (E4M3 + escalas E8M0 por 32) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exlr8 trellis + MXFP8 nativo + BF16/F32 verbatim) |

## Arquitectura y entrenamiento

El modelo base es un MoE latente de 43 capas: L0 contiene un MLP denso con tamano intermedio 14.336, y L1-L42 son capas MoE con 512 expertos enrutados con enrutamiento top-10 y un experto compartido adicional. Los expertos enrutados trabajan en un espacio latente `moe_latent_size = 2048` (proyecciones gate/up y down de 2048 -> 2048, 16 unidades de 128 canales y 16 bloques de lado oculto), mientras que el experto compartido opera en el espacio `hidden_size = 4096` (gate/up 4096 -> 2048, down 2048 -> 4096, 32 bloques de lado oculto). Los signos de capa se almacenan en `signs.in`/`signs.out` (I8 [2048]) y en `shared.signs.in`/`shared.signs.out` (I8 [4096]).

La cuantizacion se realizo con `exlr8enc` (commit `87f05617cc97746633c568b6cc6c1895638d709c`), codebook `mul1`, rotacion Hadamard por bloques de 128, shrinkage Hessiano `tau = 8000` en L5-L42 y Hessianos de calibracion `ernie55-calib-v1`. Las 394 matrices densas no-expertas (MLP denso de L0, `o_proj`, proyecciones HCA, compresor, MLA, indexer y proyecciones latentes MoE) se guardan en MXFP8 nativo con checksums `xxhash64` por bloque, reduciendo `dense/exlr8-dense-000..042.safetensors` de 13,03 GB a 8,42 GB. Se conservan sin tocar 1.078 tensores en BF16/F32: `embed_tokens`, `lm_head`, `linear_o_group_proj`, `kv_b_proj`, routers MoE, pesos de hyper-connection, sinks/offsets de atencion y todas las normas y sesgos. Las capas MTP se omiten porque `num_nextn_predict_layers` es 0 en el config upstream.

La auditoria de fidelidad decodifica las 21.546 piezas a FP32 y las compara con la referencia BF16: cero fallos duros, cero inversiones de monotonicidad (K4 < K3 < K2) y errores de Hessiano regularizado recomputados con p50 de 1,24e-09. El error de Frobenius relativo medio en expertos enrutados es 0,2862 (K2), 0,1448 (K3) y 0,0735 (K4); en el experto compartido, 0,2933 / 0,1484 / 0,0754.

## Capacidades

- Generacion de texto en ingles y chino, con arquitectura MoE de enrutamiento top-10 sobre 512 expertos.
- Razonamiento y matematicas: no hay datos publicados especificos en la informacion disponible.
- Generacion de codigo: no hay datos publicados especificos en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh).
- Seleccion de anchura de cuantizacion en tiempo de carga (K2, K3 o K4) mediante manifiesto, lo que permite ajustar calidad frente a memoria sin cambiar de checkpoint.
- Compatibilidad con serving en tensor-parallel (etiqueta `tensor-parallel`) y con recetas de carga `weight_dtype = "mxfp8"`, que reciben pesos identicos bit a bit sin repacking en carga.

## Casos de uso

- Despliegue de un MoE grande en GPUs con VRAM limitada: cargando la variante K2 se reduce el espacio de pesos de los 21.546 slots de expertos a una fraccion del checkpoint BF16, a costa de un error de Frobenius relativo medio de 0,2862 en expertos enrutados, aceptable para tareas de generacion generalista.
- Servicio en produccion con requisitos de calidad alta: seleccionando K4 en el manifiesto se obtiene un error de Frobenius relativo de 0,0735 y un error de Hessiano regularizado p50 de 0,00244, con la misma arquitectura y sin reentrenamiento.
- Evaluacion comparativa de cuantizaciones: al incluir K2, K3 y K4 en el mismo repositorio, un equipo de investigacion puede medir la degradacion de calidad por anchura sobre el mismo checkpoint y calibrar su propia politica de despliegue.
- Serving con tensor parallelism: la etiqueta `tensor-parallel` y la estructura por capas (`exlr8-layer-001..042.k{2,3,4}.safetensors`) permiten repartir expertos entre varias GPU y servir el modelo con recetas tipo `tesserax` configuradas con `weight_dtype = "mxfp8"`.
- Aplicaciones bilingues en ingles y chino: el modelo declara soporte para `en` y `zh`, por lo que encaja en pipelines de generacion de texto y asistentes para esos dos mercados.
- Integracion en pipelines de inferencia con requisitos de memoria deterministas: el formato exlr8 con checksums `xxhash64` por bloque y auditoria completa de fidelidad facilita validar la integridad de los pesos en un entorno de produccion antes de servir trafico.
- Fine-tuning o investigacion sobre el modelo base: al conservarse routers, embeddings, `lm_head`, normas y pesos de hyper-connection en BF16/F32, estos componentes permanecen manipulables sin decodificar trellis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa publicada es la fidelidad de pesos frente a la referencia BF16:

| Grupo de expertos | Anchura | Error de Frobenius relativo (min / p50 / p95 / max) | Error de Hessiano regularizado (p50 / p95 / max) |
|---|---:|---|---|
| Enrutados (21.504) | K2 | 0,2361 / 0,2862 / 0,3283 / 0,3652 | 0,03793 / 0,04918 / 0,05987 |
| Enrutados (21.504) | K3 | 0,1171 / 0,1448 / 0,1660 / 0,1848 | 0,00950 / 0,01239 / 0,01517 |
| Enrutados (21.504) | K4 | 0,0592 / 0,0735 / 0,0843 / 0,0939 | 0,00244 / 0,00318 / 0,00390 |
| Compartido (42) | K2 | 0,2854 / 0,2933 / 0,3192 / 0,3219 | 0,01616 / 0,02504 / 0,02582 |
| Compartido (42) | K3 | 0,1442 / 0,1484 / 0,1616 / 0,1628 | 0,00405 / 0,00627 / 0,00649 |
| Compartido (42) | K4 | 0,0732 / 0,0754 / 0,0820 / 0,0826 | 0,00104 / 0,00161 / 0,00167 |

## Requisitos de hardware

- El repositorio completo ocupa 334,8 GB, pero incluye las tres anchuras K2, K3 y K4 simultaneamente; en carga solo se materializa la anchura seleccionada por el manifiesto.
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, el bloque denso en MXFP8 ocupa 8,42 GB (frente a 13,03 GB en BF16) y los expertos se reparten en `exlr8-layer-001..042.k{2,3,4}.safetensors`.
- GPU recomendadas: no disponible en la informacion proporcionada. El modelo esta etiquetado como `tensor-parallel`, lo que implica despliegue multi-GPU para el checkpoint completo.
- Compatibilidad con GPU de consumo: no disponible. El tamano del checkpoint y el numero de expertos (21.546 slots) hacen improbable que quepa en una unica GPU de consumo.
- Opciones de despliegue: recetas de serving tipo `tesserax` con `weight_dtype = "mxfp8"` (carga identica bit a bit, sin repacking). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4` | no disponible (21.546 slots de expertos) | no disponible | apache-2.0 | Hugging Face, formato exlr8 trellis + MXFP8 | Cuantizacion multi-anchura K2/K3/K4 con auditoria de fidelidad |
| `baidu/ERNIE-5.5-Flash-Preview-BF16` | no disponible | no disponible | no disponible | Hugging Face (checkpoint upstream) | Referencia BF16; bloque denso de 13,03 GB frente a 8,42 GB en MXFP8 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables |

## Limitaciones y advertencias

- Los pesos requieren decodificacion con el codebook `mul1` (`0x83DCD12D`) y redondeo a FP8 E4M3 (round-to-nearest-even, saturacion a finito) antes de aplicar la transformada Hadamard y los vectores laterales; un loader que no implemente exlr8 no puede leer el checkpoint.
- Cada tensor trellis lleva el sufijo `.mul1`; los loaders deben respetar esa convencion.
- Los loaders con `weight_dtype = None` cargan ahora las 394 matrices densas en MXFP8 en lugar de BF16, lo que cambia el comportamiento respecto al checkpoint upstream.
- Las capas MTP (`model.mtp.*`) no estan incluidas en esta release; solo existen en el checkpoint BF16 upstream.
- La cuantizacion introduce error numerico: en K2 el error de Frobenius relativo medio es 0,2862 en expertos enrutados, por lo que no es una anchura adecuada para tareas sensibles a la precision.
- Idiomas soportados limitados a ingles y chino; no hay declaracion de otros idiomas.
- No hay resultados de benchmarks publicados, por lo que no se puede cuantificar la degradacion de calidad en tareas concretas (MMLU, HumanEval, GSM8K) frente al modelo BF16.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion proporcionada.
- Licencia apache-2.0 declarada en el repositorio, pero no se detallan restricciones adicionales del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`; conviene verificar la licencia upstream antes de uso comercial.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- El modelo esta etiquetado para `text-generation`; no se declaran capacidades de vision, audio ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Especificacion del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
