# FixIA/NodeSnap-Qwen2.5-VL-3B

## Resumen

NodeSnap-Qwen2.5-VL-3B es un modulo de proyeccion de tokens de elemento y cabeza de puntuacion lineal de 6,5 millones de parametros (unos 25 MB) entrenado sobre el backbone congelado Qwen/Qwen2.5-VL-3B-Instruct para la tarea de web GUI grounding, es decir, seleccionar el elemento DOM correcto a partir de una captura de pantalla y una instruccion en lenguaje natural. Lo desarrolla FixIA (FixIA Open Research) y esta publicado en Hugging Face bajo licencia MIT.

El modelo aborda un problema concreto de los agentes web pequenos: los formatos habituales de candidatos DOM (overlays Set-of-mark y listas textuales numeradas) colapsan en modelos vision-lenguaje de 3B, con alrededor del 10% de precision de elemento en Multimodal-Mind2Web Cross-Domain, porque las respuestas con indice discreto fallan ante anidamiento jerarquico y tienden a seleccionar contenedores padre en lugar de la hoja objetivo. NodeSnap propone un paradigma "point-first, snap-second": primero el VLM predice un punto espacial sin restricciones sobre la captura limpia y despues cada candidato DOM se codifica en un unico token de elemento fusionado que el decodificador congelado lee en una sola pasada junto con la tarea, el historial de acciones y todos los candidatos, y una cabeza lineal entrenada puntua cada uno.

Es relevante ahora porque demuestra que con menos de 7 millones de parametros entrenables y un backbone de 3B congelado se supera claramente a las tecnicas de prompting off-the-shelf (39,1% frente a 13,4% en Cross-Task y 37,7% frente a 11,1% en Cross-Domain), lo que abarata el despliegue de agentes web en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de proyeccion de tokens de elemento + cabeza de puntuacion lineal sobre backbone Qwen2.5-VL-3B-Instruct congelado (VLM vision-lenguaje) |
| Parametros totales | 6.519.425 parametros entrenables (metadatos del Hub); el backbone Qwen2.5-VL-3B-Instruct se descarga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

NodeSnap mantiene completamente congelado el backbone Qwen2.5-VL-3B-Instruct y entrena unicamente un modulo de proyeccion y una cabeza lineal de puntuacion. Cada candidato DOM se codifica en un unico token de elemento fusionado que combina cuatro fuentes: pixeles visuales con area-pooling sobre la rejilla de parches del codificador visual congelado (2048 dimensiones), texto DOM (tag, role, label, text) con mean-pooling del decodificador de lenguaje congelado (2048 dimensiones), geometria de caja normalizada (8 a 128 dimensiones mediante MLP) y un prior espacial de apuntado relativo al punto predicho p (distancia normalizada, indicador de contencion, ranking de area entre cajas contenedoras y area relativa, de 4 a 64 dimensiones mediante MLP). El decodificador congelado lee la tarea, el historial de acciones y los N tokens de elemento en una sola pasada forward, y la cabeza lineal entrenada puntua todos los candidatos.

El entrenamiento se realizo sobre el dataset osunlp/Multimodal-Mind2Web. Se incluyen tres checkpoints por semilla (seed0, seed1, seed2) y una variante ablacion sin prior de apuntado denominada NodeSnap-Lite (3,2 millones de parametros entrenables). El checkpoint por defecto, model.safetensors, corresponde a Seed 0, seleccionado por mayor precision en validacion sobre 18 sitios web. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Grounding de elementos web (GUI grounding): selecciona el elemento DOM objetivo a partir de una captura de pantalla, una tarea en lenguaje natural y una lista de candidatos DOM con cajas, tags, roles, labels y texto.
- Prediccion de punto espacial (pointing): devuelve coordenadas (x, y) sobre la captura limpia antes de la puntuacion de candidatos.
- Puntuacion de candidatos: asigna probabilidades a cada elemento candidato mediante la cabeza lineal entrenada.
- Uso de historial de acciones: acepta prev_actions para condicionar la seleccion en tareas multi-paso.
- Agentes web multi-paso: disenado para bucles de agente donde cada paso requiere identificar el siguiente elemento a interactuar.
- Capacidades multilingues: limitadas al ingles.
- No se documentan capacidades de tool calling generico, generacion de codigo, matematicas, vision generalista ni modo de razonamiento extendido mas alla de lo que herede el backbone.

## Casos de uso

- Automatizacion de navegacion web en agentes: el modelo selecciona el siguiente elemento DOM a partir de la captura y la instruccion del usuario en cada paso del bucle, usando prev_actions para mantener coherencia multi-paso; es adecuado porque la puntuacion de tokens de elemento evita los errores de indice de los enfoques Set-of-mark y listas textuales.
- Rellenado de formularios y flujos transaccionales: dado un formulario renderizado y una tarea como "introducir el correo y enviar", el modelo identifica el campo o boton correcto entre los candidatos DOM, con precision superior a las tecnicas off-the-shelf en splits Cross-Task (39,1% frente a 13,4%).
- Testing end-to-end de interfaces: integrado en pipelines de QA, el modelo localiza botones y enlaces para ejecutar pruebas de regresion sobre aplicaciones web, reduciendo la dependencia de selectores CSS fragiles.
- Agentes de escritorio o aplicaciones web internas: al operar sobre capturas y DOM, puede adaptarse a herramientas con estructura jerarquica compleja donde los contenedores padre confunden a los modelos pequenos.
- Despliegue en entornos con presupuesto de GPU reducido: al entrenar solo 6,5 millones de parametros sobre un backbone de 3B congelado, el coste de almacenamiento del modulo es de unos 25 MB y el requisito de computo se limita a la inferencia del backbone.
- Investigacion en grounding web: la variante NodeSnap-Lite y los tres seeds permiten reproducir ablaciones sobre el prior de apuntado y la varianza entre semillas.
- Seleccion de elementos en tareas cross-website y cross-domain: con 32,4% y 37,7% de precision respectivamente, es util en escenarios donde el modelo debe generalizar a sitios y dominios no vistos durante el entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en Multimodal-Mind2Web (precision de elemento en %, medias de 3 semillas para NodeSnap):

