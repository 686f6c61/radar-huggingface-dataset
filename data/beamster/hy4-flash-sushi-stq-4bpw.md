# beamster/Hy4-Flash-Sushi-STQ-4bpw

## Resumen

Hy4-Flash-Sushi-STQ-4bpw es un empaquetado cuantizado del modelo multimodal tencent/Hy4-flash, desarrollado por el usuario beamster para el motor de inferencia nativo de Apple Silicon llamado sushi. El modelo base es un transformer de tipo mixtura de expertos (MoE) con torre de vision, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y con una ventana de contexto de hasta 1.048.576 tokens. El pack contiene 104.184.354.726 parametros totales almacenados en safetensors y ocupa aproximadamente 208,4 GB en el repositorio.

La relevancia de este empaquetado radica en que hace viable ejecutar un modelo de gran tamano en hardware Apple Silicon mediante una cuantizacion especifica denominada STQ (Sushi Trellis Quant), que combina codewords bidimensionales PAIR1 de 4 bits para los expertos enrutados y un codebook SPEC1 de 6 bits para el tronco, el lm_head y el embedding. Ademas, incluye un borrador de decodificacion especulativa (DFly2) y mantiene las tablas Engram en bf16 sobre SSD, leidas por filas sin cargarse en memoria de GPU.

