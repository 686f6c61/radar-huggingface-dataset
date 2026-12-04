# fajardc/Tess-4.5-26B-A3B-Maya-L-GGUF

## Resumen

Tess-4.5-26B-A3B-Maya-L-GGUF es una conversión personal a formato GGUF del modelo Tess-4.5-26B-A3B, un post-entrenamiento orientado a programación agéntica desarrollado por Migel Tissera (Continuity Research) sobre el modelo base Inkling 2 Mini de Thinking Machines Lab. Esta conversión concreta la firma el usuario fajardc y está empaquetada específicamente para el motor de inferencia Project Maya (variante `maya-ik2`), no para llama.cpp.

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con bucles: 24 capas en las que las 12 centrales se ejecutan tres veces, con 128 expertos y 8 activos por token. Tess añade sobre él un adaptador LoRA sobre las proyecciones de atención y la cabeza de salida, entrenado sobre sesiones reales de ingeniería y fusionado de forma exacta; los expertos, enrutadores, controladores de bucle, torre de visión y drafter permanecen intactos respecto al modelo base.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización que no recuantiza los expertos (conserva sus bits NVFP4 originales) y que solo es compatible con un runtime concreto. El archivo pesa 17,63 GB y ofrece hasta 262.144 tokens de contexto en Maya, pero no puede abrirse con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2`: transformer MoE con bucles (24 capas, las 12 centrales ejecutadas 3 veces) |
| Parametros totales | 26.070.390.272 (26,07 B) |
| Parametros activos | 3,4 B (8 de 128 expertos por token) |
| Longitud de contexto | Hasta 262.144 tokens (256K) en Maya |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), Q8_0 (expertos capas 20-23, atencion, cabeza de salida, enrutadores), BF16 (proyecciones sink y tap), F32 (norms, gates, convoluciones cortas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo: `Tess-4.5-26B-A3B-Maya-L-NVFP4.gguf`) |

## Arquitectura y entrenamiento

La arquitectura `inkling2` del modelo base consta de 24 capas, de las cuales las 12 centrales se ejecutan tres veces (bucle de profundidad recurrente), con 128 expertos enrutados y 8 activos por token, lo que da 3,4 B de parametros activos sobre 26,07 B totales. El modelo toma texto e imagenes. Tess se publica como checkpoint fusionado en el formato propio de Inkling 2 Mini: expertos enrutados de capas 0-19 en NVFP4, expertos de capas 20-23 en MXFP8, y atencion y cabeza de salida afinadas en BF16. El post-entrenamiento de Tess consiste en un adaptador LoRA sobre las proyecciones de atencion y la cabeza de salida, entrenado sobre sesiones reales de ingenieria y fusionado exactamente; no se modifican expertos, enrutadores, controladores de bucle, torre de vision ni drafter.

La conversion a GGUF la realiza la herramienta de Project Maya (`tools/ik2/checkpoint_gguf.py`) sin paso de cuantizacion adicional por parte del autor de la ficha: los expertos de capas 0-19 conservan los bits y escalas NVFP4 del checkpoint original (una escala por experto), los expertos MXFP8 de capas 20-23 y la atencion, cabeza de salida y enrutadores se recuantizan a Q8_0, las proyecciones sink y tap de las capas de atencion completa quedan en BF16, y norms, gates y convoluciones cortas en F32. El vocabulario se toma del GGUF de unsloth de Inkling 2 Mini, y los ficheros de tokenizer son identicos byte a byte a los del modelo base. La validacion con `checkpoint_gguf_validate.py` confirma que el plan de tensores coincide (734 de 734 tensores en nombres, formas y tipos), que los expertos NVFP4 son bit-exactos y que los tensores F32 son bit-exactos.

## Capacidades

- Generacion de texto y razonamiento en modo agente, con soporte de niveles de esfuerzo (`xhigh` recomendado, `high` para menor latencia).
- Programacion agéntica: el post-entrenamiento de Tess se realizo sobre sesiones reales de ingenieria.
- Razonamiento multi-paso con controladores de bucle internos heredados del modelo base.
- Soporte de tool calling y definiciones de herramientas reales en el prompt de sistema.
- Entrada de imagenes (image-text-to-text): la torre de vision esta en el modelo base, aunque no en este archivo (Maya la obtiene por separado).
- Decodificacion especulativa mediante el drafter del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card.
- Conservacion del razonamiento de turnos anteriores en bucles agénticos (recomendado por el autor).

## Casos de uso

- Automatizacion de tareas de ingenieria de software: el modelo puede recibir definiciones reales de herramientas y un directorio de trabajo en el prompt de sistema, y ejecutar bucles agénticos multi-paso con el razonamiento de turnos previos conservado, lo que encaja con su entrenamiento sobre sesiones de ingenieria reales.
- Asistente de codigo en terminal con contexto largo: sus 262.144 tokens permiten cargar repositorios completos o historiales extensos de conversacion sin truncar, util para revisiones de codigo sobre multiples ficheros.
- Agente de refactorizacion con tool calling: integrado en pipelines donde el modelo invoca herramientas de compilacion, test o control de versiones, aprovechando el modo de esfuerzo `xhigh` para tareas que requieren planificacion.
- Analisis de capturas y diagramas tecnicos: al ser image-text-to-text, puede procesar imagenes junto con texto (siempre que Maya cargue la torre de vision correspondiente) para interpretar diagramas de arquitectura o errores en pantalla.
- Despliegue local en estacion de trabajo: con 17,63 GB de pesos y 3,4 B de parametros activos, es viable en hardware de consumo alto (el autor lo genero en una RTX 3090 mas una RTX 3070 Ti con 64 GB de RAM) para experimentacion sin depender de la nube.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para estudiar el impacto de conservar expertos en NVFP4 frente a recuantizar todo el modelo, dado que el autor documenta la validacion bit-exacta de los expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que las evaluaciones del modelo Tess original se ejecutaron con temperatura 1.0 y `top_p` 0.95, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 17,63 GB; se necesita espacio adicional para cache KV segun la longitud de contexto (hasta 262.144 tokens), por lo que contextos largos requieren bastante mas memoria que el peso del modelo.
- GPU recomendadas: el autor genero el archivo en una RTX 3090 (24 GB) junto a una RTX 3070 Ti; para contexto completo de 256K se recomienda una GPU de 48 GB o superior (A100, H100, RTX 6000 Ada) o repartir entre varias GPU.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090 o la RTX 4090 para contexto moderado; con contexto muy largo puede requerir offload a RAM del sistema.
- Opciones de despliegue: exclusivamente Project Maya con el motor `maya-ik2`. llama.cpp estandar no puede abrir este archivo porque espera el layout `inkling2_loop`; para llama.cpp debe usarse el GGUF oficial de Migel Tissera.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia |
|---|---|---|---|---|
| Tess-4.5-26B-A3B-Maya-L-GGUF (esta ficha) | 26,07 B totales / 3,4 B activos | 262.144 tokens en Maya | GGUF `inkling2`, solo Project Maya | Apache 2.0 |
| migtissera/Tess-4.5-26B-A3B-GGUF | 26,07 B totales / 3,4 B activos | no disponible | GGUF para llama.cpp | Apache 2.0 |
| Inkling-2-Mini-Prime-Maya-L-GGUF (fajardc) | 26,4 B totales / 3,4 B activos | no disponible | GGUF `inkling2`, Project Maya | no disponible |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B totales / 3,4 B activos | no disponible | pesos originales | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con Project Maya (`maya-ik2`); llama.cpp estandar no lo abre por usar el layout `inkling2` en lugar de `inkling2_loop`.
- No verificado en ejecucion: el autor indica que el archivo aun no se ha ejecutado en Maya en su maquina; las comprobaciones son de validacion del fichero, no de inferencia real.
- Vision no incluida: la torre de vision no esta en este archivo; Maya la obtiene por separado durante la configuracion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es un riesgo inherente a modelos generativos de este tamano.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la conversion es no oficial y el autor declina responsabilidad sobre el modelo base; conviene revisar las condiciones de Inkling 2 Mini.
- Configuracion de muestreo: las evaluaciones usan temperatura 1.0 y `top_p` 0.95, y el autor recomienda esfuerzo `xhigh`, prompt de sistema con directorio de trabajo y definiciones reales de herramientas; ignorar estas recomendaciones puede degradar el rendimiento en tareas agénticas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/fajardc/Tess-4.5-26B-A3B-Maya-L-GGUF
- Modelo base Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF oficial de Tess para llama.cpp: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Inkling 2 Mini (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de unsloth de Inkling 2 Mini: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Project Maya (repositorio): https://github.com/mw00/project-maya
- Documentacion de Inkling 2 en Maya: https://github.com/mw00/project-maya/blob/main/docs/INKLING2.md
- Maya-L de Inkling 2 Mini (referencia de layout): https://huggingface.co/peasantsmith/Inkling-2-Mini-Maya-GGUF
- Conversion previa del mismo autor: https://huggingface.co/fajardc/Inkling-2-Mini-Prime-Maya-L-GGUF
- Pagina de Tess-4.5 en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
