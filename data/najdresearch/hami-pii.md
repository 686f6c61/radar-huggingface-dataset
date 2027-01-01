# najdresearch/hami-pii

## Resumen

Najd Hami PII es un detector de informacion personal identificable (PII) para texto en arabe e ingles, desarrollado por najdresearch. Se publica como un modelo de clasificacion de tokens (token-classification) orientado a la redaccion y el enmascarado local de datos sensibles, con soporte explicito para texto con cambio de codigo (code-switching) entre arabe e ingles.

Su rasgo diferencial es el formato de despliegue: el artefacto pesa 14,56 MiB y se ejecuta como modulo WebAssembly en CPU, sin necesidad de GPU, PyTorch ni API de inferencia. El modelo se distribuye bajo licencia Apache 2.0 y se describe explicitamente como una "research preview" destinada a evaluacion y flujos con revision humana, no como un control unico para publicacion de datos.

El problema que aborda es la deteccion previa de datos personales en prompts y documentos antes de enviarlos a servicios externos o publicarlos. Incluye un helper en Python (`hami_pii.py`) con funciones `mask()` y `detect()`, y una integracion opcional con el SDK najd-hami para generar marcadores reversibles o alias ficticios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | No disponible (el artefacto distribuido pesa 14,56 MiB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato WebAssembly; no se documentan cuantizaciones) |
| Idiomas soportados | Arabe (ar) e ingles (en), incluido texto con cambio de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | WebAssembly (`.wasm`); artefacto de 14,56 MiB |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del detector (tipo de transformer, numero de capas, dimensiones o vocabulario). El modelo se presenta como un sistema de etiquetado de entidades (named-entity-recognition / token-classification) empaquetado en WebAssembly y ejecutable en CPU con Wasmtime o en navegador. El helper de Python verifica el digest del modelo antes de cargarlo y reutiliza la misma instancia entre peticiones.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que existe un "Arabic name classifier" ajustado en algun momento del desarrollo y que una muestra separada de dialogos ficticios en arabe fue congelada antes de ese ajuste. Se indica ademas que las fuentes pueden solaparse con el entrenamiento y que escenarios relacionados pueden reaparecer, lo que afecta a la interpretacion de las metricas.

El postprocesado documentado es relevante: los offsets cuentan puntos de codigo Unicode, empiezan en cero y excluyen el final; las coincidencias pueden solaparse; el enmascarado fusiona fragmentos solapados y usa `[PII]` cuando las etiquetas entran en conflicto; y `detect()` devuelve el texto original de cada coincidencia, por lo que hay que evitar registrar esos valores en logs.

## Capacidades

- Deteccion de entidades PII en texto en arabe e ingles, con etiquetas como `PERSON` y `EMAIL`.
- Enmascarado local (`mask()`) que sustituye los fragmentos detectados por marcadores del tipo `[PERSON]` o `[EMAIL]`.
- Deteccion con offsets (`detect()`), util para anotacion, revision y resaltado en interfaces.
- Manejo de texto con cambio de codigo arabe-ingles (code-switching).
- Ejecucion en CPU mediante WebAssembly, sin GPU, PyTorch ni API remota.
- Paridad de predicciones documentada entre Python nativo, Node.js nativo y WebAssembly en navegador sobre 15.026 entradas.
- Integracion opcional con el SDK najd-hami (`pypi.org/project/najd-hami`) para marcadores opacos o alias ficticios reversibles dentro de una misma sesion/contexto.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo de etiquetado, no un LLM generativo.

## Casos de uso

- Revision previa de prompts antes de enviarlos a un LLM externo: se aplica `mask()` al texto del usuario en local y se envia la version enmascarada, reduciendo la exposicion de correos, nombres o identificadores.
- Redaccion de documentos antes de compartirlos o publicarlos: se procesa el texto en el navegador o en un servicio interno y se sustituyen las entidades detectadas por marcadores.
- Anotacion y control de calidad en pipelines de datos: `detect()` devuelve offsets y etiquetas, lo que permite construir interfaces de revision humana o comparar contra anotaciones propias con `evaluate.py`.
- Cumplimiento y auditoria en flujos con datos de clientes: el modelo actua como primera capa de filtrado en entornos donde no se permite enviar texto a terceros, al ejecutarse en CPU y sin dependencias de GPU.
- Procesamiento de comunicaciones bilingues arabe-ingles: su soporte de code-switching lo hace aplicable a mensajes reales donde ambos idiomas aparecen mezclados en la misma frase.
- Integracion en extensiones o aplicaciones web: al compilarse a WebAssembly, puede ejecutarse en el navegador del usuario, de modo que el texto sensible no abandona el dispositivo.
- Enmascarado reversible en asistentes: con el SDK najd-hami y `mode="spoof"` o `mode="mask"`, se generan alias ficticios u referencias opacas, se envia el prompt y se restaura la respuesta en el mismo contexto.
- Estudio de fallos de redaccion automatizada: la propia model card propone su uso para investigar donde falla el enmascarado automatico, gracias a la salida estructurada con offsets.

