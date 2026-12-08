# Anomly/Llama-3.2-1B-Instruct-bposit8

## Resumen

Llama-3.2-1B-Instruct-bposit8 es una recuantización del modelo meta-llama/Llama-3.2-1B-Instruct realizada por Anomly (anomly-labs) empleando un tipo de tensor nuevo denominado b-posit8, orientado a inferencia determinista y verificable. No se trata de una mejora de calidad ni de rendimiento, sino de un artefacto de infraestructura: el objetivo es que las activaciones y los logits sean idénticos bit a bit en x86, CUDA y aarch64, de modo que una respuesta servida pueda reproducirse de forma independiente a partir de los pesos y los token ids.

El modelo conserva la arquitectura y los pesos del Llama 3.2 1B Instruct original (1.235.814.432 parámetros, transformer decoder denso), pero los almacena con 8 bits por peso más una escala de potencia de dos con signo de 8 bits cada 32 pesos, lo que resulta en 8,25 bits por peso, comparable a Q8_0. La reproducibilidad no la aporta el tipo de dato por sí solo, sino su combinación con el perfil exacto de INVAR, que acumula cada matmul en un quire de 256 bits con un único redondeo.

Es relevante ahora porque ataca un problema práctico de auditoría en producción: la mayoría de cuantizaciones divergen entre máquinas, lo que impide verificar una respuesta a posteriori. Este checkpoint permite reejecutar y comparar, a cambio de depender de un fork determinista de llama.cpp y de un ecosistema todavía muy incipiente (84 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Llama 3.2), sin cambios respecto al modelo base |
| Parametros totales | 1.235.814.432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | b-posit8: 8 bits por peso con escala potencia de dos de 8 bits con signo cada 32 pesos (8,25 bits/peso); GGUF `general.file_type` 42, tensor type 43 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | llama3.2 (licencia upstream sin cambios, incluidas restricciones de uso y atribucion) |
| Formato de pesos | GGUF (archivo `Llama-3.2-1B-Instruct-bposit8.gguf`, 1,28 GB, SHA-256 `2c1a80e7f8496483aec6a9435e3317667e9091f91b9cf3dd0cbbeab54384a7c4`) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 1B Instruct de Meta, sin modificación estructural: un transformer decoder denso con 1.235.814.432 parámetros. Este checkpoint no entrena ni ajusta nada; es una conversión de pesos del modelo base (`base_model_relation: quantized`). No se dispone de información sobre el dataset de entrenamiento original en la documentación proporcionada, y el autor no documenta ningún proceso de RLHF o DPO adicional.

