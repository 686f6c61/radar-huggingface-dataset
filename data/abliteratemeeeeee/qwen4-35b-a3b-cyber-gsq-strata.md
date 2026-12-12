# abliteratemeeeeee/Qwen4-35B-A3B-Cyber-GSQ-Strata

## Resumen

Qwen4-35B-A3B-Cyber-GSQ-Strata es un paquete de conversion al motor Strata del modelo sergiogmn/Qwen4-35B-A3B-Cyber, un ajuste fino orientado a ciberseguridad sobre la base Qwen4-35B-A3B de Alibaba. Lo publica el usuario abliteratemeeeeee como conversion comunitaria lista para servir, partiendo de los cuantizados GSQ-RCO-IQ3_XXS del publicador original y conservando los pesos sin modificar. Su interes radica en que permite ejecutar un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos sobre el motor Strata, que incorpora cache de expertos, cache de prompt y PLE, en lugar de sobre llama.cpp convencional.

El modelo hereda la arquitectura MoE de la familia Qwen4 (trunk de 40 capas segun la vista incluida en el pack) y una ventana de contexto de 262.144 tokens segun el perfil de servicio incluido. El repositorio pesa 29 GB y se distribuye en formato Strata (binarios de expertos y dense) mas un GGUF de trunk para el modo nativo. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque el ajuste fino de ciberseguridad no esta abliterado y el autor sugiere aplicar un vector de control en tiempo de ejecucion.

Es relevante para desarrolladores que quieran desplegar un modelo especializado en ciberseguridad con un consumo de VRAM contenido gracias a la cuantizacion IQ3_XXS y a la gestion de cache de expertos, y que dispongan de hardware consumer de gama alta. No obstante, se trata de una conversion de un tercero, sin benchmarks publicados ni garantias de calidad mas alla de las mediciones de velocidad del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), trunk de 40 capas segun la vista incluida |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3.000 millones (denominacion A3B) |
| Longitud de contexto | 262.144 tokens (segun el perfil de servicio incluido) |
| Tipos de cuantizacion | GSQ-RCO-IQ3_XXS (expertos en IQ3_S-heavy), tensores dense en Q8_0 convertidos a BF16 con --compat-bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (pack/experts.bin, pack/dense.bin) y GGUF (trunk40) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parametros totales de los que se activan unos 3.000 millones por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. La conversion a Strata separa los expertos enrutados (11,3 GB en codificacion nativa IQ3_S-heavy) de los tensores dense y del trunk (0,63 GB convertidos a BF16 con --compat-bf16), y anade la maquinaria de PLE, cache de expertos y cache de prompt del motor Strata. El pack incluye ademas una vista de trunk de 40 capas en GGUF (15,5 GB) para el modo --native.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el ajuste fino Cyber empleo RLHF o DPO. El autor original (sergiogmn) realizo el ajuste fino en ciberseguridad sobre la base Qwen4-35B-A3B, y esta conversion no modifica los pesos. La innovacion tecnica destacable es el uso del motor Strata con cache de expertos: al concentrarse el conjunto caliente de expertos en cache, el rendimiento mejora a lo largo de la sesion (curva de calentamiento de ~60-70 tok/s en frio hasta 120+ tok/s en caliente). El autor advierte de una restriccion critica: las fuentes GSQ-RCO cuantizan los tensores dense a Q8_0 y el motor exige BF16 en esa parte, por lo que --compat-bf16 es obligatorio en esta familia de cuantizados.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto largo (262.144 tokens).
- Razonamiento y conocimiento especializado en ciberseguridad, heredado del ajuste fino Cyber.
- Capacidad de mezcla de expertos con activacion dispersa (3.000 millones activos de 35.000 millones totales).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Control de estilo y comportamiento en tiempo de ejecucion mediante vector de control (--control-vector-scaled con --cvec-mode project), aplicable porque el ajuste fino no esta abliterado.

## Casos de uso

