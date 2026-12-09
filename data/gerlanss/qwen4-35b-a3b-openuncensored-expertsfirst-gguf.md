# gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF es una cuantizacion GGUF de precision mixta publicada por el usuario gerlanss a partir del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado sin censura del modelo Qwen4-35B-A3B de Alibaba. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 55.518.065.792 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que permite un rendimiento cercano a modelos densos de mayor tamano con un coste de computo mucho menor por token.

Esta version concreta esta disenada para inferencia local en hardware de consumo modesto: segun la model card, se ejecuta en una RTX 3060 de 12 GB de VRAM junto con 32 GB de RAM del sistema. Para lograrlo, el autor aplica cuantizacion mixta agresiva (IQ2_XS e IQ2_S en las proyecciones de los expertos enrutados, IQ4_NL en la tabla de embeddings) y un empaquetado "ExpertsFirst" que separa los tensores de expertos del resto de pesos en shards independientes.

La relevancia de esta ficha radica en que documenta un caso practico de cuantizacion extrema de un MoE grande para consumer GPU, con datos de benchmark reales medidos por el autor (50 tokens/s en frio y 65 tokens/s en caliente sobre RTX 3060) y un runtime especifico, RustingStrata, que habilita el reparto de capas MoE entre VRAM y RAM del host. La licencia declarada es Apache 2.0, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; empaquetado ExpertsFirst |
| Parametros totales | 55.518.065.792 (55,5 B) |
| Parametros activos | Aproximadamente 3 B por token (sufijo A3B del nombre) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision), cache KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards numerados + proyector de vision separado de 614 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE) de Qwen4, con 40 capas MoE segun la model card. La variante OpenUncensored modifica 78 tensores respecto al checkpoint original (presumiblemente para eliminar el alineamiento de rechazo), y esta cuantizacion los recuantiza desde los pesos BF16 del fork, mientras que los 804 tensores sin cambios reutilizan las cargas cuantizadas del build ExpertsFirst original. El resultado es un artefacto de 23,59 GB distribuido en tres shards: el primero contiene 75 tensores de expertos enrutados, el segundo los 45 restantes mas el resto de pesos del modelo, y el tercero aloja la tabla de embeddings por capa de 11,52 GB en IQ4_NL.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el checkpoint original. La innovacion tecnica destacable de este artefacto es el empaquetado "ExpertsFirst" junto con el runtime RustingStrata, que permite habilitar host share para las 40 capas MoE y mantener en VRAM solo lo imprescindible, posibilitando la ejecucion en una GPU de 12 GB. El proyector de vision se sirve como archivo separado en Q8_0, lo que confirma capacidades multimodales de entrada imagen-texto.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de prompts largos (hasta 65.536 tokens de contexto en el preset de referencia).
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y se incluye un proyector de vision de 614 MB.
- Razonamiento con modo de pensamiento desactivable: el benchmark del autor se ejecuto con "reasoning disabled", lo que implica que el modelo soporta un modo de razonamiento explicito activable.
- Capacidad de seguir instrucciones y mantener conversaciones (tag "conversational").
- Compatibilidad con endpoints tipo OpenAI: el servidor RustingStrata expone la API en http://127.0.0.1:18787/v1, lo que permite integrarlo con clientes compatibles con la API de OpenAI.
- Variante sin censura: el checkpoint OpenUncensored elimina los rechazos del alineamiento original, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: el modelo esta optimizado para ejecutarse en una RTX 3060 de 12 GB con 32 GB de RAM, lo que permite desplegar un MoE de 55 B en hardware asequible sin depender de la nube.
- Asistentes conversacionales de contexto largo: con 65.536 tokens de ventana, puede mantener conversaciones multi-turno con documentacion extensa adjunta, resumenes de reuniones o historiales de soporte sin truncar.
- Procesamiento de documentos con imagenes: gracias al proyector de vision, puede extraer y razonar sobre contenido de capturas, diagramas o formularios escaneados en flujos de digitalizacion.
- Prototipado de aplicaciones sin restricciones de contenido: la naturaleza sin censura del checkpoint lo hace adecuado para investigacion sobre seguridad, red teaming y generacion de contenido creativo adulto o sensible, siempre con las salvaguardas externas oportunas.
- Experimentacion con cuantizacion extrema de MoE: sirve como caso de estudio reproducible para investigadores que quieran medir el impacto de IQ2_XS/IQ2_S en calidad frente a BF16, con datos de benchmark y scripts incluidos en el repo.
- Servicio de API local compatible con OpenAI: al exponer /v1, puede integrarse como backend en herramientas de desarrollo (IDEs, chatbots, pipelines de automatizacion) que ya hablan el protocolo de OpenAI, sin coste de API.
- Evaluacion de runtimes alternativos: el preset RustingStrata y el benchmark.json permiten comparar el rendimiento de este runtime frente a llama.cpp o vLLM en el mismo hardware.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del benchmark local del autor, ejecutado en Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, con RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV en Q8, una peticion simultanea, 4 hilos, host share 2 y MTP desactivado. Cada ejecucion uso un prompt de 32.744 tokens y genero 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Time to first token |
|---|---:|---:|---:|
| Frio | 1 | 50,03 | 34,78 s |
| Caliente | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Las muestras individuales en caliente fueron 58,99, 65,32 y 67,47 tokens/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB de VRAM en el caso de referencia (RTX 3060), con el resto del modelo (hasta 23,59 GB en total) repartido en RAM del sistema mediante host share para las 40 capas MoE.
- RAM del sistema: 32 GB en la configuracion probada; el preset de referencia asume ese minimo.
- GPU recomendadas: RTX 3060 12 GB (probada), RTX 4070 Ti / 4080 / 4090 (mas margen para cache KV y contexto), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM combinadas con 32 GB de RAM; en tarjetas de 24 GB (RTX 3090/4090) se podria mantener mas parte del modelo en VRAM y reducir la presion sobre el host.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime de referencia, con binario Windows x86_64 y preset strata.toml), y potencialmente otros runtimes GGUF como llama.cpp u Ollama, aunque no se documenta compatibilidad explicita en la informacion disponible.
- Latencia y throughput: 50,03 tokens/s en frio con TTFT de 34,78 s; 65,32 tokens/s en caliente con TTFT de 0,197 s (mediana), todo con una sola peticion concurrente y 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B OpenUncensored ExpertsFirst (esta ficha) | 55,5 B | ~3 B | 65.536 | Apache 2.0 | GGUF en HF, runtime RustingStrata |
| Qwen4-35B-A3B (base original) | 35 B nominales (55,5 B reales) | ~3 B | no disponible | Apache 2.0 | Pesos en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5 B | ~3 B | no disponible | Apache 2.0 | Checkpoint BF16 en HF |

