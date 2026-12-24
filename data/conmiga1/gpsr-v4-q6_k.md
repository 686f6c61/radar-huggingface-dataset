# conmiga1/GPSR-v4-Q6_K

## Resumen
SKUBA GPSR v4 — Q6_K es una artefacto cuantizado en formato GGUF v3 del modelo GPSR v4 de SKUBA, un parser de comandos para robótica basado en la familia Qwen2 (identificada como Qwen2.5-Coder-3B, aunque el autor indica que el checkpoint original no está verificado). Con aproximadamente 3,1 mil millones de parámetros y un fichero de 2.538.167.040 bytes (unos 2,36 GiB), convierte instrucciones de robot en lenguaje natural en arrays JSON de acciones estructuradas según el esquema legacy v4 de SKUBA.

El modelo no ejecuta percepción, reconocimiento de voz, navegación ni acciones físicas: esas tareas quedan en manos de otros componentes del robot. Su función es extraer acciones y entidades de comandos como "How many bottles are on the table?" y devolverlas en un array JSON validable. Está afinado a partir de un merged checkpoint (`gpsr-coder3b-multi-v4-merged`) y un adaptador QLoRA v4 sobre el checkpoint v3, y se distribuye bajo licencia Qwen Research.

Es relevante para desarrolladores e investigadores que necesitan evaluar la extracción de comandos GPSR (Gesture/Command-Understanding, Perception, and Spatial Reasoning) con un planificador de tareas que valide el esquema antes de la ejecución. No obstante, el propio autor advierte de que el modelo puede omitir pasos, introducir restricciones no soportadas o generar salida malformada, y no reclama ningún resultado de benchmark para este artefacto Q6_K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformador decoder-only, ~3,1B parámetros) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (GGUF v3) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Qwen Research License (uso de investigación/evaluación; uso comercial requiere licencia separada) |
| Formato de pesos | GGUF v3 (`gpsr-v4-Q6_K.gguf`) |

## Arquitectura y entrenamiento
El artefacto se basa en la arquitectura Qwen2, un transformador causal decoder-only de aproximadamente 3,1B parámetros, según los metadatos del Hub (3.085.938.688 parámetros totales). La model card indica que la familia reportada es Qwen2.5-Coder-3B, pero deja constancia de que el checkpoint upstream original no ha sido verificado, ni si corresponde a la variante Base o Instruct ni su revisión exacta; por ese motivo omite el campo `base_model` en Hugging Face.

El linaje de entrenamiento documentado es el siguiente: el checkpoint fusionado `gpsr-coder3b-multi-v4-merged` deriva del checkpoint padre inmediato `gpsr-coder3b-multi-v3-merged` y del adaptador QLoRA `gpsr-coder3b-multi-v4-qlora/final`. A ese checkpoint fusionado se le aplicó conversión a GGUF y cuantización Q6_K. Quedan sin verificar la composición y permisos del dataset de entrenamiento, los hiperparámetros de ajuste, la revisión de la herramienta de conversión, el comando exacto de cuantización y el linaje completo anterior a v4. El prompt de sistema incluido (`system_prompt.txt`, de la constante `LEGACY_V4_PROMPT`) procede de la integración de SKUBA y no se ha contrastado de forma independiente con el script de entrenamiento original.

## Capacidades
- Generación de texto orientada a la extracción de comandos de robot en lenguaje natural.
- Conversión de comandos a arrays JSON de acciones múltiples según el esquema legacy v4 de SKUBA.
- Extracción de entidades (objetos, cantidades, ubicaciones) a partir de la frase de usuario.
- Salida en formato JSON estructurado, pensada para validación con un planificador de tareas que verifique el esquema antes de ejecutar.
- Uso conversacional en un turno mediante mensaje de sistema y mensaje de usuario con el formato `Parse this robot command: <frase>`.
- Decodificación greedy recomendada (`temperature = 0`).
- Compatibilidad con `endpoints_compatible` y runtimes GGUF como llama.cpp.
- No dispone de visión, audio, tool calling, modo thinking ni capacidades de agente autónomo según la información disponible.

