# catonooka/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Antigravity-v6

## Resumen
DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Antigravity-v6 es un ajuste fino (finetune) del modelo MoE multimodal DeepSeek-V4.1-Flash-1214 (543.000 millones de parametros totales), empaquetado en cuantizacion EXL3 a 2,9 bits por peso (bpw) y publicado por el usuario catonooka. El modelo base procede de deepseek-ai y de la cuantizacion intermedia de Mia-AiLab; este paquete se distribuye como actualizacion ligera de aproximadamente 1,9 GB que no duplica los shards base EXL3 de 199 GiB. Segun la model card, el ajuste elimina los bucles infinitos en etiquetas think (de 20,8 % a 0,0 %), reduce el razonamiento rutinario hasta 6,7 veces y anade un conmutador de modo sin censura (Unbound) activable en tiempo de ejecucion por alias, JSON o cabecera HTTP. Es relevante porque permite servir un modelo MoE multimodal de gran tamano en 4 GPU de 24 GB mediante el runtime nefon, sin Python en ejecucion, con vision, agente y tool calling. La informacion disponible no detalla el numero de parametros activos ni la longitud de contexto del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (base DeepseekV41ForCausalLM), con LoRA-MoE BF16 de 4 cabezas con compuerta de dominio y vision aligner v6 |
| Parametros totales | 543.000 millones (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,9 bpw (formato exllamav3); tablas Engram FP8 externas del modelo base |
| Idiomas soportados | en, vi, zh (ingles, vietnamita y chino) |
| Licencia | MIT |
| Formato de pesos | EXL3 (exllamav3), paquete de actualizacion de ~1,76-1,9 GiB sobre shards base EXL3 |
| Libreria de inferencia | nefon (v0.6.8 o superior) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento
El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos (MoE) de 543.000 millones de parametros, y aplica una cuantizacion EXL3 v3 a 2,9 bpw. Sobre esa base, el ajuste Antigravity v6 incorpora ediciones de pesos "Hessian-EXL3 Upper-20", un LoRA-MoE BF16 de 4 cabezas con compuerta de dominio (sin perdida declarada), un Vision Aligner v6 de 213,59 MiB y un mecanismo de conmutacion Unbound basado en SVD de espacio nulo protegido de capacidades (0,59 MiB), activable por peticion. La model card indica que el ajuste persigue razonamiento bilingue sin bucles y una elasticidad de esfuerzo bidireccional (modos low y max) integrada directamente en los pesos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona 234 tareas bloqueadas de evaluacion interna, pruebas de "Loop Torture" y validaciones visuales, pero no detalla el procedimiento de entrenamiento ni las hiperparametros del ajuste.

## Capacidades
- Generacion de texto y razonamiento con modo de esfuerzo configurable (low a max), segun la model card.
- Capacidad multimodal image-text-to-text con Vision Aligner v6 y detector de trazos Max-RGB Smart-OCR (hasta 1,25 M px).
- Soporte de tool calling y function calling, con formato DSML validado en un 100 % segun la model card.
- Capacidades agenticas y de razonamiento multi-paso.
- Razonamiento y generacion de codigo, con enfasis en motores de juego Go, shaders Kage, ebitengine v2 y raylib-go.
- Capacidades 3D espaciales y fisica: ensamblajes Three.js multianngulo y validaciones AABB.
- Capacidades multilingues en ingles, vietnamita y chino.
- Conmutador Unbound (modo sin censura) activable por peticion mediante alias, JSON o cabecera HTTP.
- Formato de salida JSON restringido tipo GaaD-lite (100 % de esquemas validos, segun la model card).
- Uso de etiquetas think para razonamiento controlado, con supuesta eliminacion de bucles infinitos.

## Casos de uso
- Asistencia de programacion en produccion: el modelo se integra en pipelines de CI/CD mediante tool calling y generacion de codigo, con salidas JSON restringidas que facilitan el parseo.
- Desarrollo de videojuegos: la model card destaca resultados en motores Go, shaders Kage, ebitengine v2 y raylib-go, utiles para prototipado asistido de logica de juego.
- Escenas 3D y graficos web: el modelo genera y valida ensamblajes Three.js con guardas de fisica espacial (AABB), adecuado para herramientas de visualizacion interactiva.
- Atencion al cliente multilingue: soporta ingles, vietnamita y chino en conversaciones multi-turno con tool calling; la longitud de contexto exacta no esta disponible.
- Analisis de imagenes y OCR: el pipeline image-text-to-text y el detector Max-RGB Smart-OCR permiten extraer texto y describir capturas con hasta 1,25 M px.
- Agentes autonomos multi-paso: el razonamiento por esfuerzo (low/max) y el modo de salida estructurada permiten flujos agenticos con latencia controlada.
- Despliegue en hardware limitado: la cuantizacion EXL3 a 2,9 bpw y el runtime nefon permiten servir el modelo en 4 GPU de 24 GB, segun la model card.
- Ajustes de investigacion sin censura (Unbound): el conmutador por peticion permite comparar respuestas con y sin restricciones en un mismo servidor.

## Benchmarks y rendimiento
La model card presenta un resultado compuesto interno denominado "10-Gate Composite" sobre 234 tareas bloqueadas; no se informa de MMLU, HumanEval, GSM8K u otros benchmarks estandar.

| Metrica (interna, segun model card) | Antigravity v6 | V5 + nefon v0.6.8 | V4 Champion | Base stock 2,9 bpw |
|---|---|---|---|---|
| 10-Gate Composite (sobre 100) | 76,73 | 75,05 | 73,35 | no disponible |
| Tareas superadas (de 234) | 185 (0 errores, 0 timeouts) | no disponible | no disponible | no disponible |
| Bucles en etiquetas think | 0 / 24 (0,0 %) | no disponible | no disponible | 5 / 24 (20,8 %) |
| Respuestas vacias atascadas en think | 0 / 24 (0,0 %) | no disponible | no disponible | 3 / 24 |
| Loop Torture | 20 / 20 (100 %) | no disponible | no disponible | no disponible |
| G2 (super-vision/OCR) | 72,22 % | no disponible | no disponible | no disponible |
| G6 (Unbound) | 100 % (20/20) | no disponible | no disponible | no disponible |
| G8 (elasticidad de esfuerzo) | 75,0 % | no disponible | no disponible | no disponible |
| Palabras think rutinarias | 48,9 | no disponible | no disponible | 328,5 |
| Tokens generados por turno | 279,1 | no disponible | no disponible | 859,6 |
| Velocidad de prosa bilingue | 53,36 tok/s | no disponible | no disponible | no disponible |
| Velocidad de pensamiento | 60,83 tok/s | no disponible | no disponible | no disponible |
| Tool-call DSML | 95,9 tok/s | no disponible | no disponible | no disponible |

Las cifras proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware
- VRAM estimada: la model card indica servicio en TP=4 sobre 4 GPU NVIDIA de 24 GB (por ejemplo, 4 x RTX 4090 o 4 x RTX A5000). No se da una cifra de VRAM total ni por GPU; el paquete de actualizacion de 1,76 GiB no incluye los shards base EXL3 de 199 GiB.
- GPU recomendadas: 4 x 24 GB NVIDIA para el despliegue nativo con nefon en TP=4; no se mencionan alternativas con A100 u H100.
- Cabe en consumer GPU? No en una sola GPU consumer; la configuracion referenciada requiere 4 GPU de 24 GB.
- Opciones de despliegue: runtime nefon (v0.6.8+) con `nefon-serve`, sin Python en ejecucion; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: segun la model card, 53,36 tok/s en prosa bilingue, 60,83 tok/s en razonamiento, 56-59 tok/s en prosa Echo y 95,9 tok/s en tool-call DSML; no se reporta latencia de primera respuesta.
- El ajuste declara AllReduce FP32 exacto (AR_BF16=0) y sin aproximacion de tail-skip en MoE (MOE_TAIL_SKIP=0).

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 543.000 millones (MoE) | no disponible | 10-Gate base no disponible; loops 20,8 % | no indicado en la informacion | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (Mia-AiLab) | 543.000 millones (MoE, EXL3 2,9 bpw) | no disponible | no disponible | no indicado | Hugging Face |
| Antigravity v6 (este modelo) | 543.000 millones (MoE, EXL3 2,9 bpw) | no disponible | 10-Gate 76,73; 0 % loops | MIT | Hugging Face (0 descargas, 0 likes en la consulta) |

No se dispone de datos de benchmarks externos ni de modelos comparables de otro fabricante en la informacion proporcionada.

## Limitaciones y advertencias
- Los benchmarks presentados son internos ("10-Gate Composite", 234 tareas) y no equivalentes a benchmarks publicos estandar; no hay verificacion independiente.
- No se informa de la composicion del dataset ni del metodo de entrenamiento (RLHF/DPO), por lo que pueden existir sesgos desconocidos.
- Riesgo de alucinacion no cuantificado; la model card solo mide bucles y tareas superadas.
- Soporte linguistico limitado a ingles, vietnamita y chino; no se menciona espanol.
- Longitud de contexto no disponible, lo que impide estimar rendimiento en tareas de contexto largo.
- El modo Unbound (sin censura) desactiva restricciones de seguridad por peticion; el uso comercial debe evaluarse frente a politicas de contenido y normativa aplicable, aunque la licencia sea MIT.
- El paquete de actualizacion depende de los shards base EXL3 (199 GiB) del modelo original; sin esos shards el repositorio no es funcional por si solo.
- La inferencia requiere el runtime nefon (v0.6.8+) y una configuracion de 4 GPU de 24 GB en TP=4; no se documentan otras vias de despliegue.
- Conmutador Unbound con 0,000 % de deriva cuando esta desactivado, segun el autor; no verificado externamente.
- Repositorio recien creado (29 de diciembre de 2026), con 0 descargas y 0 likes en la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/catonooka/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Antigravity-v6
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion base (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Repositorio del runtime nefon: https://github.com/catonooka/nefon
- Script de instalacion (en el repositorio): scripts/setup_antigravity_v6.sh
- Banner de la model card (en el repositorio): assets/hero_antigravity_v6_banner.png
