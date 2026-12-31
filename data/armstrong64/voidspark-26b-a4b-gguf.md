# armstrong64/Voidspark-26B-A4B-GGUF

## Resumen

Voidspark-26B-A4B-GGUF es un repositorio de cuantizaciones GGUF creado por el usuario armstrong64 a partir de su propio modelo base armstrong64/Voidspark-26B-A4B. Se trata de un modelo derivado de la familia Gemma 4, con arquitectura de mezcla de expertos (MoE) de 26B parametros totales y aproximadamente 4B activos (segun la nomenclatura A4B), orientado a escritura creativa, roleplay conversacional y cohesion en contexto largo. El paquete incluye cuatro variantes de cuantizacion (dos con refinado Hessiano, una con asignacion Delta-KL y una linea base sin refinar) que persiguen maxima fidelidad de voz narrativa sin sacrificar capacidades generales y STEM.

La relevancia de esta publicacion reside en su metodologia de cuantizacion: el autor aplica tecnicas de refinement Hessiano por experto (via la herramienta open source gguf-refine de AesSedai) y asignacion guiada por Delta-KL para reducir la divergencia respecto al modelo BF16 de referencia, manteniendo formatos GGUF estandar compatibles con llama.cpp, LM Studio y Unsloth. Las metricas publicadas muestran reducciones de KLD de entre el 17,8 % y el 42 % frente a cuantizaciones sin refinar del mismo tamano, con un peso de fichero que va de 14,20 GB a 18,24 GB.

El repositorio acumula 10.769 descargas y 3 likes desde su creacion el 23 de diciembre de 2026, lo que indica una adopcion activa en la comunidad de inferencia local. El modelo base esta etiquetado como gemma4, con cabeza de salida desanclada (untied head) fijada en Q8_0 y 659 tensores preservados en todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Gemma 4 (30 capas de atencion, 30 MLPs densos compartidos, expertos enrutados por capa) |
| Parametros totales | 26B (nomenclatura del repositorio, sin verificar) |
| Parametros activos | ~4B (nomenclatura A4B, sin verificar) |
| Longitud de contexto | No disponible explicitamente; el autor evaluo con ventanas de 32.768 tokens, lo que sugiere soporte al menos de 32K |
| Tipos de cuantizacion | GGUF: DKL-18G-HRef (5,61 BPW), HRef-15.5G (4,84 BPW), HRef-14G (4,37 BPW), DKL-18G (5,61 BPW) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Unsloth); existe tambien un paquete NVFP4-F8 en otro repositorio |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) construida sobre Gemma 4, con 30 capas de atencion y 30 MLPs densos compartidos siempre activos, mas expertos enrutados cuyos pesos se cuantizan de forma diferenciada en las variantes publicadas. Todas las cuantizaciones preservan los 659 tensores del modelo, la cabeza de salida desanclada (untied output.weight) fijada en Q8_0 y el nucleo siempre activo (token_embd, atencion y MLPs densos compartidos) tambien en Q8_0. Esta separacion entre nucleo fijo y expertos enrutados convierte a estos ultimos en el objetivo optimo de optimizacion.

El entrenamiento y la composicion del dataset del modelo base no se detallan en la informacion disponible; el autor describe Voidspark como una combinacion orientada a "fundamentacion de personaje fuerte, prosa vivida, sensacion conversacional espontanea y logica solida", con voces mas agresivas equilibradas mediante anclas disciplinadas. En cuanto a la innovacion tecnica del repositorio, las variantes HRef aplican refinement Hessiano por experto con gguf-refine, optimizando los codewords GGUF contra Hessianas de activacion por experto, mientras que las variantes DKL combinan esa tecnica con una asignacion de bits guiada por sensibilidad Delta-KL. El autor tambien menciona una cabeza de salida desanclada entrenada por separado en el modelo base, que contribuye a la adherencia de personaje.

## Capacidades

