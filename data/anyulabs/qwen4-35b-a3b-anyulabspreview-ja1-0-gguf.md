# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF es un paquete de cuantizaciones GGUF en cuatro niveles (`Q8_0`, `Q4_K_M`, `IQ3_S`, `IQ2_XS`) publicado por AnyuLabs sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un ajuste fino orientado al japones que conserva la alineacion de seguridad y el codificador visual del modelo original, y que AnyuLabs distribuye exclusivamente en formato cuantizado (no se publica BF16 en esta rama).

El modelo emplea una arquitectura MoE (Mixture of Experts) con aproximadamente 35.900 millones de parametros totales, de los que unos 3.000 millones estan activos en cada inferencia. El detalle mas destacable de la arquitectura es la inclusion de una capa PLE (Per-Layer N-gram Embeddings) de unos 20.000 millones de parametros, que se suministra en archivos separados (`PLE-Q8_0` de 20,27 GiB o `PLE-IQ4_NL` de 10,73 GiB) y debe cargarse conjuntamente con los pesos principales mediante un cliente de `llama.cpp` con soporte de opcion `--ple`.

Su relevancia ahora es doble: por un lado, ofrece un modelo multimodal (image-text-to-text) con razonamiento, generacion de codigo y soporte de tool calling optimizado para japones; por otro, documenta una metodologia de cuantizacion propia (AnyuLabs-KLC, basada en calibracion por divergencia KL) con verificaciones internas de calidad y de estabilidad en conversaciones multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capa PLE de N-gram per-layer embeddings |
| Parametros totales | 35.896.231.808 (metadatos del Hub; ~35B nucleo + ~20B PLE) |
| Parametros activos | ~3B (segun designacion A3B del modelo base) |
| Longitud de contexto | 164K (mencionado en las verificaciones de texto largo del autor) |
| Tipos de cuantizacion | GGUF: `Q8_0`, `Q4_K_M`, `IQ3_S`, `IQ2_XS`; PLE: `Q8_0` e `IQ4_NL`; mmproj: `BF16` |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamanos de archivo por componente:

| Archivo | Cuantizacion | Tamano | SHA-256 (primeros 12) |
|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-KLC-Pro-Q8_0.gguf | Q8_0 | 35,59 GiB | c25c96632fff |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-KLC-Pro-Q4_K_M.gguf | Q4_K_M | 23,40 GiB | 44647b3a93f1 |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-KLC-Ultra-IQ3_S.gguf | IQ3_S | 17,17 GiB | ba24b304464f |
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-KLC-Ultra-IQ2_XS.gguf | IQ2_XS | 13,05 GiB | d32684750200 |
| Qwen4-35B-A3B-PLE-Q8_0.gguf | Q8_0 | 20,27 GiB | 91ee5916668b |
| Qwen4-35B-A3B-PLE-IQ4_NL.gguf | IQ4_NL | 10,73 GiB | 06c15a411b47 |
| mmproj-Qwen4-35B-A3B-BF16.gguf | BF16 | 861 MiB | 64bd5263cc6f |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con unos 35,9B parametros totales y unos 3B activos por token. Ademas del nucleo MoE, el diseno de Qwen4-35B-A3B incorpora una capa PLE (Per-Layer Embeddings) de escala aproximada de 20B parametros, que en formato GGUF se distribuye como archivo independiente y se carga junto con el modelo. Esta capa puede descargarse a memoria de sistema con `-ot per_layer_token_embd.weight=CPU`, lo que reduzca en 0 MB su consumo de VRAM dedicada. El soporte multimodal se canaliza mediante un proyector `mmproj` en BF16 de 861 MiB, necesario solo si se van a procesar imagenes.

