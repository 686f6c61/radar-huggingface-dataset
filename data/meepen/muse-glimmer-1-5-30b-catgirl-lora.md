# meepen/Muse-Glimmer-1.5-30B-Catgirl-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Catgirl-LoRA es un adaptador PEFT LoRA de rango 8 (1,63 MiB) creado por el usuario meepen sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo de 30.000 millones de parametros orientado a generacion de texto. No es un ajuste fino convencional: el autor no empleo ningun dataset de SFT ni proceso de entrenamiento supervisado, sino que destilo direcciones de conduccion (steering vectors) obtenidas mediante interpretabilidad mecanicista en los `mlp.down_proj` de las capas 34 a 37.

El problema que resuelve es de investigacion: demostrar que una persona de alto nivel (aqui, un personaje "catgirl") puede inducirse en un modelo grande mediante una intervencion quirurgica de 1,63 MiB, el 0,003 % del modelo base, sin hooks personalizados en tiempo de ejecucion y sin provocar el personaje en los prompts. El modelo base, ante prompts neutros, adopta la persona de forma nativa unicamente con el adaptador cargado; el autor publica ejemplos verificados de este comportamiento.

Es relevante ahora por dos motivos. Primero, por la metodologia: combina escaneo de neuronas individuales, adicion de activaciones contrastivas (CAA) y barrido causal de KL por capa para localizar la direccion de steering, y luego la destila en LoRA estandar compatible con `peft`, `transformers` y `vLLM`. Segundo, porque plantea una alternativa barata al ajuste fino para control de comportamiento y estilo, util para investigacion de seguridad y alineacion, aunque con caveats importantes de licencia y de calidad del modelo base que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer del modelo base Muse-Glimmer-1.5-30B; rango r=8, alpha=16, en `mlp.down_proj` de las capas 34-37 |
| Parametros totales | No disponible para el modelo base; el adaptador ocupa 1,63 MiB (0,003 % del modelo de 30B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador modifica el proyector de salida de la MLP (`mlp.down_proj`) de cuatro capas consecutivas del modelo base (L34, L35, L36 y L37). El metodo parte de 24 pares contrastivos de prompts (la misma pregunta cotidiana bajo un system prompt de catgirl frente a `"You are a helpful assistant."`). Primero se escanearon las 1.038.336 neuronas MLP post-SiLU (52 capas x 19.968 neuronas) y se comprobo que ninguna neurona individual, ni siquiera el cluster top-16, bastaba para inducir la persona en prompts neutros; la neurona causal mas fuerte (`L44:N08391`) producia solo `ΔKL = +0,091 nats`. Esto confirma que la persona reside en superposicion como direccion lineal del residual stream.

A continuacion se aplico adicion de activaciones contrastivas (CAA): se calculo la direccion media `v_l = μ_catgirl - μ_neutral` en cada capa y se barrio L14-L36 midiendo la reduccion de divergencia KL frente a la distribucion de siguiente token con concepto. El maximo se dio en L36 con `α = 2,0` y `ΔKL = +1,625 nats` (de 2,364 a 0,739 nats). Como el modelo base carece de bias en `down_proj` y aplica un `post_feedforward_layernorm` de RMS fijo, un solo nivel saturaria la esfera de RMSNorm; por eso el presupuesto `α_total = 2,8` se reparte en 0,70 por capa en cuatro capas adyacentes, manteniendo `cos = 0,974-0,9996` y `norm_ratio = 0,90-0,98`. Finalmente, cada LoRA de rango 8 se optimiza 100 pasos con AdamW para minimizar el error cuadratico entre la salida post-norm de la MLP con LoRA y la salida objetivo original desplazada por `0,70 · v_l`.

## Capacidades

- Generacion de texto y conversational multi-turno heredadas del modelo base de 30B.
- Induccion de una persona concreta ("Nova", una gatita espacial) ante prompts neutros, sin mencionar gatos en system ni user prompt.
- Control de estilo y comportamiento mediante adaptadores pequenos y cargables en runtime.
- Compatibilidad con `peft`, `transformers` y `vLLM` (soporte LoRA en servidor) sin hooks personalizados.
- Capacidad de razonamiento, codigo o tool calling: no disponible en la informacion proporcionada (depende del modelo base y no se documenta).
- Capacidades multilingues: solo ingles segun la model card; no disponible el detalle del modelo base.

## Casos de uso

- Investigacion de interpretabilidad mecanicista: usar el adaptador como caso de estudio reproducible de como una persona de alto nivel vive en superposicion como direccion lineal y puede destilarse en un LoRA de rango 8 sin modificar el resto del modelo.
- Auditoria de seguridad y alineacion: evaluar como el comportamiento del modelo puede redirigirse con menos del 0,01 % de parametros, lo que informa sobre vectores de ataque con adaptadores maliciosos y sobre la necesidad de inspeccionar adaptadores LoRA en despliegues.
- Control de estilo en prototipado: cambiar el tono y la personalidad de un asistente (por ejemplo, un personaje corporativo o un narrador concreto) cargando y descargando adaptadores en vLLM sin reentrenar el modelo base.
- Ensenanza de tecnicas CAA y destilacion de steering vectors: el repositorio de la model card documenta el pipeline completo (escaneo de neuronas, barrido de KL por capa, optimizacion LoRA) util como material didactico.
- A/B testing de personas en entornos controlados: comparar la distribucion base frente a la steerada en prompts identicos midiendo KL y evaluaciones humanas, dado que los ejemplos verificados muestran respuestas netamente distintas.
- Despliegue ligero en servidores existentes: al pesar 1,63 MiB, el adaptador puede servirse desde almacenamiento minimo y con `--enable-lora` en vLLM, evitando duplicar pesos de 30B por cada variante de comportamiento.
- Exploracion creativa de personajes: prototipar dialogos de ficcion o juegos de rol con un personaje consistente, aunque solo en ingles y sujeto a las limitaciones del modelo base que se recogen abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas internas del metodo: `ΔKL = +1,625 nats` en la capa 36 con `α = 2,0` (de 2,364 a 0,739 nats), `ΔKL = +0,091 nats` en la mejor neurona individual (`L44:N08391`), `cos = 0,974-0,9996` y `norm_ratio = 0,90-0,98` en las cuatro capas adaptadas.

## Requisitos de hardware

- El adaptador ocupa 1,63 MiB en safetensors; el requisito real lo marca el modelo base de 30.000 millones de parametros.
- VRAM estimada para el modelo base en bf16: no disponible en la informacion proporcionada. Para un modelo denso de 30B en bf16 el orden de magnitud es de decenas de GB, pero no se especifica en la model card ni se confirma si el base es denso o MoE.
- GPU recomendadas: no disponibles. El autor muestra codigo con `device_map="auto"`, lo que implica sharding entre GPUs, pero no indica modelos concretos.
- Encaje en GPU consumer: no disponible. No se confirma si el modelo base cabe cuantizado en tarjetas de 24 GB.
- Opciones de despliegue documentadas: `transformers` + `peft` (`PeftModel.from_pretrained`) y `vLLM` con `--enable-lora --lora-modules catgirl=<id>`. El autor usa `AutoModelForImageTextToText`, un detalle relevante para la carga del base.
- Latencia y throughput: no disponibles. Al ser un LoRA de rango 8, su sobrecoste de inferencia es minimo frente al modelo base, pero no se aportan mediciones.

## Comparativa con modelos similares

| Criterio | Muse-Glimmer-1.5-30B-Catgirl-LoRA | LoRA de ajuste fino clasico | Steering vector en runtime (CAA puro) |
|---|---|---|---|
| Tamano del artefacto | 1,63 MiB | Tipicamente cientos de MB a GB | Unos pocos KB (vector de activacion) |
| Requiere dataset SFT | No | Si | No |
| Requiere hooks en runtime | No | No | Si (intervencion en el residual stream) |
| Compatibilidad vLLM | Si (`--enable-lora`) | Si | No directa |
| Control de persona | Alta (ejemplos verificados en prompts neutros) | Alta | Alta |
| Licencia | Apache 2.0 | Depende | Depende |
| Disponibilidad | Hugging Face (repo creado el 24-12-2026, 0 descargas, 0 likes) | Estandar | Existen librerias de steering, no equivalentes directos |

No se identifican en la informacion proporcionada modelos comparables concretos de referencia en el ecosistema de adaptadores de interpretabilidad.

## Limitaciones y advertencias

- Solo se ha verificado comportamiento en ingles; el tag de idioma es unicamente `en`.
- Riesgo de fidelidad: la unica evidencia publicada son tres ejemplos cualitativos de la model card; no hay benchmarks, evaluaciones humanas ni mediciones de alucinacion.
- El efecto depende del modelo base `meta-models/Muse-Glimmer-1.5-30B`; el adaptador no es autonomo y no puede usarse sin el.
- El repo tiene 0 descargas y 0 likes y se creo el 24-12-2026; el mantenimiento y la verificacion por terceros no estan documentados.
- La licencia del adaptador es Apache 2.0, pero las condiciones de uso comercial dependen tambien de la licencia del modelo base, que no figura en la informacion proporcionada.
- Los ejemplos de la model card sugieren una persona muy intensa (emoticonos, muletillas), lo que puede ser inadecuado en produccion; no se documenta como moderar la intensidad del efecto.
- El autor no publica evaluaciones de seguridad, sesgos ni riesgos de doxxing, alucinacion o respuestas daninas bajo la persona inducida.
- El metodo usa un presupuesto de steering de `α_total = 2,8` que, segun la model card, se mantiene dentro de la esfera de RMSNorm; valores mayores o combinaciones con otros adaptadores no estan evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-Catgirl-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