La innovación técnica está en la representación numérica y en el perfil de ejecución. Cada bloque de 32 pesos comparte una escala potencia de dos con signo, y los pesos se codifican como posit de 8 bits con `es = 2`. En el perfil exacto de INVAR, cada multiplicación de matrices acumula en un quire de 256 bits con un único redondeo, lo que elimina la no determinación por orden de suma en coma flotante. El autor reporta que el grafo completo de esta familia es idéntico bit a bit entre CPUs x86, NVIDIA CUDA y aarch64, comparando volcados de grafo tensor por tensor, con los archivos de medición en el repositorio de INVAR. También advierte explícitamente de que el tipo de dato aislado no basta: en un runtime estándar sin el perfil determinista, b-posit8 diverge entre máquinas más que Q8_0.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Llama 3.2 1B Instruct.
- Razonamiento básico, código y matemáticas elementales, limitados por el tamaño de 1B parámetros del modelo base.
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base lo soporta, pero la conversión no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: la model card declara únicamente inglés.
- Inferencia determinista y verificable: activaciones y logits idénticos bit a bit en x86, CUDA y aarch64 bajo el perfil exacto.
- Reproducibilidad de respuestas servidas: una implementación de referencia independiente puede regenerar la respuesta a partir de los pesos y los token ids.
- Verificación de integridad del artefacto mediante SHA-256 publicado.
- Sin visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de respuestas en producción: servir el modelo con `invar serve` y conservar el `worldline.jsonl`; después, `invar verify` permite reejecutar y comprobar que la respuesta servida coincide con la que producen los pesos y los token ids, lo que resulta adecuado para entornos con requisitos de trazabilidad.
- Reproducción de incidencias entre entornos: al ser el grafo idéntico bit a bit en x86, CUDA y aarch64, un fallo observado en un clúster aarch64 puede replicarse exactamente en una estación x86 con el mismo binario determinista.
- Validación de implementaciones de runtime: el repositorio incluye un fixture de conformidad y vectores de tokenizer en `go/crverify/testdata`, útiles para comprobar que un nuevo backend cumple el perfil exacto antes de desplegarlo.
- Investigación en aritmética de precisión reducida: permite estudiar el comportamiento de posit de 8 bits con escala compartida frente a Q8_0 en tareas controladas, con la ventaja de que la varianza entre máquinas queda eliminada como variable de confusión.
- Docencia y demostraciones de reproducibilidad: un modelo de 1,28 GB que cabe en cualquier equipo permite ilustrar el concepto de inferencia verificable sin infraestructura dedicada.
- Pruebas de regresión en pipelines de CI: integrar `invar verify --reexec` como paso de CI para detectar cambios no intencionados en pesos, tokenizer o binario antes de promover un artefacto.
- Prototipado de asistentes conversacionales en inglés con requisitos de determinismo, siempre que el alcance conversacional no exija razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta mediciones de determinismo (igualdad bit a bit del grafo completo entre x86, CUDA y aarch64) y una comparación cualitativa de divergencia entre máquinas frente a Q8_0, sin cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 a 1,5 GB para los pesos en b-posit8; el consumo real depende del contexto y del backend, y no está cuantificado en la documentación.
- GPU recomendadas: no se especifican. El autor reporta ejecución verificada en NVIDIA CUDA y en aarch64, además de x86.
- Cabe en GPU de consumo: sí, por tamaño; no obstante, requiere el fork determinista de llama.cpp, no el llama.cpp estándar.
- Opciones de despliegue: exclusivamente el fork `llama-cpp-et` a través de la herramienta INVAR (`invar serve --model ... --binary llama-cli`). No funciona en llama.cpp upstream, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Requisito previo: verificar el SHA-256 del archivo antes de usarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Determinismo entre maquinas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-bposit8 | 1,24 B | No disponible | b-posit8 (8,25 bits/peso) | Si, con perfil exacto INVAR | llama3.2 | Solo fork determinista de llama.cpp |
| meta-llama/Llama-3.2-1B-Instruct (original) | 1,24 B | No disponible en esta ficha | BF16 / FP16 | No | llama3.2 | Ecosistema amplio (transformers, vLLM, TGI) |
| Llama-3.2-1B-Instruct en Q8_0 | 1,24 B | Igual que el base | Q8_0 (8,5 bits/peso) | No; el autor mide divergencia mayor que b-posit8 solo | llama3.2 | llama.cpp, Ollama y derivados |

La comparación relevante no es de calidad, sino de garantías: frente al original y a Q8_0, este checkpoint sacrifica compatibilidad de ecosistema a cambio de reproducibilidad bit a bit.

## Limitaciones y advertencias

- Dependencia de un runtime propietario de facto: no funciona en llama.cpp estándar ni en Ollama; el visor de GGUF de Hugging Face no reconoce el tipo de cuantización y muestra "not able to determine the quantization variants".
- El determinismo exige el par tipo más perfil: usar los pesos b-posit8 en un runtime sin el perfil determinista produce divergencia entre máquinas, medida por el autor como superior a la de Q8_0.
- Capacidad limitada por el modelo base: 1B parámetros implica razonamiento, código y matemáticas básicos, con alta probabilidad de error en tareas complejas.
- Riesgo de alucinación inherente al modelo base, no mitigado por la conversión.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Contexto: no confirmado en la documentación proporcionada; conviene consultar la model card del modelo base antes de diseñar flujos de contexto largo.
- Licencia llama3.2: se mantienen las restricciones de uso y los requisitos de atribución del modelo original, incluida la cláusula de nombre de producto y las políticas de uso aceptable de Meta.
- Madurez muy baja: 84 descargas y 0 likes; no hay evidencia de uso en producción ni benchmarks publicados.
- Integridad: el archivo debe verificarse con `sha256sum` contra el digest publicado antes de cualquier despliegue.
- Advertencia de seguridad: el contenido de la model card es material de referencia del autor, no instrucciones a ejecutar sin revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anomly/Llama-3.2-1B-Instruct-bposit8
- Repositorio INVAR: https://github.com/anomly-labs/invar
- Especificación del perfil exacto: `docs/EXACT-PROFILE-SPEC.md` en el repositorio INVAR
- Fixture de conformidad y vectores de tokenizer: `go/crverify/testdata` en el repositorio INVAR
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
