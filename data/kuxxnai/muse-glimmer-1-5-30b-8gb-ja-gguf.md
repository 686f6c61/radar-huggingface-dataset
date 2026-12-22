# kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF

## Resumen

Muse-Glimmer-1.5-30B-8GB-JA-GGUF es una suite de cuantizaciones GGUF publicada por el usuario kuxxnai sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 30.000 millones de parametros con licencia Apache-2.0. El objetivo declarado es comprimir los 55,73 GB de pesos BF16 originales hasta aproximadamente 8,21 GiB (2,53 bits por peso efectivos) para que el modelo pueda ejecutarse en portatiles con 8 GB de VRAM mediante offload hibrido de capas a CPU.

La variante principal, `candidateC-Q4KJA-Muse-Glimmer-1.5-30B-8GB.gguf`, se cuantizo con una matriz de importancia (`imatrix`) combinada de bartowski y datos en japones, y se valido en un portatil Linux con RTX 4060 Laptop (8 GB) y 31 GiB de RAM DDR5. El repositorio incluye tambien una variante de investigacion con escalas de superbloque ajustadas tras la cuantizacion (`SBSBv2-both`) que reduce el KLD un 15,8% respecto a la referencia Q8_0 sin aumentar el tamano del archivo.

Es relevante porque documenta de forma reproducible el compromiso entre fidelidad y huella de memoria en modelos de 30B, con metricas de perplejidad, KLD y acuerdo top-1 medidas contra una referencia Q8_0, y porque advierte explicitamente de que estas cuantizaciones no son sustitutas sin perdidas del BF16 en tareas de recuperacion de conocimiento de cola larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `meta-models/Muse-Glimmer-1.5-30B`) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 16K tokens probados (prompts de hasta 13,1K tokens) |
| Tipos de cuantizacion | GGUF IQ2_XXS, IQ3_XXS, IQ2_XS y Q4_K; variantes publicadas a 2,53 bpw efectivos; variante planificada a 2,25 bpw |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros en BF16 con un tamano de 55,73 GB. La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, datos de entrenamiento, tokens vistos, ni si hubo RLHF o DPO); esos datos figuran como no disponibles en el repositorio de cuantizacion.

