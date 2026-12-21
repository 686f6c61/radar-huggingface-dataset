# FixIA/NodeSnap-Holo1.5-3B

## Resumen

NodeSnap-Holo1.5-3B es un modulo ligero de proyeccion de tokens de elemento y cabeza de puntuacion lineal (6,5 millones de parametros entrenables, unos 25 MB) desarrollado por FixIA sobre el backbone congelado Hcompany/Holo1.5-3B, un modelo de vision-lenguaje de 3B. Su proposito es el grounding de elementos de interfaz web (GUI grounding) para agentes web: dado un screenshot limpio, una tarea en lenguaje natural y una lista de candidatos extraidos del DOM, el sistema predice primero un punto espacial y despues selecciona el elemento DOM correcto puntuando un token fusionado por candidato.

El modelo aborda un fallo conocido de los VLM pequenos en tareas de agente web: los formatos clasicos de presentacion de candidatos DOM (Set-of-mark y listas textuales numeradas) colapsan en modelos de 3B, con alrededor del 10% de precision en el split Cross-Domain de Multimodal-Mind2Web, porque las respuestas por indice discreto fallan ante anidamiento jerarquico del DOM y seleccionan contenedores padre en lugar de la hoja objetivo. NodeSnap propone un paradigma "point-first, snap-second" que eleva esa precision al 36,4% en Cross-Domain, 39,9% en Cross-Task y 31,0% en Cross-Website.

Es relevante ahora porque demuestra que un adaptador de apenas 6,5M de parametros sobre un VLM congelado de 3B puede superar ampliamente a metodos off-the-shelf de prompting, abaratando el despliegue de agentes web en hardware modesto. El repositorio se distribuye bajo licencia MIT, aunque los pesos del backbone Holo1.5-3B se descargan aparte desde su repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de proyeccion de tokens de elemento + cabeza lineal de scoring sobre VLM congelado (Holo1.5-3B) |
| Parametros totales | 6.519.425 parametros entrenables en el adaptador; el backbone Holo1.5-3B se descarga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (adaptador y codigo); backbone Holo1.5-3B sujeto a su propia licencia |
| Formato de pesos | safetensors (`model.safetensors`, `seeds/seed0.safetensors`, `seeds/seed1.safetensors`, `seeds/seed2.safetensors`, variante `lite/`) |

## Arquitectura y entrenamiento

NodeSnap opera en dos etapas sobre el backbone Hcompany/Holo1.5-3B completamente congelado. En la primera etapa (pointing), el VLM predice una localizacion espacial sin restricciones sobre el screenshot limpio. En la segunda (element token scoring), cada candidato DOM se codifica en un unico token de elemento fusionado que combina cuatro senales: pixeles visuales con area-pooling sobre la rejilla de parches del encoder de vision congelado (2048 dimensiones), texto del DOM (tag, role, label, text) con mean-pooling del decoder de lenguaje congelado (2048 dimensiones), geometria normalizada de la caja (8 dimensiones proyectadas a 128 mediante un MLP) y un prior espacial de pointing relativo al punto predicho (distancia normalizada, indicador de contencion, ranking de area entre cajas contenedoras y area relativa; 4 dimensiones proyectadas a 64 mediante otro MLP).

El decoder congelado del backbone lee la tarea, el historial de acciones y los N tokens de elemento en un unico forward pass, y una cabeza lineal entrenada puntua cada candidato. El entrenamiento se realizo sobre el dataset osunlp/Multimodal-Mind2Web. Se incluyen tres checkpoints por semilla (seed0, seed1, seed2) y una ablacion sin prior de pointing denominada NodeSnap-Lite (3,2M parametros entrenables), que obtiene 31,9%, 22,6% y 27,9% en Cross-Task, Cross-Website y Cross-Domain respectivamente, frente a los 39,9%, 31,0% y 36,4% de NodeSnap completo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Grounding de elementos web: selecciona el elemento DOM objetivo a partir de un screenshot y una tarea en lenguaje natural.
- Prediccion de coordenadas: devuelve un punto espacial (x, y) sobre el screenshot como primera etapa.
- Puntuacion de candidatos: asigna probabilidades a cada elemento candidato del DOM y devuelve el seleccionado con su probabilidad.
- Integracion con historial de acciones: acepta `prev_actions` para condicionar la seleccion al contexto de la navegacion previa.
- Vision-lenguaje: hereda las capacidades del backbone Holo1.5-3B para procesar imagen y texto conjuntamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes web mediante seleccion de elementos, no se documenta razonamiento multi-paso explicito.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: tokens de elemento fusionados (visual + texto DOM + geometria + prior de pointing), variante NodeSnap-Lite sin prior de pointing y multiples semillas de entrenamiento.

## Casos de uso

