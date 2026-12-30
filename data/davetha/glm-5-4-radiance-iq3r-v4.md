# davetha/GLM-5.4-Radiance-IQ3R-V4

## Resumen

GLM-5.4-Radiance-IQ3R-V4 es una cuantizacion de tercera generacion del modelo base zai-org/GLM-5.4 (un modelo MoE de 754.000 millones de parametros con atencion MLA en bucle y atencion DSA) empaquetada en un unico contenedor Radiance de 300,3 GB (280 GiB). La publica el usuario davetha (comunidad Launch80) y anade, en el mismo archivo, un drafter de decodificacion especulativa de 5 capas (Inferact/GLM-5.4-DFlash2) con bloque de 8 tokens que toma lecturas del flujo de 106 visitas de la arquitectura en bucle.

El interes de esta ficha no es el modelo base en si, sino la estrategia de despliegue: consigue ejecutar un MoE de 754.000 millones con expertos enrutados cuantizados a 3 bits (IQ3R-V4, trellis con FWHT-128 y sin calibracion) sobre dos GPU consumer de 32 GB (Radeon R9700, arquitectura RDNA4) descargando los expertos frios a RAM del host via PCIe. El contexto operativo documentado llega a 128K con cache KV cuantizada en i4r, y el rendimiento declarado es de 5,1 a 6,1 tokens por segundo en decodificacion.

