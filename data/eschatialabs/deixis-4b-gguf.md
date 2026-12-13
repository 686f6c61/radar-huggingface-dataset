# eschatialabs/Deixis-4B-GGUF

## Resumen

Deixis-4B-GGUF es la distribucion en formato GGUF del modelo multimodal Deixis-4B, desarrollado por Eschatia Labs. Se trata de un modelo de vision-lenguaje especializado en GUI grounding: recibe una captura de pantalla junto con una instruccion en lenguaje natural y devuelve una accion concreta sobre la interfaz, ya sea una coordenada de clic, una caja delimitadora, un arrastre o una respuesta explicita de "no encontrado". No es un modelo de proposito general, sino una herramienta de un solo proposito optimizada para agentes de automatizacion de escritorio y web.

El modelo cuenta con 4.205.751.296 parametros totales y se distribuye bajo licencia Apache-2.0. Soporta seis idiomas (ingles, turco, aleman, japones, coreano y chino simplificado) y esta disenado para ejecucion en dispositivo, con cuantizaciones que van desde 1,97 GB (Q2_K, descartada por el autor) hasta 8,42 GB (F16). La relevancia actual radica en que permite construir agentes de computer-use que corren en hardware consumer sin depender de APIs en la nube.

Esta publicacion concreta son los builds GGUF para llama.cpp, acompanados de un proyector de vision obligatorio (`mmproj-*.gguf`) y de una evaluacion cuantitativa sobre DeixisBench, un subconjunto fijo de 280 items. El autor documenta que la version F16 en llama.cpp queda a menos de 1 punto del baseline bf16 en Transformers en todas las metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); detalles del backbone no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (esta ultima descartada por el autor) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 (modelo de texto) |
| Formato de pesos | GGUF (llama.cpp); requiere proyector `mmproj-*.gguf` en F16 o Q8_0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada: la model card no describe el backbone, el numero de capas, el mecanismo de atencion ni el esquema de entrenamiento. Lo que si se documenta es el diseno de la tarea: el modelo recibe una imagen de GUI y un objetivo textual, y produce una salida JSON restringida a dos esquemas, un objeto con coordenadas `x` e `y` (clic) o un objeto con `not_found: true`. Esta restriccion de formato explica el 100 % de parseo correcto reportado en todas las cuantizaciones validas, incluida Q2_K en su limitado porcentaje.

El pipeline incluye un proyector de vision separado del modelo de texto, distribuido como archivo `mmproj` independiente. El autor especifica que todas las cuantizaciones necesitan ese proyector y que las puntuaciones publicadas se obtuvieron con el proyector F16; el Q8_0 es mas pequeno pero no fue evaluado de forma aislada. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Localizacion de elementos de interfaz: devuelve coordenadas de clic a partir de una captura de pantalla y una descripcion del objetivo.
- Prediccion de cajas delimitadoras para elementos de UI (evaluada con IoU50).
- Prediccion de acciones de arrastre (drag) sobre la interfaz.
- Deteccion de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento no esta visible, con una tasa de rechazo correcto del 75-80 % segun cuantizacion.
- Salida estructurada en JSON con dos esquemas validos, lo que facilita el consumo programatico.
- Soporte multilingue de instrucciones en ingles, turco, aleman, japones, coreano y chino simplificado.
- Integracion con llama.cpp mediante `llama-mtmd-cli` y `llama-server`, y con Ollama.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) cuando la parte `image_url` precede a la de texto.
- No se documentan capacidades de tool calling generico, razonamiento multi-paso ni generacion de texto libre; el modelo esta acotado a la tarea de grounding.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo identifica el boton o campo objetivo en una captura y devuelve las coordenadas para que un driver de entrada ejecute el clic, lo que permite construir agentes RPA sin selectores DOM ni APIs de accesibilidad.
- Automatizacion de navegador web: dado un objetivo como "el enlace de inicio de sesion", el modelo localiza el elemento en la captura y devuelve la caja o el punto de clic, integrable en pipelines de Playwright o Selenium como paso de vision.
- Pruebas de regresion de UI: verificacion automatica de que un elemento existe y esta en la posicion esperada comparando la caja predicha con la referencia, con la salida `not_found` como senal de fallo.
- Asistentes de accesibilidad: traduccion de instrucciones en lenguaje natural a coordenadas sobre la pantalla para usuarios con dificultades motoras, ejecutando el modelo en local.
- Automatizacion en dispositivo y edge: al caber en cuantizaciones de 2,57-3,09 GB, puede desplegarse en portatiles consumer y equipos sin GPU dedicada para tareas de grounding en tiempo real.
- Soporte multilingue de interfaces: el modelo acepta instrucciones en seis idiomas, lo que permite automatizar flujos sobre aplicaciones localizadas en japones, coreano o chino sin reentrenar.
- Extraccion de elementos en capturas para pipelines de documentacion: localizar y recortar componentes de UI a partir de descripciones textuales para generar guias o material de formacion.

## Benchmarks y rendimiento

