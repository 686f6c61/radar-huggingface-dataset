# Kai9987kai/SONAPSE-AXIOM-Lab

## Resumen

SONAPSE-AXIOM Lab es una coleccion de paquetes de investigacion publicados por Kai William Piper (kai9987kai) bajo el paraguas del proyecto SONAPSE-AXIOM. No es un modelo de lenguaje en el sentido habitual: se trata de un conjunto de modelos pequenos (del orden de decenas de kilobytes) orientados a clasificacion de imagenes, seleccion de orden y memorizacion con un presupuesto de estado extremadamente reducido (uno o tres bytes), ejecutables en CPU y con binarios nativos para Windows x64 y ARM64. El pipeline declarado en el Hub es `image-classification`.

El nucleo tecnico del proyecto es un estudio sobre que debe recordar un controlador cuando solo dispone de un byte de memoria: en lugar de almacenar un unico patron de conexiones con una puntuacion de confianza, el modelo almacena un conjunto de conexiones plausibles, lo que segun el autor rinde mejor en tareas de reparto simulado con reconexiones ocasionales. Los paquetes incluyen modelos de digitos manuscritos, inferencia sobre caracteristicas de voz, calibracion y aritmetica con observaciones opcionales.

Su relevancia es acotada pero clara: es un artefacto de investigacion reproducible (codigo de entrenamiento en CPU, tests congelados, verificadores en Python estandar y binarios C99 sin firmar) que explora la interseccion entre aprendizaje continuo, enfoques neurosimbolicos y despliegue en entornos con recursos minimos. No compite con modelos fundacionales y no esta pensado para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la describe como neurosimbolica, con bancos de modelos y contratos binarios propios AXF1; no se especifica transformer ni tipo de red) |
| Parametros totales | No disponible (los artefactos se miden en bytes: modelos de 22.016 B y 18.432 B en los binarios compactos, paquetes de 87 a 372 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado retenido es de 1 o 3 bytes) |
| Tipos de cuantizacion | Cuantizado por diseno (etiqueta `quantized`); no se detallan esquemas de cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | MIT y CC-BY-4.0 por componente (`mit-and-cc-by-4-0-by-component`), con fichero LICENSE en el repo |
| Formato de pesos | Formatos propios del proyecto (`.axf`, contrato AXF1) con cargadores Python en el codigo fuente; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas `neurosymbolic`, `continual-learning` y `multimodal`, y de la descripcion funcional de los paquetes. El proyecto se organiza en doce paquetes que comparten sensores; cada columna representa un problema independiente de cuatro clases. El formato AXF1 almacena grupos de emparejamientos factibles y sus entradas son caracteristicas de digitos. Cada fila de ejemplo codifica una mascara de posiciones visibles, dos vectores de voz de 104 caracteristicas y cuatro imagenes de 64 caracteristicas.

El entrenamiento se realiza en CPU y el codigo esta incluido en el paquete completo offline (62,88 MB), junto con bancos de modelos, datos atribuidos, tests congelados, informes, un panel web y el codigo fuente de los runtimes nativos. No se especifican en la informacion proporcionada el numero de tokens ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la regla de memoria: retener un conjunto de conexiones plausibles en un byte supera a retener un patron unico con puntuacion de confianza, y redibujar las conexiones en cada trayecto degrada el rendimiento porque convierte la experiencia previa en un lastre.

## Capacidades

