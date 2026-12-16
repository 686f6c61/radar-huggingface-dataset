# FixIA/NodeSnap-Holo1.5-3B

## Resumen

NodeSnap-Holo1.5-3B es un modulo de proyeccion y puntuacion de 6,5 millones de parametros entrenado sobre el backbone congelado Hcompany/Holo1.5-3B para tareas de web GUI grounding, es decir, localizar el elemento de una pagina web que corresponde a una instruccion en lenguaje natural. Lo desarrolla FixIA (Open Research) y se publica bajo licencia MIT. El modelo no es un VLM completo desde cero: es un adaptador ligero (6,5M parametros, ~25 MB) que transforma candidatos del DOM en "element tokens" y los puntua mediante una cabeza lineal entrenada.

El enfoque es "point-first, snap-second": primero el VLM congelado predice una coordenada espacial sin restricciones sobre la captura de pantalla; despues, cada candidato del DOM se codifica en un unico element token que fusiona pixeles del area de la caja (2048-D del vision encoder), texto del DOM (2048-D del decoder), geometria normalizada de la caja (8 a 128-D via MLP) y un prior espacial relativo al punto predicho (4 a 64-D via MLP). El decoder congelado lee tarea, historial de acciones y todos los element tokens en un unico forward pass, y una cabeza lineal puntua cada candidato.

Su relevancia reside en que los formatos clasicos de candidatos DOM (Set-of-mark y listas textuales numeradas) colapsan en VLMs de 3B (~8-9% de element accuracy en Cross-Domain de Multimodal-Mind2Web), mientras que NodeSnap alcanza 36,4% en Cross-Domain, 39,9% en Cross-Task y 31,0% en Cross-Website con solo 6,5M de parametros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyeccion y puntuacion (element tokens) sobre backbone VLM congelado Hcompany/Holo1.5-3B |
| Parametros totales | 6.519.425 parametros entrenables (metadatos del Hub); backbone congelado aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

NodeSnap se construye sobre un backbone VLM completamente congelado (Hcompany/Holo1.5-3B). El modulo entrenable tiene dos componentes: (1) una proyeccion que convierte cada candidato DOM en un element token fusionando features visuales area-pooled del patch grid del vision encoder (2048-D), features textuales mean-pooled del decoder de lenguaje (2048-D), geometria normalizada de la caja (8 a 128-D via MLP) y un prior de pointing espacial relativo al punto predicho que incluye distancia normalizada, indicador de contencion, ranking de area entre cajas contenedoras y area relativa (4 a 64-D via MLP); y (2) una cabeza lineal de scoring que puntua todos los candidatos tras un unico forward pass del decoder congelado sobre tarea, historial de acciones y todos los element tokens.

El entrenamiento se realiza sobre el dataset osunlp/Multimodal-Mind2Web. Se publican tres checkpoints por semilla (seed 0, 1 y 2) y una variante ablativa NodeSnap-Lite (3,2M parametros entrenables, sin pointing prior). El checkpoint por defecto (`model.safetensors`) corresponde a Seed 0, seleccionado por mayor accuracy en validacion sobre 18 sitios web (34,3%). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Web GUI grounding: localizacion del elemento DOM que corresponde a una instruccion en lenguaje natural a partir de una captura de pantalla y una lista de candidatos con cajas y metadatos.
- Prediccion de coordenadas espaciales (pointing) sobre la captura, independiente de los candidatos.
- Puntuacion de candidatos DOM mediante element tokens con probabilidades por candidato.
- Uso de historial de acciones previas (`prev_actions`) para desambiguar el siguiente paso en una tarea multi-paso.
- Integracion con el backbone Holo1.5-3B como VLM vision-language de proposito general subyacente.
- Capacidad de ejecutarse en un unico forward pass sobre todos los candidatos, lo que facilita el despliegue en agentes web.
- No se documentan capacidades de tool calling, function calling, vision general fuera del grounding, audio, thinking mode ni multilingues mas alla del ingles.

## Casos de uso

- Agentes web autonomos: el modelo selecciona el elemento DOM objetivo en cada paso de una tarea de navegacion (por ejemplo, "abrir los posts mas votados de todos los tiempos en Reddit"), usando el historial de acciones para mantener coherencia multi-paso.
- Automatizacion de pruebas end-to-end de interfaces: dado un flujo descrito en lenguaje natural, NodeSnap identifica el boton o campo correcto sobre la captura y los candidatos extraidos del DOM, reduciendo selectores fragiles basados en XPath.
- RPA de back-office: localizacion de controles en aplicaciones web internas donde los selectores cambian con frecuencia y el DOM es jerarquico y anidado.
- Asistentes de accesibilidad: traduccion de instrucciones en lenguaje natural a elementos concretos de la pagina para usuarios con dificultades motoras o visuales.
- Extraccion estructurada de informacion: seleccion de la caja o campo correcto en formularios y tablas antes de aplicar scraping o rellenado automatico.
- Investigacion en grounding multimodal: linea base reproducible y ligera (6,5M parametros entrenables) para comparar formatos de candidatos DOM (Set-of-mark, listas textuales, pointing + hit-testing) sobre Multimodal-Mind2Web.
- Evaluacion de modelos VLM pequenos: permite medir la calidad de un backbone de 3B en tareas de GUI grounding sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Multimodal-Mind2Web (element accuracy, %):