## Casos de uso
- Validación de esquemas en un planificador de tareas robótico: el modelo devuelve un array JSON que un validador comprueba antes de pasar las acciones al componente de navegación o manipulación. Es su uso previsto explícito.
- Investigación en extracción de comandos GPSR: permite evaluar la calidad de la extracción de acciones y entidades frente a un conjunto de pruebas etiquetado, con el prompt y la decodificación fijos (`temperature = 0`).
- Integración en una pipeline de robótica con reconocimiento de voz previo: una vez transcrito el comando en inglés, el modelo produce las acciones estructuradas para el módulo de ejecución.
- Prototipado de interfaces de control por voz para robots de servicio: al separar el parser del hardware, se puede sustituir o iterar el componente lingüístico sin tocar la navegación ni la percepción.
- Evaluación de pérdidas de información en la traducción de esquemas: el modelo genera acciones legacy v4 que SKUBA traduce a su esquema de planificador actual; esa traducción puede ser lossy y sirve para estudiar qué información se preserva.
- Ejecución local en equipos modestos: al estar cuantizado en Q6_K y ocupar unos 2,36 GiB, permite desplegar el parser en un portátil o en un ordenador embebido junto al robot sin GPU de datacenter.
- Pruebas de robustez de parsing: con frases ambiguas o incompletas se puede analizar cuándo el modelo omite pasos o añade restricciones no soportadas, antes de llevar el componente a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark para este artefacto Q6_K, y que las mediciones de memoria y tiempo de inferencia del 24 de diciembre proceden de un despliegue separado en Hugging Face con cuantización de 4 bits, por lo que no describen a este Q6_K. Las evaluaciones previas en Q6_K requieren documentar conjunto de pruebas, prompt, ajustes de decodificación y resultados antes de incluir puntuaciones.

## Requisitos de hardware
- El fichero GGUF pesa 2.538.167.040 bytes (unos 2,36 GiB) en cuantización Q6_K; la VRAM o RAM necesaria para inferencia será algo superior a ese tamaño por los estados de KV y las estructuras del runtime. No se han publicado mediciones de memoria para este artefacto.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3060 de 6 GB, RTX 4060, RTX 4090) puede alojar el fichero; la cifra de 4 GB es una estimación basada en el tamaño del fichero, no un dato medido.
- En CPU, el uso de RAM esperado es ligeramente superior a los 2,36 GiB del fichero; no hay datos publicados de throughput.
- Opciones de despliegue: runtimes compatibles con GGUF, en particular llama.cpp, según recomienda la model card. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face; no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles para este Q6_K. Las mediciones mencionadas por el autor corresponden a un despliegue distinto en 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conmiga1/GPSR-v4-Q6_K | ~3,1B | no disponible | Parser de comandos GPSR a JSON | Qwen Research | GGUF en Hugging Face |
| Qwen/Qwen2.5-Coder-3B | ~3B | no disponible en esta búsqueda | Generación de código | Qwen Research | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | ~3B | no disponible en esta búsqueda | Generación de código e instrucciones | Qwen Research | Hugging Face |

Los dos modelos de Qwen aparecen en la model card como candidatos a checkpoint upstream, aunque la correspondencia exacta con este artefacto no está verificada. No se dispone de otros modelos comparables específicos de parsing de comandos GPSR en la información proporcionada.

## Limitaciones y advertencias
- El modelo puede omitir pasos, introducir restricciones no soportadas o producir salida JSON malformada; el autor exige validar las acciones y entidades generadas antes de ejecutarlas.
- Las acciones que produce son de esquema legacy v4; la integración de SKUBA las traduce al esquema actual del planificador y esa traducción puede ser lossy, por lo que no deben presentarse las acciones traducidas como salida cruda del modelo.
- El checkpoint upstream original no está verificado: se desconoce si parte de la variante Base o Instruct de Qwen2.5-Coder-3B y qué revisión exacta se usó.
- No se ha documentado la composición del dataset de entrenamiento, sus permisos, los hiperparámetros de ajuste ni el linaje completo anterior a v4.
- El `system_prompt.txt` incluido (`LEGACY_V4_PROMPT`) proviene de la integración de SKUBA y no se ha contrastado con el script de entrenamiento original.
- Solo soporta inglés y está pensado para comandos de robot; no se documentan capacidades multilingües ni de propósito general.
- La licencia Qwen Research restringe el uso a investigación y evaluación; el uso comercial requiere una licencia separada, y la redistribución exige incluir el acuerdo de licencia, mantener la atribución y las notas de modificación. No hay permisos adicionales verificados para las contribuciones de fine-tuning de SKUBA ni para sus datos de entrenamiento.
- No se han publicado benchmarks para este artefacto y las mediciones de memoria y tiempo de inferencia citadas corresponden a un despliegue diferente (4 bits), no a este Q6_K.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/conmiga1/GPSR-v4-Q6_K
- Candidato upstream (Base): https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Candidato upstream (Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
