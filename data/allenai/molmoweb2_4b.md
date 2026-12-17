# allenai/molmoweb2_4B

## Resumen

MolmoWeb2-4B es un agente web multimodal desarrollado por el Allen Institute for AI (Ai2) en colaboracion con la Universidad de Washington y la Universidad Carnegie Mellon. Se trata de un modelo especializado que, dada una instruccion en lenguaje natural, observa una captura de pantalla de la pagina web actual y emite la siguiente accion del navegador (click, escribir, hacer scroll, visitar una URL, etc.) como una llamada a herramienta, repitiendo el ciclo hasta completar la tarea.

El modelo parte de Qwen3.5-4B y se ha afinado mediante SFT sobre trayectorias de navegacion destiladas y, posteriormente, aprendizaje por refuerzo online (GRPO) sobre sitios web en vivo. Con 4.539.265.536 parametros y secuencias de entrenamiento de hasta 16.384 tokens, forma parte de una familia de cuatro tamanos (2B, 4B, 9B y 27B) publicada bajo licencia Apache 2.0 junto con datos, pipeline de generacion, codigo de entrenamiento e informe tecnico.

Su relevancia radica en que, segun el autor, supera a todos los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y se situa a la par de modelos mucho mayores como GLM 5.3 Flash (aproximadamente 12 veces su tamano) y GPT-5.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), afinado desde Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 16.384 tokens; longitud maxima de contexto en inferencia no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

MolmoWeb2-4B es un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5-4B. Su entrada consiste en una instruccion de tarea en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones pasadas mas recientes; su salida es la traza de razonamiento del modelo y la siguiente accion del navegador (click, scroll, type, visitar URL, etc.), expresada en el formato estandar de llamada a herramienta de Qwen.

El entrenamiento se realiza en dos fases: primero un ajuste supervisado (SFT) sobre trayectorias de navegacion web destiladas, y despues aprendizaje por refuerzo online con GRPO sobre sitios web en vivo. Los checkpoints intermedios de ambas fases (stage1 y stage2) se publican para reproducibilidad, aunque el modelo recomendado para uso como agente es el final tras RL. Los datos de entrenamiento provienen de los conjuntos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, tambien liberados por Ai2.

## Capacidades

- Generacion de acciones de navegador a partir de capturas de pantalla: click, escritura, scroll, visita de URL y otras acciones web.
- Soporte de tool calling / function calling en el formato estandar de Qwen, compatible con endpoints OpenAI-compatible.
- Razonamiento multi-paso orientado a agentes: procesa las 30 acciones previas para mantener coherencia en tareas de varios pasos.
- Comprension visual de la pagina (VQA) y grounding de elementos de la interfaz.
- Traza de razonamiento (etiquetas think) antes de emitir cada accion.
- Capacidad conversacional dentro del bucle del agente.
- Multilingue: solo ingles.

## Casos de uso

- Automatizacion de tareas web repetitivas: el agente recibe una instruccion como "rellena el formulario de contacto con estos datos" y ejecuta click y escritura sobre la captura de pantalla hasta completarla, aprovechando su ventana de contexto de hasta 16.384 tokens para mantener el historial de acciones.
- Testing end-to-end de aplicaciones web: se integra en pipelines de CI/CD como agente que navega por la interfaz, verifica flujos de usuario y detecta regresiones visuales o funcionales emitiendo acciones reales sobre el navegador.
- Extraccion de informacion de portales: el modelo puede navegar por sitios con paginacion y menus dinamicos, haciendo scroll y click, para localizar y recopilar datos que no estan accesibles mediante scraping estatico.
- Asistentes de compra y comparacion de productos: dado un objetivo en lenguaje natural, el agente visita tiendas, busca articulos y compara fichas, usando su comprension visual de la pagina para interpretar precios y botones.
- Rellenado de formularios administrativos: el modelo interpreta capturas de formularios web y emite las acciones de escritura y seleccion necesarias, util en procesos internos con interfaces legacy.
- Investigacion sobre agentes web: al liberarse datos, pipeline y codigo junto con los checkpoints de cada fase (SFT y RL), sirve como base reproducible para estudiar entrenamiento con refuerzo en entornos web reales.
- Automatizacion de tareas en intranets y back-offices: con un harness de navegador adecuado, puede operar sobre paneles internos donde no existe API, emitiendo las acciones paso a paso.

## Benchmarks y rendimiento

La model card indica que MolmoWeb2 supera a todos los agentes web open-weight de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que se situa a la par de GLM 5.3 Flash (aproximadamente 12 veces su tamano) y de GPT-5.4. Sin embargo, no se han publicado en la informacion disponible las cifras numericas concretas por benchmark ni la tabla comparativa detallada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, un modelo de 4B en safetensors en precision completa ronda los 9 GB de pesos (el repositorio ocupa 9,1 GB), y en cuantizacion de 8 o 4 bits se reduce aproximadamente a la mitad y a un cuarto respectivamente.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no disponible de forma explicita; por tamano, un modelo de 4B es candidato a ejecutarse en GPU consumer de gama alta con cuantizacion, pero no se confirma en la informacion.
- Opciones de despliegue: vLLM y SGLang mediante endpoint OpenAI-compatible con el parser de tool calling de Qwen; la libreria indicada en el Hub es transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-4B | 4B | Hasta 16.384 tokens en entrenamiento | Supera a agentes web open-weight de tamano similar; a la par de GLM 5.3 Flash y GPT-5.4 segun el autor | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-2B | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-9B | 9B | No disponible | No disponible | Apache 2.0 | Hugging Face (allenai) |
| MolmoWeb2-27B | 27B | No disponible | No disponible | Apache 2.0 | Hugging Face (allenai) |
| GLM 5.3 Flash | Aproximadamente 12 veces mayor | No disponible | Comparable segun el autor | No disponible | No disponible |
| GPT-5.4 | No disponible | No disponible | Comparable segun el autor | Propietaria | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se detalla en la model card; como agente que actua sobre paginas reales, las acciones erroneas pueden tener efectos sobre sitios en vivo.
- Limitaciones de idioma: el modelo solo soporta ingles.
- Restricciones de licencia: Apache 2.0, pero el autor indica que esta destinado a investigacion y uso educativo conforme a las Responsible Use Guidelines de Ai2; conviene revisar esas directrices antes de uso comercial.
- Caveats para produccion: requiere un harness de navegador que proporcione las capturas de pantalla y ejecute las acciones; las etapas stage1 y stage2 se publican para investigacion y reproducibilidad, y el uso como agente debe hacerse con el modelo final tras RL.
- Dependencia de la captura de pantalla: el modelo procesa una unica imagen del estado actual mas las 30 acciones previas, por lo que su comportamiento depende de la calidad y actualizacion de las capturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/molmoweb2_4B
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Coleccion de modelos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos MolmoWeb2: https://huggingface.co/collections/allenai/molmoweb2-data
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoints de la familia: https://huggingface.co/allenai/molmoweb2_2B, https://huggingface.co/allenai/molmoweb2_9B, https://huggingface.co/allenai/molmoweb2_27B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
