# AMAImediacom/TUA-1-MLX-fp16

## Resumen

TUA-1 es un modelo open-weight de tipo "computer-use" desarrollado por AMAImediacom (vinculado a la plataforma NOESIS / DHCF-FNO, fundada por Ilia Bolotnikov) que opera interfaces graficas de usuario a partir de instrucciones en lenguaje natural. Con solo 4,67 millones de parametros entrenables y un checkpoint de 18,7 MB, decide la siguiente accion sobre una pantalla estructurada (DOM o arbol de accesibilidad): hacer clic en un elemento, escribir texto, desplazarse o finalizar.

El modelo no es un LLM generativo: es un encoder Transformer con cabeza de puntero (pointer network) que selecciona elementos de UI y copia literalmente fragmentos de la instruccion, lo que elimina la generacion libre y garantiza acciones bien formadas. Segun la model card, supera a modelos de lenguaje pequenos en zero-shot de hasta 300 veces su tamano en tareas GUI simuladas (92,3 frente a 0,0-3,8 en tipos de tarea entrenados) y es el unico evaluado que completa tareas en paginas web reales con Chromium headless.

Su relevancia radica en el nicho de agentes de escritorio y web en local: se ejecuta en CPU a unos 70 ms por paso, sin llamadas a API, y esta pensado como ejecutor rapido subordinado a un planificador de mayor capacidad. La version publicada, `TUA-1-MLX-fp16`, apunta a inferencia en Apple Silicon mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-LN con cabeza de puntero (pointer network) |
| Parametros totales | 4.667.373 entrenables (4,67M); 4,19M congelados adicionales del prior lexico (embeddings de Needle 2, 8192 x 512) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Capacidad de entrada fija: 40 tokens de instruccion, 48 elementos de UI y 8 acciones de historial |
| Tipos de cuantizacion | FP16 (variante MLX-fp16); el checkpoint original se distribuye en FP32 |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo trabaja con representaciones de palabras hasheadas y un prior BPE) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18,7 MB en FP32); variante MLX fp16 en este repositorio |

## Arquitectura y entrenamiento

TUA-1 emplea un encoder Transformer de 6 capas, dimension oculta 192, 4 cabezas de atencion y FFN de 768 con activacion GELU. La atencion es bidireccional e incorpora un sesgo aprendido por cabeza que enlaza cada palabra de la instruccion con los elementos de UI que menciona (grounding instruccion-elemento). Las palabras se representan mediante combinacion de n-gramas de caracteres hasheados (2, 3 y 4 gramos, 8192 cubetas) y una proyeccion congelada de los embeddings de tokens de Needle 2, que aporta un prior lexico de sinonimos; los nombres, correos y contrasenas no vistos se cubren con los n-gramas hasheados. El espacio de acciones es cerrado: `click(element)`, `type(instruction span)`, `scroll(up/down)` y `done`, de modo que todo texto tecleado es copiado literalmente de la instruccion.

El entrenamiento combinó behaviour cloning con perturbaciones DART y DAgger, seguido de seis rondas de post-entrenamiento supervisado (SFT) y una fase de RL estilo GRPO dentro de un navegador real, todo ejecutado en una unica CPU de 12 nucleos segun el autor. La observacion son elementos estructurados de UI (rol, etiqueta, valor, estado, caja delimitadora) extraidos del DOM o del arbol de accesibilidad, y el modelo incluye un adaptador Playwright que convierte paginas web en vivo a ese formato, contemplando menus `` nativos y switches ARIA. La inferencia se documenta en FP32, aunque esta publicacion proporciona pesos en FP16 para MLX.

## Capacidades

