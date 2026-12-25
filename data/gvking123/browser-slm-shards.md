# gvking123/browser-slm-shards

## Resumen

`gvking123/browser-slm-shards` es un repositorio de pesos en un formato propietario (`.slmshard`) pensado para ejecutar modelos de pequeno tamano directamente en el navegador mediante WebGPU y WebAssembly. Lo publica el usuario `gvking123` y deriva de `Qwen/Qwen3-0.6B`, el modelo de 0,6 mil millones de parametros de la familia Qwen3, bajo licencia Apache-2.0.

El repositorio agrupa varias variantes: los pesos originales de Qwen3-0.6B cuantizados a 4 bits, dos versiones ajustadas (fine-tuning) para una tarea sintetica de guiado de interfaz de usuario (guia UI) en 8 y 4 bits, y una variante `guide-app` que conserva solo las primeras 20 de 28 capas del modelo y se ha ajustado para senalar el siguiente control de una aplicacion. Incluye tambien un formato de carga en streaming (`guide-app-t.q4b32.slrc` y `.rows`) que permite empezar a ejecutar capas mientras el archivo se descarga.

Su relevancia radica en que explora una via poco comun: inferencia local en el navegador con modelos sub-1000 millones de parametros y un formato propio optimizado para carga progresiva de palabras y capas. Los datos de uso son minimos (0 descargas y 0 likes en el momento de la consulta) y el autor lo declara explicitamente como archivos de investigacion cuyo formato puede cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3-0.6B (no disponible detalle adicional de la arquitectura interna) |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B); variante `guide-app` truncada a 20 de 28 capas |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base, no especificada aqui) |
| Tipos de cuantizacion | 4 bits por bloque de 32 (`q4b32`) y 8 bits por fila (`q8row`), en formato `.slmshard` propietario |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.slmshard` (formato propietario); `.slrc` y `.rows` para carga en streaming |

## Arquitectura y entrenamiento

Los pesos base corresponden a Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. El repositorio no documenta cambios en la arquitectura del modelo base para las variantes `qwen3-0.6b.q4b32.slmshard` ni `guide-0.6b`: la model card indica que los pesos de 4 bits son "unchanged otherwise", es decir, solo cuantizados. La variante `guide-app` si modifica la profundidad, conservando las primeras 20 de 28 capas del modelo original.

El ajuste fino se realizo sobre tareas sinteticas de guia: `guide-0.6b` se entreno para una tarea de guiado de interfaz de usuario sintetica, y `guide-app` para indicar el siguiente control dentro de una aplicacion. Los datos de practica de `guide-app` fueron generados por IBM Granite 4.2 3B (Apache-2.0) y adaptados de dos conjuntos creados por personas: CLINC150 (Larson et al. 2019, CC BY 3.0) y BANKING77 (Casanueva et al. 2020, CC BY 4.0). No se detallan el numero de tokens de entrenamiento, la composicion completa de los datos ni si se aplicaron tecnicas de RLHF o DPO.

El formato `.slmshard` y sus variantes `.slrc`/`.rows` constituyen la innovacion principal: la version `-t` codifica los pesos sin perdida con la tabla de palabras al final, de modo que las capas pueden ejecutarse mientras el archivo se descarga, y `.rows` aporta las filas de la tabla de palabras necesarias en primer lugar. Esto reduce el tiempo hasta el primer token en entornos web con descarga progresiva.

## Capacidades

- Generacion de texto autoregresiva basada en Qwen3-0.6B, en su variante cuantizada a 4 bits.
- Ajuste especifico para guiado de interfaz de usuario (`guide-0.6b`) en tareas sinteticas de sintesis de texto orientado a UI.
- Prediccion del siguiente control de aplicacion (`guide-app`), orientada a navegacion asistida o automatizacion de interfaz.
- Ejecucion en navegador mediante WebGPU y WebAssembly, sin servidor de inferencia dedicado.
- Carga progresiva de pesos (streaming) con `.slrc` y `.rows` para arranque mas rapido.
- Capacidad de tool calling, agentes, vision, audio o modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de guia paso a paso en aplicaciones web: `guide-app` puede senalar el siguiente control relevante en funcion del contexto de la pantalla, lo que permite construir tutoriales interactivos o asistentes de onboarding sin enviar datos a un servidor.
- Automatizacion de tests de interfaz asistida por modelo: el modelo sugiere el siguiente elemento a pulsar, util para agentes de prueba que generan secuencias de interaccion en entornos donde no se dispone de acceso completo al DOM.
- Chatbot de atencion al cliente en navegador: Qwen3-0.6B cuantizado a 4 bits se puede cargar en cliente y gestionar conversaciones sencillas de dominio acotado sin coste de servidor, aprovechando los conjuntos de practica tomados de CLINC150 y BANKING77.
- Clasificacion y enrutado de intenciones en front-end: `guide-0.6b` ajustado sobre tareas sinteticas puede clasificar peticiones de usuario en categorias de UI (por ejemplo, comandos de navegacion) antes de decidir si se requiere una llamada al backend.
- Prototipado de investigacion sobre cuantizacion y formatos de streaming: el repositorio sirve como banco de pruebas para evaluar `q4b32` frente a `q8row` y para medir el ahorro de latencia inicial que aporta el formato `.slrc` con carga por capas.
- Asistente offline en aplicaciones web progresivas: al ejecutarse en WebGPU/WASM, el modelo puede funcionar sin conexion una vez descargados los pesos, adecuado para herramientas de productividad con requisitos de privacidad.
- Evaluacion de guiado de interfaz con datos reales: `guide-app` permite investigar el ajuste de modelos de 0,6B en tareas de senalizacion de controles usando datos derivados de CLINC150 y BANKING77.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,9 GB en total, pero cada archivo individual es menor. Para la variante de 4 bits de Qwen3-0.6B (`qwen3-0.6b.q4b32.slmshard`), el peso cuantizado de 0,6B a 4 bits se situa aproximadamente en 300-400 MB, mas la memoria de estado y el overhead del runtime WebGPU; no se publican cifras exactas en la model card.
- GPU recomendadas: no especificadas. Al ejecutarse en WebGPU, depende de las GPU compatibles con el navegador (integrated o discretas con WebGPU habilitado). No hay recomendaciones explicitas de A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente si, al ser un modelo de 0,6B con cuantizacion de 4 bits, pero no hay datos de hardware confirmados por el autor.
- Opciones de despliegue: runtime propio del autor basado en WebGPU + WebAssembly; no disponible soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `gvking123/browser-slm-shards` | 0,6B (variante `guide-app` con 20/28 capas) | No disponible | Apache-2.0 | `.slmshard`, `.slrc`, `.rows` | Hugging Face, 0 descargas |
| `Qwen/Qwen3-0.6B` (base) | 0,6B | No disponible en esta ficha | Apache-2.0 | safetensors y cuantizaciones estandar | Ampliamente disponible en Hugging Face |
| IBM Granite 4.2 3B | 3B | No disponible en esta ficha | Apache-2.0 | No disponible | Disponible; se uso para generar los datos de practica |
| Otros SLM para navegador (formato propio) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento del modelo cuantizado a 4 bits no se ha medido ni documentado; la degradacion frente a los pesos originales de Qwen3-0.6B es desconocida.
- No hay informacion sobre sesgos del ajuste fino en las tareas sinteticas de guia; los datos de practica derivan de conjuntos de intenciones de dominio acotado (CLINC150, BANKING77) y sinteticos de Granite 4.2 3B.
- Riesgo de alucinacion inherente a un modelo de 0,6B; ademas, la tarea de senalar controles de interfaz puede fallar en aplicaciones complejas o no vistas durante el ajuste.
- La variante `guide-app` usa solo 20 de 28 capas, por lo que su capacidad de representacion queda reducida respecto al modelo base.
- La model card declara explicitamente que son "research files" y que el formato puede cambiar, lo que desaconseja su uso directo en produccion sin versionado.
- Licencia Apache-2.0 permite uso comercial, pero los datos de practica requieren el cumplimiento de CC BY 3.0 (CLINC150) y CC BY 4.0 (BANKING77), con atribucion correspondiente.
- No se declaran idiomas soportados, polemicas de seguridad ni evaluaciones de sesgo.
- La ejecucion en WebGPU depende del navegador y del soporte de la GPU; no hay garantias de latencia para usuarios finales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gvking123/browser-slm-shards
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- CLINC150 (Larson et al. 2019): https://github.com/clinc/oos-eval
- BANKING77 (Casanueva et al. 2020): https://github.com/PolyAI-LDN/task-specific-datasets
- Paper de CLINC150 (Larson et al. 2019): no disponible en la informacion proporcionada
- Paper de BANKING77 (Casanueva et al. 2020): no disponible en la informacion proporcionada
