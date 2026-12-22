# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw es una version cuantizada del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664. Se distribuye en el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con trellis que comprime los pesos hasta 3,50 bits por peso (bpw) y reduce el checkpoint a 15,66 GB, con un presupuesto objetivo de 20 GiB de VRAM y una ventana de contexto de 32k.

El pipeline declarado es image-text-to-text, por lo que hereda del modelo base la capacidad de procesar imagenes y texto de forma conversacional. La cuantizacion esta pensada para ser portable entre arquitecturas CUDA (sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal sin reconversion especifica, lo que permite ejecutar el mismo archivo en GPUs de consumo y de centro de datos.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, la model card no documenta datos de entrenamiento, benchmarks ni idiomas, y el formato FITQ no es un estandar ampliamente adoptado. Debe tratarse como un artefacto experimental, no como una opcion de produccion contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 30B (segun el nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k (objetivo declarado en la conversion) |
| Tipos de cuantizacion | FITQ 1.0, 3,50 bpw, KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (.fitq), 15,66 GB |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. El unico dato estructural es que el pipeline es image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje, aunque no se especifica el tipo de proyector ni el codificador empleado.

Tampoco hay informacion sobre el entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base. Respecto a la cuantizacion, FITQ 1.0 se presenta como un esquema de trellis quantization determinista y hardware-neutral, con verificacion de integridad mediante SHA-256 (`fitq verify PASS`). La conversion se realizo en un servidor con hasta 6 Tesla V100-SXM2 (sm_70) usando un fork publico de FITQ para Volta, derivado del proyecto Morrowmake/fitq (Apache 2.0).

## Capacidades
- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), aunque no se detallan tareas concretas como VQA, OCR o grounding.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso
- Prototipado de asistentes multimodales en GPU de consumo: el checkpoint ocupa 15,66 GB y esta presupuestado para 20 GiB de VRAM, por lo que puede cargarse en una RTX A4500 o en GPUs con 24 GB para experimentar con entrada de imagen y texto sin infraestructura de centro de datos.
- Evaluacion de la cuantizacion FITQ: util para investigadores que quieran medir la perdida de calidad de 3,50 bpw frente al modelo base en tareas de descripcion de imagenes o dialogo visual.
- Despliegue en entornos con VRAM limitada: al ser hardware-neutral entre sm_70 y sm_120 y Metal, el mismo archivo sirve para comparar rendimiento en V100, A100, H100, RTX 40/50 y Apple Silicon sin reconvertir.
- Investigacion sobre modelos sin censura: el modelo base pertenece a la familia "Uncensored", por lo que puede usarse en estudios sobre filtrado de seguridad y comportamiento de modelos sin alineacion restrictiva, siempre con las salvaguardas legales y eticas correspondientes.
- Integracion en pipelines de vision-lenguaje experimentales: para tareas de captioning o respuesta a preguntas sobre imagenes en entornos de laboratorio donde no se exige un SLA de produccion.
- Base para fine-tuning ligero: al estar en un formato portable y con licencia Apache 2.0, puede servir como punto de partida para adaptaciones con LoRA en tareas visuales especificas, aunque requeriria herramientas compatibles con FITQ.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 20 GiB segun el presupuesto declarado, con KV cache en q8 y contexto de 32k.
- GPU de referencia: NVIDIA RTX A4500 20 GB (sm_86).
- Compatibilidad declarada: CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, ademas de Apple Metal.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas (RTX 3090, RTX 4090, RTX 5090); en 16 GB no cabe con el presupuesto indicado.
- Opciones de despliegue: el formato .fitq requiere el runtime FITQ (Morrowmake/fitq o el fork para Volta wjsghk7664/fitq-Volta). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw | 30B (segun nombre) | 32k | FITQ 1.0, 3,50 bpw | Apache 2.0 | 0 descargas, 0 likes |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | pesos originales | Apache 2.0 | modelo base referenciado |
| Alternativas multimodales de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias
- El modelo base es "Uncensored": es probable que tenga filtros de seguridad reducidos o ausentes, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado. No se recomienda su uso en aplicaciones orientadas al publico sin capas de moderacion adicionales.
- No hay datos de benchmarks ni evaluaciones de calidad de la cuantizacion a 3,50 bpw; la perdida de precision frente al modelo original es desconocida.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El formato FITQ no es un estandar ampliamente soportado: el despliegue depende de un runtime especifico y de un fork comunitario para Volta, lo que introduce riesgo de mantenimiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (22 de diciembre de 2026), lo que sugiere un artefacto sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "Uncensored" del modelo base puede implicar responsabilidades legales adicionales segun la jurisdiccion.
- El contexto de 32k es un objetivo de conversion, no una garantia de calidad en contextos largos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Archivo de checksums: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-3.5bpw/blob/main/LICENSE