El ajuste de AnyuLabs se realizo mediante post-entrenamiento con aprendizaje por refuerzo en linea dentro de su pipeline interno AnyuSDK (130 pasos, 4.160 trayectorias on-policy). Segun la documentacion interna, se mantuvieron intactas la alineacion de seguridad del modelo base y el codificador visual, y el ajuste se concentro en calidad expresiva del japones, coherencia en textos largos y estabilidad de razonamiento. Los datos publicados por el autor incluyen la evolucion del seguimiento de requisitos: la tasa de aprobacion de la puerta determinista paso del 33,3% en los pasos 1-30 al 39,7% en los pasos 81-130, la tasa de corte por bucles repetitivos cayo de 1,88% a 0,69% y la adherencia a criterios objetivos de seguridad subio del 93,8% al 100,0%. El proceso de cuantizacion es propio (AnyuLabs-KLC, con calibracion KL) y se aplico en perfiles "Pro" (Q8_0, Q4_K_M) y "Ultra" (IQ3_S, IQ2_XS).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Generacion y reparacion de codigo, y resolucion de problemas matematicos, segun las verificaciones internas del autor (suites de codigo, matematicas, JSON y respuesta ordinaria).
- Soporte de tool calling y function calling (etiqueta `tool-use`).
- Procesamiento de imagenes en tareas image-text-to-text, mediante el proyector `mmproj` en BF16.
- Conversacion multi-turno con retencion de estado: 16 turnos consecutivos con 3/3 estados criticos retenidos y 18/18 pruebas con `presence_penalty = 0.0` en dos semillas, segun datos internos.
- Contexto largo: el autor reporta estabilidad con 164K de contexto, con una tasa media de duplicacion de 10-gramos entre turnos de 0,0011 y 0 cortes por bucle.
- Salida estructurada en JSON verificada en su suite interna.
- Idioma principal: japones (etiqueta `ja`); el base Qwen4 es multilingue, pero el ajuste publicado se etiqueta solo como japones.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones de hasta 16 turnos verificados con retencion de estado 3/3 y un contexto de 164K tokens, lo que permite arrastrar historial largo de soporte sin perder datos clave de la conversacion.
- Asistentes de codigo en entornos japoneses: con soporte de tool calling y buenas tasas internas en pruebas de codigo (20 preguntas de la suite propia), es adecuado para integracion en IDEs o bots de revision que trabajen con documentacion y comentarios en japones.
- Automatizacion de flujos con funcion calling: la combinacion de salida JSON verificada y function calling permite construir agentes que invoquen APIs internas y devuelvan estructuras parseables sin post-procesado frágil.
- Procesamiento documental multimodal: el proyector BF16 de 861 MiB habilita extraccion de informacion de imagenes y documentos escaneados en japones, util en digitalizacion de facturas, formularios o tickets.
- Generacion de respuestas largas y coherentes: la ausencia de bucles repetitivos (10-gramos duplicados a 0,0011 en el reporte del autor) y los cortes por loop a 0,69% la hacen util para resumenes y redaccion de textos extensos en japones.
- Entrenamiento y evaluacion de agentes de razonamiento: la variante Q4_K_M (23,40 GiB) cabe en GPUs de 32 GB o en Mac con 48 GB de memoria unificada, lo que permite despliegues de investigacion a coste moderado con calidad cercana a Q8_0.
- Despliegue en Apple Silicon con MLX: aunque este repo es GGUF, el mismo autor publica versiones 8bit/4bit/3bit/2bit-24GB para entornos Metal, utiles para prototipado local en Mac.

## Benchmarks y rendimiento

Los unicos datos publicados son verificaciones internas de AnyuLabs, no comparativas externas. Se resumen tal cual los facilita el autor:

| Metrica | Valor reportado |
|---|---|
| Tasa de aprobacion de puerta de calidad (pasos 1-30) | 33,3% |
| Tasa de aprobacion de puerta de calidad (pasos 31-80) | 43,5% |
| Tasa de aprobacion de puerta de calidad (pasos 81-130) | 39,7% |
| Tasa de corte por bucle repetitivo (pasos 1-30) | 1,88% |
| Tasa de corte por bucle repetitivo (pasos 31-80) | 0,63% |
| Tasa de corte por bucle repetitivo (pasos 81-130) | 0,69% |
| Adherencia a criterios objetivos de seguridad (pasos 81-130) | 100,0% |
| 10-gram duplicacion media en 164K (reportado) | 0,0011 |
| Corte por bucle en 164K (reportado) | 0 |
| Retencion de estado en 16 turnos | 3/3 |
| Suite de seguridad 40 preguntas, Q8_0 vs normal | 0,0% discrepancia |

