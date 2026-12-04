# KevziFar/cassini-composition-4b-GGUF

## Resumen

cassini-composition-4b es un modelo de lenguaje especializado desarrollado por KevziFar como componente del proyecto Cassini, una interfaz en lenguaje natural para sistemas de informacion geografica (SIG) que funciona integramente fuera de linea. El modelo no mantiene conversaciones ni genera texto libre: su unica funcion es transformar una peticion en frances en una secuencia de comandos tipados del registro de Cassini, que el usuario revisa, valida y ejecuta posteriormente en QGIS. Se distribuye unicamente en formato GGUF cuantizado Q4_K_M para su uso con llama.cpp.

Tecnicamente se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-4B (licencia Apache-2.0, © Alibaba Cloud), con 4.326.350.848 parametros totales. El adaptador se entreno sobre un conjunto de ejemplos sinteticos generados por el propio generador del repositorio de Cassini (directorio `training/`), sin datos de terceros, y posteriormente se fusiono en los pesos de la base antes de la conversion a GGUF y la cuantizacion.

Su relevancia radica en el nicho al que apunta: inferencia local, sin red, con un contrato de salida estrictamente estructurado y verificacion por parte del nucleo de Cassini antes de ejecutar cualquier accion. No es un modelo de proposito general y el autor lo declara explicitamente no evaluado fuera de ese marco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles de atencion no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 2.783.446.944 bytes) |
| Idiomas soportados | fr (entrenado y evaluado), en (declarado en metadatos; no evaluado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen/Qwen3.5-4B, con 4.326.350.848 parametros. Sobre esa base se aplico un ajuste fino con adaptador LoRA empleando un conjunto de ejemplos sinteticos compuesto por peticiones en frances y el plan de comandos esperado para cada una. Estos ejemplos fueron generados por el generador incluido en el repositorio de Cassini (`training/`), sin incorporar datos de terceros, y el entrenamiento se realizo en varias sesiones sucesivas. Posteriormente el adaptador se fusiono en los pesos de la base, se convirtio a GGUF y se cuantizo a Q4_K_M con llama.cpp.

La innovacion principal no esta en la arquitectura sino en el contrato de uso: el modelo solo emite planes de comandos tipados pertenecientes al registro de Cassini, que el nucleo del sistema verifica antes de su ejecucion y que el usuario debe validar explicitamente. El fichero GGUF se acompania de un SHA-256 (`f036c42b9143eb21c3176c71b6ba3069779f5be9b4b4839ea9c2db109a4e5698`) que Cassini comprueba antes de servirse del modelo; el autor advierte que esa huella no protege frente a un atacante con permiso de escritura en el directorio de modelos, y que un fichero sustituido entre la verificacion y la carga no se vuelve a comprobar. No se especifican el volumen de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de peticiones en frances a planes de comandos tipados del registro de Cassini (zonas tampon, intersecciones, selecciones, calculo de pendiente, campos de vision, exportacion de mapas a PDF).
- Salida estrictamente estructurada: no produce respuestas libres ni conversacion general.
- Operacion completamente local mediante llama.cpp, sin conexion de red en ningun momento.
- Verificacion criptografica del fichero de pesos por parte del nucleo antes de la generacion de un plan.
- Flujo con validacion humana: cada plan se muestra al usuario antes de ejecutarse en QGIS.
- Soporte de frances como idioma principal; el ingles figura en los metadatos pero no ha sido evaluado.
- No se documentan capacidades de tool calling generico, razonamiento multi-paso abierto, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis cartografico en oficinas tecnicas: un urbanista escribe en frances una peticion como calcular una zona tampon alrededor de una capa y el modelo devuelve el plan de comandos que, tras validacion, se ejecuta en QGIS. Es adecuado porque el dominio de salida esta acotado al registro de Cassini.
- Evaluacion ambiental: generacion de planes para intersecciones entre capas de proteccion y elementos del territorio, con revision previa del tecnico antes de cualquier calculo.
- Administraciones locales: tramitacion de consultas espaciales por personal no experto en SIG, apoyandose en la interfaz en lenguaje natural sin depender de servicios en la nube.
- Docencia universitaria: estudiantes que aprenden operaciones SIG describiendo la operacion en frances y contrastando el plan propuesto con el resultado en QGIS.
- Calculo de pendientes y campos de vision: planificacion de estudios de visibilidad o analisis de terreno en entornos sin conectividad, como trabajo de campo.
- Exportacion de cartografia a PDF: automatizacion de la preparacion de mapas finales a partir de una instruccion en lenguaje natural, con el plan verificado por el nucleo antes de la renderizacion.
- Despliegue en entornos aislados: instalaciones sin acceso a internet donde la inferencia local con llama.cpp y la verificacion por huella del fichero son requisitos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 2.783.446.944 bytes (aproximadamente 2,6 GiB), por lo que se necesita ese espacio mas la sobrecarga de contexto de llama.cpp; una estimacion prudente situa el total en torno a 3-4 GiB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles. Por tamano, el modelo es apto para GPU de consumo con 6-8 GB de VRAM o mas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp es el unico soportado oficialmente, integrado en el proceso del nucleo de Cassini. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| cassini-composition-4b | 4,33 B | no disponible | GGUF Q4_K_M | Apache-2.0 | Comandos SIG en frances |
| Qwen/Qwen3.5-4B (base) | 4,33 B | no disponible | safetensors y otros | Apache-2.0 | Proposito general |
| Alternativas especializadas en SIG | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros modelos de composicion de comandos SIG no esta disponible en la informacion proporcionada. El referente inmediato es su modelo base Qwen3.5-4B, del que se diferencia por el ajuste LoRA, la cuantizacion y la restriccion de dominio.

## Limitaciones y advertencias

- El modelo puede proponer un plan incorrecto o rechazar una peticion que considere fuera de su registro; por diseno, Cassini muestra el plan y espera la validacion del usuario antes de ejecutar nada.
- No produce respuestas libres: usarlo para conversacion general, generacion de codigo o cualquier tarea ajena a la composicion de comandos de Cassini no ha sido evaluado y no es su proposito.
- Esta ajustado para el frances; otras lenguas, incluido el ingles declarado en los metadatos, no han sido evaluadas.
- El entrenamiento se realizo exclusivamente con datos sinteticos generados por el propio proyecto, lo que puede limitar la cobertura de formulaciones reales no representadas en el generador.
- La verificacion SHA-256 no protege frente a un actor con permisos de escritura en el directorio de modelos, y no se repite entre la preparacion del plan y la carga del fichero.
- No se documentan sesgos conocidos, tasas de alucinacion ni limites de contexto; estos datos no estan disponibles.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias de idoneidad fuera del marco de Cassini. El nucleo de Cassini es Apache-2.0 y su extension QGIS es GPL, en coherencia con QGIS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KevziFar/cassini-composition-4b-GGUF
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto Cassini: https://kevzi.github.io/cassini-gis
- Contacto del autor: cassini-sig@proton.me