Es relevante ahora porque demuestra que un modelo de frontera de casi tres cuartos de billon de parametros puede servir en hardware de consumo con caché KV de 6 bits, decodificacion especulativa integrada y verificacion numerica detallada (KL de 4e-5 a 1e-4 frente a la implementacion de llama.cpp). Todavia requiere compilar una rama no oficial del motor (Radiance 2.13.0 con los PR #1841 y #1842), lo que limita su adopcion inmediata en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con MLA en bucle (glm_loop) y atencion DSA; 75 capas MoE, 256 expertos enrutados por capa |
| Parametros totales | 754.000 millones (modelo base); repo de 300,3 GB (280 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K documentados con cache KV i4r en 2x32 GB; bf16 KV no cabe a 128K en 2x32 GB |
| Tipos de cuantizacion | Expertos enrutados IQ3R-V4 (3 bits, trellis FWHT-128, RTN); FFN denso, experto compartido, proyecciones de atencion e indexador wq_b en IQ8R; kv_b, parte rope de kv_a, indexador wk y pesos, gates de bucle, normas y router en bf16; cache KV en i6r (recomendada), i4r (contexto largo) o i8 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base zai-org/GLM-5.4) |
| Formato de pesos | Contenedor Radiance (archivo unico .radiance con config YAML); no GGUF |
| Modelo base | zai-org/GLM-5.4 |
| Herramienta de conversion | rad-convert de Radiance 2.13.0 con plugin GLM-5.4 |
| Decodificacion especulativa | Drafter DFlash2 de 5 capas, bloque de 8, lectura en [82, 88, 94, 100, 106] |
| Descargas / likes | 12 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 es un transformer de mezcla de expertos (MoE) con 75 capas MoE y 256 expertos enrutados por capa, e incorpora dos elementos poco habituales: atencion latente multi-cabeza (MLA) en "bucle" (glm_loop), donde el flujo de estados visita las capas varias veces hasta un total documentado de 106 visitas, y atencion DSA con un indexador que selecciona top-k. Sobre esa arquitectura se superpone la cuantizacion de esta ficha: los expertos enrutados pasan a IQ3R-V4 (3 bits con transformada Walsh-Hadamard de 128 puntos, cuantizacion round-to-nearest sin calibrar), mientras que las partes sensibles (FFN denso, experto compartido, proyecciones de atencion, proyeccion wq_b del indexador) se conservan en IQ8R y las componentes criticas de KV y navegacion (kv_b, parte rope de kv_a, wk del indexador, gates de bucle, normas y router) quedan en bf16.

El drafter DFlash2 es un modelo especulativo de 5 capas y bloque de 8 que se engancha al flujo de estados leyendo posiciones concretas de las 106 visitas [82, 88, 94, 100, 106], de modo que las predicciones se generan sobre representaciones intermedias del propio modelo en bucle. Para ejecutarlo, el autor usa Radiance 2.13.0 con plugin GLM-5.4 (conversion via rad-convert y receta data/recipes/glm54-iq3r-v4.recipe) y un empaquetado que reparte TP2 y coloca en RAM del host los expertos frios con decaimiento de calor de 0,90. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y prosa en general; el autor cita pruebas de prosa frente a codigo.
- Razonamiento y matematicas: smoke test de matematicas y hechos en modo greedy, superado con el modelo completo en TP2.
- Generacion de codigo: el modo sin especulacion mide 5,3 tokens por segundo en codigo, y con DFlash2 y decaimiento 0,90 llega a 6,9 tokens por segundo.
- Recuperacion en contexto largo: supera pruebas multina de recuperacion ("multi-needle") de 907 y 5.397 tokens.
- Modo de decodificacion especulativa (DFlash2) integrado y token-identico en greedy a la salida sin especulacion.
- Cache KV cuantizada configurable (i8, i6r, i4r) con escalas separadas para latente y rope.
- Compatibilidad con llama.cpp: la implementacion del modelo base en llama.cpp (PR #35707) sirve de referencia numerica; no consta soporte nativo de un runtime GGUF.
- Multilingue, tool calling, agentes y capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de frontera en dos GPU consumer: como plantilla de despliegue en 2x32 GB (Radeon R9700) con expertos en RAM del host. Es exactamente el escenario para el que el autor publica la receta TP2 (270 GB de RAM libre) y para el que documenta el tunado por complejo raiz de PCIe (53 GB/s frente a 35 GB/s al compartir uno).
- Asistencia de codigo en local sin nube: con 6,9 tokens por segundo en codigo y la identidad token a token del drafter en greedy, sirve para autocompletado verificable offline en entornos con restricciones de exfiltracion de codigo.
- Recuperacion sobre corpus largos: el modelo supera multi-needle a 5.397 tokens y con cache i4r llega a 128K sobre 2x32 GB. Aplicable a RAG que exija respuestas sobre documentacion extensa sin partir el contexto.
- Evaluacion de cuantizaciones IQ3R-V4 e IQ8R: la ficha documenta KL frente a bf16 de KV (i8 5e-5, i6r 2e-4, i4r 4e-3) y frente a llama.cpp (4e-5 a 1e-4), lo que lo convierte en banco de referencia para validar recetas de cuantizacion de 3 bits.
- Linea base para comprobar ejes de especulacion: prueba de que DFlash2 con decaimiento 0,90 sube de 5,65 a 6,6 tokens por segundo de media sin alterar salidas (greedy), util para validar otros drafter en arquitecturas en bucle.
- Investigacion sobre arquitecturas con routing por bucle: el repo incluye la PR #1842 que corrige las estadisticas de routing en bucle, por lo que la rama glm54 sirve para experimentar con glm_loop y su indexador top-k (2048 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos numericos son de rendimiento y de fidelidad numerica declarados por el autor:

| Medida | Valor |
|---|---|
| Decodificacion sin especulacion (2x R9700, Gen4, EPYC 74F3, 16K) | 5,3 tok/s en codigo, 6,0 en prosa, 5,65 de media |
| Decodificacion con DFlash2, 3 tokens borrador (draft-short-from: 1) | 5,1 a 6,1 tok/s |
| DFlash2 con decaimiento de calor 0,90 (no configurable en Radiance 2.13 stock) | 6,6 tok/s de media (6,9 codigo, 6,3 prosa) |
| Compilaciones antiguas (expertos completos por GPU, TP1) | 4,4 a 4,7 tok/s sin especulacion |
| Tiempo al primer token en prompt corto | aproximadamente 4 s |
| Prompt largo 5,4K con KV cuantizada frente a bf16 | 80 s frente a 43 s |
| Acuerdo top-1 frente a llama.cpp (modelo truncado a 7 capas bf16) | 100% en todos los pasos; KL 4e-5 a 1e-4 |
| Solapamiento top-k del indexador frente a llama.cpp | 99,4% a 100% |
| KL de KV cuantizada frente a bf16 (prompt 2.211 tokens) | i8: 5e-5; i6r: 2e-4; i4r: 4e-3, manteniendo top-1 en todos los pasos |

## Requisitos de hardware

- VRAM para inferencia: el repo pesa 300,3 GB (280 GiB) y el despliegue de referencia usa 2x32 GB de VRAM con expertos frios en RAM del host; el autor indica unos 270 GB de RAM libre en el host con el termino de la configuracion TP2.
- GPU recomendadas: el autor usa 2x Radeon R9700 (RDNA4, 32 GB). Nada impide, con la rama correcta, otras GPU de gran memoria, pero no hay cifras publicadas para A100, H100, RTX 4090 u otras; se indica no disponible.
- Consumo de ventana a 128K: solo cabe con cache KV i4r en 2x32 GB; con bf16 no cabe a 128K en esa configuracion.
- Topologia PCIe: obligatorio repartir las dos GPU en complejos raiz distintos en EPYC. Compartir uno reduce el ancho de banda host->GPU de 53 a 35 GB/s y la decodificacion un 30%.
- Opciones de despliegue: exclusivamente runtime Radiance (aprender: no es llama.cpp ni GGUF). Requiere compilar la rama glm54 del mirror en GitHub del autor (Radiance 2.13.0 mas PR #1841 y #1842) o la version equivalente en Codeberg. Lanzamiento: `radiance --config glm54-iq3r-v4-tp2.radiance.yaml`, con `--kv-cache-dtype i6r` por defecto, `i4r` para contexto largo, `i8` aceptable, y `bf16` inviable a 128K en 2x32 GB.
- Latencia y throughput: decodificacion de 5,1 a 6,1 tokens por segundo en TP2 con especulacion y de hasta 6,6 con el decaimiento 0,90; tiempo al primer token de aproximadamente 4 s en prompts cortos. El cuello de botella es el streaming de expertos frios desde RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (base, zai-org) | 754B, MoE, MLA en bucle y DSA | no disponible | no disponible en la informacion | other | Hugging Face, pesos bf16 (no cabe en 2x32 GB) |
| GLM-5.4-Radiance-IQ3R-V4 (este) | 754B, recipiente de 300,3 GB | 128K con KV i4r en 2x32 GB | 5,3 a 6,6 tok/s en 2x R9700; KL 4e-5 a 1e-4 frente a llama.cpp | other | Hugging Face, runtime Radiance rama glm54 |
| GLM-5.4 segun implementacion de llama.cpp (PR #35707) | 754B (pesos GGUF no publicados aqui) | no disponible | sirve de referencia numerica, sin tasa publicada | no disponible | PR abierto en llama.cpp |
| Drafter Inferact/GLM-5.4-DFlash2 | 5 capas, bloque de 8 | no aplica | mejora de 5,65 a 6,6 tok/s sobre este build | no disponible | Hugging Face |

## Limitaciones y advertencias

- El soporte de GLM-5.4 en Radiance no esta en release: requiere compilar la rama glm54 del mirror del autor o la PR #1841 (y #1842 para la correccion de estadisticas de routing en bucle). No hay binario oficial.
- La licencia "other" hereda las condiciones de zai-org/GLM-5.4: el autor no detalla en esta ficha los terminos de uso comercial; hay que leerlos en el repositorio del modelo base.
- El rendimiento depende del streaming de expertos via PCIe: 5 a 6,6 tokens por segundo hace inviable el uso interactivo de alta latencia, y cualquier comparticion de complejo raiz PCIe cuesta hasta un 30%.
- El primer token con prompt largo y KV cuantizada tarda el doble que con bf16 (80 s frente a 43 s para 5,4K tokens); el autor indica que se esta desarrollando un kernel mas rapido.
- La cuantizacion i4r de KV da KL 4e-3 (dos ordenes de magnitud por encima de i6r, 2e-4): usar i4r solo cuando el contexto lo exija y verificar.
- La validacion frente a llama.cpp se hizo en un modelo truncado de 7 capas bf16, no en los 754.000 millones completos; el autor reconoce que no tiene contenedor bf16 de referencia del modelo completo y no aporta KL global.
- El drafter DFlash2 no mejora la tasa de decodificacion en la configuracion por defecto (5,1 a 6,1 frente a 5,3 a 6,0 sin especulacion) y solo rinde con el decaimiento de calor a 0,90, que no es configurable en Radiance 2.13 sin parchear.
- Son 270 GB de RAM del host en la configuracion TP2, una barrera de hardware que descarta estaciones de trabajo corrientes.
- No hay datos publicados sobre idiomas soportados, sesgos, tool calling, agentes ni seguridad de contenido, por lo que cualquier uso en produccion de esos requisitos es riesgo no medido.
- El archivo es un unico contenedor propietario del formato Radiance; no existe ruta GGUF ni soporte en vLLM, Ollama o TGI con estos numeros.
- Repo con 12 descargas y 0 likes, y creado el 27 de diciembre, dos dias antes de la fecha de esta ficha: es un build experimental de comunidad, no un despliegue estable.

## Enlaces

- Repo Hugging Face: https://huggingface.co/davetha/GLM-5.4-Radiance-IQ3R-V4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Drafter DFlash2: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Radiance oficial (Codeberg): https://codeberg.org/StillDeadcode/radiance
- PR #1841 (soporte GLM-5.4): https://codeberg.org/StillDeadcode/radiance/pulls/1841
- PR #1842 (correccion de estadisticas de routing en bucle): https://codeberg.org/StillDeadcode/radiance/pulls/1842
- Mirror de Radiance (GitHub), rama glm54: https://github.com/davetha/radiance/tree/glm54
- PR #35707 de llama.cpp (implementacion GLM-5.4): https://github.com/ggml-org/llama.cpp/pull/35707
- Discord de la comunidad Launch80: https://discord.gg/launch80
