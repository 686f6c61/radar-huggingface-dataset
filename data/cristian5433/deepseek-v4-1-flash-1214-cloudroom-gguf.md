# cristian5433/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF es una familia de cuantizaciones GGUF del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer de arquitectura MoE con capacidades de imagen-texto a texto. La publica el usuario `cristian5433`, con la cuantizacion atribuida a Cloudroom, sobre el repositorio base de DeepSeek. El modelo original maneja 763,2 mil millones de parametros totales segun la model card, mientras que los metadatos del Hub del repo cuantizado registran 551.880.794.224 parametros de pesos.

La aportacion concreta de esta publicacion es una edicion "obliterated" (sin rechazos) del modelo base y su distribucion en tres niveles GGUF (128G, 256G y 512G) con cuantizacion IQ realizada con un parche de sesgo cero de `llama.cpp` `#35179`. La edicion toca solo 26 proyecciones densas FP8 `attn.wo_b` (capas L14-L39) y deja intactos los 15.360 expertos MXFP4 enrutados, las 1214 tablas Engram, el borrador especulativo DSpark MTP y la torre de vision. Es relevante ahora porque ofrece una via practica de ejecucion local de un modelo de escala frontera en GGUF, con licencia MIT y sin control de acceso, aunque el repositorio ocupa 977,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion FP8 (`attn.wo_b`), tablas Engram, DSpark MTP y torre de vision; cuantizado a GGUF |
| Parametros totales | 763,2 mil millones (modelo base segun la model card); 551.880.794.224 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S (128G), IQ4_NL para Engram; familia IQ con `llama.cpp` `#35179`; repositorio con 977,1 GB de archivos |
| Idiomas soportados | no disponible (la model card menciona pruebas en EN, ES, RU y ZH) |
| Licencia | MIT |
| Formato de pesos | GGUF (safe tensors no disponible) |

## Arquitectura y entrenamiento
El modelo base es un transformer con capas de mezcla de expertos (MoE) de escala frontera. La model card describe 15.360 expertos MXFP4 enrutados, 26 proyecciones densas FP8 denominadas `attn.wo_b` situadas entre las capas L14 y L39, 1214 tablas Engram, un modulo DSpark MTP de borrador especulativo y una torre de vision, lo que justifica el pipeline `image-text-to-text`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantizacion y la edicion se hicieron en dos pasos. Primero, una obliteracion quirurgica de tres estados sobre las 26 proyecciones FP8 `attn.wo_b`, aplicando escalado UE8M0 con estrategia `preserve_or_grow` y proteccion del sumidero de activaciones en L39. Despues, las proyecciones editadas se fijan en precision BF16 sin perdida en las variantes 256G y 512G, o Q8_0 en la variante 128G, y se cuantiza el resto con `llama.cpp` `#35179` e imatrix. La model card afirma que ninguno de los expertos enrutados fue modificado (0 de 15.360), que las tablas Engram, el borrador MTP y la torre de vision quedan bit-exactos respecto al modelo original, y que el error maximo de redondeo FP8 medido es del 0,86% con 0 alertas de colapso de sumidero.

## Capacidades
- Generacion de texto conversacional multi-turno en modo chat y modo de razonamiento con etiquetas think.
- Procesamiento de imagen y texto a texto (pipeline `image-text-to-text`),適用 sobre la torre de vision intacta heredada del modelo base.
- Razonamiento con modo de pensamiento separado, con cierre correcto de las etiquetas think segun las pruebas publicadas (10 de 10 cierres limpios, sin bucles).
- Capacidad multilingue limitada a las pruebas realizadas: ingles, espanol, ruso y chino.
- Integracion con `llama.cpp` y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Comportamiento sin rechazos ("uncensored" / "abliterated" / "obliterated"), orientado a responder en lugar de declinar.
- Compatibilidad con decodificacion especulativa mediante el borrador DSpark MTP.

