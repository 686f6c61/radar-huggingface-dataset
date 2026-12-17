# basecompute/Bienenelfe-Mini-BaseQuant-V1

## Resumen

Bienenelfe-Mini-BaseQuant-V1 es una cuantizacion del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario basecompute. Se trata de un modelo MoE de 11,9 mil millones de parametros totales con solo 0,65 mil millones activos por token, orientado a investigacion y distribuido en dos formatos: un bundle `.base` para el runtime baseRT (Metal) y un GGUF para llama.cpp. La cuantizacion se realizo desde el checkpoint BF16 original.

El modelo base es un modelo de investigacion de Aleph Alpha que la propia compania no destina a produccion. Esta build cuantizada se centra en preservar la fidelidad numerica respecto al BF16: segun las mediciones del autor, la divergencia KL frente al BF16 es aproximadamente 2,98 veces menor que la del Q4_K_M oficial de Aleph Alpha, a igual tamano de fichero (8,01 GB el bundle `.base` y 8,17 GB el GGUF).

Su relevancia practica es doble: permite ejecutar un MoE de 11,9B con solo 0,65B activos en hardware de consumo (por ejemplo, un Apple M4 Max de 64 GB a mas de 170 tokens/s en decodificacion con llama.cpp), y ofrece una alternativa de cuantizacion con menor degradacion que las cuantizaciones estandar para quienes necesitan maxima fidelidad al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 0,65B |
| Longitud de contexto | 32.768 tokens (según el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Build "Medium" (8,01 GB en `.base`, 8,17 GB en GGUF); nivel de bits exacto no disponible |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y `.base` (bundle para baseRT) |

## Arquitectura y entrenamiento

El modelo base Bienenelfe-Mini es un transformer con arquitectura de mezcla de expertos (MoE): 11,9B de parametros totales con 0,65B activos por token, lo que reduce el coste computacional de inferencia a la fraccion activa. La model card no detalla el numero de expertos, la topologia de enrutamiento ni la composicion del dataset de entrenamiento; esos datos no estan disponibles en la informacion proporcionada.

Esta publicacion no es un reentrenamiento, sino una cuantizacion del checkpoint BF16 original de Aleph Alpha. El autor empleo imatrix (matriz de importancia) para guiar la cuantizacion, segun los tags del repositorio. Se generaron dos artefactos: un bundle `.base` para baseRT 0.6.1 o superior (con soporte Metal) y un GGUF compatible con llama.cpp b13172 o superior. La model card reporta que la cuantizacion se evaluo sobre texto reservado (58 prompts en diez categorias, 30.905 tokens puntuados) sin usar esos datos para construir los ficheros.

## Capacidades

- Generacion de texto conversacional y de prosa en aleman e ingles.
- Razonamiento, matematicas y ciencia, segun las categorias evaluadas en la tabla de precision (math, science, research).
- Generacion de codigo y codificacion agentica (categorias code y agentic coding en la evaluacion).
- Uso de herramientas (tool use), segun la categoria evaluada; no se detalla el mecanismo de function calling.
- Contexto largo de hasta 32.768 tokens (categoria long context evaluada).
- Capacidad multilingue limitada a aleman e ingles.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Evaluacion comparativa de cuantizaciones: investigadores que necesitan medir el impacto de la cuantizacion sobre un MoE pueden usar esta build junto a la Q4_K_M oficial y el BF16, con la tabla de divergencia KL por categoria como referencia reproducible.
- Prototipado local en Mac con Apple Silicon: el bundle `.base` para baseRT alcanza 287,4 tokens/s en decodificacion a contexto 512 en un M4 Max, lo que permite iterar sobre prompts y agentes en local sin GPU dedicada.
- Despliegue en llama.cpp en hardware de consumo: el GGUF de 8,17 GB cabe en GPUs con 10-12 GB de VRAM y se sirve con `llama-server` con contexto de 32K, adecuado para asistentes conversacionales bilingues aleman-ingles.
- Experimentos de codificacion agentica: la categoria agentic coding obtiene la divergencia KL mas baja del bundle (0,00895), lo que lo hace adecuado para pipelines de investigacion que evaluan agentes de codigo sobre modelos MoE pequenos.
- Investigacion academica sobre eficiencia MoE: con 0,65B activos y 11,9B totales, es un sujeto de estudio manejable para analizar enrutamiento de expertos, latencia y coste de memoria en un solo equipo.
- Servicio de inferencia experimental con SuperFluid: la model card documenta `superfluid serve` con runtime basert, util para prototipos de servicio gestionado en investigacion.
- Generacion de texto bilingue aleman-ingles en entornos con requisitos de licencia permisiva: Apache-2.0 facilita su uso en proyectos experimentales internos sin las restricciones de licencias no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona en su lugar una evaluacion de fidelidad: divergencia KL de la distribucion del siguiente token respecto al BF16 sobre texto reservado (58 prompts, 10 categorias, 30.905 tokens).

| Categoria | Tokens | BaseQuant `.base` | BaseQuant GGUF | Aleph Alpha `Q4_K_M` | `.base` vs `Q4_K_M` |
|---|---:|---:|---:|---:|---:|
| Agentic coding | 2.122 | 0,00895 | 0,00776 | 0,02546 | 2,84x |
| Chat | 2.703 | 0,01411 | 0,01193 | 0,04973 | 3,53x |
| Code | 2.826 | 0,01369 | 0,01287 | 0,04340 | 3,17x |
| Long context | 2.048 | 0,01418 | 0,01599 | 0,04024 | 2,84x |
| Math | 4.199 | 0,00808 | 0,00829 | 0,02433 | 3,01x |
| Multilingual | 4.170 | 0,01279 | 0,01056 | 0,03407 | 2,66x |
| Prose | 3.751 | 0,01467 | 0,01360 | 0,04302 | 2,93x |
| Research | 2.449 | 0,01366 | 0,01039 | 0,03772 | 2,76x |
| Science | 3.811 | 0,00885 | 0,00942 | 0,02772 | 3,13x |
| Tool use | 2.826 | 0,01101 | 0,00987 | 0,03232 | 2,94x |
| **Total** | **30.905** | **0,01183** | **0,01090** | **0,03522** | **2,98x** |

Rendimiento medido en un Apple M4 Max (64 GB), en tokens por segundo (llama.cpp b13261 con flash attention activada):

| Escenario | baseRT `.base` | llama.cpp BaseQuant GGUF | llama.cpp `Q4_K_M` | `.base` vs `Q4_K_M` |
|---|---:|---:|---:|---:|
| Prefill, 512 tokens | 7.829 | 4.858 | 4.882 | 1,60x |
| Prefill, 4.096 tokens | 8.350 | 5.242 | 5.201 | 1,61x |
| Decode, 1 peticion, contexto 512 | 287,4 | 172,5 | 180,4 | 1,59x |
| Decode, 1 peticion, contexto 4.096 | 274,7 | 165,5 | 171,9 | 1,60x |
| Decode, 1 peticion, contexto 16.384 | 239,2 | 151,3 | 156,3 | 1,53x |
| Decode, 4 peticiones, contexto 512 | 665,6 | 485,6 | 475,0 | 1,40x |
| Decode, 4 peticiones, contexto 4.096 | 617,3 | 449,1 | 437,3 | 1,41x |
| Decode, 4 peticiones, contexto 16.384 | 504,4 | 366,8 | 359,1 | 1,40x |
| **Media geometrica** | **843,3** | **553,4** | **556,4** | **1,52x** |

## Requisitos de hardware

- VRAM estimada: unos 8 GB para los pesos cuantizados (8,01 GB el `.base`, 8,17 GB el GGUF) mas la cache KV para el contexto; con 32K de contexto conviene reservar 12-16 GB en total.
- GPU recomendadas: no hay mediciones en GPU en la informacion disponible; el unico hardware medido es un Apple M4 Max de 64 GB con Metal. Cualquier GPU con 12 GB o mas de VRAM puede alojar el GGUF en llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores (por ejemplo, RTX 4070/4080/4090) con llama.cpp; la arquitectura MoE de 0,65B activos favorece el throughput.
- Opciones de despliegue: baseRT (0.6.1 o superior, Metal) con `basert serve`; llama.cpp (b13172 o superior) con `llama-server -hf basecompute/Bienenelfe-Mini-BaseQuant-V1 -hff Bienenelfe-Mini-BaseQuant-V1-Medium.gguf -c 32768 -ngl 99`; SuperFluid con runtime basert.
- Latencia y throughput: en M4 Max, 172,5 tokens/s en decodificacion a contexto 512 con llama.cpp y 287,4 tokens/s con baseRT; prefill de 4.858 tokens/s (llama.cpp) y 8.350 tokens/s (baseRT) para 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| basecompute/Bienenelfe-Mini-BaseQuant-V1 | 11,9B totales / 0,65B activos (MoE) | 32.768 | GGUF, `.base` | Apache-2.0 | KL media 0,01183 (`.base`) / 0,01090 (GGUF) frente a BF16 |
| Aleph-Alpha/Bienenelfe-Mini (Q4_K_M oficial) | 11,9B totales / 0,65B activos (MoE) | no disponible | GGUF | Apache-2.0 | Mismo tamano (referencia); KL media 0,03522 |
| Aleph-Alpha/Bienenelfe-Mini (BF16) | 11,9B totales / 0,65B activos (MoE) | no disponible | safetensors | Apache-2.0 | Checkpoint original sin cuantizar; referencia de fidelidad |

No hay datos de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: Aleph Alpha no lo destina a produccion ni despliegue; la model card remite a la guia de uso responsable del modelo original.
- Sesgos conocidos: no disponibles; al ser un modelo de investigacion sin ficha de evaluacion de sesgos en la informacion proporcionada, deben asumirse los sesgos tipicos de los datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion introduce ademas una divergencia adicional frente al BF16 (KL media de 0,01090-0,01183).
- Cobertura linguistica limitada a aleman e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion exige versiones minimas de runtime: baseRT 0.6.1 o superior (Metal) y llama.cpp b13172 o superior; versiones anteriores pueden no cargar los ficheros.
- El bundle `.base` solo se ha validado en Metal (Apple Silicon); no hay datos de funcionamiento en otras plataformas.
- Licencia Apache-2.0 permisiva para uso comercial, pero la recomendacion del autor del modelo base es no usar Bienenelfe-Mini en produccion.
- El contexto maximo documentado en los ejemplos es de 32.768 tokens; no se especifica si el modelo base soporta ventanas mayores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte conocido.

## Enlaces

- Hugging Face: https://huggingface.co/basecompute/Bienenelfe-Mini-BaseQuant-V1
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Instalador de SuperFluid: https://superfluid.sh/install.sh