## Benchmarks y rendimiento

La model card publica una evaluacion por paneles. La metrica principal es la cobertura completa de todos los caracteres etiquetados no espacio en mensajes sensibles; "clean flagged" mide mensajes limpios que dispararon al menos una falsa alarma; la precision de caracteres mide la proporcion del texto marcado que llevaba etiqueta sensible.

| Panel | Mensajes sensibles cubiertos por completo | Mensajes limpios con falsa alarma | Precision de caracteres |
|---|---:|---:|---:|
| Development | 11.297/12.902 (87,56 %) | 380/1.884 (20,17 %) | 81,17 % |
| Arabe | 5.569/6.096 (91,35 %) | 376/1.715 (21,92 %) | 83,57 % |
| Ingles | 5.712/6.790 (84,12 %) | 4/159 (2,52 %) | 79,96 % |
| Mixto | 16/16 | 0/10 | 100 % |
| Dialogos ficticios en arabe (muestra separada) | 77/120 (64,17 %) | 10/120 (8,33 %) | 88,09 % |

Datos adicionales de la model card:

- Seis slices solo positivos dentro de development obtuvieron 974/1.152 (84,55 %); estos slices no permiten medir falsas alarmas.
- La muestra separada de dialogos se congelo antes del ajuste del clasificador de nombres arabes, es pequena y carece de adjudicacion humana independiente.
- Latencia: en un Apple M4 Pro, la inferencia calida en Python con Wasmtime tuvo una mediana de 1,80 ms por mensaje.
- Paridad de predicciones entre Python nativo, Node.js nativo y WebAssembly en navegador sobre 15.026 entradas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el artefacto ocupa 14,56 MiB y se ejecuta como WebAssembly, por lo que no requiere GPU ni VRAM dedicada.
- GPU recomendadas: no aplica; el modelo no usa aceleracion por GPU en el flujo documentado.
- Cabe en cualquier equipo consumer, incluidos portatiles y navegadores, al ejecutarse en CPU.
- Despliegue: runtime WebAssembly (Wasmtime en Python), Node.js o navegador; helper en Python (`hami_pii.py`) instalado junto al modelo descargado desde el Hub.
- Dependencias: `huggingface_hub` y `wasmtime` para la ejecucion en Python; `najd-hami` (probado con 1.2.0) solo si se quiere restauracion de marcadores.
- Latencia: mediana de 1,80 ms por mensaje en inferencia calida con Python y Wasmtime sobre un Apple M4 Pro.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (por ejemplo, otros detectores PII en arabe o en ingles, o modelos de token-classification de tamano similar) en la informacion disponible. No se dispone, por tanto, de una comparativa cuantitativa fiable de parametros, contexto, rendimiento, licencia y disponibilidad frente a alternativas.

## Limitaciones y advertencias

- Es una "research preview": la propia model card la destina a evaluacion y flujos con revision humana, y advierte de que puede pasar por alto informacion sensible; no debe usarse como unico control antes de publicar datos.
- Nombres ambiguos: solo 2 de 18 ejemplos sensibles de dialogo con nombres ambiguos pasaron; un nombre con cambio de codigo puede quedar parcialmente visible.
- Exceso de enmascarado: el detector puede marcar saludos, palabras corrientes y texto adyacente; la alta cobertura puede ocultar ese coste. La precision de entidad y de limites exactos no queda cubierta por la metrica principal.
- Falsas alarmas: un 20,17 % de mensajes limpios fueron marcados en development, y un 21,92 % en el panel de arabe, frente al 2,52 % en ingles.
- Regresiones: frente al checkpoint de dialogo anterior, 20 mensajes de development ganaron cobertura completa y 18 la perdieron, incluidos 17 en ingles; el lanzamiento no supero la comprobacion de no regresion.
- Sesgos y dominio: la muestra separada de dialogos en arabe es pequena, sin adjudicacion humana independiente, y las fuentes pueden solaparse con el entrenamiento.
- Riesgo de fuga por registros: `detect()` devuelve el texto original de cada coincidencia; hay que mantener esos valores fuera de los logs.
- Restauracion: los alias generados por el SDK pueden variar y no restaurarse si se modifican o faltan; conviene revisar tanto el prompt saliente como la respuesta restaurada.
- Diferencia de comportamientos: instanciar el detector propio del SDK najd-hami usa un modelo incluido distinto y puede dar resultados diferentes al de este repositorio.
- Licencia: Apache 2.0, permisiva para uso comercial; aun asi, la model card restringe el uso responsable como control unico de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/najdresearch/hami-pii
- Informe de benchmarks: benchmarks.md (en el repositorio del modelo)
- Resultados en JSON: benchmarks.json (en el repositorio del modelo)
- Datos y licencias: ATTRIBUTION.md (en el repositorio del modelo)
- Helper de Python: hami_pii.py (en el repositorio del modelo)
- Script de evaluacion: evaluate.py (en el repositorio del modelo)
- SDK de Python najd-hami: https://pypi.org/project/najd-hami/
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs o demos.
