# mradermacher/Nanbeige4.3-3B-RP-Uncensored-i1-GGUF

## Resumen

Nanbeige4.3-3B-RP-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Nanbeige4.3-3B-RP-Uncensored, publicada por el usuario mradermacher. Se trata de un derivado de la familia Nanbeige 4.3 de 3B parametros, ajustado para roleplay (RP) y con las restricciones de contenido relajadas (uncensored). El repositorio no incluye model card propia: la unica informacion disponible son los metadatos de la cuantizacion y el enlace al modelo base.

El modelo base es un transformer denso de aproximadamente 3.000 millones de parametros (el campo de parametros del repo indica 1.421.266, cifra que no es coherente con un modelo de 3B y que probablemente refleja un recuento parcial o erroneo). No se dispone de informacion sobre arquitectura detallada, contexto, datos de entrenamiento ni licencia en la informacion proporcionada.

La relevancia de esta publicacion es practica: ofrece los pesos del modelo en formato GGUF con un conjunto amplio de niveles de cuantizacion (desde IQ1_S hasta Q6_K), lo que permite ejecutarlo en hardware de consumo. Al estar recien creado y sin descargas, debe considerarse un artefacto de disponibilidad temprana y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer denso, familia Nanbeige 4.3) |
| Parametros totales | aproximadamente 3B (segun nombre del modelo; el repo indica 1.421.266, dato no coherente) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, quantize_version 2, output_tensor_quantised 1) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre, se trata de un modelo de la familia Nanbeige 4.3 con aproximadamente 3.000 millones de parametros, presumiblemente un transformer denso, pero no hay confirmacion de capas, atencion, tokenizador ni contexto maximo.

Respecto al entrenamiento, el sufijo RP-Uncensored indica un ajuste fino orientado a roleplay con filtros de contenido reducidos o eliminados. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de destilado o merging empleado por el autor del modelo base (master-is-six). La cuantizacion la ha realizado mradermacher con imatrix (matriz de importancia) y la herramienta de conversion a GGUF indicada en los metadatos.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y narrativa.
- Conversaciones multi-turno con mantenimiento de personaje, segun el ajuste RP declarado.
- Generacion creativa sin las restricciones de contenido habituales (uncensored), lo que incluye contenido para adultos.
- Capacidades de razonamiento, codigo y matematicas: no verificadas ni documentadas para este ajuste.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base Nanbeige tiene origen chino, pero no se confirma el soporte de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Roleplay conversacional local: el ajuste RP y el tamano de 3B permiten ejecutar el modelo en un portatil con GPU de consumo, manteniendo sesiones de rol con contexto moderado.
- Escritura creativa asistida: generacion de narrativa y dialogos sin las restricciones de contenido de modelos alineados, util para ficcion adulta o generos oscuros.
- Prototipado de chatbots con personalidad: al ser GGUF y caber en VRAM reducida, sirve para iterar rapidamente en diseno de personajes y prompts de sistema.
- Experimentacion con cuantizaciones agresivas: el repositorio ofrece IQ1_S e IQ2_XXS, utiles para medir la degradacion de calidad en entornos con menos de 2 GB de VRAM.
- Base para ajuste fino adicional: al estar disponible en GGUF no es ideal para fine-tuning, pero el modelo base original (safetensors) puede servir como punto de partida para LoRA.
- Evaluacion comparativa de ajustes uncensored: permite contrastar el comportamiento de un 3B sin alineacion frente a modelos alineados del mismo tamano en tareas de rechazo y seguridad.
- Despliegue en entornos aislados sin conexion: al ser un fichero GGUF autonomo, se puede distribuir en equipos sin acceso a red para demos o pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con IQ1_S/IQ2_XXS; 2-2,5 GB con Q4_K_M; 3-3,5 GB con Q6_K (estimacion a partir del tamano de 3B, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o A100 para mayor velocidad y contexto.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas; las cuantizaciones IQ1/IQ2 permiten incluso GPUs integradas con poca memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored (i1-GGUF) | ~3B | no disponible | no disponible | GGUF | Ajuste RP sin censura, cuantizaciones multiples |
| Llama 3.2 3B Instruct | 3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alineado, multilingue, ecosistema amplio |
| Qwen2.5 3B Instruct | 3B | 32K | Apache 2.0 (segun version) | safetensors, GGUF | Buen rendimiento en codigo y multilingue |
| Phi-3.5-mini | 3,8B | 128K | MIT | safetensors, GGUF | Razonamiento y codigo, alineado |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no hay datos de rendimiento del modelo evaluado para contrastar.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo elevado de alucinacion y de contenido inapropiado al tratarse de un ajuste uncensored sin alineacion.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base podria tener restricciones no declaradas.
- Idiomas no confirmados: el rendimiento en castellano es incierto y probablemente inferior al de modelos multilingues alineados.
- Contexto desconocido: no se puede garantizar el soporte de conversaciones largas.
- Cuantizaciones muy agresivas (IQ1_S, IQ2_XXS) degradan notablemente la coherencia; no recomendadas para produccion.
- Repositorio sin descargas ni validacion: no hay evidencia de que los ficheros funcionen correctamente ni de que la cuantizacion sea fiel al modelo original.
- El recuento de parametros del repo (1.421.266) no cuadra con un modelo de 3B, lo que sugiere metadatos incompletos o erroneos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-RP-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
