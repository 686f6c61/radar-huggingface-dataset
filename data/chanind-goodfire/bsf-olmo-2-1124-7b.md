# chanind-goodfire/bsf-olmo-2-1124-7b

## Resumen
`chanind-goodfire/bsf-olmo-2-1124-7b` es un conjunto de block-sparse featurizers (BSF) entrenados sobre el flujo residual del modelo `allenai/OLMo-2-1124-7B` de 7.000 millones de parametros. No es un modelo base de lenguaje generativo, sino un artefacto de interpretabilidad compuesto por decenas de diccionarios dispersos de JumpReLU que descomponen las activaciones por bloques en caracteristicas reutilizables. Lo publica el usuario de Hugging Face `chanind-goodfire`, no el equipo de OLMo, y se distribuye con licencia no indicada en la ficha.

La relevancia practica esta en el diseno por bloques: en lugar de un SAE clasico con neuronas individuales, cada bloque agrupa un numero fijo de latentes (4, 8 o 12) que se activan conjuntamente segun un nivel de activacion objetivo L0. El repositorio cubre tres capas del modelo base (2, 8 y 16), varios tamanos de diccionario (16.384, 32.768 y 65.536 bloques) y distintos valores de L0 (8, 16 y 32 bloques activos), lo que permite elegir el compromiso entre fidelidad de reconstruccion (FVU) y esparsidad al analizar un modelo de 7B.

El uso principal es el analisis mecanistico del modelado interno de `allenai/OLMo-2-1124-7B`, la deteccion de caracteristicas interpretables y la monitorizacion de activaciones. El repositorio ocupa unos 461,8 GB y requiere SAELens 6.61.0 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con bloques JumpReLU sobre el residual stream |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (artefacto que se aplica sobre las activaciones de OLMo-2-1124-7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Compatible con la libreria `saelens` (SAELens 6.61.0 o posterior) |

## Arquitectura y entrenamiento
Cada featurizer se entrena sobre un punto de gancho concreto del residual stream del modelo base (`blocks.2.hook_resid_post`, `blocks.8.hook_resid_post` o `blocks.16.hook_resid_post`). La estructura es de bloques esparsos: cada bloque agrupa un numero fijo de latentes (4, 8 o 12), de modo que al activarse un bloque se activan sus latentes, y el numero objetivo de bloques activos por token (L0) se controla mediante configuracion. La funcion de activacion es JumpReLU, lo que introduce una no linealidad con umbral y favorece la esparsidad efectiva frente a las funciones de activacion continuas.

El repositorio aporta una rejilla amplia de configuraciones: 16.384, 32.768 y 65.536 bloques; tamanos de bloque 4, 8 y 12; y objetivos L0 de 8, 16 o 32 bloques. La model card reporta metricas de reconstruccion FVU (fraccion de varianza no explicada) y perdida de cross-entropy en nats (dCE), asi como recuento de latentes muertas e inertes. Por ejemplo, para `layer_2/blocks_16k_size_8/l0_16` la ficha indica FVU 0,144, dCE 0,026, 8 latentes muertas y 27 inertes; para `layer_16/blocks_16k_size_12/l0_32` la ficha indica FVU 0,208, dCE 0,054, 22 latentes muertas y 29 inertes. La model card no describe la composicion del conjunto de datos de entrenamiento, el numero de tokens usados ni si se aplicaron etapas de RFHL, DPO o tecnicas de regularizacion adicionales.

## Capacidades
- Descomposicion de activaciones residuales del modelo `allenai/OLMo-2-1124-7B` en caracteristicas interpretables con estructura de bloques.
- Extraccion de caracteristicas con control explicito de esparsidad mediante el numero objetivo de bloques activos L0.
- Carga directa en Python a traves de `sael_lens.SAE.from_pretrained(...)` especificando la configuracion (capa, tamano de diccionario, tamano de bloque y L0).
- Monitorizacion de activaciones para experimentos de interpretabilidad y analisis mecanistico.
- Compatibilidad con el ecosistema SAELens 6.61.0 o posterior.
- No es un modelo generador de texto: no ofrece capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue ni modo de pensamiento.

## Casos de uso
- Analisis mecanistico de `allenai/OLMo-2-1124-7B`: aplicar los featurizers de la capa 2, 8 o 16 sobre un corpus de prueba para identificar caracteristicas activas y estudiar el circuito interno del modelo.
- Deteccion de caracteristicas interpretables: usar la configuracion `layer_2/blocks_16k_size_8/l0_16` (FVU 0,144, dCE 0,026) como punto de partida para explorar representaciones con baja perdida de reconstruccion y esparsidad moderada.
- Auditoria de comportamientos del modelo base: monitorizar la activacion de caracteristicas concretas ante prompts de segmentos concretos para localizar sesgos o patrones no deseados.
- Comparacion de configuraciones de interpretabilidad: evaluar el compromiso entre FVU, dCE, latentes muertas e inertes mediante la rejilla publicada por el autor.
- Investigacion academica sobre featurizers de bloques esparsos: reutilizar los diccionarios y las metricas publicadas para reproducir experimentos sobre JumpReLU con bloques.
- Trazabilidad de activaciones en entornos de analisis: integrar los featurizers en cuadernos de SAELens para inspeccionar activaciones capa por capa de OLMo-2-1124-7B.
- Construccion de dashboards de interpretabilidad: cargar varias configuraciones del repositorio y mostrar la evolucion de caracteristicas activas a lo largo de una generacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta metricas internas de reconstruccion y fidelidad de los featurizers (FVU, dCE, latentes muertas e inertes) por configuracion, no benchmarks de tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 461,8 GB, pero cada configuracion individual (capa, diccionario, tamano de bloque y L0) tiene un tamano menor; no se detalla por configuracion en la ficha.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no determinada; depende de la configuracion seleccionada y de los requisitos de SAELens.
- Opciones de despliegue: `saelens` (SAELens 6.61.0 o posterior) mediante `SAE.from_pretrained("chanind-goodfire/bsf-olmo-2-1124-7b", "layer_2/blocks_16k_size_4/l0_8")`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas en la informacion disponible. El articulo describe un artefacto de interpretabilidad especifico de `allenai/OLMo-2-1124-7B`; no se proporcionan referencias a otros featurizers, SAE o block-sparse featurizers comparables en la ficha.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependera del modelo base OLMo-2-1124-7B y del corpus de entrenamiento de los featurizers.
- Riesgo de alucinacion: no aplica como modelo generativo; el riesgo reside en interpretaciones erroneas de caracteristicas por parte del analista.
- Limitaciones de contexto o idioma: no aplica directamente; el artefacto trabaja con activaciones de OLMo-2-1124-7B y hereda las limitaciones del modelo base.
- Restricciones de licencia: la licencia no esta indicada en la ficha; no se puede asumir uso comercial sin verificacion adicional.
- Caveat de produccion: el repositorio ocupa 461,8 GB; conviene descargar solo las configuraciones concretas necesarias mediante `SAE.from_pretrained`.
- Requiere SAELens 6.61.0 o posterior; versiones anteriores pueden no cargar correctamente los pesos.
- El conjunto de latentes muertas e inertes varia por configuracion (por ejemplo, 361 muertas e inertes en `layer_8/blocks_16k_size_12/l0_8` frente a 5 y 42 en `layer_2/blocks_16k_size_4/l0_8`), lo que debe considerarse al seleccionar la configuracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-2-1124-7b
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B
- Libreria SAELens: https://github.com/decoderesearch/SAELens
