# luxfi/zen-designer-235b-a22b-instruct

## Resumen

Zen Designer 235B-A22B Instruct es un modelo multimodal de vision-lenguaje especializado en generacion de diseno, sintesis de interfaces (UI/layout), critica visual y OCR, desarrollado por Zen LM en colaboracion con Hanzo AI, Inc. y Zoo Labs Foundation. El checkpoint se distribuye bajo licencia Apache-2.0 y esta etiquetado con el pipeline `visual-question-answering`, por lo que su entrada natural es una imagen (o texto e imagen combinados) y su salida es texto en formato instruct.

El nombre indica una arquitectura de mezcla de expertos (MoE) con 235B parametros totales y 22B parametros activos, aunque la model card disponible no detalla la configuracion interna de expertos ni el mecanismo de vision. El repositorio ocupa 471,3 GB en el Hub y los metadatos registran 235.670.022.896 parametros totales. Su relevancia actual reside en que ofrece una alternativa abierta y de licencia permisiva para tareas de diseno asistido por IA multimodal, un nicho dominado por modelos propietarios, y en que se publica junto a variantes complementarias (Thinking y GGUF) para distintos entornos de despliegue.

Los idiomas declarados son ingles y chino, y el modelo se distribuye en formato `safetensors` compatible con `transformers`. No se han publicado resultados numericos de benchmarks ni especificaciones detalladas de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal de vision-lenguaje (detalle de configuracion no disponible) |
| Parametros totales | 235.670.022.896 (~235B) |
| Parametros activos | ~22B (segun la nomenclatura A22B del nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variante publicada aparte); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 471,3 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La informacion disponible solo indica que se trata de un modelo multimodal de tipo MoE con 235B parametros totales, ~22B activos y un codificador de vision capaz de recibir imagenes (pipeline `visual-question-answering`). No se detalla la familia de transformer (decoder-only con adaptador de vision, hybrid, etc.), el numero de expertos, la estrategia de enrutamiento, ni si se empleo atencion lineal o decodificacion especulativa.

Tampoco se documentan los datos de entrenamiento: no consta el numero de tokens, la composicion del dataset, la presencia de RLHF, DPO u otras fases de alineamiento, ni tecnicas de post-entrenamiento. La unica diferenciacion de checkpoints indicada es la existente entre la variante Instruct (salida directa de instrucciones) y la variante Thinking (razonamiento multi-paso con una plantilla de razonamiento dedicada, segun la model card). Para obtener estos detalles seria necesario consultar la documentacion del proyecto o los papers enlazados.

## Capacidades

- Generacion de texto y comprension de imagenes (visual question answering) con salida de tipo instruct.
- Generacion de diseno e interfaz: sintesis de layouts y UI a partir de instrucciones.
- Critica visual: evaluacion y comentarios sobre imagenes o disenos existentes.
- OCR: extraccion de texto a partir de imagenes.
- Capacidades multimodal de entrada imagen + texto.
- Idiomas: ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la variante Thinking lo cubre con plantilla dedicada; la variante Instruct se orienta a salida directa.
- Modo thinking: reservado a la variante Thinking del mismo modelo.

## Casos de uso

- Generacion de prototipos de UI: a partir de una descripcion textual o un wireframe, el modelo puede producir propuestas de layout y componentes. Es adecuado por su especializacion declarada en "design generation" y "UI/layout synthesis".
- Revision de diseno asistida: dado un mockup o captura de pantalla, el modelo puede emitir una critica visual estructurada para complementar revisiones de producto.
- OCR en documentacion de diseno: extraccion de etiquetas, textos y cadenas de UI de imagenes para pipelines de traduccion o documentacion.
- Accesibilidad y descripcion de imagenes: generar descripciones de imagenes y elementos de UI para lectores de pantalla o catalogos.
- Automatizacion de flujos de diseno en herramientas internas: mediante la variante GGUF, integrar el modelo en runtimes locales donde se requiere privacidad de los diseños.
- Comparacion visual entre variantes de un mismo diseno: preguntas especificas sobre diferencias, jerarquia visual y consistencia entre dos imagenes.
- Asistencia bilingue ing/zh en equipos de diseno con documentacion mixta, aprovechando los idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras oficiales. Como referencia orientativa, un modelo de 235B parametros en precision 16 bits implicaria del orden de 470 GB de peso solo para los pesos; en 8 bits, del orden de 235 GB; en 4 bits, del orden de 120 GB. El uso de MoE con ~22B activos reduce el coste computacional por token, pero no la huella de memoria, que depende de los pesos totales cargados.
- GPU recomendadas: no disponibles en la model card. Por el tamano de pesos, se requeririan configuraciones multi-GPU (por ejemplo, clusters de A100/H100 o equivalentes) para cargar el checkpoint completo en precision alta.
- Uso en GPU de consumo: el checkpoint completo no cabe en GPU de consumo (RTX 4090 de 24 GB). Solo seria viable mediante cuantizacion agresiva distribuida entre varios dispositivos, sin datos de rendimiento disponibles.
- Opciones de despliegue: `transformers` (libreria declarada); variante GGUF para runtimes locales compatibles con GGUF (por ejemplo, llama.cpp u Ollama, si el formato lo permite; no confirmado en la model card). Compatibilidad con vLLM o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen Designer 235B-A22B Instruct | 235B totales / ~22B activos | No disponible | Apache-2.0 | Hub de Hugging Face | Especializado en diseno y VQA |
| Zen Designer 235B-A22B Thinking | No disponible | No disponible | Apache-2.0 | Hub de Hugging Face | Variante con plantilla de razonamiento dedicada |
| Zen Designer 235B-A22B GGUF | No disponible | No disponible | Apache-2.0 | Hub de Hugging Face | Variante cuantizada para runtimes locales |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros proveedores en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa con alternativas equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; todo modelo entrenado en datos web puede heredar sesgos de esos datos.
- Riesgo de alucinacion: no cuantificado; en tareas de OCR y critica visual conviene validar la salida contra la imagen original.
- Cobertura linguistica limitada: solo ingles y chino declarados; no hay soporte confirmado para castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; revisar `LICENSE` y `NOTICE` en el repositorio.
- El repositorio de 471,3 GB y el tamano del modelo implican requisitos de infraestructura elevados; verificar antes de planificar despliegues.
- La model card disponible no incluye detalles de contexto maximo, cuantizaciones mas alla de GGUF ni resultados de evaluacion; estos datos deben confirmarse en la documentacion oficial.
- El modelo no se orienta a razonamiento multi-paso en la variante Instruct; para ello existe la variante Thinking.
- Fecha de creacion y actualizacion del repositorio: 2027-01-01; descargas y likes registrados en 0, lo que sugiere un modelo muy reciente sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luxfi/zen-designer-235b-a22b-instruct
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen Designer: https://huggingface.co/collections/zenlm/zen-designer-interfaces-and-visual-design
- Variante Instruct (referenciada en la model card): https://huggingface.co/zenlm/zen-designer-235b-a22b-instruct
- Variante Thinking (referenciada en la model card): https://huggingface.co/zenlm/zen-designer-235b-a22b-thinking
- Variante GGUF (referenciada en la model card): https://huggingface.co/zenlm/zen-designer-gguf
- Leadership: https://www.linkedin.com/in/antje-worring/
- CTO fundador: https://www.linkedin.com/in/zeekay/