Se trata de la variante de mayor calidad de la familia Sushi-STQ, con una divergencia KL de 0,0194 frente al checkpoint original en BF16 y un top-1 del 96,30 %, muy superior al pack de 2,25 bpw. Esta disenado exclusivamente para el motor sushi 1.8.0 o superior sobre macOS 26.2 o posterior, por lo que no es un artefacto portable a otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision (modelo base hy_v4_flash) |
| Parametros totales | 104.184.354.726 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | STQ 4 bits (expertos enrutados, PAIR1), STQ 6 bits (tronco, lm_head, embedding, SPEC1), STQ 4 bits (DFly2, SPEC1), bf16 (tablas Engram y torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (pack STQ para sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mixtura de expertos con 41 capas y 512 expertos enrutados por capa, segun la descripcion del empaquetado. Incorpora una torre de vision en bf16 que habilita la entrada de imagenes, ademas de un modulo de decodificacion especulativa denominado DFly2 que actua como drafter para acelerar la generacion. Las tablas Engram se distribuyen como parte del modelo y se leen desde el SSD por filas, lo que reduce la presion sobre la memoria unificada del sistema.

El empaquetado no entrena el modelo: aplica cuantizacion STQ sobre el checkpoint tencent/Hy4-flash. Los expertos enrutados se almacenan con codewords bidimensionales PAIR1 de 4 bits en orden de tile pair-major, mientras que el tronco, el lm_head y el embedding usan el codebook SPEC1 de 6 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es la propia cuantizacion STQ combinada con la decodificacion especulativa DFly2 y la gestion fuera de memoria de las tablas Engram.

## Capacidades

- Generacion de texto y comprension de imagenes gracias a la torre de vision incluida en bf16.
- Razonamiento, matematicas y generacion de codigo, segun las categorias de evaluacion reportadas (code, math, reasoning).
- Procesamiento de contexto muy largo, con ventana de hasta 1.048.576 tokens.
- Capacidades multilingues, evaluadas en la categoria multilingual del informe de calidad.
- Decodificacion especulativa integrada mediante el drafter DFly2, que acelera la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de 1.048.576 tokens permite procesar manuales, informes o expedientes completos junto con sus figuras, usando la torre de vision para interpretar diagramas y tablas escaneadas.
- Asistencia de codigo en local sobre Mac: el pack puede servir autocompletado y explicacion de codigo en un flujo de desarrollo integrado en el escritorio, aprovechando el rendimiento del motor sushi en Apple Silicon sin depender de la nube.
- Procesamiento de imagenes medicas o tecnicas en entornos con requisitos de privacidad: al ejecutarse localmente en un Mac, los datos no salen del dispositivo, lo que encaja en flujos donde no se permite el envio a servicios externos.
- Investigacion sobre cuantizacion extrema: sirve como referencia practica para estudiar el impacto de STQ a 4 y 6 bits comparando la KLD por categoria frente al checkpoint original, con datos publicados de code, math, reasoning, design, wikitext, multilingual, story y science.
- Generacion de resumenes multilingues de material mixto texto-imagen: la evaluacion multilingue del pack respalda su uso en la sintesis de contenido en varios idiomas a partir de fuentes heterogeneas.
- Prototipado de asistentes conversacionales multimodales en macOS: el pipeline image-text-to-text y el soporte conversacional permiten construir demos de chat que aceptan capturas de pantalla o fotos como entrada.
- Evaluacion comparativa de decodificacion especulativa: el DFly2 incluido permite medir el efecto del drafter en latencia y throughput dentro de sushi, util para experimentos de optimizacion de inferencia.

## Benchmarks y rendimiento

Los datos publicados corresponden a la divergencia KL frente al checkpoint original en BF16, medida por sushi con cache KV de 8 bits y DFly2 desactivado, sobre ocho categorias, 2 prompts de 512 tokens cada uno y 7.859 posiciones.

| Pack | KLD | top-1 | Disco |
|---|---|---|---|
| Sushi-STQ-4bpw | 0,0194 | 96,30 % | 194 GiB |
| Sushi-STQ-2.25bpw | 0,1022 | 91,72 % | 163 GiB |

| Pack | code | math | reasoning | design | wikitext | multilingual | story | science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-4bpw | 0,0060 | 0,0058 | 0,0137 | 0,0166 | 0,0369 | 0,0168 | 0,0500 | 0,0079 |
| Sushi-STQ-2.25bpw | 0,0290 | 0,0399 | 0,0875 | 0,1079 | 0,0802 | 0,1099 | 0,3256 | 0,0368 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma explicita; el pack ocupa unos 194 GiB en disco, de los cuales 76 GiB son pesos y 118 GiB son tablas Engram que se leen desde el SSD y no se cargan en memoria de GPU.
- Hardware objetivo: Apple Silicon con macOS 26.2 o posterior; no esta pensado para GPU NVIDIA ni AMD.
- GPU recomendadas: no aplica; el motor sushi es nativo de Apple Silicon. No se especifican modelos de Mac concretos en la informacion disponible.
- Opciones de despliegue: exclusivamente el motor sushi 1.8.0 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card remite a la documentacion de uso de sushi para consultar memoria y contexto por modelo de Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Sushi-STQ-4bpw | 104,18 mil millones | 1.048.576 | KLD 0,0194; top-1 96,30 % | tencent-hy-license | Solo motor sushi en Apple Silicon |
| Hy4-Flash-Sushi-STQ-2.25bpw | no disponible | 1.048.576 | KLD 0,1022; top-1 91,72 % | tencent-hy-license | Solo motor sushi en Apple Silicon |
| tencent/Hy4-flash (original BF16) | no disponible | no disponible | Referencia de calidad | tencent-hy-license | Pesos originales en Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor sushi 1.8.0 o superior y de macOS 26.2 o posterior; no puede ejecutarse en otros runtimes ni en GPU de otros fabricantes.
- El pack requiere unos 194 GiB de disco, con 118 GiB correspondientes a tablas Engram que deben residir en SSD y leerse por filas, lo que impone requisitos de almacenamiento y de ancho de banda de disco.
- La cuantizacion introduce perdida de calidad respecto al original: la KLD global es de 0,0194, con el peor valor en la categoria story (0,0500) y wikitext (0,0369).
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en el pack.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; solo se confirma que existe una categoria multilingue en la evaluacion de calidad.
- Licencia tencent-hy-license: es necesario revisar los terminos del modelo base antes de cualquier uso comercial, ya que el pack es una obra derivada sujeta a dicha licencia.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no deben asumirse en produccion sin verificacion previa.
- El numero de parametros activos del MoE no esta disponible, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Hy4-Flash-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio del motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Pack hermano de 2,25 bpw: https://huggingface.co/beamster/Hy4-Flash-Sushi-STQ-2.25bpw
- Proyecto mlx-serve (origen de sushi): https://github.com/ddalcu/mlx-serve