## Requisitos de hardware

- VRAM estimada (nucleo + PLE en RAM de sistema): Q8_0 + PLE-Q8_0 = 55,86 GiB; Q4_K_M + PLE-IQ4_NL = 34,13 GiB; Q4_K_M + PLE-Q8_0 = 43,66 GiB; IQ3_S + PLE-IQ4_NL = 27,90 GiB; IQ2_XS + PLE-IQ4_NL = 23,78 GiB.
- GPU recomendadas: Q8_0 en A100 80GB o H100 80GB (VRAM >= 48 GB y RAM >= 32 GB); Q4_K_M en GPU de 48 GB (A6000/RTX 6000 Ada) o en Mac de 64 GB+; IQ3_S en GPU de 24-32 GB (RTX 4090, L40S 48 GB con margen) con RAM >= 32 GB; IQ2_XS en GPU de 16-24 GB (RTX 4080/4090) para texto y contexto corto.
- Comparte memoria en entornos de memoria unificada: 96 GB+ para Q8_0, 48 GB+ para Q4_K_M, 36-48 GB+ para IQ3_S, 32 GB+ para IQ2_XS.
- Cabe en consumer GPU en las variantes IQ2_XS (24 GB, texto corto) e IQ3_S (RTX 4090 24 GB con RAM 32 GB). Q4_K_M es la frontera superior recomendable para consumer de gama alta.
- Opciones de despliegue: `llama.cpp` en version reciente (obligatorio por la opcion `--ple`), Ollama y LM Studio solo si su build incluye soporte de PLE externo; se recomienda `-ot per_layer_token_embd.weight=CPU --ple <archivo PLE>`. El proyector multimodal se anade con `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF | 35,9B totales / ~3B activos + ~20B PLE | 164K | Apache 2.0 | GGUF (4 niveles) | Ajuste japones, multimodal, cuantizacion KLC |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos + PLE | no disponible | no disponible | no disponible | Modelo de partida oficial |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsEdition1.0 | ~35B totales / ~3B activos | no disponible | no disponible | BF16 y cuantizaciones | Rama principal; aqui aparece como mainline BF16 |
| AnyuLabs Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX (8/4/3/2bit) | equivalentes al presente | no disponible | no disponible | MLX | Misma base en formato Apple Silicon |

No se dispone de datos publicados de otros modelos comparables (por ejemplo, alternativas MoE de 30-40B con foco en japones) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version Preview: la rama `JA1.0` se gestiona con numeracion independiente de la linea principal y no publica pesos BF16.
- El modelo esta entrenado y etiquetado solo para japones; el rendimiento en castellano no esta documentado y no se debe asumir.
- La arquitectura requiere cargar la capa PLE; si el cliente llama.cpp no soporta `--ple` externo, no arranca.
- En GPU dedicada sin offload a CPU, el PLE puede consumir hasta 20 GiB de VRAM adicionales y provocar OOM; hay que usar `-ot per_layer_token_embd.weight=CPU`.
- En memoria unificada (Mac), CPU offload no ahorra memoria fisica total; hay que dimensionar segun los totales recomendados.
- Los datos de evaluacion son internos, no benchmarks publicos de terceros; la cuantizacion IQ2_XS puede degradar calidad de forma apreciable respecto a Q4_K_M.
- El token de fin y los parametros de muestreo (`presence_penalty=0.0` validado) deben ajustarse a lo probado por el autor para evitar degradaciones.
- La licencia Apache 2.0 permite uso comercial, pero al heredarse del base conviene verificar las condiciones de uso de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion: no se publican metricas de fidelidad en tareas abiertas; en produccion se recomienda validacion de salidas JSON y grounding.
- No se aportan datos de sesgos; la alineacion de seguridad proviene del modelo base y no se ha revalidado en externo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama principal BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- MLX 8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-8bit
- MLX 4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-4bit
- MLX 3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-3bit
- MLX 2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-JA1.0-MLX-2bit-24GB
- Proyecto llama.cpp: https://github.com/ggerganov/llama.cpp