- Automatizacion de navegacion web: un agente recibe una tarea en lenguaje natural y un screenshot, y NodeSnap selecciona el elemento DOM a clicar; es adecuado porque resuelve el anidamiento jerarquico del DOM que hace fallar a los metodos por indice discreto.
- Rellenado de formularios: dado un formulario renderizado y campos del DOM, el modelo identifica el campo objetivo para cada valor; la fusion de texto DOM y geometria de caja permite distinguir campos visualmente similares.
- Testing end-to-end de interfaces: en pipelines de CI/CD, el modelo localiza botones y enlaces a partir de descripciones de tareas, reduciendo la fragilidad de selectores CSS fijos.
- Agentes de comercio electronico: seleccion de productos, filtros y botones de compra en paginas con DOM profundo; el prior de pointing evita seleccionar contenedores padre en lugar de la hoja objetivo.
- Asistentes de accesibilidad: traduccion de instrucciones en lenguaje natural a elementos interactivos concretos de la pagina para usuarios con dificultades motoras.
- Investigacion en GUI grounding: punto de partida reproducible con tres semillas y ablacion Lite para comparar formatos de representacion de candidatos DOM sobre Multimodal-Mind2Web.
- Automatizacion de tareas administrativas en portales: navegacion por menus y tablas con historial de acciones (`prev_actions`) para mantener coherencia en flujos multi-paso.

## Benchmarks y rendimiento

Resultados declarados por el autor en Multimodal-Mind2Web (precision de elemento en %, no verificados):

| Metodo | Parametros entrenables | Cross-Task (n=860) | Cross-Website (n=656) | Cross-Domain (n=2.879) |
|---|---:|---:|---:|---:|
| Set-of-mark (off-the-shelf) | 0 | 8,6% | 7,8% | 8,6% |
| Textual list (off-the-shelf) | 0 | 9,2% | 8,1% | 9,1% |
| Pointing + hit-testing (off-the-shelf) | 0 | 25,7% | 24,2% | 28,3% |
| NodeSnap-Lite (sin prior de pointing) | 3,2M | 31,9% | 22,6% | 27,9% |
| NodeSnap | 6,5M | 39,9% | 31,0% | 36,4% |

Resultados por semilla incluidos en el repositorio:

| Checkpoint | Val. (18 sitios) | Cross-Task | Cross-Website | Cross-Domain |
|---|---:|---:|---:|---:|
| `seeds/seed0.safetensors` (por defecto) | 34,3% | 39,9% | 29,6% | 35,8% |
| `seeds/seed1.safetensors` | 33,7% | 40,9% | 31,9% | 36,1% |
| `seeds/seed2.safetensors` | 33,3% | 38,8% | 31,7% | 37,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa unos 25 MB y el backbone Holo1.5-3B se descarga en tiempo de ejecucion, por lo que el requisito dominante es el del VLM de 3B.
- GPU recomendadas: no disponible; por el tamano del backbone (3B) es razonable esperar ejecucion en GPUs de consumo con cuantizacion, aunque el autor no publica requisitos concretos.
- Cabe en consumer GPU: no disponible (no se documenta).
- Opciones de despliegue: el repositorio proporciona `nodesnap.py` con la clase `NodeSnapSelector` (metodo `from_pretrained` y `predict`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Enfoque | Cross-Domain (Mind2Web) | Licencia |
|---|---:|---|---:|---|
| Set-of-mark (off-the-shelf sobre Holo1.5-3B) | 0 | Prompting con marcas visuales | 8,6% | segun backbone |
| Textual list (off-the-shelf sobre Holo1.5-3B) | 0 | Lista numerada de candidatos | 9,1% | segun backbone |
| Pointing + hit-testing (off-the-shelf sobre Holo1.5-3B) | 0 | Pointing y hit-testing | 28,3% | segun backbone |
| NodeSnap-Lite | 3,2M | Tokens de elemento sin prior de pointing | 27,9% | MIT |
| NodeSnap-Holo1.5-3B | 6,5M | Point-first, snap-second con tokens de elemento | 36,4% | MIT (adaptador) |

No se dispone de comparativas con otros adaptadores de grounding web de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena sobre Multimodal-Mind2Web y puede heredar sesgos de ese dataset.
- Riesgo de alucinacion: el modelo puntua candidatos DOM existentes, pero el pointing inicial puede predecir coordenadas fuera del elemento objetivo en paginas no vistas.
- Limitaciones de contexto o idioma: solo ingles; no se documenta longitud de contexto.
- Restricciones de licencia: el adaptador y el codigo son MIT, pero el backbone Hcompany/Holo1.5-3B se descarga aparte y queda sujeto a su propia licencia, que debe revisarse antes de uso comercial.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); la precision en Cross-Website (31,0%) es notablemente inferior a Cross-Task (39,9%), lo que indica degradacion en sitios no vistos.
- El repositorio solo distribuye los 6,5M de parametros del adaptador; el despliegue requiere descargar y cargar el backbone de 3B, con el coste de VRAM asociado.
- No se documentan requisitos de hardware, latencias ni integraciones con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/FixIA/NodeSnap-Holo1.5-3B
- Repositorio GitHub: https://github.com/FixIA-Open-Research/NodeSnap
- Modelo companion: https://huggingface.co/FixIA/NodeSnap-Qwen2.5-VL-3B
- Backbone: https://huggingface.co/Hcompany/Holo1.5-3B
- Dataset: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
