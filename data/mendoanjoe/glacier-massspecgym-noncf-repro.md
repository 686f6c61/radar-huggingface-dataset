# mendoanjoe/glacier-massspecgym-noncf-repro

## Resumen

`mendoanjoe/glacier-massspecgym-noncf-repro` no es un modelo de lenguaje entrenado, sino un repositorio de reproduccion experimental asociado al articulo GLACIER: Rethinking Mass Spectrum Prediction as an Object Detection Problem (arXiv:2606.29161v2). Lo publica el usuario mendoanjoe con el objetivo de replicar el entrenamiento del modelo GLACIER sobre el conjunto de datos MassSpecGym, en concreto una ejecucion con semilla 1 y sin ajuste fino contrastivo (non-CF), evaluada sobre el pliegue MCES oficial.

El repositorio contiene la configuracion de lanzamiento fijada (pinned) y la instrumentacion necesaria para reproducir el experimento, apoyandose en el commit `e2fc3a95022b585bc372f4e5b63ae3a2ca3b97c6` del repositorio oficial del grupo Coley (`coleygroup/ms-pred`). El estado declarado en la model card es "inconclusive": no se entreno ningun modelo porque la creacion de computo remoto devolvio un error 403 Forbidden, y no se publica ningun checkpoint.

Por tanto, este repositorio debe interpretarse como material de auditoria y trazabilidad de un protocolo experimental de espectrometria de masas (prediccion de espectros, recuperacion por masa y bootstrap de espectros), no como un artefacto de inferencia listo para usar. Su relevancia actual es metodologica: documenta de forma explicita la separacion entre experimento preparado y resultados ejecutados, algo poco habitual en repositorios de reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; el articulo de referencia plantea la prediccion de espectros como problema de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publica checkpoint) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: fija la configuracion de lanzamiento para reproducir el entrenamiento de GLACIER segun el articulo arXiv:2606.29161v2, usando el commit `e2fc3a95022b585bc372f4e5b63ae3a2ca3b97c6` del repositorio `coleygroup/ms-pred`. El planteamiento del articulo reformula la prediccion de espectros de masas como un problema de deteccion de objetos, si bien la model card no detalla capas, dimensiones ni numero de parametros.

El protocolo experimental concreto incluye: entrenamiento con semilla 1 sin ajuste fino contrastivo, evaluacion sobre el pliegue MCES oficial de MassSpecGym, recuperacion de masas con pool fijo (fixed-pool mass retrieval) y un bootstrap de espectros de 20.000 remuestreos al 99,9%. No se especifican el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO, porque el objeto de estudio no es un modelo de lenguaje. La ejecucion quedo en estado inconcluso por un error 403 al crear computo remoto, de modo que no existen resultados de entrenamiento ni checkpoint publicado.

## Capacidades

- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Reproduccion experimental: contiene scripts y configuracion para relanzar el entrenamiento GLACIER non-CF con semilla fija.
- Prediccion de espectros de masas (objetivo del articulo de referencia, no ejecutado en este repositorio).
- Recuperacion por masa con pool fijo sobre MassSpecGym.
- Bootstrap estadistico de espectros con 20.000 remuestreos al 99,9%.
- Trazabilidad de protocolo: documenta el estado de ejecucion frente a los resultados esperados.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Auditoria de reproducibilidad: un revisor puede comparar la configuracion fijada en este repositorio con el commit oficial de `coleygroup/ms-pred` para verificar que el protocolo non-CF y la semilla 1 se aplican de forma consistente.
- Base para relanzar el experimento: un equipo con acceso a computo puede tomar la configuracion pinned y ejecutar el entrenamiento que aqui fallo por el 403, obteniendo el checkpoint ausente.
- Verificacion del pliegue MCES: permite comprobar que la particion de evaluacion usada coincide con la oficial de MassSpecGym, evitando fugas de datos en comparaciones posteriores.
- Analisis del bootstrap de espectros: los 20.000 remuestreos al 99,9% sirven como referencia metodologica para estudios de intervalos de confianza en prediccion espectral.
- Docencia en metodologia cientifica: el repositorio ejemplifica como separar experimento preparado de resultados ejecutados, util en cursos de ciencia reproducible.
- Integracion en pipelines de espectrometria de masas: una vez entrenado el modelo subyacente, el protocolo de recuperacion por pool fijo puede adaptarse a tareas de identificacion de compuestos en metabolomica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El estado del repositorio es "inconclusive" y no existe checkpoint entrenado, por lo que no hay metricas de recuperacion, MCES ni bootstrap que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados).
- GPU recomendadas: no disponible; el fallo documentado es de creacion de computo remoto (403 Forbidden), no de capacidad de GPU.
- Ajuste en GPU de consumo: no evaluable sin checkpoint.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama o TGI no son pertinentes para un repositorio de reproduccion sin pesos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de reproduccion de GLACIER sobre MassSpecGym, ni se dispone de datos de parametros, contexto o rendimiento de este artefacto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No contiene ningun modelo entrenado ni checkpoint: no puede usarse para inferencia.
- El estado declarado es "inconclusive" por un error 403 Forbidden al crear computo remoto; los resultados del articulo no se han replicado aqui.
- Depende de un commit concreto de un repositorio externo (`coleygroup/ms-pred`); cambios aguas arriba pueden romper la reproducibilidad.
- No se documentan sesgos, porque no hay modelo que evaluar; el riesgo principal es de interpretacion: citar este repositorio como si aportara resultados seria un error.
- Licencia MIT: permite uso comercial del codigo y la configuracion, pero no otorga derechos sobre pesos inexistentes ni sobre el articulo de referencia.
- Ambito limitado a espectrometria de masas; no es extrapolable a tareas de NLP, vision o agentes.
- Sin garantias de mantenimiento: creado y actualizado el 2026-11-30 en una unica sesion, con 0 descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mendoanjoe/glacier-massspecgym-noncf-repro
- Estado y protocolo de ejecucion: https://huggingface.co/datasets/mendoanjoe/glacier-massspecgym-repro-results/blob/main/STATUS.md
- Articulo GLACIER (arXiv): https://arxiv.org/abs/2606.29161v2
- Repositorio oficial del grupo Coley (commit fijado): https://github.com/coleygroup/ms-pred/tree/e2fc3a95022b585bc372f4e5b63ae3a2ca3b97c6
- ML Intern (entorno de ejecucion citado en la model card): https://hf.co/chat?mode=ml-intern
