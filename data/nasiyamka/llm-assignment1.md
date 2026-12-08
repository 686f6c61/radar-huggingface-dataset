# nasiyamka/llm-assignment1

## Resumen

`nasiyamka/llm-assignment1` es un repositorio de Hugging Face que contiene la entrega de un trabajo de curso sobre modelos de lenguaje, no un modelo publicado para uso general. Lo firma el usuario `nasiyamka` y el paquete incluye dos implementaciones en PyTorch: una "baseline" y una "variant", cada una con su propio codigo fuente en Python y sus pesos guardados en ficheros `best.pt`.

El repositorio no proporciona model card tecnica al uso: el README se limita a instrucciones de ejecucion (comandos `generate` y `evaluate` mediante `tools.py`), notas sobre el entorno de entrenamiento (`environment.txt`) y advertencias de seguridad sobre ejecutar codigo de terceros. No se declara arquitectura, numero de parametros, longitud de contexto ni idiomas soportados.

Por tanto, esta ficha documenta lo que se puede verificar del artefacto (estructura del paquete, tamano del repo de unos 0,2 GB, ausencia de licencia y de pipeline declarados) y marca explicitamente como "no disponible" todo aquello que la informacion proporcionada no cubre. Es relevante unicamente como referencia de empaquetado de modelos academicos, no como candidato para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo personalizado en PyTorch, sin detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoints de PyTorch: `baseline/best.pt` y `variant/best.pt`) |

## Arquitectura y entrenamiento

La model card indica que se trata de "custom PyTorch models" y que baseline y variant conservan codigo fuente Python separado. No se especifica si son transformers, MoE, SSM ni hibridos, ni se detalla el numero de capas, dimensiones ocultas, cabezas de atencion o vocabulario. Tampoco se documenta el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste como RLHF o DPO.

El unico rastro del proceso de entrenamiento es la mencion de `environment.txt`, que "records the training packages", es decir, las dependencias usadas durante el entrenamiento. Se menciona tambien la existencia de tests del estudiante en `tests/` y la necesidad de preservar `manifest.json` y el SHA del commit en el Hub, lo que sugiere un flujo de evaluacion academico con verificacion de integridad del envio.

## Capacidades

- Generacion de texto mediante el subcomando `generate` de `tools.py`, con opciones de prompt y numero de tokens a generar.
- Evaluacion sobre texto externo mediante el subcomando `evaluate`, con el texto de evaluacion suministrado por separado.
- Ejecucion en CPU (`--device cpu`) segun los ejemplos de la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.
- No se declara ninguna capacidad adicional mas alla de la generacion y evaluacion basicas descritas.

## Casos de uso

- Reproduccion de resultados academicos: el paquete permite ejecutar `evaluate` sobre el mismo texto de evaluacion para comparar baseline y variant, util para validar la entrega de un curso.
- Estudio de empaquetado de modelos: sirve como ejemplo de como estructurar un envio con codigo fuente, checkpoints `.pt`, tests y `manifest.json` en un repositorio de Hugging Face.
- Pruebas de integridad de envios: el requisito de preservar el SHA del commit y el manifiesto se puede usar para verificar que los pesos evaluados son los entregados.
- Comparacion de dos variantes de un mismo modelo: al mantener source separado, permite analizar diferencias de comportamiento entre baseline y variant con el mismo prompt y numero de tokens.
- Docencia y practicas de PyTorch: el codigo de `tools.py` y los tests pueden servir como material de referencia para ejercicios de generacion de texto.
- Auditoria de seguridad de artefactos: la propia model card advierte de ejecutar solo codigo de confianza, por lo que el paquete es un caso practico para revisar riesgos de cargar checkpoints `.pt` de terceros.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni despliegue en pipelines reales, dado que no hay especificaciones ni licencia declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repo (0,2 GB) incluye codigo y checkpoints, pero no permite derivar el numero de parametros ni la VRAM necesaria.
- GPU recomendadas: no disponibles; los ejemplos de la model card usan `--device cpu`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el unico metodo documentado es la ejecucion directa con Python y PyTorch a traves de `tools.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la informacion proporcionada no define arquitectura, tamano ni tarea concreta mas alla de la generacion de texto basica en un contexto academico.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano ni en ninguna otra lengua.
- Ausencia total de especificaciones: sin parametros, contexto ni datos de entrenamiento, es imposible evaluar sesgos, alucinacion o robustez.
- Riesgo de seguridad: la model card advierte "Only run source you trust"; cargar checkpoints `.pt` implica ejecutar codigo Python arbitrario si se usan utilidades de carga no seguras.
- Dependencia de un entorno concreto: requiere el entorno del curso, con PyTorch y el tokenizer correspondiente, recogidos en `environment.txt`; fuera de ese entorno puede no funcionar.
- El texto de evaluacion se suministra por separado, por lo que los resultados no son reproducibles sin ese material adicional.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- No apto para produccion: es un envio de curso, no un modelo mantenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nasiyamka/llm-assignment1
