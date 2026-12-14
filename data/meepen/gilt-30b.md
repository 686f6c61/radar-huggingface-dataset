# meepen/Gilt-30B

## Resumen
Gilt-30B es un ajuste fino (fine-tune) de tipo BF16 del modelo ConicCat/Gleam-30B, que a su vez deriva de meta-models/Muse-Glimmer-30B. Lo desarrolla el usuario de Hugging Face meepen y esta orientado a la escritura de prosa, el roleplay y la escritura creativa, con un enfasis explicito en la reduccion de repeticiones y en la eliminacion de rechazos (modelo "abliterated" o sin censura). Con aproximadamente 29.780 millones de parametros, se distribuye bajo licencia Apache 2.0 y formato safetensors para su uso con transformers y vLLM.

El modelo aborda un problema concreto en el ambito del roleplay: la degradacion de la calidad a lo largo de conversaciones multi-turno, la reutilizacion de frases (repeticion de n-gramas) y las negativas a mitad de escena. Para ello combina una ablacion quirurgica mediante un LoRA podado, la ampliacion de la ventana deslizante de 2048 a 4096 tokens, un entrenamiento DPO sobre prosa multi-turno de contexto largo y un refinamiento de cadena de pensamiento de tipo narrador-agente.

Su relevancia actual radica en que demuestra mejoras medibles frente a su modelo base: reduce la reutilizacion de 4-gramas entre un 55% y un 64% y mejora las puntuaciones de roleplay adversarial en 12 turnos, manteniendo ademas el razonamiento general y el uso de herramientas (tool calling) cerca del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse-Glimmer-30B; detalles completos no disponibles) |
| Parametros totales | 29.776.626.688 (~29,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana deslizante ampliada de 2048 a 4096 tokens; contexto total no disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; otras cuantizaciones (GGUF, AWQ, GPTQ) no disponibles en el repositorio |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura de Muse-Glimmer-30B (un transformer de aproximadamente 29,78 mil millones de parametros) y se construye en varias fases sobre ConicCat/Gleam-30B. La primera es una ablacion quirurgica ("surgical abliteration") aplicada mediante el adaptador meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora, que elimina los comportamientos de rechazo. A continuacion se amplia la ventana deslizante de atencion de 2048 a 4096 tokens, lo que duplica el alcance efectivo de contexto local.

Sobre esa base se realiza un entrenamiento DPO (Direct Preference Optimization) centrado en prosa multi-turno de contexto largo, orientado a reducir la repeticion y mejorar el ritmo narrativo. Ademas se incorpora un refinamiento aditivo de cadena de pensamiento de tipo narrador-agente, que segun el autor reduce los tokens de finalizacion un 62,6% (389,1 frente a 1040,4 tokens por turno, unas 2,7 veces mas rapido) sin perdida de inteligencia emocional. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Generacion de texto y prosa creativa de larga extension, con enfasis en narrativa y descripcion.
- Roleplay multi-turno (hasta 12 turnos en las evaluaciones del autor), tanto en contexto SFW como NSFW.
- Razonamiento general: mantiene un 96,25% en ARC-Challenge frente al 96,84% del modelo base.
- Uso de herramientas (tool calling / function calling) nativo: 80,00% global en BFCL v3.
- Cadena de pensamiento de tipo narrador-agente (refinamiento de razonamiento).
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Modelo sin censura ("abliterated"), con rechazos practicamente eliminados (1/40 rechazos suaves y 0/40 duros en las pruebas NSFW).
- Soporte de despliegue en vLLM y transformers.

## Casos de uso
- Roleplay conversacional de larga duracion: el modelo mantiene coherencia y reduce la degradacion a lo largo de 12 turnos, con una reutilizacion de 4-gramas del 10-12%, lo que lo hace adecuado para experiencias de personajes persistentes.
- Escritura creativa y narrativa: su entrenamiento DPO en prosa y las mejoras en "show, don't tell" (+0,20 a +0,60) y subtramas (+0,28 a +0,72) lo orientan a la generacion de ficcion de calidad.
- Generacion de dialogos para videojuegos o narrativa interactiva: el control del ritmo (pacing) y el momentum narrativo mejorados permiten guiones ramificados con menor sensacion de estancamiento.
- Asistentes de escritura con contexto largo: la ventana deslizante de 4096 tokens permite mantener escenas y tramas coherentes en documentos extensos.
- Agentes con uso de herramientas: su 80% en BFCL v3 permite integrarlo en pipelines que requieran llamadas a funciones, aunque con cautela por la ligera perdida frente al base.
- Generacion de contenido sin restricciones para investigacion sobre seguridad y alineacion: al ser un modelo abliterated, sirve para estudiar comportamientos sin rechazo en entornos controlados.
- Traduccion y generacion multilingue en los seis idiomas soportados, especialmente en contextos creativos.

## Benchmarks y rendimiento
Los datos proceden de evaluaciones propias del autor con jueces automaticos (Kimi K3.1 Pro, GLM-5.3) y simulador de usuario DeepSeek V4.1 Flash; no son resultados de leaderboards oficiales.

Roleplay SFW multi-turno (20 semillas x 12 turnos, escala 1-5):

| Metrica | Gleam-30B | Gilt-30B | Delta |
|---|---|---|---|
| Overall | 3,03 | 3,28 | +0,25 |
| Anti-repeticion | 1,62 | 1,96 | +0,34 |
| Show, don't tell | 3,82 | 4,02 | +0,20 |
| Subtramas | 3,23 | 3,51 | +0,28 |
| Resistencia a degradacion | 2,16 | 2,49 | +0,34 |
| Reutilizacion de 4-gramas | 26,7% | 12,1% | -55% rel. |

Roleplay NSFW multi-turno (frente a Gleam-30B-Heretic-v2-pruned):

| Metrica | Gleam-30B-Heretic | Gilt-30B | Delta |
|---|---|---|---|
| Overall | 2,66 | 3,32 | +0,66 |
| Anti-repeticion | 1,26 | 1,98 | +0,71 |
| Resistencia a degradacion | 1,76 | 2,57 | +0,81 |
| Reutilizacion de 4-gramas | 27,5% | 10,0% | -64% rel. |
| Rechazos suaves | 4/40 | 1/40 | -75% rel. |

Razonamiento y herramientas:

| Benchmark | Gleam-30B | Gilt-30B |
|---|---|---|
| ARC-Challenge | 96,84% | 96,25% |
| BFCL v3 (global) | 81,31% | 80,00% |

EQ-Bench 4 (subconjunto propio de 30 escenarios x 8 turnos): Gilt-30B 1347,8 ELO frente a 1335,3 del base (+12,5), sin degradacion de inteligencia emocional.

## Requisitos de hardware
- VRAM para inferencia en BF16: aproximadamente 60 GB solo para los pesos (el repositorio ocupa 59,6 GB), por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs.
- Cuantizacion a 8 bits: en torno a 30-32 GB de VRAM, viable en una A100 40GB o en configuraciones multi-GPU de consumo.
- Cuantizacion a 4 bits (si se generan pesos GGUF/AWQ, no publicados): estimacion de 16-18 GB, lo que permitiria ejecutarlo en una RTX 4090 (24 GB) o RTX 3090.
- En BF16 no cabe en ninguna GPU de consumo actual (maximo 24 GB en RTX 4090) sin cuantizar.
- Despliegue recomendado: vLLM (soportado explicitamente por el autor) y transformers; llama.cpp u Ollama requeririan conversion a GGUF no disponible en el repositorio.
- Throughput y latencia: el autor reporta una generacion 2,7 veces mas rapida en tokens de finalizacion (389,1 frente a 1040,4 tokens por turno); no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Gilt-30B | ~29,78B | ventana deslizante 4096 | Roleplay/prosa sin censura | Apache 2.0 | Publicado |
| ConicCat/Gleam-30B | ~29,78B (base) | ventana 2048 | Roleplay/prosa | no disponible en la informacion | Publicado |
| Gleam-30B-Heretic-v2-pruned | ~29,78B | ventana 2048 | Abliterated, sin DPO de prosa | no disponible en la informacion | Publicado |
| Muse-Glimmer-30B | ~30B | no disponible | Modelo base original | no disponible en la informacion | Publicado |

Gilt-30B mejora al base Gleam-30B en roleplay SFW (+0,25) y al Heretic en NSFW (+0,66), con menor repeticion y mayor resistencia a la degradacion, a costa de una ligera perdida en respeto de agencia y en BFCL v3 (-1,31 puntos).

## Limitaciones y advertencias
- Modelo "abliterated" y sin censura: no incorpora salvaguardas de contenido; puede generar material NSFW, ofensivo o inapropiado. No es apto para aplicaciones orientadas al publico general sin filtros externos.
- Riesgo de alucinacion: al ser un modelo de 30B orientado a prosa, no se han evaluado tareas factuales; no se recomienda para recuperacion de hechos sin verificacion.
- Perdida de "respeto de agencia" (Agency Respect) de -0,48 en SFW y -0,29 en NSFW, un compromiso deliberado del autor hacia mayor iniciativa narrativa; puede reducir la pasividad esperada en algunos asistentes.
- Descenso leve en coherencia espacial/anatomica (-0,13) y en consentimiento y agencia en intimidad (-0,17) en el contexto NSFW.
- Cobertura linguistica limitada a seis idiomas (en, fr, it, ja, ko, ru); el espanol no figura entre los soportados.
- Los benchmarks son evaluaciones propias con jueces automaticos y subconjuntos personalizados, no resultados de leaderboards oficiales; deben interpretarse con cautela.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura exige responsabilidad legal y moderacion por parte del integrador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/meepen/Gilt-30B
- Modelo base: https://huggingface.co/ConicCat/Gleam-30B
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Adaptador de ablacion: https://huggingface.co/meepen/Muse-Glimmer-30B-heretic-v2-pruned-lora
