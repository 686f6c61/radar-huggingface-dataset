# himanvic/CodeMitra-4B-Hinglish-GGUF

## Resumen

CodeMitra-4B-Hinglish es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.5-4B`, desarrollado por el autor independiente Himanvic. Se trata de un asistente especializado en programación y depuración de código que responde en hinglish romanizado (es decir, hindi escrito con alfabeto latino, sin emplear el silabario devanagari) y está orientado a explicar errores, estructuras de datos y algoritmos (DSA) y stacks tecnológicos modernos. Su propósito declarado es funcionar de forma totalmente offline en equipos modestos, concretamente portátiles con 4 GB de VRAM (RTX 3050 / GTX 1650) o PCs con 8 GB de RAM.

El modelo se distribuye en formato GGUF con dos cuantizaciones (Q4_K_M y Q8_0) y está pensado para integrarse en herramientas de desarrollo como Ollama, LM Studio, Continue.dev y VS Code. Con 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y una licencia Apache 2.0, se posiciona como una alternativa ligera y de bajo coste para asistentes de código en entornos con recursos limitados, especialmente para el mercado indio.

La relevancia actual del modelo radica en su enfoque en un nicho lingüístico poco cubierto (hinglish para programación) y en su optimización para hardware de consumo, lo que lo hace accesible para estudiantes y desarrolladores que no disponen de GPUs de gama alta. El repositorio acumula 1739 descargas y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido SSM (según referencia a tensores `ssm_beta` de Qwen3.5), basado en Qwen3.5 |
| Parametros totales | 4.326.350.848 (≈4,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,82 GB), Q8_0 (4,61 GB) |
| Idiomas soportados | en, hi (hinglish romanizado, sin devanagari) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer de la familia Qwen3.5 que, según la model card, incorpora tensores híbridos SSM (state space model), lo que exige versiones recientes de Ollama (v0.40+) para cargar correctamente los pesos. El ajuste fino se realizó presumiblemente con la librería Unsloth (etiqueta `unsloth` en el repositorio) sobre un dataset propio denominado `himanvic/CodeMitra-Hinglish-Coding-Sample`, orientado a explicaciones de bugs, DSA y stacks tecnológicos de 2026 en hinglish romanizado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo evita "alucinar contexto faltante", lo que sugiere un entrenamiento orientado a la honestidad ante información incompleta, aunque no se detalla la metodología. El modelo base Qwen3.5 incorpora un modo de razonamiento (`Thinking...`) activado por defecto, que puede desactivarse con `--think=false` para respuestas instantáneas.

## Capacidades

- Generación de texto y explicación de código en hinglish romanizado (sin devanagari).
- Depuración de errores (debugging): identificación y explicación de bugs.
- Explicación de estructuras de datos y algoritmos (DSA).
- Descripción de stacks tecnológicos modernos (referidos como "2026 tech stacks").
- Modo de razonamiento (`Thinking...`) activado por defecto, desactivable para respuestas rápidas.
- Soporte de conversación multi-turno (pipeline `conversational`).
- Integración con herramientas de desarrollo: Ollama, LM Studio, Continue.dev, VS Code.
- Capacidades multilingües limitadas a inglés e hindi (hinglish).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente de depuración offline en portátiles modestos: el modelo cabe en 4 GB de VRAM con Q4_K_M, por lo que puede ejecutarse en una RTX 3050 o GTX 1650 para explicar errores de código sin conexión a internet.
- Tutoría de DSA para estudiantes indios: explica estructuras de datos y algoritmos en hinglish romanizado, facilitando la comprensión a quienes piensan en hindi pero programan en inglés.
- Integración en VS Code con Continue.dev: permite autocompletado y explicaciones de código dentro del editor, con la persona de CodeMitra precargada mediante los ficheros `system` y `params` incluidos en el repositorio.
- Soporte en aulas con hardware limitado: al requerir solo 8 GB de RAM en CPU, puede desplegarse en PCs de estudiantes sin GPU dedicada.
- Explicación de stacks tecnológicos modernos: útil para desarrolladores que migran a frameworks recientes y necesitan explicaciones en su idioma materno romanizado.
- Prototipado rápido con Ollama: el comando `ollama run hf.co/himanvic/CodeMitra-4B-Hinglish-GGUF:Q4_K_M` permite tener el asistente operativo en minutos, ideal para demos y pruebas.
- Despliegue en entornos con requisitos de privacidad: al ser 100% offline, es adecuado para código propietario que no puede enviarse a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4 GB con Q4_K_M (2,82 GB de pesos) y 8 GB o más con Q8_0 (4,61 GB de pesos).
- GPU recomendadas: RTX 3050 o GTX 1650 (4 GB VRAM) para Q4_K_M; GPU con 8 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3050, GTX 1650 y similares con Q4_K_M; en GPUs de 8 GB o más con Q8_0.
- Alternativa en CPU: 8 GB de RAM para Q4_K_M y 16 GB o más para Q8_0 (MacBook o PC).
- Opciones de despliegue: Ollama (v0.40+ obligatorio por los tensores SSM híbridos), LM Studio, llama.cpp (presumiblemente, al ser GGUF), Continue.dev y VS Code.
- Latencia y throughput estimados: no disponibles; la model card solo indica que Q4_K_M ofrece "la latencia más baja" y es la opción por defecto en Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| CodeMitra-4B-Hinglish | ≈4,3 mil millones | no disponible | Apache 2.0 | GGUF | Código y debugging en hinglish, offline |
| Qwen2.5-Coder-3B | ≈3 mil millones | 32K (típico en la familia) | Apache 2.0 | safetensors, GGUF | Código general multilingüe |
| Qwen2.5-Coder-7B | ≈7 mil millones | 32K (típico en la familia) | Apache 2.0 | safetensors, GGUF | Código general multilingüe |
| DeepSeek-Coder-1.3B | ≈1,3 mil millones | 16K (típico) | DeepSeek License | safetensors, GGUF | Código general |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la información proporcionada y deben contrastarse con sus respectivas model cards. La comparativa se basa en categoría (asistentes de código ligeros) y no en benchmarks medidos.

## Limitaciones y advertencias

- El modelo está especializado en hinglish romanizado; su rendimiento en castellano, otros idiomas o hindi en devanagari no está documentado y probablemente sea limitado.
- Riesgo de alucinación: aunque la model card afirma que evita inventar contexto faltante, no se aportan métricas que lo respalden.
- La longitud de contexto no está especificada, lo que impide planificar su uso en conversaciones o ficheros de código extensos.
- Requiere Ollama v0.40+ por los tensores SSM híbridos; versiones anteriores fallan al cargar con el error `missing tensor 'blk.0.ssm_beta.weight'`.
- El modo de razonamiento (`Thinking...`) está activado por defecto y añade latencia; debe desactivarse con `--think=false` para respuestas rápidas.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no es adecuado para pipelines agénticos complejos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones de la licencia del modelo base.
- El repositorio tiene 0 likes y un autor independiente; no hay garantías de mantenimiento, soporte ni actualizaciones.
- No se han publicado benchmarks, por lo que la calidad real del ajuste fino no puede verificarse objetivamente.

## Enlaces

- Hugging Face: https://huggingface.co/himanvic/CodeMitra-4B-Hinglish-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/himanvic/CodeMitra-Hinglish-Coding-Sample
- GitHub del proyecto: https://github.com/himanvic/CodeMitra-4B-Hinglish
- Demo en Google Colab: https://colab.research.google.com/github/himanvic/CodeMitra-4B-Hinglish/blob/main/CodeMitra_4B_Hinglish_Demo.ipynb
- Página del autor: https://himanvic.pages.dev
- Demo en vídeo: https://huggingface.co/himanvic/CodeMitra-4B-Hinglish-GGUF/resolve/main/CodeMitra-4B-demo.mp4
