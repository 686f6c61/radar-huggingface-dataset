# jcbtc/Ornith1.5-Ciru-Halo-Agent-vllm-strix-halo

## Resumen

Ornith1.5-Ciru-Halo-Agent es una distribucion cuantizada y optimizada del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario jcbtc bajo el proyecto Ciru. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue orientado especificamente a hardware AMD Strix Halo (arquitectura gfx1151) sobre ROCm y vLLM. El paquete integra pesos en safetensors, kernels numericos propios, decodificacion especulativa DFlash2 y un conjunto de perfiles de cache y planificacion ajustados para exprimir un presupuesto de memoria unificado.

El modelo base es un Mixture of Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (la nomenclatura A3B), con capacidades de vision y texto (pipeline image-text-to-text) y una ventana de contexto de 262.144 tokens. La contribucion de Ciru se centra en el runtime: perfiles de cache KV de 44 GiB y un perfil experimental de 16 GiB, ocho slots de planificador, decodificacion especulativa con cache de borradores multimodal y politicas de atencion adaptativas (K0/K3/K7) que se seleccionan segun la longitud de contexto.

Es relevante ahora porque demuestra que un MoE multimodal de 35B puede servirse con concurrencia real y contexto completo en una maquina de escritorio con memoria unificada, un escenario historicamente reservado a GPUs de datacenter. El repositorio ocupa 25,2 GB y se distribuye con licencia MIT, lo que facilita su uso comercial, aunque la documentacion de rendimiento es fragmentaria y mayoritariamente interna al proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (modelo base Ornith-1.5-35B-A3B), con runtime vLLM y decodificacion especulativa DFlash2 |
| Parametros totales | 35.000 millones (aprox., segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aprox., segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos cuantizados (nivel exacto no disponible); perfiles de cache KV de 44 GiB y 16 GiB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas MoE de 35B totales y unos 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria elevada. La variante Ciru no modifica los pesos en su semantica, sino que anade una capa de runtime: kernels de convolucion, residual y RMSNorm con barreras de sincronizacion explicitas, atencion particionada por consulta, preservacion de la aritmetica empaquetada de un solo token en las recurrencias Q8/Q16 y una cache de borradores multimodal que usa posiciones fisicas de secuencia mientras mantiene las posiciones rotatorias originales.

El pipeline de decodificacion especulativa DFlash2 combina un modelo borrador con el modelo objetivo, con cadencias de prefill configurables (16), umbrales (8192) y tamanos de chunk (1120). La planificacion nativa acotada permite que las respuestas en curso sigan decodificando mientras llegan prompts largos, a costa de aumentar el TTFT de los recien llegados. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Procesamiento de vision: entrada image-text-to-text con soporte de imagenes intercaladas en la conversacion.
- Tool calling y function calling, con pruebas de continuacion de imagen, herramienta y artefacto documentadas.
- Modo de razonamiento explicito (etiquetas think) activable y desactivable por configuracion.
- Ejecucion agentica multi-paso con hasta ocho peticiones concurrentes en el planificador.
- Continuacion de artefactos y reentrada de direcciones nativas en flujos de agente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de atencion al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos o historiales completos gracias a los 262.144 tokens de ventana, con vision para adjuntos de capturas o facturas.
- Automatizacion de soporte tecnico con tool calling: integrado en vLLM sobre Strix Halo, puede invocar APIs de ticketing, consultar bases de conocimiento y encadenar varios pasos de diagnostico en una sola sesion.
- Procesamiento de documentacion tecnica con imagenes: extraccion y resumen de manuales que combinan texto y diagramas, aprovechando el pipeline image-text-to-text y el modo de razonamiento.
- Asistente de desarrollo en local: generacion y revision de codigo con contexto de repositorio amplio, desplegado en una estacion de trabajo AMD sin GPU de datacenter.
- Servicio de inferencia para equipos pequenos: con ocho slots concurrentes y throughput medido de 52,50 tokens/s en C2 y 151,85 tokens/s en C8, puede atender a un equipo interno con una sola maquina.
- Analisis de imagenes medicas o industriales asistido: clasificacion y descripcion preliminar de imagenes con razonamiento explicito, siempre con supervision humana dado el riesgo de alucinacion.
- Backend de agentes de larga duracion: la planificacion acotada mantiene respuestas existentes mientras llegan prompts nuevos, util en pipelines donde conviven tareas cortas y analisis de 128k tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados son mediciones internas del runtime Ciru:

| Medicion | Valor | Contexto |
|---|---|---|
| Throughput C2 | 52,50 tokens/s | Generacion nativa solapada, version 4.1.4 |
| Throughput C8 | 151,85 tokens/s | Generacion nativa solapada, version 4.1.4 |
| Throughput salida, perfil 16 GiB | 0,6 % a 1,6 % inferior al perfil 44 GiB | 1, 4 y 8 peticiones concurrentes |
| TG muestreado 512 tokens, 8k | -1,43 % | 4.1.3 frente a 4.1.2 |
| TG muestreado 512 tokens, 64k | +110,30 % | 4.1.3 frente a 4.1.2 |
| Throughput C8 en frio | -11,42 % | 4.1.3 frente a 4.1.2 |
| Calidad de codigo | +4,07 % (44 GiB); +5,89 % (16 GiB) | Comparativas de salida completa |
| Calidad JSON | +4,76 % (16 GiB) | Comparativas de salida completa |
| TTFT prompt nuevo 128k | 154,7 s (antes 114,5 s) | Piloto de llegada 8k/128k |
| Pausa maxima de entrega existente | 1,54 s (antes 5,63 s) | Piloto de llegada 8k/128k |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 25,2 GB en safetensors; el perfil de cache KV estandar reserva 44 GiB y el experimental 16 GiB, sobre memoria unificada.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con grafica integrada Strix Halo (gfx1151) y ROCm; presupuesto simulado de 64 GB en las pruebas documentadas.
- No cabe en GPUs de consumo convencionales con 8-24 GB de VRAM dedicada salvo cuantizaciones mas agresivas no documentadas.
- GPU de datacenter (A100, H100, RTX 4090): no se documenta soporte ni rendimiento en la informacion disponible.
- Despliegue: vLLM con wheels fijados por el proyecto Ciru; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia: TTFT de 154,7 s para un prompt nuevo de 128k durante una respuesta en curso; throughput de 52,50 tokens/s en C2 y 151,85 tokens/s en C8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue objetivo |
|---|---|---|---|---|---|
| Ornith1.5-Ciru-Halo-Agent | 35B totales / 3B activos | 262.144 | Si | MIT | AMD Strix Halo, vLLM/ROCm |
| Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | 262.144 | Si | no disponible | Generico |
| Alternativas MoE de 30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento son mediciones internas del proyecto Ciru, no comparaciones completas del modelo ni resultados de benchmarks estandar.
- El autor reconoce que la calidad agentica sin restricciones "permanece sin puntuar" (unscored) en varias versiones.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El perfil de 16 GiB es experimental y se valido con un presupuesto de memoria simulado, no en hardware real con esa restriccion.
- El rendimiento depende criticamente de la version del runtime Ciru; las actualizaciones han introducido regresiones de hasta el 38 % en TG con EOS natural.
- La reparacion de slots fisicos de DFlash se describe como "scoped runtime repair", no como una nueva puntuacion completa de agente ni una cualificacion KLD.
- El soporte esta limitado a hardware AMD Strix Halo con ROCm; no hay garantias en otras plataformas.
- Aunque la licencia es MIT, el modelo base puede tener condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Ornith1.5-Ciru-Halo-Agent-vllm-strix-halo
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio del proyecto Ciru: https://github.com/ciru-ai/ornith-ciru-halo-agent
- Pull request de la comunidad: https://github.com/ciru-ai/ornith-ciru-halo-agent/pull/2
- Notas de parche 4.1.7: PATCH-NOTES-4.1.7.md (en el repositorio del proyecto)
- Notas de parche 4.1.3: PATCH-NOTES-4.1.3.md (en el repositorio del proyecto)
- Instrucciones de instalacion: INSTALL.md (en el repositorio del proyecto)
- Resultados detallados: RESULTS.md (en el repositorio del proyecto)
- Validacion 4.1.6: evaluation/CIRU-V4.1.6-VALIDATION.json (en el repositorio del proyecto)
- Validacion 4.1.5: evaluation/CIRU-V4.1.5-VALIDATION.json (en el repositorio del proyecto)
- Validacion 4.1.4: evaluation/CIRU-V4.1.4-VALIDATION.json (en el repositorio del proyecto)
- Paper referenciado: arXiv:2602.06036
