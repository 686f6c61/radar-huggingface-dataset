# llmkat/drafter

## Resumen

`llmkat/drafter` (publicado tambien como `llmkat/llama-draft`) es un modelo borrador de 8,87 millones de parametros disenado especificamente para decodificacion especulativa sobre los modelos `llmkat/llama` y `llmkat/qwen3`, con los que comparte tokenizer. No es un modelo de proposito general: es una herramienta de validacion (test fixture) que propone el token clave correcto tras cada puntero y el token `<miss>` en cualquier otro caso, de forma que el motor de inferencia acepta y rechaza borradores en un patron fijo y determinista.

Su proposito es verificar la correccion de implementaciones de decodificacion especulativa en servidores como vLLM o SGLang. Dado que la salida final del modelo grande no debe cambiar al activar el borrador, cualquier desviacion indica un fallo en la gestion del bloque de KV-cache del motor, no una diferencia de redondeo. El autor senala que cada token correcto gana por unos 39 nats, un margen enorme que hace inequivoca la deteccion de errores.

Por su tamano (menos de 9 millones de parametros) y su naturaleza sintetica, no compite con modelos generativos reales. Su relevancia es de ingenieria: permite a desarrolladores de motores de inferencia y de pipelines de serving comprobar de forma reproducible que la decodificacion especulativa no altera la salida y que las flags del servidor funcionan como se espera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tags del repo) |
| Parametros totales | 8.870.283 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se distribuye como un transformer con arquitectura de la familia Llama, en formato safetensors y cargable con la libreria `transformers`. Con 8,87 millones de parametros, su funcion es actuar como modelo borrador en decodificacion especulativa: propone varios tokens candidatos que el modelo grande verifica en una sola pasada. Comparte tokenizer con `llmkat/llama` y `llmkat/qwen3`, requisito imprescindible para que la verificacion de borradores sea valida.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, ni sobre si se aplicaron tecnicas de RLHF o DPO. Por la descripcion funcional (propone el token clave tras cada puntero y `<miss>` en el resto de casos), el comportamiento parece construido o ajustado de forma sintetica para producir un patron de aceptacion y rechazo fijo y verificable. No se documentan innovaciones adicionales como atencion lineal o decodificacion especulativa propia; el modelo es el objeto de prueba, no la innovacion.

## Capacidades

- Generacion de texto limitada a un comportamiento sintetico: emitir el token clave esperado tras cada puntero y `<miss>` en cualquier otro contexto.
- Servir como modelo borrador en decodificacion especulativa con vLLM (metodo `draft_model`).
- Validacion de motores de inferencia: comprobar que la salida del modelo grande no cambia al activar el borrador.
- Deteccion de fallos en la gestion de bloques de KV-cache (un token incorrecto implica lectura erronea del bloque, con un margen de unos 39 nats).
- Pruebas de integracion con SGLang y text-generation-inference (segun tags del repo).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Validacion de decodificacion especulativa en vLLM: lanzar `vllm serve llmkat/llama` con `--speculative-config` apuntando a este borrador y ejecutar `check.py` para confirmar que la salida no varia y que el patron de aceptacion/rechazo es el esperado.
- Pruebas de regresion en CI: integrar `check.py` en pipelines de integracion continua de un fork o wrapper de vLLM para detectar roturas en la gestion de KV-cache tras cambios en el codigo.
- Verificacion de implementaciones en SGLang: usar el borrador como fixture para comprobar que la ruta de decodificacion especulativa de SGLang produce resultados identicos al modo sin borrador.
- Auditoria de flags de servidor: el modelo permite comprobar que las opciones del servidor (numero de tokens especulativos, metodo de borrador) se aplican realmente y no se ignoran silenciosamente.
- Desarrollo de motores de inferencia alternativos: cualquier implementacion nueva de decodificacion especulativa puede contrastarse contra este borrador, cuyo comportamiento determinista facilita el diagnostico.
- Formacion y documentacion: ejemplo minimo y reproducible para explicar como funciona la decodificacion especulativa y como se verifica su correccion sin depender de un modelo grande real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta el margen de aproximadamente 39 nats por token correcto frente a tokens incorrectos, que es una medida de separacion de logits, no un benchmark de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (8,87 millones de parametros, aproximadamente 35 MB en fp32 o 18 MB en fp16), aunque en la practica se carga junto al modelo grande que verifica los borradores.
- GPU recomendadas: cualquier GPU capaz de ejecutar el modelo grande; el borrador apenas anade carga de memoria. Se ha probado con vLLM, que requiere GPU (A100, H100, L40S, RTX 4090, etc. segun el modelo principal).
- Cabe en cualquier GPU consumer, incluida una RTX 3060 de 12 GB, siempre que el modelo grande tambien quepa.
- Opciones de despliegue: vLLM (metodo `draft_model`), SGLang y text-generation-inference segun los tags; tambien es cargable con `transformers`.
- Latencia y throughput: no disponibles. El beneficio de la decodificacion especulativa depende del modelo grande y del numero de tokens especulativos configurado (el ejemplo usa 3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llmkat/drafter | 8,87 M | no disponible | Borrador de prueba para decodificacion especulativa | MIT | Hugging Face |
| Modelos borrador convencionales (p. ej. variantes pequenas de Llama) | cientos de millones a miles de millones | variable | Acelerar inferencia real | variable | Hugging Face |
| Modelos generativos pequenos (p. ej. Llama 3.2 1B) | 1,2 mil millones | 128k | Generacion de texto real | licencia Llama | Hugging Face |

No se dispone de datos de rendimiento comparables. La comparativa es estructural: `llmkat/drafter` no busca acelerar cargas reales ni generar texto util, sino validar motores de inferencia, por lo que no es sustituible por un borrador de produccion.

## Limitaciones y advertencias

- No es un modelo de proposito general: su salida esta restringida a un patron sintetico y no debe usarse para generacion de texto real.
- Solo funciona con modelos que compartan su tokenizer (`llmkat/llama` y `llmkat/qwen3`); no es reutilizable con otros modelos.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue porque el modelo no esta pensado para esas tareas.
- Licencia MIT, que permite uso comercial y modificacion, pero el uso previsto es exclusivamente de pruebas.
- El numero de descargas (55) y de likes (0) es muy bajo, lo que sugiere poca validacion externa; conviene revisar el repositorio de GitHub del autor para conocer el estado del proyecto.
- La fecha de creacion indicada (2026) debe tratarse con cautela; verificar la version concreta antes de integrarla en un pipeline.
- No se documentan requisitos de contexto ni limites de longitud; el comportamiento en secuencias largas no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmkat/drafter
- Modelo principal: https://huggingface.co/llmkat/llama
- Modelo alternativo compatible: https://huggingface.co/llmkat/qwen3
- Repositorio y documentacion del proyecto: https://github.com/sansblues/llmkat