Resultados sobre el subconjunto fijo de 280 items de DeixisBench (100 clic, 100 caja, 40 objetivo ausente, 40 arrastre). Valores en porcentaje salvo el tamano de archivo.

| Cuantizacion | Tamano modelo texto | Parse | Click | Box IoU50 | Drag | Ausente rechazado | Falsos rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 | 8,42 GB | 100,0 | 64,0 | 52,0 | 37,5 | 75,0 | 7,0 |
| Q8_0 | 4,48 GB | 100,0 | 64,0 | 51,0 | 40,0 | 75,0 | 8,0 |
| Q6_K | 3,46 GB | 100,0 | 62,0 | 52,0 | 37,5 | 75,0 | 8,0 |
| Q5_K_M | 3,09 GB | 100,0 | 64,0 | 51,0 | 40,0 | 80,0 | 7,0 |
| Q4_K_M | 2,74 GB | 100,0 | 62,0 | 49,0 | 32,5 | 77,5 | 9,0 |
| IQ4_XS | 2,57 GB | 100,0 | 61,0 | 49,0 | 37,5 | 77,5 | 10,0 |
| Q3_K_M | 2,30 GB | 100,0 | 58,0 | 48,0 | 27,5 | 67,5 | 5,0 |
| Q2_K | 1,97 GB | 2,5 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |

Baseline bf16 en Transformers: parse 100,0, click 65,0, box IoU50 52,0, drag 37,5, ausente rechazado 75,0, falsos rechazos 6,0. El resultado F16 en llama.cpp queda a menos de 1 punto del bf16 en todas las metricas. En Ollama, con la imagen en un mensaje separado y el prompt despues, el subconjunto de 280 items da click 61,0, box 52,0, drag 35,0 y ausente rechazado 77,5 en ambos endpoints, a menos de 3 puntos de la fila Q4_K_M de llama.cpp.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5-4 GB para Q4_K_M (2,74 GB de modelo de texto mas el proyector F16), y en torno a 9-10 GB para F16 (8,42 GB mas el proyector).
- El proyector de vision es obligatorio y suma memoria aparte del modelo de texto; el autor recomienda F16 para las puntuaciones publicadas y menciona un Q8_0 mas pequeno sin evaluar.
- Cabe en GPU consumer: Q4_K_M y IQ4_XS entran en tarjetas de 4-6 GB; Q8_0 y F16 requieren 6-12 GB. GPU de datacenter como A100 o H100 no son necesarias para este tamano.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (`mertkayacs/deixis-4b`, Q4_K_M) y endpoint compatible con OpenAI de llama-server.
- Advertencia de orden de entrada: en Ollama, dentro de un mismo mensaje el texto se coloca antes que la imagen y el modelo falla la mayoria de objetivos; hay que enviar la imagen en un mensaje propio y el prompt despues. En `/v1/chat/completions` la parte `image_url` debe preceder a la de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de GUI grounding en la informacion proporcionada para establecer una comparativa con cifras verificables. Se indica a continuacion lo que si es comparable dentro del propio repositorio:

| Modelo | Parametros | Contexto | Click | Box IoU50 | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Deixis-4B F16 (llama.cpp) | 4,2 B | no disponible | 64,0 | 52,0 | Apache-2.0 | GGUF |
| Deixis-4B Q4_K_M | 4,2 B | no disponible | 62,0 | 49,0 | Apache-2.0 | GGUF |
| Deixis-4B bf16 (Transformers) | 4,2 B | no disponible | 65,0 | 52,0 | Apache-2.0 | safetensors |

Comparativa con alternativas externas de la misma categoria: no disponible.

## Limitaciones y advertencias

- Q2_K esta descartada por el propio autor: el parseo cae al 2,5 % y todas las metricas de acierto a 0. No debe usarse en produccion.
- La tasa de acierto de clic ronda el 58-64 % segun cuantizacion, y el arrastre baja al 27,5-40 %; no es un modelo de precision alta y requiere verificacion o reintentos en flujos criticos.
- Los falsos rechazos se situan entre el 5 y el 10 %, es decir, el modelo declara `not_found` en objetivos que si estan presentes.
- Sensibilidad al orden de entrada: si el texto precede a la imagen, el rendimiento se desploma (en Deixis-0.8B, 1 de 40 aciertos frente a 19 de 40 con imagen primero). Es un caveat critico de integracion.
- El modelo esta acotado a la tarea de grounding; no se documentan capacidades de generacion de texto libre, razonamiento o tool calling generico.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni evaluacion de alucinacion fuera de la tarea.
- La licencia Apache-2.0 se aplica al modelo de texto segun la model card; conviene verificar los terminos del proyector de vision y de los pesos base antes de un uso comercial.
- Longitud de contexto no documentada, lo que impide planificar conversaciones multi-turno largas o capturas de muy alta resolucion sin prueba previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Sitio del proyecto: https://deixisai.com
- Codigo: https://github.com/EschatiaLabs/Deixis
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Coleccion de modelos: https://huggingface.co/collections/eschatialabs/deixis-6b179a00cb06ec3bde1181fc
- Modelo en Ollama: `mertkayacs/deixis-4b`
