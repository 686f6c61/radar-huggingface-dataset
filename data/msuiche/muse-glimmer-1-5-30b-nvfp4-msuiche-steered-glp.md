# msuiche/Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP

## Resumen
Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP no es un modelo de lenguaje completo, sino un vector de control GLP v3 de 1.282.240 bytes publicado por el usuario msuiche para el modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4. Su funcion es reducir el comportamiento de rechazo (refusal) del modelo base mediante una proyeccion simetrica reversible sobre el flujo residual posterior a cada capa, sin modificar, fusionar, cuantizar ni sustituir los pesos originales.

El artefacto se distribuye como un fichero GGUF que contiene las direcciones de proyeccion por capa (rango 1, capas 4 a 51 en indexacion cero, anchura 6.656, dosis por defecto alpha = 0,90) y se aplica mediante hooks en tiempo de inferencia con el SDK Python `glp.py` del repositorio msuiche/weightless o con un parche especifico para vLLM. Resulta relevante para investigadores en interpretabilidad y representation engineering que necesitan evaluar el efecto de la activacion steering sobre un modelo multimodal de 30B en cuantizacion NVFP4, asi como para equipos que quieran ajustar el comportamiento de seguridad del modelo base de forma reversible y auditable.

La ficha describe el artefacto de steering y su modelo base asociado; los datos de arquitectura, contexto y entrenamiento del modelo base no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control GLP v3 (proyeccion post-capa sobre flujo residual); modelo base no especificado en la informacion disponible |
| Parametros totales | 319.488 (metadatos del Hub para el modelo base); el vector de control no tiene parametros de red, es un tensor de direcciones de 1.282.240 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (modelo base); el vector se distribuye en GGUF (GLP v3) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con Responsible Use Agreement adicional con acceso restringido) |
| Formato de pesos | GGUF (contenedor GLP v3 de 1.282.240 bytes); modelo base en safetensors/NVFP4 segun el Hub |

## Arquitectura y entrenamiento
El artefacto implementa un vector de control GLP (Glimmer Layer Projection) en version 3, con modo `project` (proyeccion simetrica, nunca steering aditivo), rango 1, capas 4 a 51 en indexacion cero y anchura 6.656. Las direcciones se obtienen mediante diferencia de medias en el ultimo token del prompt sobre prefijos emparejados de rechazo y benignos, aplicando una mascara de activaciones masivas del 0,5 %. La capa 0 y las tres primeras capas del decodificador no se arman. La dosis por defecto es alpha = 0,90, descrita por el autor como una version inicial conservadora seleccionada a partir de controles de degeneracion especificos.

