# datazoo/anofox-decide-models

## Resumen

Anofox Decide models es un repositorio espejo publicado por DataZoo que empaqueta artefactos de pesos de dos familias de modelos orientados a clasificación de texto y toma de decisiones: Julia-1 (de SupersonicLabs) y Laya (de convaiinnovations), este último en variantes multilingual y typed-decisions. No se trata de un modelo entrenado por DataZoo, sino de una réplica byte a byte de los checkpoints originales con licencia Apache-2.0, sin conversión ni cuantización de pesos, destinada a servir como fuente estable y verificable para el motor anofox-decide.

El repositorio incluye los pesos originales (F32 para Julia-1, F16 con temperatura F32 para laya-multilingual y F16 para laya-typed-decisions), tokenizer, configuraciones, model cards upstream, licencias y un manifest.json con revisiones, rutas, tamaños y SHA-256 de cada fichero. El tamaño total del repo es de 2,1 GB.

Su relevancia actual es de infraestructura más que de modelado: garantiza reproducibilidad y trazabilidad de artefactos para pipelines de decisión, con puertas de calidad explícitas (zero-change gate) que han bloqueado la publicación de versiones cuantizadas al detectar cambios en las decisiones emitidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos pertenecen a Julia-1 y Laya; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguna incluida; la cuantización está explícitamente excluida (fallan la zero-change gate: 19/400, 8/400 y 1/48 decisiones cambiadas). No hay defaults q8_0/q6_K ni alias opt-in |
| Idiomas soportados | no disponible (la variante laya-multilingual sugiere cobertura multilingüe, sin listado concreto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (F32 para julia-1; F16 y F16 con temperatura F32 para las variantes de laya); tag ggml en el repo |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de Julia-1 ni de Laya: la model card se centra en el proceso de empaquetado, no en el diseño de los modelos. Se sabe que los checkpoints upstream fijados de Laya contienen tensores en F16 (no BF16) y que el motor existente los ensancha sin pérdida a F32 al cargarlos. Julia-1 se mantiene en fp32.

El repositorio no realiza entrenamiento ni ajuste: replica byte a byte los artefactos originales, conserva las model cards upstream y añade una model card de espejo. Incluye grafos sin pesos y mapas de tensores en la extensión, de modo que no se requiere conversión en el primer uso. El proceso de reconstrucción se ejecuta con `python3 tools/mirror_models/rebuild.py --output /absolute/staging/anofox-decide-models` desde el repositorio anofox-decide, con un lock de origen que fija cada fichero upstream. No se mencionan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Clasificación de texto (pipeline text-classification declarado en el repo).
- Toma de decisiones tipadas (variante laya-typed-decisions), orientada a emitir decisiones estructuradas verificables.
- Soporte multilingüe en la variante laya-multilingual (sin listado de idiomas).
- Verificación de integridad por SHA-256 de cada payload mediante manifest.json.
- Fallback controlado: si el espejo devuelve 404 o no es accesible, el motor recurre al upstream fijado; un desajuste de SHA-256 es terminal y no dispara fallback.
- No se declaran capacidades de generación abierta, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de tickets en producción: el modelo emite una decisión por ticket y la zero-change gate compara decisiones antes y después de cualquier cambio de artefacto, lo que permite auditar regresiones antes de desplegar.
- Enrutado de conversaciones en atención al cliente: la variante laya-multilingual clasifica entradas en varios idiomas y deriva cada caso al flujo adecuado.
- Validación de pipelines de decisión tipada: laya-typed-decisions produce salidas con tipos definidos, adecuadas para sistemas que exigen contratos estrictos de respuesta.
- Reproducibilidad en investigación: el manifest.json con SHA-256 permite reconstruir exactamente el entorno de evaluación de Julia-1 y Laya en cualquier máquina.
- Integración en CI/CD de modelos: el script de reconstrucción y el lock de origen permiten regenerar el espejo de forma determinista y comparar hashes como paso de verificación.
- Despliegue con requisito de licencia permisiva: al ser Apache-2.0 y conservar LICENSE y NOTICE, encaja en productos comerciales que exigen trazabilidad de licencias.
- Archivado a largo plazo: al no aplicar conversión ni cuantización, los artefactos sirven como referencia byte-idéntica de los checkpoints originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la tasa de decisiones cambiadas frente a los checkpoints originales: 19/400 para julia-1, 8/400 para laya-multilingual y 1/48 para laya-typed-decisions, todas ellas por encima del umbral de cero cambios exigido para publicar cuantizaciones.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de los pesos de Julia-1 y Laya, cuyo número de parámetros no se declara. El repo completo ocupa 2,1 GB, lo que da una cota superior del almacenamiento necesario para los artefactos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: motor anofox-decide (con carga de safetensors y ensanchado F16 a F32); el tag ggml sugiere soporte de ese ecosistema, pero no se documentan binarios ni alias cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anofox-decide-models (este repo) | no disponible | no disponible | Apache-2.0 | Hugging Face (datazoo) | Espejo byte-idéntico de Julia-1 y Laya, sin cuantización |
| SupersonicLabs/Julia-1 (upstream) | no disponible | no disponible | no disponible en la información | Hugging Face | Origen de los pesos F32 empaquetados |
| convaiinnovations/laya (upstream) | no disponible | no disponible | no disponible en la información | Hugging Face | Origen de las variantes F16 multilingual y typed-decisions |

No se dispone de datos de rendimiento ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo entrenado por DataZoo: cualquier limitación de Julia-1 o Laya se hereda sin cambios.
- La cuantización está excluida por fallo de la zero-change gate; no existen alias q8_0/q6_K ni variantes optimizadas para memoria.
- Los consumidores deben fijar un commit subido, nunca `main`; hasta que se suba, `hf_revision` es null y la extensión usa un placeholder TODO con fallback al upstream fijado.
- Un desajuste de SHA-256 es terminal y no activa fallback, lo que puede bloquear la carga si el artefacto se corrompe.
- No se documentan sesgos, riesgo de alucinación, cobertura de idiomas ni límites de contexto; al ser clasificación, el riesgo de alucinación no aplica del mismo modo que en generación, pero no hay evaluación publicada.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; las licencias de los modelos upstream no se detallan en la información disponible.
- El repositorio no incluye datos de benchmarks ni de rendimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/datazoo/anofox-decide-models
- Upstream Julia-1: https://huggingface.co/SupersonicLabs/Julia-1/tree/a85b127321d580d65176c89ced8273f305745d85
- Upstream Laya: https://huggingface.co/convaiinnovations/laya/tree/55cf4c4ebb4ebe31b2550e8bdf3bd21b99753851
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