- Analisis de codigo y deteccion de vulnerabilidades: el ajuste fino Cyber permite revisar fragmentos de codigo y configuraciones en busca de patrones inseguros, aprovechando la ventana de 262.144 tokens para procesar ficheros y repositorios completos en una sola pasada.
- Asistencia en respuesta a incidentes: el modelo puede resumir y correlacionar registros extensos (logs, trazas de red) dentro de su contexto largo, ayudando a identificar indicadores de compromiso en sesiones de triaje.
- Generacion de informes de seguridad: redaccion de resumenes tecnicos y recomendaciones de mitigacion a partir de hallazgos de escaneo, con el modelo servido via API compatible con endpoints.
- Formacion y concienciacion: generacion de escenarios y explicaciones sobre tecnicas de ataque y defensa para equipos de seguridad, en un entorno controlado y con la licencia Apache-2.0 que permite uso interno.
- Despliegue en estaciones de trabajo con GPU consumer: gracias a la cuantizacion IQ3_XXS y a la cache de expertos del motor Strata, cabe en tarjetas de 16 GB como la RTX 5070 Ti, lo que permite entornos de analisis locales sin depender de la nube.
- Prototipado de asistentes especializados: integracion en pipelines internos de CI/CD o en herramientas de revision automatica mediante el servidor Strata (strata serve) y su API compatible con endpoints.
- Experimentacion con tecnicas de control de comportamiento: el vector de control en tiempo de ejecucion permite ajustar el tono y las restricciones del modelo sin reentrenar, util para equipos que investigan alineamiento y moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta mediciones de velocidad en su hardware (RTX 5070 Ti 16 GB, Ryzen 5950X, 32 GB RAM, motor 0.1.77): 133 tok/s en decodificacion en frio con contexto corto inmediatamente tras la carga, y una curva de calentamiento en sesiones largas (frio ~60-70 tok/s hasta 120+ tok/s en caliente) porque el conjunto de expertos de 11,3 GB excede ligeramente el presupuesto de una tarjeta de 16 GB junto con el trunk y la KV cache.

## Requisitos de hardware

- VRAM estimada: el pack completo pesa 29 GB en disco, pero en ejecucion el conjunto de expertos (11,3 GB) mas el trunk y la KV cache condicionan el consumo; con cuantizacion IQ3_XXS y cache de expertos el autor lo ejecuta en una GPU de 16 GB.
- GPU recomendadas: RTX 5070 Ti 16 GB (medida por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 80 GB para mayor margen y sesiones largas sin penalizacion de calentamiento.
- Cabe en GPU consumer: si, en tarjetas de 16 GB como la RTX 5070 Ti, con la advertencia de que el conjunto de expertos roza el limite y provoca una curva de calentamiento en sesiones largas.
- Opciones de despliegue: motor Strata (strata serve con perfil JSON), que es el formato nativo del pack; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos ficheros.
- Latencia y throughput: 133 tok/s en decodificacion en frio con contexto corto; 120+ tok/s en caliente en sesiones largas segun el autor.
- Configuracion de servicio de referencia: --kv q4_0, --prefill 4096, --expert-cache auto, --kv-resident 4096, --kv-grow, --spec 2, contexto de 262k.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-GSQ-Strata (este) | 35.000 M | 3.000 M | 262.144 | Apache-2.0 | Strata + GGUF | Conversion comunitaria para motor Strata, cuantizacion IQ3_XXS |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35.000 M | 3.000 M | no disponible | Apache-2.0 | GGUF (GSQ-RCO) | Modelo original del ajuste fino Cyber, fuente de esta conversion |
| Qwen4-35B-A3B (base) | 35.000 M | 3.000 M | no disponible | Apache-2.0 | no disponible | Base sin ajuste de ciberseguridad de Alibaba |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de un tercero (abliteratemeeeeee), no una publicacion oficial de Qwen ni de sergiogmn; la calidad y el soporte dependen del autor de la conversion.
- No se han publicado benchmarks ni evaluaciones de calidad; solo hay mediciones de velocidad del autor.
- El ajuste fino Cyber no esta abliterado, por lo que puede rechazar peticiones o mostrar sesgos de seguridad; el autor sugiere un vector de control para modular el comportamiento, sin garantia de resultados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios tecnicos como ciberseguridad donde una recomendacion incorrecta puede tener consecuencias graves.
- Requiere el shard PLE del repositorio original (Qwen4-35B-A3B-Cyber-GSQ-RCO-IQ3_XXS-00002-of-00002.gguf), que no se re-sube en este repo; sin el, el pack no es funcional.
- La conversion nativa sin --compat-bf16 falla con fuentes GSQ-RCO; es obligatorio usar --compat-bf16, lo que limita la portabilidad a otros motores.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano.
- En GPU de 16 GB el conjunto de expertos excede el presupuesto y provoca una curva de calentamiento que degrada la latencia en sesiones largas.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado en ciberseguridad debe revisarse por personal cualificado antes de aplicarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliteratemeeeeee/Qwen4-35B-A3B-Cyber-GSQ-Strata
- Modelo base (ajuste fino Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF del modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Proyecto Strata (motor y herramientas de conversion): no disponible como enlace concreto en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles
