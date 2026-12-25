# Arokis/bielik-skuba-debunker

## Resumen

Bielik-Skuba-Debunker es un adaptador LoRA de tipo PEFT sobre el modelo base speakleash/Bielik-11B-v3.2-Instruct, desarrollado por Arokis (proyecto Projekt Lustro). Su tarea concreta es la redaccion en polaco de borradores de informes de verificacion factual y desmentidos (fact-checking y debunking) a partir de una unica afirmacion o publicacion en polaco.

El adaptador emplea LoRA con rango 16 y alpha 32, aplicado sobre 50 capas y 350 modulos de proyeccion, y se distribuye en dos formatos: PEFT para Transformers/vLLM y MLX para Apple Silicon. Trabaja exclusivamente en polaco y acepta entradas de entre 1 y 4096 caracteres, devolviendo un informe de hasta 12.000 caracteres.

El modelo se publica como research preview, no promocionado a produccion. La model card advierte explicitamente de que no recupera fuentes, no verifica citas ni emite puntuaciones de credibilidad: solo redacta texto de borrador para revision humana. Esta etiqueta de estado y la ausencia de evaluacion semantica ligada al checkpoint publicado son relevantes para cualquiera que considere integrarlo en un flujo de moderacion o fact-checking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer autoregresivo Bielik-11B-v3.2-Instruct; rango 16, alpha 32, 50 capas, 350 modulos de proyeccion |
| Parametros totales | No disponible (adaptador; el modelo base completo no consta en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de 1 a 4096 caracteres; salida truncada a 12.000 caracteres (longitud de contexto en tokens no disponible) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PEFT en safetensors y formato MLX) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (adapter_config.json, adapter_model.safetensors) y MLX (mlx/) |

## Arquitectura y entrenamiento

El adaptador se monta sobre speakleash/Bielik-11B-v3.2-Instruct mediante LoRA con rango 16 y alpha 32, cubriendo 50 capas y 350 modulos de proyeccion. Es un adaptador de generacion exclusivamente: la cabeza clasificadora no se distribuye. La model card menciona tambien una variante MLX pensada para servir en Apple Silicon, ademas de la version PEFT para vLLM y Transformers.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO y procedimiento de ajuste) no estan disponibles en la informacion proporcionada. La unica referencia metodologica es que el checkpoint publicado corresponde a la iteracion @500 y que no tiene evaluacion semantica vinculada al checkpoint; los resultados historicos de @400 se reportan por separado y no deben interpretarse como rendimiento de @500. Las 120 familias selladas indicadas no fueron evaluadas.

## Capacidades

- Redaccion de borradores de informes de verificacion factual y desmentidos en polaco a partir de una afirmacion o publicacion.
- Contrato de salida JSON estable con los campos task, report, model_revision, input_hash y truncated.
- Generacion de texto en polaco exclusivamente; el parametro lang debe ser pl.
- Tramo de entrada controlado: entre 1 y 4096 caracteres; truncado marcado por el campo truncated en la respuesta.
- No soporta recuperacion de fuentes, verificacion de citas ni puntuacion de credibilidad.
- No es un modelo de tool calling ni de agentes; la model card indica explicitamente responder sin invocaciones a herramientas.
- Disponibilidad via API publica sin clave (POST https://projektlustro.eu/v1/disinfo/debunker), con limite de 30 peticiones por minuto por IP.

## Casos de uso

- Redaccion de borradores de fact-checking para redaccion humana: el modelo genera un informe o correccion en polaco a partir de una afirmacion; un editor revisa el texto antes de publicarlo.
- Triaje de medios sociales: una peticion por afirmacion detectada por una cola o clasificador separado; el informe resultante se adjunta como nota de moderacion sin decision automatica.
- Notas de moderacion adjuntas a publicaciones: el informe se archiva junto al contenido marcado, dejando la decision final en manos del moderador.
- Investigacion sobre generacion de informes de fact-checking en polaco: el contrato JSON estable y el campo input_hash facilitan la trazabilidad en experimentos.
- Integracion local en flujos de Transformers/vLLM: el adaptador PEFT se carga sobre Bielik-11B-v3.2-Instruct con PeftModel, util para entornos sin acceso a la API publica.
- Servicio de investigación en Apple Silicon: la variante MLX permite ejecutar el adaptador en hardware Apple sin GPU dedicada, usando la API publica como referencia funcional.
- Evaluacion de sistemas anti-desinformacion: el fallo cerrado de la API (422 para entradas invalidas, 429 por limite, 503 si el upstream no esta disponible) encaja en pipelines que necesitan distinguir entre ausencia de respuesta y respuesta fabricada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint @500 no tiene evaluacion semantica vinculada; los resultados historicos de @400 se reportan por separado y no se presentan como rendimiento de @500. Las 120 familias selladas no fueron puntuadas.

## Requisitos de hardware

- Adaptador PEFT: el checkpoint distribuido ocupa aproximadamente 1,0 GB en el repositorio; la VRAM total depende del modelo base Bielik-11B-v3.2-Instruct cargado en float16 o cuantizado, dato no disponible en la informacion proporcionada.
- Servicio publico: la API publica funciona sobre una L40S con escalado a cero; tras inactividad tarda aproximadamente dos minutos en arrancar.
- GPU recomendadas: L40S es la GPU indicada en el servicio publico; para ejecucion local se asume una GPU con capacidad para un modelo de aproximadamente 11B (recomendacion concreta no disponible).
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: Transformers con PEFT, vLLM y MLX (Apple Silicon); el adaptador no se distribuye en GGUF ni para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la API admite 30 peticiones por minuto por IP y el console web reintenta respuestas transitorias (408/500/502/503/504/524) con backoff exponencial abortable (2 s, x1.5, tope 6 s, limite de 15 minutos).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma tarea o tamano.

## Limitaciones y advertencias

- Estado research preview: no promocionado a produccion y sin evaluacion semantica ligada al checkpoint @500.
- No recupera fuentes, no verifica citas y no emite puntuaciones de credibilidad; se descarta su uso como veredicto autoritativo.
- No es apto para moderacion autonoma: no debe eliminar, ocultar ni reportar publicaciones de forma automatica.
- Solo polaco: cualquier lang distinto de pl provoca un error 422.
- Riesgo de alucinacion: pese a la instruccion de no inventar direcciones ni identificadores de fuentes, el modelo no dispone de mecanismos de verificacion externa.
- La API publica es fail-closed: devuelve 422 para entradas invalidas, 429 por limite de tasa (30 peticiones/minuto/IP) y 503 retryable si el upstream no esta disponible; no devuelve informes fabricados.
- El modelo base speakleash/Bielik-11B-v3.2-Instruct es de acceso restringido (gated); como alternativa la model card propone el mirror no restringido cpral/Bielik-11B-v3.2-Instruct-ungated.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de licencia; se recomienda revisar las condiciones del modelo base antes de uso en produccion.
- La cabeza clasificadora no se distribuye: no hay salida de puntuacion ni clasificacion asociada al adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Arokis/bielik-skuba-debunker
- Manifest del adaptador: https://huggingface.co/Arokis/bielik-skuba-debunker/blob/main/manifest.json
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Mirror no restringido del modelo base: https://huggingface.co/cpral/Bielik-11B-v3.2-Instruct-ungated
- Consola web del modelo: https://projektlustro.eu/model/bielik-skuba-debunker/
- Referencia de la API: https://projektlustro.eu/model/debunker-api.html
- Endpoint publico: https://projektlustro.eu/v1/disinfo/debunker