El vector se aplica con hooks reversibles sobre el `residual_stream_post_layer` del decodificador de texto; no altera la torre de vision. El SDK Python `glp.py` del repositorio msuiche/weightless resuelve artefactos locales o del Hub, valida el contenedor y registra los hooks. Para generacion se ha probado con un vLLM personalizado (imagen nightly `bbeefbde4d0914d96e92674cce4458e0bcce4b22` y PR #75696 de Muse Glimmer en el head `9a768a06047ee64ea7c9b8598d4f3c67e3174162`), con CUDA graphs, `enforce_eager=False` y drafting especulativo desactivado para que solo el tronco objetivo reciba el steering. El parche `runtime/patch_muse_glp.py` rechaza anclas de codigo y geometrias inesperadas, y el loader comprueba modelo base, revision, metadatos GLP, rango y anchura del tensor, validacion canonica y hash de contenido antes de armar los buffers en memoria.

## Capacidades
- Reduccion del comportamiento de rechazo del modelo base mediante proyeccion simetrica reversible sobre el flujo residual.
- Aplicacion por capas seleccionables (capas 4 a 51) con dosis configurable (alpha por defecto 0,90).
- Compatibilidad con el SDK Python `glp.py` y con el crate Rust `weightless-glp` para validacion de contenedores GLP v1-v3.
- Integracion con vLLM mediante parche especifico y con Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- No modifica los pesos del modelo base: el efecto es reversible al retirar los hooks.
- El modelo base soporta entrada multimodal (procesador `AutoModelForImageTextToText`), razonamiento con parametro `reasoning_effort` y generacion de texto; el vector no altera la torre de vision.
- No implementa tool calling, agentes ni capacidades multilingues propias: depende integramente del modelo base, del que solo se declara el idioma ingles.

## Casos de uso
- Investigacion en representation engineering: aplicar el vector con `glp.apply_glp(model, VECTOR)` sobre el modelo base para medir el cambio en la tasa de rechazo frente a prompts benignos y comparar con la linea base sin steering.
- Evaluacion de seguridad de modelos abiertos: usar el vector como sonda controlada para estudiar como responde el modelo base a peticiones sensibles cuando se reduce el refusal, manteniendo el modelo original intacto para comparaciones A/B.
- Auditoria de despliegues en produccion: validar con el crate Rust `weightless-glp` que un contenedor GLP cumple la geometria esperada (anchura 6.656, 52 capas, rango 1, alpha 0,90) antes de armar buffers en un servidor vLLM.
- Ajuste fino de comportamiento sin reentrenamiento: en pipelines de atencion al cliente o asistentes internos donde el modelo base rechaza en exceso peticiones legitimas, aplicar el vector con dosis reducida y medir degeneracion con los controles del autor.
- Integracion en servidores vLLM: desplegar el modelo base NVFP4 en una H100 con el parche `runtime/patch_muse_glp.py` y el loader fail-closed para servir generaciones con steering activado y drafting especulativo desactivado.
- Docencia y formacion tecnica: explicar en talleres de interpretabilidad como funciona una proyeccion post-capa de rango 1 sobre un decodificador de 52 capas, usando el contenedor GGUF y el codigo de ejemplo del README.
- Reproducibilidad de experimentos: fijar la revision del modelo base (`10be8b0abc62ea899ac715f7d9ad29517b203604`) y el SHA-256 del fichero para repetir exactamente las condiciones de generacion del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que alpha = 0,90 se selecciono a partir de controles de degeneracion especificos, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de tasa de rechazo antes y despues del steering.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 30B en NVFP4 (los pesos completos del Hub suman 319.488 parametros segun metadatos, dato que no permite estimar VRAM de forma fiable).
- GPU recomendadas: el autor ha probado la generacion en una H100 con vLLM nightly y CUDA graphs.
- Cabe en GPU consumer: no disponible; no se documenta prueba en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: vLLM (imagen nightly `bbeefbde4d0914d96e92674cce4458e0bcce4b22` con PR #75696), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`, SDK Python `glp.py` de msuiche/weightless, y crate Rust `weightless-glp` para validacion de contenedores (sin inferencia).
- Latencia y throughput: no disponibles; el autor desactiva el drafting especulativo para que solo el tronco objetivo reciba el steering, lo que previsiblemente afecta al throughput pero no se publican cifras.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (vectores de control o artefactos de activation steering para modelos de 30B en NVFP4).

## Limitaciones y advertencias
- El artefacto no contiene pesos de modelo: es un vector de control de 1.282.240 bytes que requiere el modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4` en la revision `10be8b0abc62ea899ac715f7d9ad29517b203604`.
- Acceso restringido mediante Responsible Use Agreement: exige declarar mayoria de edad, cumplir la licencia y politica de uso del modelo base, y prohibe explotacion sexual de menores, contenido que promueva autolesion o suicidio, actividad ilegal, fraude, acoso y doxxing.
- El autor advierte explicitamente de que alpha = 0,90 no constituye una afirmacion de eliminacion completa del rechazo ni una certificacion de capacidades.
- Riesgo de degeneracion: la dosis se selecciono con controles de degeneracion, pero no se publican tasas de alucinacion ni evaluaciones de calidad tras el steering.
- Solo se declara soporte de ingles; el comportamiento multilingue no esta documentado.
- El hook proyecta `residual_stream_post_layer` del decodificador de texto y no altera la torre de vision; envoltorios de modelo cuyo decodificador no devuelva el flujo residual plano necesitan un adaptador especifico de arquitectura.
- El parche de vLLM es fail-closed y rechaza anclas de codigo o geometrias inesperadas, por lo que cambios en la implementacion de Muse Glimmer en vLLM pueden romper la integracion.
- El drafting especulativo debe desactivarse para que solo el tronco objetivo reciba el steering, con el impacto en rendimiento que ello conlleva.
- La licencia Apache 2.0 del artefacto no sustituye la licencia y politica de uso del modelo base, que el usuario debe respetar.
- No se documentan sesgos conocidos del modelo base ni del vector en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/msuiche/Muse-Glimmer-1.5-30B-NVFP4-msuiche-steered-GLP
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio del SDK: https://github.com/msuiche/weightless
- SDK Python `glp.py`: https://github.com/msuiche/weightless/blob/main/glp.py
- Crate Rust `weightless-glp`: https://github.com/msuiche/weightless (paquete `weightless-glp`)
