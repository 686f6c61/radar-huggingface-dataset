# anjomj/Kimi-K31-Distill-4B-GGUF

## Resumen

Kimi-K31-Distill-4B-GGUF es un modelo de razonamiento de 4.022 millones de parametros obtenido por destilacion de trazas de Kimi-K3.1-Pro (MoE de 2,78 billones de parametros de Moonshot AI) y Kimi-K3 sobre el modelo base Qwen/Qwen3-4B. Lo publica el usuario independiente anjomj en formato GGUF, empaquetado con cuantizaciones mixtas Q4_K_M e IQ4_XS protegidas con una importance matrix (imatrix) calibrada en dominio, y con los tensores sensibles de embedding y cabeza de salida en q6_K. El objetivo declarado es ofrecer razonamiento estilo Kimi en CPU y portatiles de consumo, con un peso de 2,33 GiB para la variante recomendada.

La receta combina rejection sampling multiorigen (5.820 trazas unicas), ajuste fino con DoRA + rsLoRA + NEFTune sobre Qwen3-4B cuantizado en NF4, y una mezcla de pesos 95/5 con el modelo base para mitigar el olvido catastrofico. El resultado es un modelo de texto conversacional con modo de razonamiento explicito mediante etiquetas think, entrenado solo en ingles y con licencia Apache-2.0 en los pesos derivados de Qwen3-4B.

Es relevante por su perfil de despliegue: razonamiento destilado en un unico fichero GGUF que corre en CPU a 8,16 tok/s de generacion en un Intel Core i5-1035G1 de 15 W, con una tasa de emision de etiquetas think del 100 % y un 90 % de acierto en una porcion de 10 items de GSM8K. La contrapartida es que se trata de un artefacto de autor unico, sin benchmarks publicos amplios ni validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con ajuste DoRA/rsLoRA |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (con q6_K en `token_embd` y `output.weight`), IQ4_XS (4,50 BPW, mismo esquema mixto) |
| Idiomas soportados | ingles (declarado `language: en`) |
| Licencia | Apache-2.0 (pesos derivados de Qwen3-4B); las trazas docentes de Kimi-K3.1-Pro y Kimi-K3 quedan sujetas a los terminos de la Kimi K3 License |
| Formato de pesos | GGUF (`llama.cpp b13098`), con `imatrix.dat`, `curation_report.json` y `eval_results.json` adjuntos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only denso de 4,02 B de parametros, y se ajusta con adaptadores de rango bajo sobre las 252 proyecciones lineales de atencion y MLP, con `r=32`, `lora_alpha=64`, `use_dora=True`, `use_rslora=True` y `neftune_noise_alpha=5.0`. El entrenamiento usa el base cuantizado en NF4 con doble cuantizacion y enmascaramiento de perdida solo en turnos del asistente; el checkpoint reportado (paso 400, epoca 1,015, 3,19 M de tokens) alcanza `train_loss=0.452`, `eval_loss=0.498` y una precision media por token de evaluacion del 85,7 %.

Los datos de destilacion son 5.820 trazas unicas con rejection sampling: 1.548 trazas directas de matematicas y codigo de Kimi-K3.1-Pro (sobre-muestreadas 2x durante el SFT) y 4.272 trazas verificadas de Kimi-K3 en instrucciones estrictas, ciencia y logica, codigo ejecutable, matematicas formales, contexto largo con anclaje y uso de herramientas en modo agente. El filtrado exige bloques de razonamiento equilibrados con etiquetas think, verificacion numerica contra la respuesta de referencia, rechazo de bucles por 8-gramas y deduplicacion de trayectorias. Tras el ajuste se fusionan los 252 modulos DoRA en FP32 con una mezcla lineal 0,95/0,05 (95 % destilado, 5 % base) como tecnica anti-olvido, y se cuantiza con una importance matrix generada sobre 24 fragmentos (12.288 tokens) de texto de calibracion de Kimi-K3.1.

## Capacidades

- Generacion de texto conversacional y razonamiento explicito en modo think, con emision de las etiquetas think en el 100 % de los casos medidos.
- Razonamiento matematico: 90 % de acierto en una porcion de 10 items held-out de GSM8K segun la evaluacion local del autor.
- Codigo ejecutable y matematicas formales, heredados de las trazas docentes de Kimi-K3.1-Pro y Kimi-K3.
- Seguimiento estricto de instrucciones y razonamiento cientifico y logico.
- Uso de herramientas y flujo agentico de varios pasos, segun la composicion declarada del dataset de destilacion.
- Contexto largo con anclaje a fuentes (grounded long-context), limitado por la ventana efectiva del modelo base.
- Capacidad multilingue limitada: el modelo declara solo ingles.

## Casos de uso