- Seleccion de elementos de UI mediante puntero (clicks sobre elementos concretos identificados en la observacion).
- Tecleado literal de texto extraido de la instruccion (horas como `19:00`, fechas como `2026-11-02` o correos como `maya.l@mail.com` se conservan exactos).
- Desplazamiento (scroll arriba/abajo) y accion de finalizacion.
- Grounding instruccion-elemento: vincula cada palabra relevante de la instruccion con los elementos de UI que le conciernen.
- Inferencia de objetivo en peticiones expresadas por resultado, como "stop emailing me" (destildar actualizaciones por email y pulsar Save sin indicacion explicita).
- Manejo de sinonimos y palabras no vistas mediante prior lexico congelado y n-gramas hasheados.
- Integracion con navegador real via adaptador Playwright (paginas web en vivo, menus nativos y switches ARIA).
- No dispone de generacion libre de texto, razonamiento abierto, codigo, matematicas, vision por imagen ni tool calling general; su papel es la ejecucion de instrucciones GUI breves y explicitas.

## Casos de uso

- Automatizacion de login repetitivo: el modelo ejecuta instrucciones como "log in as zara with password k7mq2x", escribiendo las credenciales de forma literal y sin riesgo de corrupcion, en unos 70 ms por paso en CPU.
- Gestion de preferencias en paginas de ajustes: instrucciones como "set Size to large and save" o "stop emailing me" se resuelven con clics y desplazamientos sobre el arbol de accesibilidad, aprovechando la inferencia de objetivo para peticiones formuladas por resultado.
- Ejecutor local subordinado a un planificador: un LLM de mayor tamano descompone una tarea compleja y TUA-1 actua como capa de ejecucion rapida y determinista en la maquina del usuario, sin coste de API.
- Testing de interfaces web en CI: con el adaptador Playwright y Chromium headless se pueden automatizar flujos de smoke test (17 tareas dev resueltas con 10 aciertos y 7/12 en el segundo conjunto) como validation adicional en pipelines de integracion continua.
- Asistentes de accesibilidad y automatizacion de escritorio: al consumir arboles de accesibilidad, puede operar aplicaciones que expongan esa estructura en equipos modestos (CPU de portatil) sin GPU dedicada.
- Rellenado de formularios internos con datos sensibles: al copiar literalmente fragmentos de la instruccion y no generar texto libre, reduce el riesgo de alucinacion en campos como correos, fechas y contrasenas dentro de una red corporativa.
- Prototipado de agentes GUI on-device: el checkpoint de 18,7 MB cabe en cualquier dispositivo Apple con MLX o en un servidor CPU, lo que facilita entornos de laboratorio y demostraciones sin infraestructura GPU.

## Benchmarks y rendimiento

| Benchmark | TUA-1 (4,7M) | Needle 2 (45M) | Gemma 3 270M IT | FunctionGemma 270M | Qwen2.5 1.5B Instruct | Qwen2.5 3B Instruct |
|---|---|---|---|---|---|---|
| GUI-Sim: tipos de tarea entrenados (13) | 92,3 | 0,0 | 0,0 | 0,0 | 3,8 | — |
| GUI-Sim: tipos de tarea no vistos (8) | 56,2 | 0,0 | 0,0 | 0,0 | 0,0 | — |
| GUI-Sim: entrenados, objetivos cumplidos | 92,8 | 6,4 | 11,1 | 5,2 | 21,3 | — |
| GUI-Sim: no vistos, objetivos cumplidos | 65,3 | 0,0 | 4,9 | 0,7 | 5,6 | — |
| GUI-Sim dev subset: exito / objetivos | — | 0,0 / 8,7 | 0,0 / 12,5 | 0,0 / 12,5 | 7,7 / 15,1 | 11,1 / 68,9 |
| TUA-Web Dev (17 tareas, Chromium headless) | 10 / 17 | 0 / 17 | 0 / 17 | 0 / 17 | 0 / 17 | — |
| TUA-Web Set 2 (12 tareas) | 7 / 12 | 0 / 12 | 0 / 12 | 0 / 12 | 0 / 12 | — |