No se dispone de datos de rendimiento comparativo (benchmarks academicos) entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS e IQ2_S en las proyecciones de expertos es extremadamente agresiva (2 bits efectivos); es previsible una degradacion de calidad frente al checkpoint BF16, especialmente en tareas de razonamiento complejo, matematicas y codigo.
- El modelo es una variante "uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido danino, ilegal o inapropiado. No es apto para produccion orientada al publico sin filtros y moderacion externos.
- El benchmark se ejecuto con razonamiento desactivado; el rendimiento con modo de razonamiento activo (mas tokens generados) no esta documentado.
- El rendimiento medido (50-65 tokens/s) corresponde a una unica peticion concurrente; el throughput con multiples usuarios no esta disponible.
- La compatibilidad esta validada con RustingStrata en Windows x86_64; el soporte en Linux/macOS y en otros runtimes GGUF no se documenta.
- El contexto de 65.536 tokens es la capacidad del preset, no necesariamente el maximo arquitectonico del modelo base, que no se detalla.
- Los idiomas soportados no estan declarados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el caracter sin censura del checkpoint puede incumplir politicas de plataformas o normativas locales segun el caso de uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion de baja precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision concreta del checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR de correccion CUDA host-share en Windows: https://github.com/RustingStudio/RustingStrata/pull/227