- Asistente de razonamiento en portatil sin GPU: el fichero Q4_K_M de 2,33 GiB corre en CPU con `llama-server` a 8,16 tok/s de generacion, suficiente para consultas interactivas con cadenas de razonamiento visibles.
- Resolucion de problemas matematicos paso a paso: el modelo emite bloques think con el desarrollo intermedio, util en herramientas educativas que necesitan mostrar el procedimiento y no solo el resultado.
- Generacion y revision de codigo en local: las trazas de codigo ejecutable de Kimi-K3.1-Pro permiten usarlo como autocompletado o revisor en entornos sin conectividad ni GPU.
- Prototipado de agentes con tool calling: el modelo fue destilado con trayectorias de uso de herramientas, por lo que sirve para validar bucles de varios pasos antes de escalar a un modelo mayor.
- Despliegue en entornos con restricciones de memoria: la variante IQ4_XS ocupa 2,11 GiB y unos 2,56 GB con cache KV Q8_0 de 4K, apta para contenedores pequenos o dispositivos de borde.
- Filtrado y extraccion de datos con contexto largo: su entrenamiento en contexto anclado permite resumir o responder sobre documentos extensos dentro de la ventana configurada (4.096 tokens en el ejemplo del autor).
- Base para experimentos de destilacion: los ficheros `imatrix.dat` y `curation_report.json` documentan la receta y permiten reproducir o adaptar el proceso a otros dominios.

## Benchmarks y rendimiento

Los unicos datos disponibles son la evaluacion local del autor sobre el fichero Q4_K_M, medida en un Intel Core i5-1035G1 (CPU de 15 W, 12 GB de RAM, solo CPU). No hay resultados publicados en benchmarks estandar comparables (MMLU, HumanEval completo, GSM8K completo).

| Metrica | Resultado | Entorno |
|---|---|---|
| GSM8K held-out (porcion de 10 items) | 90,0 % (9/10) | i5-1035G1, CPU |
| Tasa de emision de etiquetas think | 100,0 % | i5-1035G1, CPU |
| Prompt processing (`pp256`, `-t 4`) | 44,89 tok/s | i5-1035G1, CPU |
| Generacion (`tg128`, `-t 4`) | 8,16 tok/s | i5-1035G1, CPU |

## Requisitos de hardware

- VRAM o RAM para inferencia: 2,33 GiB de pesos en Q4_K_M y 2,11 GiB en IQ4_XS; con cache KV Q8_0 de 4K la variante IQ4_XS requiere unos 2,56 GB en total.
- GPU recomendadas: no disponible; el autor no publica mediciones en GPU. Cualquier GPU con 4 GB o mas de VRAM puede alojar los pesos, pero no hay cifras de rendimiento verificadas.
- Consumer GPU: si, cabe en tarjetas integradas y dedicadas de gama baja con 4 GB o mas; el caso validado es CPU pura.
- Opciones de despliegue: `llama.cpp` (version b13098 o posterior), `llama-server` con flags `-c 4096 -ctk q8_0 -ctv q8_0`; al ser GGUF es compatible con Ollama y otros runners basados en llama.cpp.
- Latencia y throughput: 8,16 tok/s de generacion y 44,89 tok/s de procesamiento de prompt en el i5-1035G1 con 4 hilos; no hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K31-Distill-4B-GGUF | 4,02 B | no disponible (ejemplo a 4.096) | 90 % en GSM8K (10 items, local) | Apache-2.0 con caveat sobre trazas Kimi | GGUF en Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en la informacion | no disponible | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Otros destilados de razonamiento sobre Qwen3-4B | 4,02 B | no disponible | no disponible | variable segun autor | GGUF en Hugging Face |

No se dispone de datos verificados de benchmarks ni de contexto para establecer una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Evaluacion muy limitada: el 90 % de GSM8K procede de 10 items, una muestra demasiado pequena para inferir capacidad matematica general.
- Solo ingles declarado; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a un modelo de 4 B destilado; no se han publicado evaluaciones de factualidad.
- Sesgos no evaluados: no hay analisis de sesgo ni de seguridad en la model card.
- Contexto no especificado: el autor no declara la ventana nativa del modelo base y el ejemplo de despliegue usa 4.096 tokens, por lo que el uso con documentos largos requiere verificacion propia.
- Licencia con caveat: los pesos derivan de Qwen3-4B (Apache-2.0), pero las trazas docentes de Kimi-K3.1-Pro y Kimi-K3 estan sujetas a los terminos de la Kimi K3 License, lo que puede condicionar el uso comercial de los derivados.
- Artefacto de autor unico con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente ni mantenimiento garantizado.
- La mezcla 95/5 con el base mitiga el olvido, pero no lo elimina; el modelo puede degradarse en tareas fuera del dominio de destilacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anjomj/Kimi-K31-Distill-4B-GGUF
- Demo Gradio: https://huggingface.co/spaces/anjomj/Kimi-K31-Distill-4B-Chat
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Moonshot AI (Kimi-K3.1-Pro y Kimi-K3): no disponible en la informacion proporcionada
- Paper o blog tecnico del autor: no disponible en la informacion proporcionada
