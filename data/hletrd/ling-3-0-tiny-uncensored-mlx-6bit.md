# hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-6bit es una cuantizacion nativa de 6 bits para `mlx-lm` del modelo hletrd/Ling-3.0-tiny-Uncensored, una variante "abliterated" (sin rechazos) del modelo Ling-3.0-tiny. El autor de la cuantizacion es hletrd y esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX. El modelo base emplea una arquitectura hibrida denominada `bailing_hybrid` con componentes de mezcla de expertos (MoE), segun las etiquetas del repositorio.

El paquete tiene 7.893.355.648 parametros totales y ocupa 6,67 GB en formato safetensors con cuantizacion afin de grupo (group_size=64). La cuantizacion se ha construido con una tecnica de optimizacion post-entrenamiento basada en Hessiana completa (2-pass Full-Hessian Group-OBS) y un refinado Gauss-Seidel de escala y sesgo, aplicando 6 bits a los expertos MoE enrutados y 8 bits a la atencion, expertos compartidos, capa densa 0, embeddings y `lm_head`.

Su relevancia es doble: por un lado ofrece una via para ejecutar un modelo MoE de ~7,9 mil millones de parametros en equipos Apple con memoria unificada moderada; por otro, preserva el caracter "uncensored" del modelo base, lo que lo hace util para investigacion sobre alineamiento y para tareas donde los rechazos del modelo son un obstaculo, con las advertencias que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `bailing_hybrid` con mezcla de expertos (MoE) |
| Parametros totales | 7.893.355.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (expertos MoE enrutados, g64) y 8 bits (atencion, expertos compartidos, capa densa 0, embeddings, `lm_head`, g64) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX affine, group_size=64) |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Ling-3.0-tiny, identificada en el repositorio con la arquitectura `bailing_hybrid` y componentes MoE. La model card no detalla la composicion exacta de la arquitectura (numero de capas, dimension oculta, numero de expertos ni tokens de entrenamiento), por lo que esos datos no estan disponibles. La condicion de "abliterated" implica que se han eliminado o atenuado las direcciones de rechazo del modelo original, aunque el procedimiento concreto no se documenta.

La innovacion tecnica destacable de este paquete es el proceso de cuantizacion: se aplica OBS (Optimal Brain Surgeon) de grupo con Hessiana completa en dos pasadas, seguido de un refinado Gauss-Seidel exacto de escala y sesgo. El resultado es un formato estandar de `mlx-lm` sin sobrecarga de runtime personalizada. Segun las mediciones del autor, la cuantizacion de 6 bits alcanza una KL media de 0,011992 sobre tres conjuntos de texto, un 6,80 % mejor que la cuantizacion RTN estandar de MLX del mismo tamano (0,012867), y supera 6 de 7 comprobaciones de respuesta en runtime real.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Ling-3.0-tiny.
- Modo "uncensored": no aplica los rechazos tipicos del modelo alineado original.
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en Apple Silicon: el paquete esta disenado para `mlx-lm` y permite ejecutar un modelo MoE de ~7,9 mil millones de parametros en Macs con memoria unificada, usando el comando `mlx_lm.generate` directamente.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar como se comporta un modelo sin capas de rechazo y comparar con su version alineada.
- Generacion de texto creativo sin filtros: util para escritura de ficcion o guiones donde los rechazos del modelo alineado interrumpen el flujo creativo.
- Prototipado rapido de aplicaciones conversacionales en local: la integracion con `mlx-lm` permite levantar un endpoint de generacion con pocas lineas de codigo.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas KL comparativas entre 8, 6, 4 y 3 bits, lo que lo convierte en un caso de referencia para estudiar el impacto de la cuantizacion OBS frente a RTN.
- Experimentos de destilacion o evaluacion comparativa: al estar disponible en varios tamanos de cuantizacion, permite medir la degradacion de calidad segun el presupuesto de memoria.

## Benchmarks y rendimiento

Los datos publicados corresponden a metricas de fidelidad de cuantizacion (KL divergence frente al modelo BF16 de referencia), no a benchmarks de tareas estandar.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit (OBS) | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit (OBS) | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit (OBS) | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

La comprobacion de control self-KL del BF16 es 0,000071. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,67 GB de pesos en 6 bits; con overhead de runtime de `mlx-lm` se recomienda al menos 8-10 GB de memoria unificada.
- Hardware objetivo: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA/AMD convencionales porque usa el formato MLX.
- Opciones de despliegue: `mlx-lm` (version probada 0.32.2). No compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-6bit | 7,89 B (MoE) | no disponible | 6 bits MLX (g64) | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored (BF16) | 7,89 B (MoE) | no disponible | BF16 | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-8bit | 7,89 B (MoE) | no disponible | 8 bits MLX | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored-MLX-4bit | 7,89 B (MoE) | no disponible | 4 bits MLX | MIT | Hugging Face |

No se dispone de informacion sobre modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored" / abliterated, el modelo puede generar contenido que el modelo original rechazaria; no es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- La cuantizacion de 6 bits introduce una degradacion medible (KL media 0,011992 frente a 0,000071 del BF16), mayor en textos fuera de dominio (held-out).
- La longitud de contexto no esta documentada, lo que impide garantizar ventanas largas en produccion.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue solido.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- Aunque la licencia es MIT, el uso comercial del modelo base abliterated puede conllevar riesgos reputacionales y de cumplimiento que el autor no cubre.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
