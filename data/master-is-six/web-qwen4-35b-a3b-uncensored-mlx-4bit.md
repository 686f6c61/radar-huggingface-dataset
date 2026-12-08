# master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Web-Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo Web-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante "abliterated" (sin censura) de un modelo de arquitectura Qwen4 con mezcla de expertos (MoE), derivada a su vez de un modelo base del que no se detalla el origen exacto en la informacion disponible. El repositorio pesa 32,2 GB y almacena 55.964.637.075 parametros totales segun los safetensors.

La relevancia de esta ficha es acotada: la model card es extremadamente escasa, no incluye benchmark oficiales auditables en el propio repositorio (remite a los del modelo padre), no declara licencia, idiomas ni pipeline, y el modelo acumula 0 descargas y 0 likes en el momento de la consulta. Esta pensado para ejecutarse en hardware Apple Silicon mediante MLX, con integracion en LM Studio, mlx-vlm y mlx-lm.

La cuantizacion emplea 4,594 bits por peso con group_size=64 y proteccion de router/gate a 8 bits, lo que segun el autor preserva la calidad del enrutado MoE. El nombre comercial "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el dato real de safetensors (55,96 mil millones) no cuadra con esa nomenclatura, algo que conviene verificar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles no disponibles |
| Parametros totales | 55.964.637.075 (safetensors); el nombre indica "35B-A3B" |
| Parametros activos | ~3B segun el nombre del modelo; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group_size=64, affine, 4,594 bpw, router/gate a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) segun el tag `qwen4_moe`, presumiblemente basada en la familia Qwen. La model card menciona una "abliteration de baja distorsion" y un "post-entrenamiento multi-etapa completo (Web v2)", pero no detalla numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO. El autor indica explicitamente que las recetas de entrenamiento internas son propietarias y que los benchmark del modelo padre son los que se pueden auditar.

La innovacion tecnica declarada es la cuantizacion MLX de 4 bits con proteccion del router y las puertas de la MoE a 8 bits, verificada mediante una prueba de carga y decodificacion con `mlx` antes de la subida. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto y razonamiento general (inferido de la familia Qwen4; no confirmado en la model card).
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": el modelo ha sido sometido a abliteration para reducir los rechazos, segun la model card.
- Compatible con LM Studio, mlx-vlm, mlx-lm, Open WebUI, Claude Code, OpenCode y SillyTavern via servidor local compatible con OpenAI.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado en MLX 4-bit (30,01 GiB) y se puede servir con `mlx_lm.server`, lo que permite ejecutarlo en un Mac con suficiente memoria unificada sin GPU dedicada.
- Prototipado de asistentes conversacionales sin censura: util para experimentar con generacion de texto en dominios donde los filtros estandar resultan restrictivos, siempre asumiendo el riesgo de contenido inapropiado.
- Integracion en LM Studio: al estar empaquetado para el backend MLX de LM Studio, se puede cargar directamente para pruebas de escritorio y comparativas rapidas.
- Despliegue como servidor compatible con OpenAI: la model card documenta el arranque con `mlx_lm.server` en el puerto 8080, lo que permite conectarlo a Open WebUI, SillyTavern u otras herramientas que hablen la API de OpenAI.
- Experimentacion con arquitecturas MoE en local: al ser una MoE con ~3B activos (segun el nombre), el coste por token es menor que el de un modelo denso de 35B, lo que lo hace atractivo para pruebas de rendimiento en hardware de consumo.
- Evaluacion de cuantizacion MLX: sirve como referencia para estudiar el impacto de la cuantizacion 4-bit con proteccion de router en la calidad de un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita cifras del modelo padre (`89,77%` en un promedio de 3.196 tareas y `frontend_50 98,0%`) pero no las reproduce en este repositorio ni las compara con modelos similares, por lo que no se incluyen como datos verificados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,01 GiB de pesos en 4 bits, mas overhead de contexto y KV cache; se recomienda al menos 36-40 GB de memoria unificada para uso comodo.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2/M3/M4 Max o Ultra con 48 GB o mas). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con 48 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es directamente compatible sin reconversion.
- Opciones de despliegue: `mlx_lm.server`, `mlx-vlm`, LM Studio (backend MLX), Open WebUI y SillyTavern via API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,96B totales (safetensors); nombre indica 35B-A3B | no disponible | no disponible | Hugging Face (0 descargas) |
| Modelo padre Web-Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial esta permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- El modelo es "uncensored" por abliteration: puede generar contenido inapropiado, ofensivo o inseguro, y no incorpora garantias de alineamiento.
- Riesgo elevado de alucinacion, agravado por la falta de benchmark publicados y de documentacion sobre datos de entrenamiento.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificacion de aplicaciones multilingues o de contexto largo.
- El numero de parametros de safetensors (55,96B) no coincide con la nomenclatura "35B-A3B"; conviene verificar el modelo real antes de dimensionar hardware.
- El repositorio tiene 0 descargas y 0 likes, y las recetas de entrenamiento son propietarias: no hay validacion independiente de la calidad.
- Solo es compatible con el ecosistema MLX de Apple; no se puede ejecutar directamente en vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- La cuantizacion 4-bit puede degradar tareas de razonamiento complejo o codigo, aunque el autor afirma proteger el router a 8 bits.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