| Metodo | Parametros entrenables | Cross-Task (n=860) | Cross-Website (n=656) | Cross-Domain (n=2.879) |
|---|---:|---:|---:|---:|
| Set-of-mark (off-the-shelf) | 0 | 9,4% | 6,4% | 8,2% |
| Textual list (off-the-shelf) | 0 | 13,4% | 10,5% | 11,1% |
| Pointing + hit-testing (off-the-shelf) | 0 | 30,6% | 30,2% | 33,3% |
| NodeSnap-Lite (sin prior de apuntado) | 3,2M | 32,2% | 25,2% | 28,5% |
| NodeSnap | 6,5M | 39,1% | 32,4% | 37,7% |

Desglose por seed incluido en el repositorio:

| Checkpoint | Val. (18 sitios) | Cross-Task | Cross-Website | Cross-Domain |
|---|---:|---:|---:|---:|
| seeds/seed0.safetensors (por defecto) | 37,0% | 40,7% | 32,5% | 39,2% |
| seeds/seed1.safetensors | 36,2% | 39,1% | 31,6% | 36,6% |
| seeds/seed2.safetensors | 36,4% | 37,7% | 33,2% | 37,1% |

Los valores de model-index declarados por el autor (39,1% Cross-Task, 32,4% Cross-Website, 37,7% Cross-Domain) coinciden con la media de las tres semillas. Todos los resultados estan marcados como no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modulo NodeSnap ocupa unos 25 MB (6,5M parametros) y el backbone Qwen2.5-VL-3B-Instruct se descarga aparte, por lo que el requisito dominante es el del backbone de 3B.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la documentacion; depende del backbone de 3B y de la cuantizacion elegida, no detallada.
- Opciones de despliegue: el repositorio proporciona nodesnap.py con la clase NodeSnapSelector.from_pretrained; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor destaca que el decodificador congelado lee todos los tokens de elemento en una sola pasada forward.

## Comparativa con modelos similares

| Modelo / metodo | Parametros entrenables | Enfoque | Cross-Task | Cross-Website | Cross-Domain | Licencia |
|---|---:|---|---:|---:|---:|---|
| NodeSnap-Qwen2.5-VL-3B | 6,5M | Point-first + tokens de elemento | 39,1% | 32,4% | 37,7% | MIT |
| NodeSnap-Lite | 3,2M | Sin prior de apuntado | 32,2% | 25,2% | 28,5% | MIT |
| Pointing + hit-testing (off-the-shelf) | 0 | Apuntado directo del VLM | 30,6% | 30,2% | 33,3% | Depende del backbone |
| Textual list (off-the-shelf) | 0 | Lista numerada de candidatos | 13,4% | 10,5% | 11,1% | Depende del backbone |
| Set-of-mark (off-the-shelf) | 0 | Overlays visuales numerados | 9,4% | 6,4% | 8,2% | Depende del backbone |

No se dispone de comparativas con otros modelos de grounding web de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Precision absoluta moderada: el mejor resultado es 39,1% en Cross-Task y 32,4% en Cross-Website, insuficiente para automatizacion sin supervision en produccion.
- Solo ingles: el modelo esta etiquetado unicamente para en, por lo que las instrucciones en otros idiomas no estan soportadas oficialmente.
- Dependencia del backbone: el modulo no es autonomo; requiere descargar Qwen2.5-VL-3B-Instruct y su licencia y condiciones aplican al backbone.
- Resultados no verificados: las metricas del model-index estan marcadas como verified: false y proceden del autor.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre Multimodal-Mind2Web puede heredar sesgos de ese dataset en cuanto a tipos de sitios y estructuras DOM.
- Riesgo de alucinacion: al predecir un punto espacial sin restricciones, el modelo puede apuntar a regiones sin candidato asociado; la seleccion final depende de la lista de candidatos proporcionada.
- Restricciones de licencia: los pesos de NodeSnap y el codigo del repositorio son MIT, lo que permite uso comercial; el backbone congelado se rige por su propia licencia.
- Caveat de produccion: el rendimiento depende de la calidad de los candidatos DOM extraidos y de la resolucion de la captura; no se documentan pruebas de robustez ante cambios de viewport o escalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FixIA/NodeSnap-Qwen2.5-VL-3B
- Repositorio de codigo: https://github.com/FixIA-Open-Research/NodeSnap
- Modelo companero: https://huggingface.co/FixIA/NodeSnap-Holo1.5-3B
- Backbone: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
