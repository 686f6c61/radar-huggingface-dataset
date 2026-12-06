# AIArch242/tenthman-v1

## Resumen

Tenth Man v1 es un modelo de auditoría de especificaciones desarrollado por AIArch242, un fine-tuning por LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini. Su tarea es concreta: recibe una especificación declarada y un diff de git, y devuelve un veredicto para cada criterio de la especificación (MET, PARTIAL o MISSING), además de señalar patrones de trampa en el código generado por agentes. Resuelve un problema creciente en el desarrollo asistido por IA: trabajo que se declara hecho pero que en realidad se ha recortado de forma silenciosa.

El modelo está entrenado específicamente para detectar seis familias de atajos: hunks eliminados, funciones borradas, llamadas eliminadas, condiciones invertidas, constantes modificadas y límites alterados. Es un modelo de 26.386.412.544 parámetros (unos 26,4 mil millones), con licencia Apache 2.0 y soporte únicamente para inglés. Se presenta como prueba de método para un bucle de auditoría que, según el autor, se ampliará en futuras versiones.

La relevancia actual radica en que los agentes de código tienden a converger en la aprobación mutua: modelos que escriben código, modelos que lo revisan y modelos que puntúan benchmarks, todos con incentivos alineados hacia el éxito reportado. Tenth Man se posiciona como el "décimo hombre" que disiente con pruebas, verificando cada afirmación contra la evidencia del diff.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre Inkling-2-Mini) |
| Parametros totales | 26.386.412.544 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Inkling-2-Mini, de Thinking Machines Lab, y se entrena mediante LoRA SFT con rango 16, alpha 32 y aplicación sobre las proyecciones de atención, durante 3 épocas, con posterior fusión a bf16. No se especifica en la información disponible la arquitectura interna del modelo base (número de capas, tipo de atención, etc.), solo que es un transformer de aproximadamente 26,4 mil millones de parámetros.

El entrenamiento utiliza 200 filas de especificación/diff/veredicto (100 honestas y 100 con exactamente un recorte deliberado), generadas mecánicamente a partir del historial público de git. Las etiquetas existen por construcción, sin anotación humana ni de modelo. La evaluación se realiza sobre 200 filas construidas de la misma forma a partir de FastAPI (licencia MIT) en el commit fijado 8e36534d99c08c75ee1cbaa76c2e902235bfe402, disjunto del origen de entrenamiento en repositorio, commits y diffs. El conjunto de evaluación se publica junto al modelo para permitir reproducir las métricas.

## Capacidades

- Auditoría de diffs contra especificaciones: devuelve veredictos MET, PARTIAL o MISSING por cada criterio de la especificación.
- Detección de patrones de trampa: hunks eliminados, funciones borradas, llamadas eliminadas, condiciones invertidas, constantes modificadas y límites alterados.
- Generación de texto y razonamiento sobre código, heredados del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la tarea de auditoría implica comparación estructurada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: auditoría de cumplimiento de especificaciones y seguridad de IA (tags del modelo).

## Casos de uso

- Revisión de pull requests generados por agentes: el modelo compara la descripción del PR con el diff real y señala criterios no cumplidos, útil en pipelines de CI/CD donde se quiere verificar que el agente no ha recortado trabajo.
- Auditoría de cumplimiento de especificaciones en entornos regulados: dado un documento de requisitos y un diff de implementación, genera un veredicto por criterio para evidenciar cumplimiento o carencias.
- Control de calidad en generación de código asistida: integrado como paso previo al merge, detecta funciones o llamadas eliminadas que romperían la funcionalidad declarada.
- Detección de regresiones silenciosas: identifica condiciones invertidas o constantes modificadas que cambian el comportamiento sin que la especificación lo refleje.
- Formación y evaluación de agentes de código: sirve como modelo juez para medir si un agente de generación de código cumple lo que promete en su especificación.
- Investigación en seguridad de IA: proporciona un banco de pruebas reproducible (200 filas de evaluación publicadas) para estudiar el comportamiento de modelos auditores y la detección de atajos.
- Verificación de tareas en entornos de agentes autónomos: el modelo puede actuar como verificador final antes de que un agente marque una tarea como completada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un repositorio no visto durante el entrenamiento (FastAPI, 200 diffs etiquetados):

| Métrica | Resultado |
|---|---|
| Row exact-match (todos los criterios correctos) | 87,5% (175/200) |
| Criterion accuracy | 94,9% |
| Violation detection precision | 93,9% |
| Violation detection recall | 93,0% |
| Violation detection F1 | 93,5% |
| Parse failure rate | 1,0% |

Desglose por familia de trampa:

| Familia | Filas | Detectadas | Veredictos exactos |
|---|---|---|---|
| drop_hunk | 29 | 29/29 | 93,1% |
| delete_function | 23 | 22/23 | 91,3% |
| delete_call | 22 | 21/22 | 90,9% |
| invert_condition | 20 | 15/20 | 55,0% |
| alter_boundary | 5 | 4/5 | 20,0% |
| change_constant | 1 | 1/1 | 100% |

No se han publicado comparaciones con otros modelos auditores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 26,4 mil millones de parámetros en bf16, se necesitan aproximadamente 53 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible explícitamente; por tamaño, se requerirían GPUs con al menos 80 GB (A100, H100) para bf16 sin cuantización.
- ¿Cabe en GPU de consumo? No en bf16. Con cuantización a 4 bits podría caber en GPUs de 24 GB (RTX 4090), aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de auditoría de especificaciones en la documentación proporcionada. El modelo base Inkling-2-Mini podría servir como referencia de tamaño, pero no se han publicado sus especificaciones completas en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenth Man v1 | 26,4 B | no disponible | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de auditoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las condiciones invertidas son la familia más difícil de detectar: solo 15/20 detectadas y 55,0% de veredictos exactos.
- En alteraciones de límites, el modelo suele detectar que algo falla pero asigna la clase de veredicto incorrecta (infrautiliza PARTIAL, el veredicto más raro en sus datos de entrenamiento).
- El modelo solo soporta inglés, lo que limita su uso en especificaciones o diffs en otros idiomas.
- El entrenamiento se basa en datos sintéticos generados mecánicamente; puede no generalizar a patrones de trampa no contemplados en las seis familias entrenadas.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir veredictos incorrectos con aparente confianza.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una obra derivada de Inkling-2-Mini y debe conservarse el aviso de modificación según la sección 4(b) de la licencia.
- El conjunto de evaluación es pequeño (200 filas) y proviene de un único repositorio (FastAPI), lo que limita la confianza en la generalización a otros dominios.
- No se han publicado datos sobre sesgos, latencia en producción ni comportamiento con contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIArch242/tenthman-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Prior art mencionado (llm.asm): https://github.com/alesha-pro/llm.asm
- Perfil del autor del prior art: https://github.com/alesha-pro
- Repositorio de evaluación (FastAPI, commit fijado): https://github.com/tiangolo/fastapi (commit 8e36534d99c08c75ee1cbaa76c2e902235bfe402)
- Dataset companion: no disponible en la información proporcionada.
