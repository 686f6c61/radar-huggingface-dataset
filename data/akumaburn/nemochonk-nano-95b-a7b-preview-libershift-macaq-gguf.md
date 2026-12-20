# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp de un modelo MoE de 98.492.739.727 parametros (aproximadamente 98,5 mil millones) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El autor, akumaburn, publica una version "LiberShift" con el alineamiento de seguridad eliminado deliberadamente (abliterated/uncensored) y la distribuye en formatos cuantizados refinados mediante MACaQ-R, una tecnica que re-resuelve los pesos cuantizados de cada experto frente a activaciones muestreadas del propio modelo en lugar de aceptar el redondeo estandar de llama.cpp.

El modelo es relevante por dos motivos tecnicos. Primero, Mistral entrenó con quantization-aware training los 512 expertos enrutados por capa en MXFP4 y solo libero esa forma, por lo que no existe una copia de mayor precision de los expertos: el fichero MXFP4 "lossless" es el techo de calidad y todas las demas cuantizaciones son re-cuantizaciones de pesos ya de 4 bits. Segundo, la refinacion MACaQ-R reduce el KL entre un 62% y un 92% respecto a las cuantizaciones imatrix convencionales de llama.cpp, lo que hace utilizables ficheros de 2 bits (IQ2_M, 36,2 GB) que sin refinar resultarian incoherentes.

El repositorio ocupa 262,6 GB e incluye un proyector de vision F16 de 3,34 GB, lo que confirma capacidad image-text-to-text. La licencia es `mistral-5-ecosystem-open-weight` con la etiqueta `research-only`, y el autor advierte explicitamente de que se trata de un artefacto de investigacion sin garantia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 512 expertos enrutados por capa segun la model card; base Mistral |
| Parametros totales | 98.492.739.727 (~98,5 B) |
| Parametros activos | ~7 B (indicado por el sufijo A7B del nombre) |
| Longitud de contexto | no disponible en la informacion proporcionada (las mediciones de VRAM se hicieron a 32K) |
| Tipos de cuantizacion | MXFP4 (lossless), Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS, todas con refinamiento MACaQ-R; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiqueta `research-only`, `license: other`) |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF F16 |

## Arquitectura y entrenamiento

Se trata de un transformer con arquitectura Mixture-of-Experts de Mistral: 512 expertos enrutados por capa y aproximadamente 7 B de parametros activos sobre un total de 98,5 B, lo que permite inferencia con coste computacional de un modelo de ~7 B pero con la capacidad de representacion de uno de ~95 B. El sufijo `mtp` en las etiquetas sugiere soporte de multi-token prediction, aunque la informacion disponible no detalla su implementacion.

El dato clave del entrenamiento es que los expertos enrutados fueron entrenados con quantization-aware training en MXFP4 y Mistral solo publico esa forma. Esto implica que no existe una version BF16 de los expertos contra la que medir: el autor usa su propio GGUF MXFP4 (perplejidad 6,735 en WikiText-2) como referencia "lossless". Sobre esa base, la variante LiberShift aplica una edicion de rechazo (refusal-editing) que cuesta KL 0,0131 y +0,2% de perplejidad respecto al modelo fuente sin editar. La innovacion tecnica destacable es MACaQ-R: en lugar de aceptar el redondeo de llama.cpp, re-resuelve los pesos cuantizados de cada experto contra activaciones muestreadas del propio modelo, reduciendo el KL de 0,0519 a 0,0194 en Q3_K_M (62,6%) y de 1,2808 a 0,0983 en IQ2_M (92,3%).

## Capacidades

