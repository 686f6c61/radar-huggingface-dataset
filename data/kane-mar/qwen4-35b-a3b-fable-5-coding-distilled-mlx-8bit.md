# kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el usuario kane-mar en Hugging Face, derivado de la familia Qwen4 en su variante 35B-A3B y adaptado específicamente para tareas de código mediante un proceso de destilación denominado Fable 5 Coding Distilled. La distribución se realiza en formato MLX cuantizado a 8 bits, lo que indica que está pensado para su ejecución en hardware Apple Silicon (macOS) a través del framework MLX de Apple. El repositorio tiene un tamaño total de 59.0 GB.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño (35.000 millones de parámetros totales, 3.000 millones activos según la nomenclatura A3B) en equipos con memoria unificada, aplicando cuantización de 8 bits y un formato de pesos compatible con MLX. Su relevancia radica en la combinación de destilación orientada a código con despliegue local en cuantización agresiva, aunque la model card publicada por el autor es prácticamente vacía y no documenta detalles de entrenamiento, licencia ni rendimiento.

La información disponible proviene exclusivamente de los metadatos del repositorio; la model card no contiene descripción técnica, por lo que numerosos campos se recogen como "no disponible".

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`) sobre transformer; detalles no disponibles |
| Parámetros totales | 35B (según nomenclatura "35B-A3B" del nombre del repo; no verificado) |
| Parámetros activos | 3B (según nomenclatura "A3B" del nombre del repo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX), safetensors |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (8-bit) |

## Arquitectura y entrenamiento

El tag `qwen4_moe` y el nombre del repositorio indican una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen4, con 35B parámetros totales y 3B activos según la denominación del autor. No se dispone de información verificada sobre el número de expertos, el mecanismo de enrutamiento, la dimensión de las cabezas de atención ni la longitud de contexto nativa.

El sufijo "Fable-5-Coding-Distilled" sugiere un proceso de destilación orientada a generación de código, probablemente a partir de un modelo docente de mayor capacidad, pero no hay documentación en la model card sobre el dataset, el número de tokens de entrenamiento, la composición del corpus, ni si se emplearon técnicas como RLHF, DPO o destilación por logits. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta sección queda, por tanto, pendiente de documentación por parte del autor.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Enfoque declarado en código, derivado del proceso de destilación "Coding" indicado en el nombre.
- Razonamiento y matemáticas: no documentado explícitamente.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: limitado al inglés según el tag `en`.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Autocompletado y asistencia de código en local con Apple Silicon: el formato MLX 8-bit permite cargar el modelo en equipos Mac con memoria unificada suficiente, ofreciendo completado de código sin salida a la red.
- Generación de funciones y módulos en pipelines de desarrollo: el modelo puede emplearse vía la librería MLX como backend de un plugin de IDE, generando fragmentos a partir de prompts en inglés.
- Prototipado de asistentes de programación offline: al ejecutarse localmente, resulta adecuado para entornos con requisitos de privacidad y sin conexión a internet.
- Refactorización asistida: dado su enfoque en código, puede usarse para tareas de reescritura y simplificación de funciones, siempre que se valide el resultado con tests.
- Educación y aprendizaje de programación: sirve como tutor local para explicar fragmentos de código, aunque la falta de benchmarks impide garantizar calidad.
- Evaluación de destilaciones MoE: útil como objeto de estudio para investigadores que analicen el efecto de cuantizar a 8 bits un MoE de 35B activando 3B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, y el repositorio no aporta comparativas frente a modelos similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 59.0 GB, por lo que se necesita al menos esa cantidad de memoria unificada más overhead de ejecución (estimación orientativa: 64-70 GB).
- Hardware recomendado: equipos Mac con Apple Silicon y memoria unificada de 64 GB o superior (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max de 64-128 GB).
- GPU consumer NVIDIA: no aplicable directamente; el formato MLX está orientado a Apple Silicon. No es probable que quepa en GPU consumer de 24 GB en esta cuantización.
- Opciones de despliegue: librería MLX / MLX-LM en macOS. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit | 35B (3B activos, no verificado) | no disponible | no disponible | MLX safetensors 8-bit | Hugging Face (0 descargas) |
| Qwen3-30B-A3B | 30B (3B activos) | no disponible en esta ficha | Apache 2.0 (según documentación pública de Qwen) | safetensors / GGUF | Hugging Face |
| Qwen2.5-Coder-32B | 32B denso | 128K aprox. (según documentación pública) | Apache 2.0 (según documentación pública) | safetensors / GGUF | Hugging Face |

Nota: la comparativa se ofrece a título orientativo sobre la familia Qwen; para los modelos alternativos, los datos deben verificarse en sus respectivas model cards, ya que no provienen de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- La model card está vacía: no hay documentación sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Riesgo de alucinación no cuantificado: sin benchmarks ni pruebas de calidad publicadas.
- Idioma: solo se declara inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución; debe contactarse con el autor antes de usarlo en producción.
- El recuento de parámetros (35B/3B) procede del nombre del repositorio y no ha sido verificado por el autor.
- Cuantización a 8 bits: puede introducir degradación en tareas sensibles a precisión como matemáticas o razonamiento complejo.
- Formato MLX restringe el despliegue a Apple Silicon y excluye servidores Linux con NVIDIA sin reconversión.
- Repositorio con 0 descargas y 0 likes: disponibilidad y soporte comunitario nulos.
- Uso en producción de código requiere revisión humana y tests automatizados dados los riesgos de seguridad y corrección.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