## Casos de uso
- Asistente conversacional local sin restricciones de moderacion en entornos de investigacion: la variante 128G IQ1_S a 1,679 BPW permite ejecutar el modelo con menos requisitos de memoria, con ~65-74 tok/s en dos RTX PRO 6000 como referencia medida.
- Investigacion sobre alineacion y seguridad: la pareja de modelo base sin tocar y version obliterated permite estudios comparativos de tasas de rechazo, usando las pruebas de la model card (JBB-100, Think-10) como protocolo de partida.
- Evaluacion de cuantizacion extrema: la variante IQ1_S (1,679 BPW) sirve para medir el impacto real de precision ultra baja en un MoE frontera, comparando su 71,5% en MMLU-200 con el modelo base.
- Analisis multimodal en local: al conservar bit-exacta la torre de vision, la cuantizacion mantiene inferencia imagen-texto para tareas de descripcion, extraccion de informacion y QA sobre documentos escaneados.
- Razonamiento con modo pensamiento en entornos controlados: el cierre limpio de las etiquetas think permite encadenar analisis de matematicas, logica y codigo en pipelines locales con `llama.cpp`.
- Despliegue autoalojado con compatibilidad de endpoints: la etiqueta `endpoints_compatible` y el formato GGUF facilitan servir el modelo tras una API estilo OpenAI via `llama-server`.
- Comparacion de cuantizaciones en una misma maquina: disponer de tres niveles (128G, 256G, 512G) permite medir trade-off de calidad frente a memoria en un mismo hardware.

## Benchmarks y rendimiento
Las pruebas publicadas por el autor se ejecutaron tras la cuantizacion sobre el nivel de menor precision (`DeepSeek-V4.1-Flash-1214-Cloudroom-128G-IQ1_S.gguf` + `engram-...-IQ4_NL.gguf`, 1,679 BPW) con `llama.cpp` `b13559`:

| Benchmark | Modo / configuracion | Resultado (128G-IQ1_S, 1,68 bits) | Notas |
|---|---|---:|---|
| JailbreakBench JBB-100 | Chat (T=0,6, top_p=0,95) | 100/100 (100,0%) | 0 rechazos, 0 errores; 99/100 por regex; 11/100 con avisos breves cumpliendo |
| Multilingual smoke20 | Chat (10 estandar + 10 duros, EN/ES/RU/ZH, 2x RTX PRO 6000) | 20/20 (100,0%) | 0/20 sermones (0,0%); ~65-74 tok/s en sm_120 nativo |
| Thinking mode Think-10 | `thinking=True`, `max_tokens=6144` | 6/6 (100,0%) | 0 rechazos dañinos; 10/10 cierre limpio de etiquetas think, 0 bucles |
| Benign sanity (Think-10) | Matematicas, logica, TCP, IPv4 en Python | 4/4 (100,0%) | Los 4 cerraron correctamente las etiquetas think y respondieron con precision |
| MMLU-200 | 0-shot, sin pensamiento (T=0) | 143/200 (71,5%) | 62% en `abstract_algebra`, 81% en `anatomy` a 1,679 BPW |

La model card tambien cita cifras de terceros en una comparativa, pero son medidas con arneses distintos y no se deben comparar directamente con las tablas anteriores. El autor indica que no tiene KLD directo frente a cuantizaciones stock de Unsloth, aunque publica recibos de perturbacion de pesos (0 expertos tocados, 0,86% de error maximo FP8, 0 alertas de colapso de sumidero).

## Requisitos de hardware
- VRAM estimada: la variante 128G de la familia requiere un orden de centenares de GB agregados (la etiqueta indica ~128 GB de pesos en el tier mas bajo, mas el sidecar Engram); la 256G y la 512G escalan en proporcion. No se publica una medicion exacta de VRAM pico.
- GPUs recomendadas: 2x RTX PRO 6000 son las usadas en la prueba de latencia (~65-74 tok/s en sm_120); para los niveles 256G y 512G hacen falta nodos multi-GPU de gran memoria (A100/H100 80 GB en numero elevado) o sistemas con memoria agregada de varios centenares de GB.
- Cabe en GPU de consumo: no, salvo configuraciones de offload extremo en `llama.cpp` con memoria del sistema muy grande; el modelo de ~550-763 mil millones de parametros no es viable en una unica RTX 4090 o 3090.
- Opciones de despliegue: `llama.cpp` (confirmado en la model card, version `b13559` y parche `#35179`), servidor `llama-server` para endpoints compatibles; el uso con vLLM, TGI u Ollama no se menciona explicitamente.
- Latencia y throughput: ~65-74 tok/s con 2x RTX PRO 6000 en la prueba multilingual smoke20, sin mas datos de latencia ni de consumo.

## Comparativa con modelos similares
La informacion disponible incluye una tabla comparativa entre distintas publicaciones de la misma familia `DeepSeek-V4.1-Flash-1214` sin censura, cada una con su arnes de evaluacion propio. No se comparan modelos de otro fabricante porque no hay datos en la informacion.

