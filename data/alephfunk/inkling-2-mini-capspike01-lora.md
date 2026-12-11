# AlephFunk/inkling-2-mini-capspike01-lora

## Resumen

Inkling-2-Mini CAPSPIKE-01 es un conjunto de dos adaptadores LoRA de rango 32 entrenados sobre el modelo base thinkingmachines/Inkling-2-Mini por el usuario AlephFunk, en el contexto del proyecto MoralityLabAI/BPD. No se trata de un modelo completo, sino de pesos de adaptación PEFT que modifican el comportamiento del modelo base mediante aprendizaje por refuerzo con verificación (reinforcement learning respaldado por verificador) sobre gimnasios de investigación sintéticos sembrados públicamente. Los adaptadores se publican como copia de archivo de los experimentos CAPSPIKE-01 (PR #341) y se evaluaron en CAPSPIKE-02B.

El repositorio contiene dos especialistas: capspike01-phase5-research-final y capspike01-v2-3840-final, cada uno en formato PEFT (safetensors) y como LoRA GGUF nativo en f16 con 193 pares de tensores. Cada adaptador pesa aproximadamente 1,38 GiB en safetensors y 1,525 GiB en GGUF. Los pesos del modelo base no se incluyen; solo se distribuyen los deltas de adaptación.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin benchmarks publicados. Su interés radica en documentar un flujo de trabajo de RL verificado de coste cero sobre un modelo pequeño, más que en ofrecer un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer thinkingmachines/Inkling-2-Mini; rango 32, alpha 32, all-linear |
| Parametros totales | 818.792.448 (según safetensors del repo; corresponde a los adaptadores, no al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA GGUF en f16; el modelo base admite las cuantizaciones propias de llama.cpp (no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA nativo f16, 193 pares) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 con alpha 32 aplicados a todas las capas lineales (all-linear) del modelo base Inkling-2-Mini. Se entrenaron mediante reinforcement learning con verificador (verifier-backed RL) sobre gimnasios de investigación sintéticos sembrados públicamente, con un coste declarado de 0,00 dólares en APIs de pago y sin acceso a cohortes BPD selladas o protegidas. El entrenamiento se enmarca en la fase CAPSPIKE-01 (PR #341 del repositorio MoralityLabAI/BPD) y la evaluación en CAPSPIKE-02B (PR #346, commit fe0a83e5a88c8485938ac109da33d058162eab05).

La innovación técnica destacable es el flujo de exportación: los adaptadores se pueden adjuntar directamente a llama.cpp mediante la opción --lora usando los ficheros GGUF f16, o bien fusionarse antes de cuantizar mediante el script experiments/capspike01/local_export.py del repositorio BPD. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Adaptación de comportamiento del modelo base mediante RL verificado; las capacidades concretas dependen enteramente de thinkingmachines/Inkling-2-Mini, cuyas especificaciones no se detallan en la información proporcionada.
- Dos especialistas diferenciados: capspike01-phase5-research-final y capspike01-v2-3840-final, entrenados en fases distintas del experimento.
- Exportación a GGUF LoRA nativo para inferencia local con llama.cpp.
- Compatibilidad con el ecosistema PEFT para carga y fusión de adaptadores.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL verificado: reproducir el pipeline CAPSPIKE-01 cargando los adaptadores sobre Inkling-2-Mini y ejecutando los gimnasios sintéticos del repositorio BPD para comparar los dos especialistas.
- Inferencia local ligera: adjuntar los ficheros GGUF f16 con llama.cpp --lora en equipos sin GPU dedicada, aprovechando el tamaño reducido del adaptador (1,525 GiB) frente al modelo base.
- Experimentación académica con PEFT: usar los adaptadores como punto de partida para estudiar el efecto del rango 32 all-linear sobre un modelo pequeño en tareas de razonamiento verificable.
- Auditoría de artefactos de RL: verificar los checksums SHA-256 publicados en manifest.json para validar la integridad de los pesos en entornos de investigación reproducibles.
- Fusión y cuantización personalizada: emplear local_export.py para fusionar el adaptador con el modelo base y generar cuantizaciones propias adaptadas al hardware disponible.
- Docencia sobre adaptadores LoRA: ilustrar el ciclo completo de entrenamiento RL, exportación a GGUF y despliegue local con un caso real y de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; los adaptadores en sí ocupan aproximadamente 1,38 GiB (safetensors) o 1,525 GiB (GGUF f16) y se suman a los requisitos del modelo base Inkling-2-Mini.
- GPU recomendadas: no disponible; depende del modelo base y de la cuantización elegida.
- Viabilidad en GPU de consumo: no disponible; el tamaño del adaptador es reducido, pero el requisito real lo marca el modelo base.
- Opciones de despliegue: llama.cpp con --lora (soportado explícitamente), carga PEFT vía la librería peft, y fusión previa a cuantización mediante experiments/capspike01/local_export.py.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de RL verificado sobre modelos pequeños) con datos de rendimiento, licencia o disponibilidad que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar por separado thinkingmachines/Inkling-2-Mini; el repositorio solo contiene los deltas de adaptación.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; debe consultarse la licencia del modelo base y del repositorio BPD antes de cualquier uso en producción.
- Idiomas no especificados: no hay garantía de comportamiento multilingüe.
- Sin benchmarks ni evaluaciones independientes publicadas; el rendimiento real es desconocido.
- Artefacto de investigación con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Los datos de entrenamiento son gimnasios sintéticos sembrados públicamente; la generalización a dominios reales no está demostrada.
- El recuento de 818.792.448 parámetros corresponde a los tensores del repositorio (adaptadores), no al modelo base; no debe interpretarse como tamaño del modelo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlephFunk/inkling-2-mini-capspike01-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio BPD (MoralityLabAI): https://github.com/MoralityLabAI/BPD
- PR #341 (CAPSPIKE-01): https://github.com/MoralityLabAI/BPD/pull/341
- PR #346 (CAPSPIKE-02B): https://github.com/MoralityLabAI/BPD/pull/346
- Commit de evaluación: https://github.com/MoralityLabAI/BPD/commit/fe0a83e5a88c8485938ac109da33d058162eab05
