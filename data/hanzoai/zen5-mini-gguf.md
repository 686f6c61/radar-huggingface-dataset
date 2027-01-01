# hanzoai/zen5-mini-gguf

## Resumen

Zen 5 Mini (GGUF) es un modelo de la familia Zen 5 distribuido por Hanzo AI como "Hanzo AI Edition", una derivacion empresarial y agentica del maestro canonico `zenlm/zen5-mini-gguf`, orientada a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. El repositorio `hanzoai/zen5-mini-gguf` es un repositorio de documentacion y metadatos de especificacion: no aloja ficheros de pesos GGUF en la actualidad. Su referencia upstream declarada es `MiniMax-M2.5`.

La relevancia inmediata del repositorio es limitada para despliegue: no contiene pesos descargables, no publica numero de parametros, ventana de contexto ni benchmarks, y tiene cero descargas y cero likes en el momento de la consulta. Para obtener pesos reales de la familia Zen 5, la propia model card remite a `zenlm/zen5`, que ofrece pesos de 9B en formato MLX 4-bit. La licencia declarada es Apache-2.0, lo que facilita su integracion en productos comerciales sujeto a las obligaciones de atribucion del NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (referencia upstream declarada: MiniMax-M2.5) |
| Parametros totales | no disponible (la model card menciona pesos Zen 5 de 9B en `zenlm/zen5`, no atribuibles con certeza a este repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nombre del repositorio y tag `gguf`); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (etiqueta del repositorio); el repositorio no contiene ficheros de pesos |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones o cabezas de atencion. La model card unicamente declara como referencia upstream `MiniMax-M2.5`, sin aportar detalles sobre el proceso de entrenamiento de Zen 5 Mini.

Tampoco se documentan volumen de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF, DPO o similares. El repositorio se presenta explicitamente como documentacion y metadatos de especificacion, con verificacion de integridad mediante un fichero `SHA256SUMS` y atribucion legal mediante `NOTICE` y `LICENSE`.

## Capacidades

- Generacion de texto: no disponible; la model card no describe capacidades funcionales.
- Razonamiento y matematicas: no disponible.
- Generacion y analisis de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible; el etiquetado como distribucion "agentica" sugiere uso en agentes, pero no se documenta ninguna capacidad concreta.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.
- Integracion con infraestructura propietaria: la model card indica que la edicion Hanzo esta pensada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

## Casos de uso

- Evaluacion de la familia Zen 5 antes de desplegar: el repositorio sirve como punto de entrada documental para revisar licencia, atribucion y verificacion de integridad (`SHA256SUMS`) antes de decidir si se adopta el modelo en un entorno corporativo.
- Cumplimiento y auditoria de licencias: al declarar Apache-2.0 con fichero `NOTICE` y referencia upstream explicita, el repositorio permite a un equipo legal trazar la cadena de derivacion (finetune de `zenlm/zen5-mini-gguf`) antes de distribuirlo en un producto.
- Integracion en Hanzo Cloud: la edicion esta orientada a `api.hanzo.ai` y `hanzo-engine`, por lo que su uso previsto es el consumo mediante la API gestionada de Hanzo en lugar de un despliegue local de pesos.
- Referencia para pipelines de agentes empresariales: la model card califica la distribucion como "enterprise & agentic", lo que apunta a escenarios de agentes multi-paso, aunque las capacidades concretas de tool calling no estan documentadas.
- Onboarding de desarrolladores en el ecosistema Zen LM: los enlaces a `zenlm.io`, Zoo Labs Foundation y Zoo Network permiten localizar la documentacion y los pesos alternativos (por ejemplo, `zenlm/zen5` en MLX 4-bit para hardware Apple).
- Archivo y trazabilidad de versiones: el registro de digests SHA-256 y la relacion de finetune respecto al modelo base permiten reproducir y verificar builds en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no publicarse el numero de parametros ni los niveles de cuantizacion, no es posible estimar requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar que quepa en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: el formato declarado es GGUF, por lo que en teoria seria compatible con llama.cpp y Ollama, pero el repositorio no contiene ficheros de pesos, por lo que no hay despliegue posible desde esta fuente.
- Latencia y throughput estimados: no disponible.
- Alternativa practica: la model card remite a `zenlm/zen5` para pesos de 9B en MLX 4-bit, formato orientado a Apple Silicon (serie M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| hanzoai/zen5-mini-gguf | no disponible | no disponible | GGUF (etiqueta) | Apache-2.0 | No: repositorio solo de documentacion |
| zenlm/zen5-mini-gguf (base) | no disponible | no disponible | GGUF | no disponible en esta ficha | Referenciado como maestro canonico |
| zenlm/zen5 | 9B (segun la model card citada) | no disponible | MLX 4-bit | no disponible en esta ficha | Si, pesos descargables |
| MiniMax-M2.5 (upstream declarado) | no disponible | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita a lo declarado en la model card; no hay datos de rendimiento ni de contexto para ninguno de los modelos listados en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene ficheros de pesos GGUF: no es desplegable tal cual y cualquier intento de descarga de pesos desde esta URL fallara.
- No se publican parametros, contexto, idiomas ni arquitectura, lo que impide evaluar el modelo tecnicamente con los datos disponibles.
- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas equivalentes.
- Riesgo de alucinacion y sesgos: no evaluables sin datos de entrenamiento ni evaluaciones publicadas.
- El campo de idiomas del repositorio esta vacio; no se garantiza soporte de castellano ni de otros idiomas.
- La licencia Apache-2.0 es permisiva y permite uso comercial, pero exige conservar avisos de copyright y el fichero NOTICE; la cadena de derivacion respecto a `zenlm/zen5-mini-gguf` debe verificarse antes de redistribuir.
- El repositorio registra cero descargas y cero likes y fue creado el 2027-01-01, por lo que no existe validacion de la comunidad ni historial de mantenimiento.
- La referencia upstream a `MiniMax-M2.5` no viene acompanada de detalles de licencia de ese modelo en la informacion disponible; conviene revisar el NOTICE y el LICENSE del maestro canonico antes de produccion.
- El etiquetado "agentic" no esta respaldado por documentacion de tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen5-mini-gguf
- Modelo base (maestro canonico): https://huggingface.co/zenlm/zen5-mini-gguf
- Pesos Zen 5 9B en MLX 4-bit: https://huggingface.co/zenlm/zen5
- NOTICE del modelo base: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen5-mini-gguf/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
