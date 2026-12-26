# easyminnn/univtac-insert-hole-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k

## Resumen

`easyminnn/univtac-insert-hole-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k` es un checkpoint de politicas de robotica (policy weights) publicado en Hugging Face por el usuario `easyminnn`. Segun la model card, se trata de los pesos finales de EMA (iteracion 5000) generados por `FinalEMAWeights` para una tarea de insercion de una pieza en un agujero ("insert hole") dentro de una variante del cosmos-framework orientada a manipulacion tactil (`cosmos3-tactile-wam`, `univtac`).

El repositorio ocupa 30,9 GB y contiene unicamente pesos en bf16 en formato torch DCP, sin estado de optimizador, lo que indica que es un artefacto de investigacion destinado a reanudar inferencia o evaluacion, no un modelo de proposito general. No hay informacion publica sobre arquitectura, numero de parametros, contexto, licencia ni idiomas en los metadatos del repositorio.

Su relevancia actual es acotada: se trata de un experimento interno del grupo autor con nomenclatura de configuracion de entrenamiento (`pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k`) y sin documentacion tecnica detallada, por lo que debe tratarse como material de referencia dentro de un pipeline de simulacion o robotica tactil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del run sugiere tower3, pero no se documenta la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP en bf16 (`iter_000005000/model`), sin estado de optimizador |

Tamano del repositorio: 30,9 GB. Fecha de creacion: 2026-12-26. Ultima actualizacion: 2026-12-26. Descargas: 0. Likes: 0. Tags: `region:us`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Los unicos datos tecnicos explicitos son que los pesos corresponden a la iteracion 5000 (`iter_000005000`) y que se han exportado como pesos finales de EMA mediante la utilidad `FinalEMAWeights`. El identificador del run (`univtac-insert-hole-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k`) codifica hiperparametros de entrenamiento (probablemente pretrain de 40k pasos, torre 3, learning rate y warmup/decay `tl03`/`tlr3`, `preserve` activado, semilla 4, batch size 256 y 5k pasos), pero no se aporta informacion sobre el dataset, numero de tokens o trayectorias de demostracion, ni sobre si se ha aplicado RLHF, DPO o aprendizaje por imitacion.

El codigo asociado reside en `github.com/jiminlx/cosmos-framework`, en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`), dentro del workspace `cosmos-framework-dexbench-contact-20261220`, y el directorio de origen corresponde a un checkpoint de NAVER DDN etiquetado como `cosmos3-tactile-wam/univtac`. El prefijo `cosmos3-tactile-wam` sugiere un modelo de accion orientado a manipulacion con realimentacion tactil inspirado en la familia Cosmos, aunque no se proporcionan detalles del mecanismo de accion, del encoder multimodal ni de los datos de entrenamiento.

## Capacidades

- Generacion de trayectorias de accion para una tarea especifica: insercion de una pieza en un agujero ("insert hole") en entornos de manipulacion.
- Integracion con el ecosistema `cosmos-framework` en el commit indicado para cargar los pesos (bf16, torch DCP).
- Capacidad de continuar entrenamiento o evaluacion desde un checkpoint EMA limpio (sin estado de optimizador).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso en lenguaje natural.
- No se documenta soporte multilingue.
- No se documenta ninguna capacidad especial adicional (vision, audio, modo de razonamiento, etc.).

## Casos de uso

- Reproduccion de experimentos de investigacion en robotica tactil: cargar los pesos en el commit `b903e790b5e76ecc11e06003b60994137860e930` de `cosmos-framework` para evaluar la politica entrenada en la tarea `insert-hole` dentro del benchmark interno `dexbench-contact`.
- Evaluacion comparativa de checkpoints: al ser un export de EMA de la iteracion 5000, sirve como linea base frente a otros runs con distinta configuracion (por ejemplo, `tower1` o `tower2`, o distinto batch size) para comparar tasas de exito en la tarea de insercion.
- Generacion de datos sinteticos en simulacion: ejecutar la politica en un entorno simulado con contacto para generar trayectorias que alimenten entrenamientos posteriores (por ejemplo, BC o refuerzo).
- Destilacion a politicas mas pequenas: los pesos bf16 en torch DCP pueden usarse como profesor en un proceso de destilacion hacia un modelo de menor coste para despliegue en robot real.
- Analisis de robustez al contacto: la tarea de insercion depende de la precision en el ultimo tramo del movimiento; el checkpoint permite medir sensibilidad a perturbaciones de posicion y de fuerza.
- Punto de partida para fine-tuning en tareas de ensamblaje adyacentes: al no incluir estado de optimizador, el coste de reanudacion es mayor, pero los pesos EMA suelen ofrecer un punto de arranque mas estable que los pesos no promediados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio contiene 30,9 GB de pesos en bf16; cargar el modelo completo requiere al menos ese espacio en memoria o en disco mapeado, y en la practica algo mas para buffers de ejecucion.
- GPU recomendadas: no disponible de forma explicita. Por el tamano del repo (mas de 30 GB en bf16), el modelo no cabe en GPUs de consumo con menos de 32 GB de memoria; encajan GPUs de centro de datos tipo A100 80 GB o H100 80 GB, y con fragmentacion podria entrar en H100 NVL o A100 40 GB segun el uso real de memoria.
- GPUs de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas con 16 GB o 24 GB en bf16 sin cuantizacion o fragmentacion adicional, y no hay variantes cuantizadas publicadas.
- Opciones de despliegue: la model card solo indica carga mediante el framework `cosmos-framework` (commit indicado) leyendo los pesos torch DCP. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha identificado en la informacion proporcionada ningun modelo comparable publicado con la misma tarea y nomenclatura; el resto de checkpoints del proyecto (`univtac`) no se describen en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univtac-insert-hole-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo de 30,9 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se describen arquitectura, datos de entrenamiento, ni hiperparametros fuera del nombre del run.
- Licencia no disponible: no puede asumirse uso comercial; el uso y la redistribucion deben tratarse como no permitidos hasta que el autor publique condiciones.
- Riesgo de sobreajuste a la tarea concreta `insert-hole` y al entorno de simulacion/robot asociado al workspace `dexbench-contact`; no hay evidencia de generalizacion a otras tareas.
- El export es solo de pesos (sin estado de optimizador), por lo que no permite reanudar el entrenamiento exactamente desde la iteracion 5000; seria necesario reinicializar el optimizador.
- Dependencia fuerte de una version concreta del codigo: se cita un commit concreto (rama `alin-dev`), lo que implica riesgo de incompatibilidad si la rama cambia.
- No hay informacion sobre sesgos, idiomas, riesgo de alucinacion ni evaluacion en entornos reales; al no ser un modelo de lenguaje, las categorias habituales de alucinacion no aplican de la misma forma, pero si el riesgo de fallo fisico en tareas de contacto.
- Tamano de 30,9 GB en bf16 sin cuantizaciones alternativas: el despliegue en hardware limitado no esta soportado por los artefactos publicados.
- Repositorio sin descargas ni likes y creado y actualizado el mismo dia: no hay validacion de la comunidad ni evidencia de uso externo.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hole-pt40k-tower3-tl03-tlr3-preserve-s4-bs256-5k
- Codigo: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
