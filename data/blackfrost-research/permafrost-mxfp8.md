# Blackfrost-Research/PermaFrost-MXFP8

## Resumen

PermaFrost-MXFP8 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Blackfrost-Research, un fine-tune del modelo base Amazon-FMR/Ergo-mxfp8. Con 1,14 billones de parametros totales y pesos en formato MXFP8 (safetensors), esta orientado a generacion de texto, razonamiento y tareas de ciberseguridad (red-team, purple-team y security research), segun los tags de la model card. El repositorio ocupa 1167,3 GB y el acceso esta restringido: requiere aceptar condiciones en Hugging Face.

El modelo declara una ventana de contexto de 1M tokens (tag "1m-context") y un pipeline de entrenamiento que combina tecnicas de RL (DAPO, RLVR), destilacion o preferencias (OPD, DWM) y "baked weights", ademas de etiquetas think para razonamiento explicito. La licencia es amazon-ergo, heredada del modelo base de Amazon-FMR, lo que condiciona fuertemente el uso comercial.

Es relevante ahora porque combina una arquitectura MoE de gran escala con cuantizacion MXFP8 nativa y un enfoque explicito hacia casos de seguridad ofensiva/defensiva, un nicho poco cubierto por modelos generalistas. No obstante, la informacion publica disponible es escasa: no se detallan idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 1.139.373.801.216 (1,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun tag "1m-context") |
| Tipos de cuantizacion | MXFP8 (pesos nativos); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo (licencia "other" en HF) |
| Formato de pesos | safetensors (MXFP8) |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y lo etiqueta como fine-tune de Amazon-FMR/Ergo-mxfp8. Los pesos se distribuyen en safetensors con cuantizacion MXFP8, un formato de coma flotante de 8 bits con escala por bloque pensado para reducir el coste de memoria frente a BF16/FP16 en modelos de gran tamano. No se especifican el numero de expertos, el numero de parametros activos por token, la profundidad ni el mecanismo de atencion (si es densa, lineal o hibrida).

En cuanto al entrenamiento, los tags mencionan DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), lo que sugiere un ajuste por refuerzo sobre tareas verificables, probablemente matematicas y codigo. Tambien aparecen OPD y DWM, junto con "baked-weights" y "derisked", terminos no estandarizados que apuntan a un proceso de consolidacion de pesos y mitigacion de riesgos. No se publican el volumen de tokens de entrenamiento, la composicion del dataset ni detalles del pipeline de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento explicito mediante etiquetas think (modo de pensamiento).
- Razonamiento multi-paso y agentico, segun los tags "reasoning" y el uso de RLVR/DAPO.
- Capacidades orientadas a ciberseguridad: red-team, purple-team y security research.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de codigo y configuraciones en busca de vulnerabilidades: con 1M tokens de contexto puede ingerir repositorios o ficheros de configuracion completos y razonar sobre ellos en una sola pasada.
- Red-team asistido: generacion de hipotesis de ataque, tecnicas de evasion y escenarios de prueba para equipos de seguridad ofensiva, apoyandose en el modo de razonamiento.
- Purple-team y formacion: simulacion de adversarios y defensas en ejercicios controlados, con explicaciones paso a paso gracias a las etiquetas think.
- Analisis de logs y trazas de seguridad: el contexto largo permite correlacionar eventos de multiples fuentes sin trocear la evidencia.
- Asistencia a analistas SOC: resumen y triaje de alertas con razonamiento verificable, siempre con supervision humana dada la criticidad del dominio.
- Investigacion en seguridad: generacion de PoCs, analisis de malware y redaccion de informes tecnicos en entornos aislados.
- Razonamiento sobre documentacion tecnica extensa: normativas, RFCs o manuales que superan la ventana de modelos convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 1,14 B de parametros en MXFP8 (8 bits), los pesos ocupan aproximadamente 1,14 TB; se requiere un nodo multi-GPU con al menos ese volumen de memoria agregada, mas overhead de activaciones y KV cache.
- GPU recomendadas: clusters de H100 (80 GB) o B200; un nodo de 16x H100 80 GB (1,28 TB) es el minimo practico para cargar los pesos completos sin offload.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090, 5090, etc.) ni en configuraciones multi-GPU domesticas.
- Opciones de despliegue: vLLM o TGI para servir en cluster; llama.cpp/Ollama no son viables a esta escala. El contexto de 1M tokens exige planificacion cuidadosa de memoria KV (posiblemente con atencion paginada o cuantizacion de KV cache).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PermaFrost-MXFP8 | 1,14 B (MoE) | 1M | amazon-ergo | Gated en HF |
| Amazon-FMR/Ergo-mxfp8 (base) | no disponible | no disponible | amazon-ergo | HF |
| Otros MoE de escala similar (p. ej. familias abiertas de >1 B) | ~1 B | variable | variable | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable libremente.
- Licencia amazon-ergo: restricciones de uso comercial no detalladas en la informacion disponible; revisar los terminos antes de cualquier despliegue productivo.
- Especializacion en ciberseguridad: el sesgo hacia red-team/purple-team puede producir contenido ofensivo; requiere guardrails y supervision humana.
- Riesgo de alucinacion inherente a los LLM, agravado en dominios tecnicos de alta precision como seguridad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es incierto.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- El contexto de 1M tokens implica costes de memoria y latencia elevados; validar el comportamiento en la practica.
- El termino "derisked" no esta estandarizado; no hay garantias publicas sobre mitigaciones de seguridad aplicadas.
- Modelo muy reciente (diciembre de 2026) y con muy pocas descargas (5), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/PermaFrost-MXFP8
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