- Generacion de texto creativo: prosa narrativa, ficcion, escritura de voz y estilo, con enfasis declarado en fidelidad de voz y cohesion en contexto largo.
- Roleplay y conversacion multi-turno: el modelo conserva la plantilla de chat canonica de Google Gemma 4, con la cabeza desanclada contribuyendo a mantener la personalidad de los personajes.
- Razonamiento general y capacidades STEM: las cuantizaciones se evaluan tambien sobre texto general y no-prosa (conjunto WikiText-103 y calibration_datav6), y el autor reporta mejoria sustancial en ese regimen.
- Capacidades multilengues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision: el paquete NVFP4-F8 del autor Chadwarden incluye una torre de vision en BF16, lo que indica que el modelo base podria incluir componente multimodal; no obstante, no se confirma ni detalla en el repositorio GGUF.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- Escritura creativa asistida en local: el modelo puede generar ficcion y prosa narrativa con coherencia estilistica sostenida en ventanas de hasta 32K tokens, aprovechando las metricas de KLD creativo del autor para elegir la cuantizacion equilibrada (HRef-15.5G) en equipos de 16-24 GB de VRAM.
- Roleplay conversacional con personajes persistentes: la cabeza de salida desanclada y la plantilla de chat Gemma 4 permiten mantener personajes con consistencia de voz a lo largo de sesiones largas, con HRef-14G como opcion para equipos con 12-16 GB.
- Generacion de contenido editorial y guiones: la variante DKL-18G-HRef ofrece maxima fidelidad al BF16 de referencia con una reduccion de KLD del 21,8 % frente a la cuantizacion sin refinar, adecuada para produccion de textos largos donde importa el matiz estilistico.
- Investigacion en tecnicas de cuantizacion: los ficheros de benchmark (href_benchmark_summary.json) y la diferencion por expertos permiten reproducir experimentos de Hessian refinement y Delta-KL sobre un modelo MoE de 26B, siendo un caso de estudio util para laboratorios de compresion.
- Despliegue en entornos sin GPU de gama alta: la HRef-14G de 14,20 GB cabe en GPU de consumo de 16 GB y en configuraciones con offload parcial a CPU, manteniendo un KLD general de 1,2487 frente a 1,5096 de la version sin refinar del mismo tamano.
- Integracion en pipelines de LM Studio o llama.cpp para pruebas de personajes: el formato GGUF estandar y la plantilla de chat permiten probar rapidamente diferentes cuantizaciones en la misma tarea de escritura y comparar sensacion de voz sin cambiar de framework.
- Experimentacion con NVFP4 en RTX 50-series: el paquete Basalt del autor Chadwarden permite ejecutar el modelo en formato NVFP4/FP8 nativo en Blackwell, si se dispone de hardware de esa generacion.

## Benchmarks y rendimiento

El autor reporta resultados de evaluacion frente a logits de referencia en BF16 sobre dos conjuntos estrictamente no vistos de 32.768 tokens (8 x 4K):

| Modelo | Tamano | Creative Mean KLD | Creative Median KLD | Creative Top-1 | General Mean KLD | General Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| DKL-18G-HRef (refinado) | 18,24 GB | 0,01759 (-21,8 %) | 0,00705 (-24,5 %) | 94,08 % | 0,8896 (-17,8 %) | 69,13 % |
| DKL-18G (base sin refinar) | 18,24 GB | 0,02251 | 0,00934 | 93,41 % | 1,0821 | 65,94 % |
| HRef-15.5G (refinado) | 15,75 GB | 0,02513 (-22,2 %) | 0,01033 (-27,1 %) | 92,97 % | 1,1038 (-9,7 %) | 65,29 % |
| HRef-15.5G (stock antes de refinar) | 15,75 GB | 0,03230 | 0,01417 | 91,92 % | 1,2225 | 63,40 % |
| HRef-14G (refinado) | 14,20 GB | 0,03774 (-34,2 %) | 0,01536 (-42,0 %) | 91,38 % | 1,2487 (-17,3 %) | 62,35 % |
| HRef-14G (stock antes de refinar) | 14,20 GB | 0,05739 | 0,02650 | 88,89 % | 1,5096 | 58,90 % |

