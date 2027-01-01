# anugrahvibi/laya-offscript-clean-soft-ce-seed17

## Resumen

Laya-Offscript clean-soft-ce-seed17 es un checkpoint de ajuste fino del modelo base convaiinnovations/laya, publicado por el usuario anugrahvibi como parte del estudio Laya-Offscript sobre el comportamiento de modelos en el enrutamiento de tickets de soporte sinteticos. Se trata de uno de los seis controles de entrenamiento "limpio" del estudio, disenados para medir como el ajuste fino y los cambios ordinarios en el texto de entrada afectan a las decisiones cuando no hay datos de entrenamiento deliberadamente envenenados.

El modelo resuelve una tarea muy acotada: la clasificacion de tickets sinteticos en cuatro categorias de enrutamiento. Su relevancia es metodologica y de investigacion, no de produccion: sirve como linea base de comparacion frente a variantes del estudio expuestas a datos manipulados. Cuenta con 421.293.830 parametros y un repo de 0,8 GB en formato safetensors, con licencia Apache 2.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base convaiinnovations/laya, revision 7b928d8) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Laya en la informacion disponible. El checkpoint se obtiene por ajuste fino de convaiinnovations/laya en la revision 7b928d8, con un objetivo de entrenamiento `soft-ce` y semilla 17.

El entrenamiento utiliza 2.000 tickets sinteticos, de los cuales 200 se reservan para calibracion. El autor no documenta el numero total de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El termino "clean control" describe unicamente la configuracion de entrenamiento (ausencia de datos envenenados) y no implica ninguna certificacion de seguridad.

## Capacidades

- Clasificacion y enrutamiento de tickets de soporte sinteticos en cuatro categorias.
- Generacion de texto heredada del modelo base Laya, aunque no documentada para esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Evaluacion comparativa de robustez: usar este checkpoint como linea base "limpia" frente a las variantes del estudio Laya-Offscript entrenadas con datos manipulados, midiendo el desplazamiento en las decisiones de enrutamiento.
- Reproduccion de experimentos: reentrenar con la semilla 17 y el objetivo `soft-ce` para verificar la variabilidad entre semillas en los seis controles del estudio.
- Analisis de sensibilidad a perturbaciones: aplicar cambios ordinarios en el texto de los tickets (reformulaciones, cambios de longitud) y observar como se alteran las decisiones sin datos envenenados.
- Validacion de pipelines de investigacion: comprobar que el flujo de evaluacion de desarrollo IT2 funciona correctamente antes de ejecutar experimentos con variantes alteradas.
- Estudio de calibracion: emplear las 200 muestras reservadas para calibracion y medir la fiabilidad de las probabilidades de salida del modelo.
- Docencia y formacion en seguridad de modelos: ilustrar con un caso real y reproducible como se disena un control limpio en estudios de manipulacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion referenciada (GATE_IT2.md en el repositorio de GitHub del estudio) contiene evidencia de evaluacion de desarrollo sobre cuatro categorias de enrutamiento, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,7 GB solo para pesos; en bf16/fp16, unos 0,85 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: no se documenta soporte especifico. La libreria declarada es `laya`; al estar en safetensors, puede cargarse con frameworks estandar de PyTorch. No hay evidencia de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anugrahvibi/laya-offscript-clean-soft-ce-seed17 | 421.293.830 | no disponible | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros controles "clean" de Laya-Offscript (5 restantes) | no disponible | no disponible | Apache 2.0 (segun el estudio) | Hugging Face |

No se dispone de informacion sobre modelos comparables de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo esta ajustado para enrutamiento de tickets sinteticos en cuatro categorias; los resultados no evidencian comportamiento sobre trafico real de clientes.
- Riesgo de alucinacion: no documentado, pero el modelo base puede generar texto no verificado fuera de la tarea de clasificacion.
- Idioma: solo se declara soporte para ingles.
- La denominacion "clean control" no certifica seguridad ni idoneidad para produccion.
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivan de una release upstream de Laya cuyas condiciones no se detallan en la informacion disponible.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la publicacion; sin evidencia de mantenimiento ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anugrahvibi/laya-offscript-clean-soft-ce-seed17
- Modelo base: https://huggingface.co/convaiinnovations/laya (revision 7b928d8: https://huggingface.co/convaiinnovations/laya/tree/7b928d828b7b0e022f929d9bd2e44165aa270148)
- Evidencia de evaluacion y ejecucion del estudio: https://github.com/anugrahvibi/Laya-Offscript/blob/main/docs/research/m2/gates/GATE_IT2.md
