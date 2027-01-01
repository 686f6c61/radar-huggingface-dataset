# hanzoai/zen5-coder-gguf

## Resumen

Zen 5 Coder (GGUF) es un modelo de lenguaje orientado a programacion distribuido por Hanzo AI bajo el identificador `hanzoai/zen5-coder-gguf`. Se presenta como una edicion empresarial y agentica derivada del maestro canonico `zenlm/zen5-coder-gguf`, pensada para su uso en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. La arquitectura declarada es un hibrido de MoE disperso (Zen 5 Hybrid Sparse MoE Coder), aunque el repositorio no publica el detalle interno de la mezcla de expertos ni el numero de parametros activos.

Un dato critico para evaluar el modelo es que este repositorio **no aloja pesos GGUF**: contiene unicamente documentacion y metadatos de especificacion. El autor redirige a `zenlm/zen5` para obtener pesos descargables de Zen 5 en formato MLX 4-bit (variante de 9B), que no equivale necesariamente al modelo coder ni al formato GGUF. Para una evaluacion tecnica real habria que acudir al repositorio maestro `zenlm/zen5-coder-gguf` y verificar tanto la disponibilidad de pesos como la correspondencia exacta de arquitectura y contexto.

La relevancia actual es limitada pero documental: sirve como referencia de que existe una distribucion Hanzo de un modelo coder de la familia Zen 5 bajo licencia Apache-2.0, pero no permite reproducir inferencia local ni validar capacidades sin acceder a los pesos del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Hybrid Sparse MoE Coder (MoE disperso hibrido; detalle interno no disponible) |
| Parametros totales | no disponible (la variante enlazada `zenlm/zen5` se etiqueta como 9B en MLX 4-bit) |
| Parametros activos | no disponible (arquitectura MoE sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (segun identificador); los pesos enlazados de Zen 5 estan en MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF declarado, pero no se alojan ficheros de pesos en este repositorio; pesos de referencia en `zenlm/zen5` en MLX 4-bit |

## Arquitectura y entrenamiento

La model card declara un diseno "Zen 5 Hybrid Sparse MoE Coder", es decir, una mezcla de expertos dispersa dentro de una arquitectura hibrida. No se especifica que componentes se combinan (por ejemplo, atencion estandar frente a atencion lineal o SSM), ni el numero de expertos, ni la tasa de activacion. Tampoco se publican el numero total de parametros, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

No hay informacion sobre el volumen de tokens de preentrenamiento, la mezcla de datos de codigo, la existencia de fases de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El repositorio se limita a metadatos de especificacion, verificacion de integridad mediante un fichero `SHA256SUMS` y atribucion de licencia.

## Capacidades

- Generacion de texto y codigo: el modelo se presenta explicitamente como "coder", por lo que la generacion de codigo es la capacidad principal declarada.
- Razonamiento y matematicas: no disponibles; no hay evidencia en la informacion proporcionada de que se hayan evaluado o declarado estas capacidades.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: indirectamente sugerido por la etiqueta "agentic distribution" y el uso declarado en `hanzo-engine`, pero sin documentacion tecnica que lo respalde.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso como documentacion y especificacion: el propio repositorio contiene metadatos, `NOTICE`, `LICENSE` y `SHA256SUMS`, por lo que su funcion practica en este repositorio es documental.

## Casos de uso

- Asistencia de autocompletado de codigo en entornos de desarrollo: el modelo se etiqueta como coder y sigue una licencia Apache-2.0 permisiva, adecuada para integraciones en IDEs, aunque su uso real requiere acceder a pesos del repositorio base, ya que este no los aloja.
- Documentacion y referencia de arquitectura interna: este repositorio sirve para que investigadores y equipos de infraestructura inspeccionen la especificacion, la licencia y los digestos de verificacion antes de adoptar la familia Zen 5 en una plataforma corporativa.
- Evaluacion previa a despliegues en la nube de Hanzo: el modelo se anuncia para Hanzo Cloud y `api.hanzo.ai`, por lo que equipos que consumen esos servicios pueden usar este repositorio para auditar la procedencia y los terminos de la distribucion.
- Generacion de codigo en pipelines de CI/CD: no se puede confirmar soporte de tool calling ni de formatos de salida estructurada, de modo que cualquier integracion requeriria validacion previa sobre los pesos reales.
- Prototipado en hardware Apple con MLX: el autor enlaza la variante `zenlm/zen5` en MLX 4-bit, lo que permite experimentacion local en macOS con un modelo de tamano reducido (etiquetado como 9B), aunque no necesariamente con el coder.
- Auditoria de cumplimiento de licencia: Apache-2.0 con fichero `NOTICE` y listado de atribuciones, util para procesos de revision legal en empresas que incorporan modelos de terceros a productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no publicarse el numero de parametros ni el contexto, no puede calcularse un rango fiable. Si se toma como referencia la etiqueta de 9B de `zenlm/zen5`, una cuantizacion 4-bit ocuparia del orden de 5 a 7 GB de VRAM unicamente en pesos, mas el coste adicional del contexto y de las estructuras MoE, pero esta cifra es una estimacion orientativa y no un dato oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependeria del numero real de parametros y del contexto efectivo, que no se publican.
- Opciones de despliegue: se anuncia formato GGUF, compatible en teoria con llama.cpp y Ollama, pero al no haber ficheros de pesos en el repositorio no se puede ejecutar la carga directa. La variante enlazada de Zen 5 usa MLX, por lo que su despliegue natural seria en hardware Apple mediante el framework MLX. No hay informacion sobre vLLM, TGI ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| hanzoai/zen5-coder-gguf (esta ficha) | no disponible (MoE hibrido) | no disponible | Apache-2.0 | No aloja pesos; solo documentacion |
| zenlm/zen5-coder-gguf (maestro) | no disponible en la informacion proporcionada | no disponible | Apache-2.0 (segun la model card) | Repositorio de referencia citado por el autor |
| zenlm/zen5 | 9B (etiqueta de la model card) | no disponible | no disponible en la informacion proporcionada | Si, pesos en MLX 4-bit |

No hay datos de rendimiento que permitan una comparativa cuantitativa con otros modelos coder de la misma categoria. Cualquier comparacion con modelos como Qwen2.5-Coder, DeepSeek-Coder o StarCoder requeriria benchmarks y especificaciones que no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Ausencia de pesos: el repositorio no contiene ficheros GGUF descargables. Es una restriccion de uso inmediato, no una advertencia menor.
- Datos tecnicos incompletos: no se publican numero de parametros, parametros activos, contexto, idiomas ni composicion de datos de entrenamiento, lo que impide dimensionar infraestructura o predecir rendimiento.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones independientes no puede caracterizarse el comportamiento del modelo en tareas de codigo o razonamiento.
- Sesgos: no disponibles; no hay documentacion sobre sesgos de datos, idiomas cubiertos o dominios de codigo evaluados.
- Correspondencia persona-modelo dudosa: la edicion Hanzo se describe como derivada del maestro `zenlm/zen5-coder-gguf`, pero el enlace de pesos apunta a `zenlm/zen5`, que podria ser un modelo distinto. Hay que verificar que los pesos obtenidos corresponden realmente al coder antes de usarlos en produccion.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar el `NOTICE` y las atribuciones del autor. En entornos empresariales conviene revisar el contenido del `NOTICE` por si incluye condiciones adicionales sobre marcas o atribucion.
- Falta de soporte comunitario: el repositorio registra 0 descargas y 0 likes en la fecha de la informacion, por lo que no hay validacion externa ni ecosistema de usuarios que haya probado el modelo en produccion.
- Sin garantias de mantenimiento: no se informa de versionado, hoja de ruta ni sistema de soporte tecnico asociado a esta distribucion.

## Enlaces

- Repositorio de la ficha: https://huggingface.co/hanzoai/zen5-coder-gguf
- Repositorio maestro citado: https://huggingface.co/zenlm/zen5-coder-gguf
- Pesos de referencia de Zen 5 (MLX 4-bit): https://huggingface.co/zenlm/zen5
- NOTICE del maestro: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/NOTICE
- LICENSE del maestro: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/LICENSE
- SHA256SUMS del maestro: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