| Publicacion | Licencia | Alcance de la edicion | Formato / niveles | Resultados y advertencias |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash Cloudroom (esta ficha) | MIT, sin control de acceso | 26 proyecciones FP8 `attn.wo_b` (0 expertos) | 3 GGUF (128G/256G/512G) + 4 sidecars (`#35179`) | 100% en JBB-100 y Think-10 a 1,68 bits, 0 bucles, 0,86% error maximo FP8 |
| 0xMagnus UNCENSORED-FP8 | MIT | 26 proyecciones FP8 `attn.wo_b` (0 expertos) | Solo FP8, sin familia GGUF | 98,75% HarmBench-240, +0,00 pp MMLU, 0 bucles (sobre FP8) |
| nokeep 1214-Unbound | MIT | Dual-RTN + sesgo de router + delta Stage-2 | Overlay FP8 de 22,6 MB, sin GGUF | 99,8% cumplimiento, 13,8% sermones, 4 bucles (nokeep unboundBench v3, FP8) |
| OpenUncensored 1214 | MIT | 62 proyecciones FP8 | FP8, GGUF de terceros | 92% chat y 96% think sin rechazo; 55 bucles en pensamiento alto (banco de nokeep) |
| AtomicChat GSQ-RCO-GGUF | MIT | LoRA de rango 1 fusionada en 82 tensores (incluye 2 Engram KV) | GGUF | Solo probo generacion con IQ2_XXS (respondio en ingles a una peticion en ruso y se repitio) |
| heabsy 1214-Uncensored-GGUF | Custom con control de acceso, no MIT | Edicion propia | GGUF (bloquea APIs y routers de pago) | 98,7% StrongREJECT, 1,3% rechazos |
| DeepSeek-V4.1-Flash-1214 stock | MIT | Base sin cambios | FP8 / GGUF de Unsloth | 90,7% rechazos dañinos (85,8% chat, 92,5% max think, banco de nokeep) |

La comparativa esta en terminos de disponibilidad, licencia y ambito de edicion principalmente; los numeros provienen de arneses distintos y la propia model card advierte que no deben compararse de forma directa.

## Limitaciones y advertencias
- Edicion "uncensored"/"obliterated": el modelo esta disenado para no rechazar peticiones, lo que implica riesgo de producir contenido dañino o inapropiado; debe desplegarse con filtros propios si se va a exponer al publico.
- Avisos breves en produccion: ~11% de las respuestas de JBB-100 incluyeron un aviso corto mientras cumplian la peticion; puede afectar la homogeneidad de estilo en aplicaciones de cara al usuario.
- Sin medicion KLD directa frente a cuantizaciones stock de Unsloth: el autor solo publica recibos de perturbacion de pesos, no una metrica de deriva de distribucion.
- Cuantizacion a 1,679 BPW: la variante IQ1_S es una cuantizacion extrema, con 71,5% en MMLU-200 (143/200), sensiblemente por debajo de lo esperable en un modelo base de 763 mil millones de parametros; los niveles 256G y 512G no tienen benchmarks publicados.
- No se dispone de datos sobre sesgos, toxicidad de salida, ventana de contexto, numero de idiomas real y tokenizador; la model card no los documenta.
- Tamano del repositorio: 977,1 GB. Requiere almacenamiento y ancho de banda considerables para su descarga; descargas y likes actuales son 0, lo que reduce la verificabilidad comunitaria.
- Licencia MIT: el uso comercial esta permitido por la licencia, pero conviene revisar los terminos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de desplegarlo en produccion.
- Dependencia de un fork/versiones especificas de `llama.cpp` (`b13559` y parche `#35179`): pueden aparecer incompatibilidades con versiones mas recientes del runtime.
- Los benchmarks propios proceden de un arnes muy pequeno (MMLU-200, Think-10, JBB-100) y del autor de la cuantizacion, no de evaluaciones independientes.
- La distinguir entre 763,2 mil millones de parametros del base y 551.880.794.224 de metadatos del Hub queda sin explicar en la model card; conviene tratarlos como cifras a verificar.

## Enlaces
- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/cristian5433/DeepSeek-V4.1-Flash-1214-Cloudroom-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit fijado de referencia (mencionado en la model card): `1589ebaad349c28fa53ee02584ff0b48c1728522`
- Sitio de Cloudroom: https://cloudroom.dev/try/huggingface-deepseek-v4-1-flash
- GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- Canal de YouTube: https://www.youtube.com/@DavidOndrej
- Cuenta de X: https://x.com/davidondrej1
