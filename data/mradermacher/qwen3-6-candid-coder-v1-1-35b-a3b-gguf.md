# mradermacher/Qwen3.6-Candid-Coder-V1.1-35B-A3B-GGUF

## Resumen

Qwen3.6-Candid-Coder-V1.1-35B-A3B-GGUF es la distribucion en formato GGUF, publicada por mradermacher, del modelo DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B. Se trata de una variante afinada sobre la familia Qwen3.5/3.6 orientada a generacion de codigo, razonamiento y uso de herramientas (tool calling), con enfasis en flujos de trabajo de agentes. El nombre "Candid" y las etiquetas "abliterated" y "uncensored" indican que el modelo base ha sido modificado para eliminar o reducir los mecanismos de rechazo y las capas de alineacion restrictivas.

El modelo cuenta con 35.505.251.456 parametros totales segun los pesos en safetensors, y el sufijo "A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token, aunque esta cifra no se confirma de forma explicita en la informacion disponible. El repositorio GGUF ocupa 242,9 GB e incluye un conjunto amplio de cuantizaciones estaticas, desde Q2_K (13,3 GB) hasta Q8_0 (37,9 GB), lo que permite desplegarlo en hardware muy diverso.

La relevancia de esta ficha radica en que el modelo es un artefacto de cuantizacion practico para usar en llama.cpp y entornos compatibles con endpoints, pero la informacion publicada es escasa: no hay model card detallada del modelo base, no se declaran benchmarks, la licencia no esta disponible y el unico idioma declarado es el ingles. Esto obliga a tratar cualquier evaluacion de rendimiento con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas sugieren transformer MoE de la familia Qwen3.5/3.6; "A3B" apunta a ~3B activos) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B, sin confirmacion oficial) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Las etiquetas del repositorio apuntan a la familia Qwen3.5/3.6, con marcas "kat-coder", "ornith", "sage" y "apex" que probablemente identifican etapas o variantes del pipeline de entrenamiento del autor original (DarkKitsune). El sufijo "A3B" en el nombre es consistente con una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token, pero el dato no aparece confirmado de forma explicita.

El modelo base ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos que busca neutralizar las direcciones de activacion asociadas a rechazos y respuestas restrictivas. Esto explica las etiquetas "abliterated", "uncensored" y "not-for-all-audiences". No se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo en multiples lenguajes, con etiquetas especificas de "coding" y "code" en el repositorio.
- Razonamiento multi-paso y modo de pensamiento (etiquetas "reasoning" y "thinking" implicitas en la familia Qwen3.x; la model card no las detalla).
- Uso de herramientas y function calling (etiquetas "tool-use" y "agent").
- Flujos de agente con multiples pasos y orquestacion de llamadas a herramientas.
- Generacion de texto general en ingles.
- Capacidades multilingues limitadas: solo se declara ingles.
- Comportamiento sin censura en las respuestas, derivado del proceso de abliteration.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar funciones, explicar codigo y proponer refactorizaciones; su naturaleza de codigo y su ventana de contexto (no confirmada) lo hacen adecuado para integrarse en extensiones tipo Continue o Cline mediante servidores compatibles con OpenAI.
- Agente autonomo de resolucion de tareas: gracias al soporte de tool calling y a las etiquetas de agente, puede encadenar llamadas a APIs, ejecutar comandos en sandbox y verificar resultados en pipelines de automatizacion.
- Generacion de tests y documentacion tecnica: util para producir suites de pruebas unitarias y docstrings a partir de fragmentos de codigo existentes, reduciendo el trabajo manual en repositorios grandes.
- Analisis de codigo legacy: con una ventana de contexto suficiente (no confirmada), puede resumir modulos extensos, detectar patrones obsoletos y proponer migraciones.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (21,8 GB) y Q5_K_M (25,4 GB) permiten ejecucion en GPUs de consumo alto o en configuraciones CPU+GPU con llama.cpp, sin depender de la nube.
- Investigacion sobre alineacion y robustez: al ser un modelo abliterated, sirve como caso de estudio para comparar comportamientos con y sin capas de rechazo en tareas de seguridad.
- Generacion de codigo en entornos con requisitos de privacidad: al poder ejecutarse en local, evita enviar codigo propietario a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead de contexto. Q2_K ~13,3 GB, Q4_K_M ~21,8 GB, Q8_0 ~37,9 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S/Q4_K_M; A100 40 GB o H100 para Q6_K y Q8_0; multiples GPUs para las cuantizaciones mayores.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints OpenAI; el repo declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos (segun el sufijo), el throughput deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-Candid-Coder-V1.1-35B-A3B (este) | 35,5B totales, ~3B activos (sugerido) | No disponible | No disponible | GGUF + safetensors en HF |
| Qwen2.5-Coder-32B-Instruct | 32,5B densos | 128K (segun model card oficial) | Apache 2.0 | GGUF, safetensors, multiples proveedores |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B totales, 2,4B activos (MoE) | 128K | DeepSeek License | GGUF, safetensors |
| Codestral-22B | 22B densos | 32K | MNPL (no comercial) | safetensors, GGUF comunitario |

La comparativa es orientativa: los datos del modelo de esta ficha son parciales y no se dispone de benchmarks que permitan una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar el repositorio del modelo base antes de utilizarlo en produccion.
- Modelo "abliterated" y "uncensored": puede generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en codigo, matematicas o razonamiento.
- Riesgo de alucinacion en codigo y en llamadas a herramientas, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- El proceso de abliteration puede degradar capacidades de razonamiento e instruccion en comparacion con el modelo original.
- La model card del repositorio GGUF es generica de mradermacher y no aporta informacion sobre el entrenamiento o la evaluacion del modelo base.
- Repositorio de 242,9 GB: requiere espacio en disco considerable y gestion cuidadosa de descargas multiparte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.6-Candid-Coder-V1.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/DarkKitsune/Qwen3.6-Candid-Coder-V1.1-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.6-Candid-Coder-V1.1-35B-A3B-i1-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Qwen3.6-Candid-Coder-V1.1-35B-A3B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
