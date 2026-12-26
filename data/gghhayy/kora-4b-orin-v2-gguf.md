# Gghhayy/KORA-4B-ORIN-v2-GGUF

## Resumen

KORA-4B-ORIN-v2-GGUF es un paquete de pesos en formato GGUF publicado en el Hub por el usuario Gghhayy, derivado de un modelo de la familia Qwen3.5 con aproximadamente 4.330 millones de parametros y capacidad vision-lenguaje. Segun los archivos del repositorio (`Qwen3.5-4B.Q4_K_M.gguf` y `Qwen3.5-4B.BF16-mmproj.gguf`) y las etiquetas del Hub, el modelo se ha afinado y convertido mediante Unsloth y esta listo para ejecutarse con `llama.cpp`, tanto en modo texto (`llama-cli`) como multimodal (`llama-mtmd-cli`).

Su relevancia practica esta en que empaqueta un modelo de 4B cuantizado a Q4_K_M junto a un proyector multimodal (mmproj) en formato BF16, lo que permite inferencia local con vision sobre hardware de consumo y sin dependencia de un backend propietario. El repositorio ocupa 3,5 GB y fue creado y actualizado el 26 de diciembre de 2026, sin descargas ni "likes" registrados en el momento de la consulta.

La informacion publicada es notablemente escasa: no hay model card descriptiva del proceso de entrenamiento, ni licencia explicita, ni idiomas declarados. Esta ficha documenta lo verificado en el Hub y marca como "no disponible" todo dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 con proyector multimodal (mmproj) para vision; detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Quantizacion disponible en el repo: Q4_K_M (pesos principales en GGUF) y BF16 para el mmproj |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Qwen3.5-4B.Q4_K_M.gguf` y `Qwen3.5-4B.BF16-mmproj.gguf`) |

## Arquitectura y entrenamiento

El repositorio contiene dos artefactos: un GGUF cuantizado en Q4_K_M con los pesos principales del modelo y un mmproj en BF16 que actua como adaptador multimodal para procesar imagenes. La model card indica que el modelo fue afinado y convertido a GGUF con Unsloth, biblioteca de fine-tuning optimizada en memoria, y que el entrenamiento se realizo con una mejora de velocidad de 2x sobre el finetuning estandar segun el autor.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de instruccion, RLHF o DPO, ni la arquitectura exacta del codificador visual. La etiqueta `qwen3_5` y los nombres de archivo sugieren como base Qwen3.5-4B, pero no se documentan diferencias concretas entre el modelo base y el afinado, ni el metodo de merge utilizado. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto e interaccion conversacional, con la etiqueta `conversational` del Hub.
- Procesamiento de imagenes y tareas vision-lenguaje mediante el proyector mmproj (ejecutable con `llama-mtmd-cli`).
- Uso en modo solo texto mediante `llama-cli` con plantilla Jinja (`--jinja`).
- Compatibilidad declarada con endpoints en el Hub (etiqueta `endpoints_compatible`).
- Soporte de chat multi-turno a traves de la plantilla Jinja de llama.cpp.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no documentadas explicitamente en la informacion disponible.
- Idiomas: no disponibles.

## Casos de uso

- Clasificacion y descripcion de imagenes en local: ejecutando `llama-mtmd-cli -hf Gghhayy/KORA-4B-ORIN-v2-GGUF --jinja` junto al mmproj, puede etiquetar fotos de producto, generar alt-text accesible o describir capturas en un flujo de preprocesamiento sin enviar datos a la nube.
- Automatizacion de asistencia sobre imagenes de documentos: el modelo puede leer capturas o fotos de recibos y responder preguntas sobre ellas; el bajo requisito de VRAM lo hace apto para prototipos y demos.
- Pruebas de integracion con un endpoint compatible del Hub: la etiqueta `endpoints_compatible` permite desplegarlo como endpoint gestionado para validar prompts y plantillas antes de mover la inferencia a servidores propios.
- Chat conversacional local en escritorio: el formato GGUF Q4_K_M se ejecuta en llama.cpp y puede integrarse en aplicaciones de escritorio o plugins sin GPU dedicada.
- Evaluacion comparativa de fine-tunes Qwen3.5: util como sujeto de estudio para equipos que comparan checkpoints afinados de la misma familia con cuantizaciones fijas (Q4_K_M + BF16 mmproj).
- Generacion de prototipos de agentes multimodal: usando la plantilla Jinja y el modo conversacional, sirve para construir demos de asistentes que alternan texto e imagenes antes de optimizar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M de un modelo de aproximadamente 4.330 millones de parametros ocupan normalmente entre 2,5 y 3,0 GB; el mmproj en BF16 anade un pequeno overhead. En la practica, se puede trabajar con menos de 6 GB de VRAM en tareas de texto y con 6-8 GB en tareas multimodales, dependiendo de la longitud de contexto.
- GPU recomendadas: modelos con al menos 6 GB de VRAM (RTX 3060 6 GB, RTX 4060, RTX 4070) para multimodal; A100, H100 o GPUs de datacenter solo si se necesita alto paralelismo o contexto muy largo.
- Caben en GPUs de consumo: si, en la gama media con 6-8 GB de VRAM; en modo CPU tambien es viable gracias a cuantizacion Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-cli` para texto, `llama-mtmd-cli` para multimodal), Ollama (con advertencia: la model card indica que Ollama no soporta mmproj separados y propone crear el modelo a partir del Modelfile con el modelo bf16 merged).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KORA-4B-ORIN-v2-GGUF | 4.326.350.848 | no disponible | GGUF (Q4_K_M + BF16 mmproj) | no disponible | Fine-tune de Qwen3.5-4B segun nomenclatura; sin benchmarks publicados |
| Qwen3.5-4B (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Se menciona solo porque es la nomenclatura empleada en los archivos; datos no verificados aqui |
| Otros GGUF de 4B con vision | no disponible | no disponible | GGUF | variable | No se han identificado alternativas concretas en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un fine-tune de un modelo base Qwen3.5, heredara los sesgos no mitigados que no se hayan corregido en el proceso.
- Riesgo de alucinacion estandar en modelos de 4B: probable en tareas de razonamiento prolongado y en generacion factual abierta; no se han publicado evaluaciones de veracidad.
- Contexto e idiomas no declarados: no se puede garantizar el comportamiento multilingue ni la ventana maxima efectiva.
- Licencia no disponible: no se puede confirmar el uso comercial; la licencia del modelo base Qwen3.5 y las condiciones de Unsloth deberian verificarse antes de explotacion comercial.
- Alcance del repo: no existe una model card descriptiva del finetune (dataset, hiperparametros, objetivo); la reproducibilidad es baja.
- Omision en Ollama: la propia model card advierte que Ollama no carga mmproj separados, por lo que la ruta multimodal en Ollama requiere mergear previamente el modelo en bf16.
- Ausencia de descargas y likes: el checkpoint no ha sido validado por la comunidad; el rendimiento real es incierto.
- Uso de `--jinja` es necesario para plantillas de chat; sin esta bandera, la salida puede no seguir el formato esperado.
- No se recomienda usar este modelo en produccion critica sin benchmarks propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gghhayy/KORA-4B-ORIN-v2-GGUF
- Unsloth (usado para finetuning y conversion): https://github.com/unslothai/unsloth
- Documentacion de llama.cpp (modos `llama-cli` y `llama-mtmd-cli`): https://github.com/ggml-org/llama.cpp