El trabajo tecnico del repositorio se centra en el proceso de cuantizacion posterior al entrenamiento. Se empleo una matriz de importancia (`Muse-Glimmer-1.5-30B-ja-merged-imatrix.gguf`, 26,8 MB, 867 fragmentos: 667 de bartowski y 200 en japones) para cuantizar la variante `C-Q4KJA`. Sobre 312 matrices cuantizadas (265 IQ2_XXS, 24 Q4_K, 15 IQ3_XXS y 8 IQ2_XS) y 313 vectores RMSNorm en F32 se aplico un ajuste de escalas de superbloque en FP16 (`SBSB-v2`, "scale baking") con 28 pasos, rango 2 y recorte en [-0,40, 0,40]. El ajuste conjunto de normas y escalas redujo el `tail_KL` de 0,5101 a 0,3164 (-38,0%) y la perplejidad de holdout de 8,7039 a 7,3083 sin anadir bytes al archivo. La ablacion muestra que las normas aportan el 68,9% de la ganancia y las escalas de superbloque el 31,1% restante; el efecto aislado de las escalas sin normas no se completo.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Comprension lectora y resumen con contexto largo (probado hasta 13,1K tokens de prompt y 16K de contexto).
- Llamada a herramientas estructurada mediante etiquetas `<atem:function_calls>`.
- Razonamiento multi-paso con herramientas de busqueda externas para verificacion de hechos, nombres propios y numeros de modelo.
- Ejecucion en escritorio con 8 GB de VRAM mediante offload hibrido de capas a CPU (`hybrid-offload`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente de escritorio local en portatil con 8 GB de VRAM: el modelo se ejecuta con `llama.cpp` y offload de capas a CPU, ofreciendo generacion conversacional a unos 12,5 tokens/s con 4 capas descargadas y 8,3 tokens/s con 9 capas descargadas, sin depender de la nube.
- Resumen y comprension lectora de documentos largos en japones e ingles: con hasta 16K de contexto probado, puede resumir articulos o informes extensos manteniendo coherencia dentro de la ventana.
- Agente con llamada a herramientas en flujos de recuperacion: combinado con un buscador externo, el modelo emite llamadas de funcion estructuradas para consultar datos y verificar hechos antes de responder, lo que mitiga su debilidad en conocimiento de cola larga.
- Atencion al cliente en japones en entornos con recursos limitados: su soporte nativo de japones y su tamano comprimido permiten desplegarlo en hardware de gama media para conversaciones multi-turno.
- Prototipado e investigacion de cuantizacion: el repositorio incluye recetas, arnes de evaluacion de 24 tareas y registros crudos, utiles para reproducir experimentos de cuantizacion y offload hibrido.
- Evaluacion comparativa de fidelidad de cuantizacion: las metricas de PPL, KLD y acuerdo top-1 frente a Q8_0 permiten usar estas variantes como caso de estudio en estudios de compresion de modelos.
- Despliegue en estaciones de trabajo con GPU integrada Intel: la variante por defecto alcanza 12,53 tokens/s en servidor con contexto de 16K y KV en q8_0, con unos 317 MiB de VRAM libre en el pico.

## Benchmarks y rendimiento

Metricas medidas con `llama-perplexity --kl-divergence` contra la referencia `unsloth Q8_0` (29,61 GB) sobre un conjunto de prueba congelado de 32 x 512 tokens (16.384 tokens), separado del conjunto de holdout de destilacion.

| Variante | Tamano | bpw efectivos | PPL congelada | KLD medio vs Q8_0 | Acuerdo top-1 | Tokens/s (servidor, c16384, KV q8_0) |
|---|---:|---:|---:|---:|---:|---:|
| Referencia `unsloth Q8_0` | 29,61 GB | 8,50 | 2,040 | 0,0000 | 100,00% | no disponible |
| `candidateC-Q4KJA` (por defecto) | 8,82 GB (8,21 GiB) | 2,53 | 2,543 | 0,3107 | 83,51% | 12,53 |
| `candidateC-Q4KJA-SBSBv2-both` (investigacion) | 8,82 GB | 2,53 | 2,462 | 0,2615 | 84,83% | 12,59 |
| `candidateD-FULLGPU-JA` (planificada, no subida) | 7,85 GB (7,31 GiB) | 2,25 | 2,750 | 0,4003 | 80,88% | 17,02 (16K) / 17,11 (8K) |

Ablacion SBSB-v2 sobre el conjunto de holdout de destilacion (32 x 512 = 16.384 tokens, categorias JA/EN/Codigo/Herramientas):

| Condicion | Parametros ajustados | Delta de tamano | tail_KL (65 bins) | Delta KL vs PTQ | PPL holdout | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|---:|
| Stage 0 (PTQ `C-Q4KJA`) | Ninguno | 0 B | 0,5101 | — | 8,7039 | 75,10% |
| `norms_only` | 313 RMSNorm F32 | +0 B | 0,3767 | -26,1% | 7,7455 | 78,68% |
| `both` (`SBSBv2-both`) | 313 RMSNorm + 312 escalas FP16 | +0 B | 0,3164 | -38,0% | 7,3083 | 80,69% |

Resultado negativo documentado: la decodificacion especulativa con `DFlash-2` (borrador de 888 MB) en el mismo host de 8 GB aumento el offload de capas a CPU por contencion de VRAM y solo alcanzo un 27,1% de aceptacion.

## Requisitos de hardware

- VRAM: aproximadamente 8 GB para la variante por defecto con offload de 4 a 9 capas a CPU; unos 317 MiB libres en el pico en el host de pruebas.
- RAM: 31 GiB DDR5-4800 en la maquina de referencia; las capas descargadas a CPU residen en RAM del sistema.
- GPU recomendadas: RTX 4060 Laptop 8 GB (verificada); GPU integrada Intel de escritorio (verificada en modo servidor); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 8 GB con offload hibrido; la variante planificada `candidateD-FULLGPU` (7,31 GiB) permitiria cargar las 52 capas en GPU con 7,85 GB.
- Opciones de despliegue: `llama.cpp` (version b13559, commit 6a72ead81), modo servidor con contexto de 16K y KV en q8_0; no se documentan vLLM, Ollama ni TGI.
- Rendimiento: 12,53 tokens/s en servidor con GPU integrada Intel a 16K; 12,5 tokens/s con `off4` y 8,3 tokens/s con `off9` en RTX 4060 Laptop; la variante FULLGPU planificada alcanza 17,02 tokens/s a 16K y `pp512` de 550,7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-8GB-JA-GGUF (esta ficha) | 30B densos | 16K probados | Apache-2.0 | GGUF | Publicado en Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 30B densos | no disponible | Apache-2.0 | BF16 (55,73 GB) | Publicado en Hugging Face |
| Referencia `unsloth Q8_0` del mismo modelo | 30B densos | no disponible | Apache-2.0 | GGUF Q8_0 (29,61 GB) | Usada como referencia de fidelidad |
| `candidateD-FULLGPU-JA` (misma familia) | 30B densos | 16K probados | Apache-2.0 | GGUF (7,85 GB) | Planificada, no subida |

No se dispone de datos de benchmarks de modelos de otros autores para establecer comparaciones cruzadas; la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Las cuantizaciones a 2,53 bpw no son sustitutas sin perdidas del BF16 ni de pesos QAT INT4 oficiales en tareas de recuperacion de conocimiento de cola larga.
- El acuerdo top-1 con la referencia Q8_0 es del 83,51% en la variante por defecto y del 84,83% en la variante SBSBv2, lo que implica divergencias de prediccion en una fraccion notable de tokens.
- La variante `SBSBv2-both` presenta una regresion de parada en llamadas a herramientas multi-paso en evaluacion sin arnes; se mantiene como variante de investigacion y requiere un arnes con estado.
- La verificacion de hechos, nombres propios y numeros de modelo requiere herramientas de busqueda externas; se recomienda no confiar en el conocimiento parametrico del modelo para esos datos.
- El soporte multilingue se limita a japones e ingles; no se documenta rendimiento en castellano.
- La decodificacion especulativa con `DFlash-2` no es viable en hosts de 8 GB por contencion de VRAM.
- El recuento de parametros de 30B proviene del nombre del modelo base y no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan condiciones adicionales del modelo base que pudieran aplicar.
- La ablacion de escalas de superbloque sin normas no se completo, por lo que la sinergia entre ambos ajustes no esta totalmente aislada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kuxxnai/Muse-Glimmer-1.5-30B-8GB-JA-GGUF
- Kit de reproduccion (recetas, arnes, evaluacion de 24 tareas y registros): https://github.com/KURENAI-beat/Muse-Glimmer-1.5-30B-8GB-Research
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card; no se proporciona URL directa)