- Clasificacion de imagenes (pipeline declarado en el Hub), en particular digitos manuscritos.
- Seleccion de orden en tareas de reparto simulado con reconexiones ocasionales.
- Inferencia sobre caracteristicas de voz (vectores de 104 caracteristicas).
- Aritmetica con observaciones opcionales y calibracion (paquete de laboratorio de sensores).
- Aprendizaje continuo con presupuesto de estado de uno o tres bytes.
- Ejecucion en CPU con binarios nativos para Windows x64 y ARM64, y tambien en C99.
- Verificacion reproducible mediante scripts en Python de biblioteca estandar (`verify.py`, `verify_release.py`) y un verificador nativo.
- No dispone de generacion de texto, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Investigacion academica sobre memoria minima en controladores: el modelo permite reproducir el experimento del byte unico y comparar reglas de memoria (conjunto de conexiones plausibles frente a patron unico con confianza) en misiones simuladas.
- Clasificacion de digitos manuscritos en entornos embebidos: los paquetes de digitos y el binario nativo de 18-22 KB permiten ejecutar inferencia sin Python en Windows x64 o ARM64, util en dispositivos con restricciones severas de almacenamiento.
- Validacion de pipelines de verificacion de artefactos: el proyecto incluye SHA-256 publicados, indices de ficheros y verificadores, lo que sirve como caso de estudio de cadena de suministro reproducible para releases de modelos.
- Docencia en sistemas neurosimbolicos: los contratos binarios documentados y el codigo C99 legible permiten ilustrar como se disena y audita un runtime de inferencia minimo.
- Experimentos de aprendizaje continuo con presupuesto de estado: la tarea de reparto con reconexiones ocasionales es un banco de pruebas concreto para medir cuanto ayuda la experiencia previa cuando el entorno cambia.
- Integracion en simuladores de logistica: el simulador y su planificador son componentes separados del selector de orden nativo, por lo que pueden reutilizarse para evaluar politicas de memoria en misiones de cuatro paradas.
- Auditoria de seguridad de binarios sin firmar: al distribuirse ejecutables nativos sin firmar, el proyecto sirve como ejemplo practico de revision de codigo fuente antes de ejecutar releases de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona resultados cualitativos: los binarios compactos de 22.016 bytes (x64) y 18.432 bytes (ARM64) devolvieron las mismas secuencias de puntuacion que sus originales en el test congelado, y la regla de memoria basada en conjuntos de conexiones plausibles rindio mejor que la de patron unico con confianza en las entregas simuladas. No se proporcionan cifras numericas de precision, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no aplica; el proyecto esta disenado para CPU y los modelos ocupan decenas o cientos de kilobytes.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en cualquier equipo consumer: los paquetes van de 37.694 B (comandos opticos compactos) a 372.711 B (laboratorio de sensores); el proyecto completo offline ocupa 62,88 MB.
- Opciones de despliegue: binarios nativos Windows x64 y ARM64, codigo C99, cargadores Python del propio proyecto, y un servidor local (`python -m axiom serve --port 8788`) con interfaz web en `/courier`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (controladores neurosimbolicos con presupuesto de estado de uno a tres bytes y contratos binarios propios). Los modelos de clasificacion de imagenes convencionales no son comparables en tamano, formato ni objetivo de investigacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse con benchmarks de LLM.
- Sesgos conocidos: no se documentan en la informacion disponible; el entrenamiento se limita a datos sinteticos y conjuntos atribuidos del propio proyecto.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las predicciones del selector de orden y del clasificador pueden ser incorrectas fuera de la distribucion de las tareas simuladas.
- Limitaciones de contexto e idioma: el estado retenido es de uno o tres bytes, lo que restringe drasticamente la informacion que el controlador puede conservar entre pasos; no hay soporte multilingue declarado.
- Restricciones de licencia: licencia compuesta MIT y CC-BY-4.0 por componente; es necesario revisar el fichero LICENSE para determinar que componentes quedan bajo cada una antes de un uso comercial.
- Los binarios nativos no estan firmados; el propio autor recomienda revisar el codigo C y ejecutar solo ficheros de confianza.
- Los formatos de pesos (`.axf`, AXF1) son especificos del proyecto y solo se cargan mediante sus modulos Python; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-20; se trata de un artefacto de investigacion sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab
- Modelo sintetico original: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM
- Estudio y limitaciones: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/882cb07606d90761d2fd89d1b757f086ec827b7d/research/RESULTS.md
- Arbol de codigo fuente: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/882cb07606d90761d2fd89d1b757f086ec827b7d
- Guia de reproduccion: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/882cb07606d90761d2fd89d1b757f086ec827b7d/REPRODUCTION_GUIDE.md
- Documentacion GLYPH: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/882cb07606d90761d2fd89d1b757f086ec827b7d/docs/verification/GLYPH.md
- Documentacion FACES: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/882cb07606d90761d2fd89d1b757f086ec827b7d/docs/FACES.md
- Documentacion COURIER: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/882cb07606d90761d2fd89d1b757f086ec827b7d/docs/COURIER.md
- Documentacion SENSORS: https://github.com/kai9987kai/SONAPSE-AXIOM/blob/882cb07606d90761d2fd89d1b757f086ec827b7d/docs/SENSORS.md
- Inventario de release: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/blob/main/release-index.json
- Hashes de investigacion: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/blob/main/evidence/research-index.json
- Metadatos de release FACES: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/blob/main/releases/faces-release.json
- Replay del nucleo: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/blob/main/evidence/core-replay.json
- Verificaciones adicionales: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/blob/main/evidence/supplement-checks.json
- Licencia: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM-Lab/blob/main/LICENSE