| Metodo | Parametros entrenables | Cross-Task (n=860) | Cross-Website (n=656) | Cross-Domain (n=2.879) |
|---|---:|---:|---:|---:|
| Set-of-mark (off-the-shelf) | 0 | 8,6 | 7,8 | 8,6 |
| Lista textual (off-the-shelf) | 0 | 9,2 | 8,1 | 9,1 |
| Pointing + hit-testing (off-the-shelf) | 0 | 25,7 | 24,2 | 28,3 |
| NodeSnap-Lite (sin pointing prior) | 3,2M | 31,9 | 22,6 | 27,9 |
| NodeSnap | 6,5M | 39,9 | 31,0 | 36,4 |

Resultados por semilla publicados en el repositorio:

| Checkpoint | Val. (18 sitios) | Cross-Task | Cross-Website | Cross-Domain |
|---|---:|---:|---:|---:|
| seeds/seed0.safetensors (por defecto) | 34,3 | 39,9 | 29,6 | 35,8 |
| seeds/seed1.safetensors | 33,7 | 40,9 | 31,9 | 36,1 |
| seeds/seed2.safetensors | 33,3 | 38,8 | 31,7 | 37,2 |

Nota: los valores de la model card para Cross-Website y Cross-Domain en NodeSnap son medias de 3 semillas (31,0 y 36,4), mientras que las filas por semilla muestran los valores individuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modulo NodeSnap ocupa ~25 MB en safetensors y el backbone Holo1.5-3B congelado debe cargarse en memoria (tamano de pesos del backbone no disponible en la informacion proporcionada).
- GPU recomendadas: no disponible; por tamano del backbone (3B) cabe en GPUs de consumo con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de 3B del backbone, aunque no se confirma con datos del autor.
- Opciones de despliegue: carga via `NodeSnapSelector.from_pretrained` del modulo `nodesnap.py` del repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | Rendimiento (Cross-Domain Mind2Web) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| NodeSnap-Holo1.5-3B | 6,5M (backbone 3B congelado) | No disponible | 36,4% | MIT | Hugging Face + GitHub |
| NodeSnap-Qwen2.5-VL-3B | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo companero) |
| Set-of-mark off-the-shelf (sobre Holo1.5-3B) | 0 | No disponible | 8,6% | No disponible | Referencia interna |
| Pointing + hit-testing off-the-shelf (sobre Holo1.5-3B) | 0 | No disponible | 28,3% | No disponible | Referencia interna |

El modelo companero NodeSnap-Qwen2.5-VL-3B aplica el mismo enfoque sobre el backbone Qwen2.5-VL-3B, pero no se aportan sus resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado unicamente en ingles (`language: en`); el rendimiento en otros idiomas no esta evaluado.
- El modelo es un adaptador de grounding sobre un backbone congelado: no genera texto libre ni resuelve tareas fuera de la seleccion de elementos DOM.
- Depende de la calidad de los candidatos DOM proporcionados; si el elemento objetivo no esta en la lista, no puede seleccionarlo.
- Accuracy absoluta moderada (31-40% segun split): insuficiente como unico mecanismo de control en produccion sin supervision, reintentos o validacion posterior.
- Riesgo de seleccionar contenedores padre en lugar de hojas cuando el DOM tiene anidamiento profundo, aunque el pointing prior reduce este fallo respecto a Set-of-mark.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- Requiere cargar el backbone Holo1.5-3B completo, con los requisitos de VRAM y licencia que apliquen a ese modelo base.
- No se documentan sesgos especificos, pero al entrenarse sobre Multimodal-Mind2Web hereda los sesgos de dominio de ese dataset (sitios web mayoritariamente en ingles).
- Licencia MIT para los pesos y codigo de NodeSnap; el uso comercial del backbone Holo1.5-3B debe verificarse en su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FixIA/NodeSnap-Holo1.5-3B
- Repositorio GitHub: https://github.com/FixIA-Open-Research/NodeSnap
- Demo Space: https://huggingface.co/spaces/FixIA/NodeSnap-Demo
- Modelo companero: https://huggingface.co/FixIA/NodeSnap-Qwen2.5-VL-3B
- Backbone base: https://huggingface.co/Hcompany/Holo1.5-3B
- Dataset: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