Datos tomados de la model card del autor; no se han verificado de forma independiente. Los resultados de TUA-Web corresponden a creacion propia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo practicamente nulo. El checkpoint FP32 ocupa 18,7 MB y la variante MLX fp16 es aun mas pequena, por lo que cabe en cualquier GPU o en RAM de sistema.
- GPU recomendadas: ninguna imprescindible; segun el autor, se ejecuta en CPU con unos 70 ms por paso. Cualquier GPU consumer (RTX 3060, RTX 4090) o Accelerate/MLX en Apple Silicon es suficiente con margen amplio.
- Cabe en GPU consumer: si, en todas las actuales y en generaciones anteriores con varios GB de VRAM; tambien en dispositivos Apple via MLX.
- Opciones de despliegue: pesos PyTorch/safetensors con el codigo del proyecto, MLX (variante fp16 de este repositorio) y el adaptador Playwright para navegador. No hay informacion de soporte en vLLM, llama.cpp, Ollama o TGI, y el pipeline del Hub figura como `other`.
- Latencia y throughput estimados: ~0,07 s por paso en CPU segun la model card; no se publican datos de throughput en lotes ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Naturaleza | GUI-Sim entrenado | GUI-Web real | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TUA-1 | 4,7M | Pointer network GUI | 92,3 | 10/17 y 7/12 | Apache 2.0 | Hugging Face, codigo del proyecto |
| Needle 2 | 45M | LLM pequeno (se usa como prior lexico) | 0,0 | 0/17; 0/12 | No disponible en la informacion | Usado internamente como embeddings congelados |
| Gemma 3 270M IT | 270M | LLM de proposito general | 0,0 | 0/17; 0/12 | No disponible en la informacion | Disponible publicamente |
| FunctionGemma 270M | 270M | LLM orientado a function calling | 0,0 | 0/17; 0/12 | No disponible en la informacion | Disponible publicamente |
| Qwen2.5 1.5B Instruct | 1,5B | LLM de proposito general | 3,8 | 0/17; 0/12 | No disponible en la informacion | Disponible publicamente |

La comparacion no es plenamente homogenea: TUA-1 esta especializado en accion GUI con espacio de salida cerrado, mientras que los demas son LLM generales evaluados zero-shot. Los datos proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Capacidad de entrada muy acotada: 40 tokens de instruccion, 48 elementos de UI y 8 acciones de historial por paso; pantallas densas o instrucciones largas requieren recorte o troceado externo.
- Solo resuelve instrucciones GUI cortas y explicitas; no sirve como planificador ni como asistente conversacional. Para tareas abiertas necesita un LLM que descomponga el objetivo.
- Rendimiento limitado fuera de dominio: 56,2 de exito en tipos de tarea no vistos frente a 92,3 en los entrenados, y 10/17 y 7/12 en paginas web reales, tasas aun baja para produccion sin supervision.
- Depende criticamente de la calidad de la extraccion de DOM o arbol de accesibilidad; interfaces no accesibles, canvas o aplicaciones sin estructura expuesta pierden informacion de observacion.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios; no se documentan restricciones adicionales en la informacion disponible.
- Sesgos e idiomas: no se declaran idiomas soportados ni evaluaciones multilingues; el entrenamiento y la evaluacion se describen en ingles, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de accion incorrecta sobre elementos: al ser un modelo de puntero, puede seleccionar el elemento equivocado en pantallas con etiquetas ambiguas; se recomienda confirmacion humana en operaciones destructivas o con datos personales.
- Estado de publicacion temprano: repositorio creado el 2026-12-29 con 0 descargas y 0 likes, tamano de repo reportado de 0,0 GB pese al checkpoint descrito de 18,7 MB; los resultados proceden unicamente del autor y no hay replicacion independiente.
- La model card incluye un banner de donaciones y enlaces a plataformas de financiacion; no afecta a la licencia, pero conviene tenerlo presente al auditar la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMAImediacom/TUA-1-MLX-fp16
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del fundador: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones (Boosty): https://boosty.to/amaimediacom
- Donaciones (DonationAlerts): https://www.donationalerts.com/r/djbionicl
- Donaciones (donatex.gg): https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
