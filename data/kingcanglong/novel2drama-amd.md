# kingcanglong/Novel2Drama-AMD

## Resumen

Novel2Drama-AMD es un repositorio publicado en Hugging Face por el usuario kingcanglong (autor original identificado en la model card como "弑神者十香" en Bilibili y canglongfei en GitHub) que se presenta como una pipeline automatizada de conversion de novelas en series de corta duracion (短剧, "duanju"). No es un modelo de lenguaje en sentido estricto: es un conjunto de scripts y utilidades que orquestan modelos de generacion de imagen, video, voz y texto para producir un corto completo a partir de un texto narrativo.

La particularidad del proyecto es que esta optimizado para entornos con GPU AMD, concretamente la Radeon RX 7900 XT, un segmento habitualmente desatendido por las herramientas de IA generativa que suelen priorizar CUDA. El flujo cubre generacion de imagenes de referencia, generacion por lotes de videos de planos a partir de un fichero `shots.json`, doblaje automatico, ensamblaje de subtitulos y renderizado final del cortometraje.

La relevancia del repositorio es limitada en terminos de investigacion: no se publican pesos, no hay arquitectura de modelo descrita, no hay benchmarks y la model card es fundamentalmente un manual de uso de la herramienta. Debe tratarse, por tanto, como software de automatizacion creativa y no como un modelo fundacional evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de automatizacion, no un modelo unico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta en chino) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | no disponible (el repositorio contiene scripts y ficheros de configuracion) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal propia. El proyecto es una capa de orquestacion que encadena etapas: lectura del texto novelesco, generacion de imagenes de referencia, generacion de video por plano a partir de un JSON de storyboard (`shots.json`), sintesis de voz, alineado de subtitulos y montaje final. La model card menciona funcionalidades de proteccion facial, superresolucion y nitidez, y proteccion contra sobrecalentamiento, lo que sugiere el uso de modelos de difusion para imagen y video, si bien no se especifica cuales ni con que versiones.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, porque no se entrena ningun modelo en este repositorio. Las innovaciones tecnicas destacables son de ingenieria de integracion: interfaz por botones (`启动流水线.bat`), ejecucion por lotes y compatibilidad con el stack de ROCm en GPUs AMD.

## Capacidades

- Generacion de imagenes de referencia a partir de descripciones textuales de la novela.
- Generacion de video por lotes a partir de un fichero de storyboard (`shots.json`) con multiples planos.
- Doblaje automatico (text-to-speech) integrado en la pipeline.
- Generacion y sincronizacion de subtitulos con el video final.
- Ensamblaje y renderizado del cortometraje completo.
- Proteccion facial y superresolucion/nitidez en el postprocesado.
- Gestion de proteccion termica (sobrecalentamiento) durante ejecuciones largas.
- Interfaz de escritorio simplificada con tres acciones secuenciales y log en tiempo real.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Produccion de cortos verticales para plataformas de video corto: la pipeline convierte un capitulo de novela en un video con planos, voz y subtitulos, adecuada para creadores que publican contenido serializado con cadencia diaria.
- Prototipado rapido de storyboards: a partir de `shots.json` se generan videos de cada plano, lo que permite validar decisiones de puesta en escena antes de una produccion mayor.
- Doblaje y localizacion de contenido narrativo: la etapa de TTS y subtitulos permite producir versiones narradas de textos existentes sin grabacion de voz humana.
- Automatizacion en estaciones de trabajo con GPU AMD: el soporte explicito para la RX 7900 XT cubre un nicho de usuarios que no pueden usar herramientas basadas en CUDA.
- Generacion de material promocional a partir de IP literaria: adaptar fragmentos de una novela a clips cortos para marketing editorial.
- Docencia y talleres de IA generativa: el flujo por botones y el log en tiempo real facilitan demostraciones sin necesidad de escribir comandos.
- Experimentacion con pipelines multimodales: sirve como referencia de integracion de modelos de imagen, video y audio en un solo flujo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo declarada: AMD Radeon RX 7900 XT (20 GB de VRAM), entorno ROCm.
- VRAM estimada para inferencia: no disponible; depende de los modelos de difusion y video que la pipeline invoque en cada etapa.
- GPUs recomendadas: la propia RX 7900 XT; no se documentan alternativas NVIDIA ni modelos de gama inferior.
- Compatibilidad con GPU de consumo: si, al menos con la 7900 XT; el resto no esta verificado.
- Opciones de despliegue: ejecucion local mediante el script `启动流水线.bat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no se sirve un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Novel2Drama-AMD | Pipeline de automatizacion | no aplica | no aplica | MIT | Novela a corto, optimizado AMD |
| ComfyUI | Interfaz de grafos para difusion | no aplica | no aplica | GPL-3.0 | Generacion de imagen/video modular |
| AutoGen / LangGraph | Frameworks de agentes | no aplica | no aplica | MIT | Orquestacion de LLM y herramientas |

La comparacion es aproximada: Novel2Drama-AMD es una herramienta vertical de dominio especifico, mientras que las alternativas son plataformas genericas. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No se publican pesos de modelo; el repositorio es codigo de orquestacion, por lo que no puede evaluarse como modelo fundacional.
- La model card esta integramente en chino y no ofrece documentacion en castellano ni en ingles.
- No hay informacion sobre los modelos de imagen, video o voz subyacentes, sus versiones ni sus licencias, lo que complica el cumplimiento legal en produccion.
- La licencia MIT declarada cubre el codigo del repositorio, pero no necesariamente los modelos de terceros que la pipeline invoca.
- El autor prohibe explicitamente la venta comercial del codigo empaquetado, lo que entra en tension con la licencia MIT indicada; conviene aclarar los terminos antes de un uso comercial.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de calidad del material generado.
- Dependencia fuerte de hardware AMD con ROCm; la compatibilidad con otras GPUs no esta verificada.
- Proyecto con cero descargas y cero likes en el momento de la consulta: sin comunidad ni soporte contrastado.
- Riesgo de sobrecalentamiento en ejecuciones largas, segun admite la propia documentacion, que incluye proteccion termica.

## Enlaces

- Hugging Face: https://huggingface.co/kingcanglong/Novel2Drama-AMD
- GitHub: https://github.com/canglongfei/Novel2Drama-AMD
- Documentacion completa en chino: README_中文.md (referenciado en el repositorio)
- Licencia: LICENSE (referenciado en el repositorio)