- Generacion de texto conversacional y razonamiento (etiquetas `reasoning`, `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el proyector mmproj F16 de 3,34 GB.
- Codigo y matematicas: capacidades esperables de un MoE de Mistral de esta escala, aunque no hay benchmarks publicados en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: la etiqueta `reasoning` lo sugiere, pero no hay documentacion de soporte de agentes.
- Multilingue: no disponible; no se listan idiomas.
- Modo "thinking": la model card no menciona etiquetas think de forma explicita; no disponible.
- Comportamiento sin censura: el alineamiento de seguridad ha sido eliminado deliberadamente, por lo que el modelo responde a peticiones que el modelo fuente rechaza.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como artefacto controlado para estudiar hasta que punto la edicion de rechazo (abliteration) cambia el comportamiento y que coste tiene en calidad (KL 0,0131 y +0,2% de perplejidad medidos). Es su uso declarado.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica mediciones de KL y perplejidad para cada tipo de cuantizacion antes y despues de MACaQ-R, lo que lo convierte en un banco de pruebas para comparar metodos de cuantizacion de MoE en llama.cpp.
- Despliegue local en GPU de consumo o workstation: con IQ2_XXS (30,2 GB, 31,2 GiB de VRAM a 32K de contexto) cabe en una GPU de 32 GB; IQ2_M (36,2 GB) cabe en 40 GB; IQ3_XXS (41,0 GB) en 48 GB. Adecuado para entornos sin acceso a la nube.
- Analisis de imagenes en local: cargando el proyector mmproj F16 (3,34 GB adicionales) el modelo acepta entrada image-text-to-text, util para prototipos de descripcion o extraccion de informacion de imagenes en entornos aislados.
- Servidores de inferencia con llama.cpp: los GGUF son compatibles con llama.cpp y con endpoints compatibles (etiqueta `endpoints_compatible`), lo que permite integrarlos en un servidor HTTP local para pruebas de razonamiento de un modelo de ~95 B con coste de ~7 B activos.
- Estudio de degradacion por cuantizacion extrema: el par IQ2_M refinado (KL 0,0983) frente al sin refinar (KL 1,2808) es un caso de estudio concreto de como la refinacion convierte un fichero incoherente en uno utilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica metricas de calidad de cuantizacion medidas con `llama-perplexity --kl-divergence` sobre WikiText-2 test, 80 x 512 tokens, vocabulario completo, contra el propio MXFP4 lossless (perplejidad 6,735):

| Fichero | Tipo | Tamano | VRAM 32K ctx | KL vs lossless | KL sin refinar | Perplejidad | Sin refinar |
|---|---|---|---|---|---|---|---|
| MXFP4 | lossless | 59,9 GB | ~59 GiB | 0,000000 | — | 6,735 | — |
| Q3_K_M | Q3_K_M + MACaQ-R | 51,3 GB | 50,8 GiB | 0,0194 | 0,0519 | +1,4% | +4,2% |
| IQ3_XXS | IQ3_XXS + MACaQ-R | 41,0 GB | 41,2 GiB | 0,0449 | 0,1331 | +3,4% | +12,9% |
| Q2_K | Q2_K + MACaQ-R | 40,7 GB | 41,0 GiB | 0,0782 | 0,2308 | +7,1% | +23,6% |
| IQ2_M | IQ2_M + MACaQ-R | 36,2 GB | 36,8 GiB | 0,0983 | 1,2808 | +9,6% | +232,5% |
| IQ2_XXS | IQ2_XXS + MACaQ-R | 30,2 GB | 31,2 GiB | 0,2075 | 0,8440 | +20,4% | +117,0% |

## Requisitos de hardware

- VRAM estimada a 32K de contexto con proyector de vision cargado: 59 GiB (MXFP4), 50,8 GiB (Q3_K_M), 41,2 GiB (IQ3_XXS), 41,0 GiB (Q2_K), 36,8 GiB (IQ2_M), 31,2 GiB (IQ2_XXS).
- GPU recomendadas segun el autor: 80 GB para MXFP4, 64 GB para Q3_K_M, 48 GB para IQ3_XXS, 40 GB para IQ2_M, 32 GB para IQ2_XXS. No se mencionan modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo de gama alta solo con IQ2_XXS (31,2 GiB, requiere una GPU de 32 GB o repartir entre varias). No cabe en GPUs de 24 GB.
- El proyector de vision consume 3,3 GiB adicionales; prescindir de el ahorra esa memoria, y reducir el contexto ahorra algo mas.
- Despliegue: llama.cpp (formato nativo del repo) y endpoints compatibles. No se documenta soporte de vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles. El coste computacional corresponde a ~7 B de parametros activos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF | ~98,5 B totales, ~7 B activos | no disponible (medido a 32K) | Solo KL y perplejidad de cuantizacion | mistral-5-ecosystem-open-weight, research-only | Hugging Face, 2388 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~98,5 B totales, ~7 B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (modelo fuente) |
| akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift | ~98,5 B totales, ~7 B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight | Hugging Face (modelo base de esta cuantizacion) |

No se dispone de datos de benchmarks ni de especificaciones de contexto en la informacion proporcionada para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado deliberadamente: el modelo intentara cumplir peticiones daninas, peligrosas, ilegales o poco eticas que el modelo fuente rechaza, sin moderacion de contenido. Es un artefacto de investigacion.
- Licencia `mistral-5-ecosystem-open-weight` con etiqueta `research-only`: restricciones para uso comercial no detalladas en la informacion disponible, pero la etiqueta indica uso exclusivo de investigacion.
- El autor declina toda garantia y responsabilidad.
- Los expertos solo existen en MXFP4: no hay version de mayor precision, por lo que el techo de calidad es el fichero MXFP4 y todas las cuantizaciones re-cuantizan pesos ya de 4 bits.
- IQ2_XXS tiene +20,4% de perplejidad respecto al lossless, visible en uso; es el suelo de calidad del repositorio.
- Q2_K esta dominado por IQ3_XXS (0,3 GB mayor, 43% menos KL y un tercio de la deriva de perplejidad); el autor recomienda no usarlo.
- IQ2_M solo es utilizable gracias a la refinacion MACaQ-R; la version sin refinar es incoherente (perplejidad 22,4 frente a 6,72).
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- El repo ocupa 262,6 GB, lo que exige espacio en disco considerable si se descargan varios ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF
- Modelo base (LiberShift): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Modelo fuente Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- MACaQ (repositorio de la tecnica de refinacion): https://github.com/huawei-csl/MACaQ
- Infografia de KL y perplejidad: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
