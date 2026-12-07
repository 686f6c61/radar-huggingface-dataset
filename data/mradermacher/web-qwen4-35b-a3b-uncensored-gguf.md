# mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-GGUF es la cuantizacion en formato GGUF realizada por mradermacher del modelo Web-Qwen4-35B-A3B-Uncensored, un derivado "abliterated" (sin censura) del modelo Qwen4-35B-A3B de arquitectura MoE, especializado en desarrollo web frontend, Three.js, WebGL y diseno de interfaces. El modelo base fue publicado por el usuario master-is-six y esta pensado para tareas de generacion de codigo web, maquetacion y razonamiento estetico sobre UI/UX.

La relevancia de esta publicacion radica en que ofrece los pesos en formato GGUF con multiples niveles de cuantizacion estatica (desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS), lo que permite ejecutar un modelo de gran tamano en hardware de consumo mediante llama.cpp u Ollama. Incluye ademas ficheros mmproj para el proyector multimodal, lo que indica soporte de entrada de imagenes.

El modelo declara 55.518.065.792 parametros totales en safetensors, aunque la nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros y unos 3 mil millones activos por token. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del modelo; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (safetensors del modelo base) |
| Parametros activos | aproximadamente 3B segun la nomenclatura "35B-A3B"; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), tal como indican los tags `moe`, `qwen4_moe` y `qwen4-35b-a3b`. La nomenclatura "35B-A3B" apunta a aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, aunque el conteo real de safetensors del modelo base asciende a 55.518.065.792 parametros, una discrepancia que la informacion disponible no permite resolver. El modelo incluye componentes multimodales, dado que se distribuyen ficheros mmproj para el proyector de vision.

La variante "Uncensored" fue sometida a un proceso de "abliteration", una tecnica de modificacion de pesos orientada a eliminar los mecanismos de rechazo aprendidos durante el alineamiento (RLHF/DPO). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento o abliteration. Tampoco hay datos publicados sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo frontend: HTML, CSS, JavaScript y frameworks de interfaz, segun los tags del modelo.
- Programacion grafica: Three.js y WebGL para escenas 3D y visualizaciones interactivas.
- Razonamiento sobre diseno UI/UX y evaluacion estetica de interfaces.
- Capacidades multimodales: la presencia de ficheros mmproj indica soporte de entrada de imagenes (detalles no disponibles).
- Generacion de texto conversacional multi-turno.
- Modelo "uncensored": no aplica rechazos de contenido por alineamiento, lo que amplia el rango de respuestas generadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas: ingles y chino principalmente.

## Casos de uso

- Generacion de maquetacion web: el modelo puede producir estructuras HTML y CSS completas para prototipos de paginas, aprovechando su especializacion declarada en desarrollo web frontend.
- Creacion de escenas 3D interactivas: con soporte declarado de Three.js y WebGL, resulta adecuado para generar codigo de visualizaciones 3D, configuradores de producto o experiencias inmersivas en navegador.
- Asistente de diseno de interfaces: puede proponer y justificar decisiones de UI/UX y evaluar la estetica de un diseno descrito o, si se usa el proyector multimodal, de una captura de pantalla.
- Generacion de codigo en pipelines de desarrollo: al distribuirse en GGUF, puede integrarse en entornos locales de desarrollo o servidores de CI para autocompletar o revisar fragmentos de codigo web.
- Prototipado rapido de aplicaciones web: util para generar esqueletos de aplicaciones con componentes interactivos en pocas iteraciones, reduciendo el tiempo de arranque de un proyecto.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar el modelo con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, util para equipos que necesitan privacidad de codigo.
- Investigacion sobre modelos sin censura: la variante abliterated sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en tareas creativas o de analisis de contenido sensible, con las precauciones oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia orientativa, un modelo de ~55B parametros en Q4_K_M ocupa del orden de 30-35 GB, y en Q8_0 supera los 55 GB, aunque estas cifras no estan confirmadas para este modelo concreto.
- Cuantizaciones pequenas (Q2_K, Q3_K_S): podrian caber en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) si el reparto de capas en CPU lo permite.
- Cuantizaciones medias (Q4_K_M, IQ4_XS): recomendables GPUs de 24-48 GB o configuraciones hibridas GPU+CPU.
- Cuantizaciones altas (Q6_K, Q8_0, F16): requieren GPUs profesionales tipo A100 80 GB, H100 o multiples GPUs.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si el soporte de la arquitectura esta disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria con los que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- Al ser una variante "uncensored"/abliterated, el modelo puede generar contenido que otros modelos alineados rechazarian; requiere supervision y filtros adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no esta especificada, lo que impide planificar cargas de contexto largo con garantias.
- Discrepancia entre el conteo de parametros de safetensors (55.518.065.792) y la nomenclatura "35B-A3B"; conviene verificar la configuracion real antes de dimensionar infraestructura.
- Las cuantizaciones son estaticas; el autor indica que no hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion, lo que puede afectar a la calidad en niveles bajos.
- Aunque la licencia es Apache 2.0, el uso comercial del contenido generado debe revisarse conforme a la legislacion aplicable y a las politicas internas de cada organizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Web-Qwen4-35B-A3B-Uncensored-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