Conclusiones publicadas por el autor: DKL-18G-HRef combina ambos metodos con el mismo tamano de fichero y velocidad que DKL-18G; HRef-15.5G ahorra unos 2,5 GB y practicamente iguala al DKL-18G sin refinar en ambos regimenes (ratio de PPL frente a BF16 de 1,0067 frente a 1,0154 en creative); HRef-14G ahorra 4,0 GB y obtiene la mayor ganancia del refinamiento, acercandose a una cuantizacion de 15,75 GB sin refinar. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: entre 14 GB y 19 GB segun la variante elegida (14,20 GB para HRef-14G, 15,75 GB para HRef-15.5G, 18,24 GB para DKL-18G y DKL-18G-HRef), mas margen para la cache KV en contexto largo.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A100 40/80 GB, H100 para despliegues con contexto extendido y concurrencia.
- Compatibilidad con GPU de consumo: la HRef-14G cabe en GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con margen limitado; la HRef-15.5G cabe en sistemas de 24 GB sin problemas.
- Opciones de despliegue: llama.cpp, LM Studio, Unsloth (formatos GGUF estandar); el paquete NVFP4-F8 Basalt requiere hardware RTX 50-series/Blackwell. El autor no menciona vLLM ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles; el autor indica que las variantes DKL-18G-HRef y DKL-18G tienen "la misma velocidad", sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voidspark-26B-A4B-GGUF (DKL-18G-HRef) | 26B totales / ~4B activos | >=32K (evaluado) | KLD creativo 0,01759; KLD general 0,8896 | No disponible | Hugging Face, 10.769 descargas |
| Voidspark-26B-A4B-GGUF (HRef-15.5G) | 26B / ~4B | >=32K | KLD creativo 0,02513; KLD general 1,1038 | No disponible | Hugging Face |
| bartowski/armstrong64_Voidspark-26B-A4B-GGUF | 26B / ~4B | Heredado del base | Linea completa de cuantizaciones imatrix, sin dataset propio publicado en esta ficha | No disponible | Hugging Face |
| Chadwarden/armstrong64_Voidspark-26B-A4B-NVFP4-F8-basalt | 26B / ~4B (NVFP4 expertos, FP8 atencion) | Heredado del base | Empaquetado de 17,16 GiB para RTX 50-series | No disponible | Hugging Face |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B / ~4B | No disponible | Base de roleplay citada como referencia por el autor | No disponible | Hugging Face |

Los modelos comparables son todos derivados del mismo espacio Gemma 4 MoE y del ecosistema voidspark; no se dispone de datos de modelos de otra familia (Llama, Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo orientado a escritura creativa y roleplay hay riesgo de deriva hacia estilos narrativos o personajes consistentes con el entrenamiento, sin garantias de diversidad.
- Riesgo de alucinacion: no cuantificado en la ficha; el refinamiento Hessiano mejora la divergencia respecto a BF16, pero no elimina los errores factuales del modelo base.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; el autor evaluo con ventanas de 32.768 tokens, pero la longitud de contexto oficial del modelo base no se detalla.
- Restricciones de licencia: la licencia aparece como "no disponible" tanto en Hugging Face como en la model card. No se puede asumir uso comercial sin verificar con el autor o con la licencia del modelo base Gemma 4.
- Caveats para produccion: el recuento de parametros (26B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM; la cuantizacion esta orientada a fidelidad subjetiva de voz en escritura y roleplay, por lo que no se recomienda como modelo general de codigo o herramientas sin validacion previa; no se publican resultados en benchmarks estandar, lo que limita la comparacion objetiva frente a alternativas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Linea completa de cuantizaciones imatrix de Bartowski: https://huggingface.co/bartowski/armstrong64_Voidspark-26B-A4B-GGUF
- Paquete NVFP4-F8 Basalt: https://huggingface.co/Chadwarden/armstrong64_Voidspark-26B-A4B-NVFP4-F8-basalt
- Modelo de referencia Irrlicht: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Herramienta gguf-refine (AesSedai): https://github.com/AesSedai/gguf-refine
- Paquete Basalt (jesdga95): https://github.com/jesdga95/basalt
- Resultados de benchmark en JSON: href_benchmark_summary.json (incluido en el repositorio)
