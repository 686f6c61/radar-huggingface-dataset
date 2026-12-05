# etherluminifer/llm-from-scratch

## Resumen

llm-from-scratch es un modelo de lenguaje tipo GPT-2 small desarrollado por el usuario etherluminifer como proyecto de aprendizaje. Se trata de una implementación escrita y entrenada desde cero en Rust utilizando el framework Burn, sobre el split `sample-10BT` del dataset fineweb-edu. El modelo tiene 12 capas, dimensión oculta de 768 y una ventana de contexto de 1024 tokens, con un vocabulario BPE byte-level de 32.000 entradas.

No es un modelo conversacional ni un asistente: su única función es la continuación de texto. El checkpoint publicado corresponde a la menor pérdida de validación obtenida (3,4259 tras una época sobre 10.000 millones de tokens). Su interés es fundamentalmente didáctico y de ingeniería: demuestra que es posible entrenar un transformer completo fuera del ecosistema Python/PyTorch, usando Rust y Burn.

El modelo se distribuye en formato `model.mpk`, un registro nativo de Burn, por lo que no es compatible con `transformers` ni con herramientas estándar de inferencia como llama.cpp o vLLM. Para ejecutarlo es necesario clonar el repositorio de GitHub del autor y compilar el proyecto, que depende de LibTorch a través del crate `tch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parametros totales | no disponible (tamano GPT-2 small, aproximadamente 124 M segun la arquitectura descrita) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Burn, sin variantes cuantizadas publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | `model.mpk` (registro de Burn); configuracion en `config.json`, tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 small: 12 capas de transformer decoder-only con dimensión de modelo de 768, atención multi-cabeza estándar y tokenizador BPE byte-level con vocabulario de 32.000 tokens. La ventana de contexto es de 1024 tokens. La implementación está escrita íntegramente en Rust sobre el framework Burn, sin dependencia de PyTorch en el código del modelo (aunque la compilación requiere LibTorch por el crate `tch`).

El entrenamiento se realizó sobre el split `sample-10BT` de fineweb-edu, un corpus de texto educativo en inglés filtrado por calidad. Se completó una época sobre 10.000 millones de tokens, alcanzando una pérdida de validación de 3,4259. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de ajuste fino posterior al preentrenamiento. Tampoco se detalla la composición exacta del dataset más allá de la referencia a fineweb-edu. La decodificación es greedy (argmax), lo que provoca repeticiones en la salida.

## Capacidades

- Continuación de texto en inglés: el modelo completa fragmentos de texto a partir de un prompt dado.
- Generación autoregresiva con decodificación greedy (argmax), sin muestreo estocástico configurado por defecto.
- Entrenamiento sobre corpus educativo, lo que puede reflejar cierto sesgo hacia registro expositivo y académico.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de razonamiento (thinking) ni etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- Multilingüismo: únicamente inglés; no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo de chat: no está ajustado para seguir instrucciones ni mantener conversaciones.

## Casos de uso

- Experimentación educativa en entrenamiento de LLM: sirve para estudiar el pipeline completo de preentrenamiento (tokenización, bucle de entrenamiento, evaluación de pérdida) en un lenguaje distinto de Python, con curvas de pérdida publicadas en `metrics.csv`.
- Investigación sobre frameworks alternativos: permite evaluar el rendimiento y la ergonomía de Burn y Rust para cargas de trabajo de deep learning, comparando con implementaciones equivalentes en PyTorch.
- Pruebas de infraestructura de inferencia en Rust: útil para validar toolchains de compilación con LibTorch, gestión de dispositivos (CPU/CUDA) y despliegue de modelos fuera del ecosistema habitual.
- Generación de texto de relleno o completado en dominios educativos: dado su entrenamiento sobre fineweb-edu, puede completar párrafos de tono expositivo en inglés, aunque con calidad limitada por su tamaño y la decodificación greedy.
- Referencia para comparativas de arquitectura: al ser una reimplementación fiel de GPT-2 small, permite contrastar resultados de pérdida con el GPT-2 original bajo el mismo corpus.
- Docencia y formación técnica: adecuado como ejemplo práctico en cursos sobre transformers, donde los estudiantes pueden inspeccionar el código, el tokenizador y las curvas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de validación de 3,4259 tras una época sobre 10.000 millones de tokens del split `sample-10BT` de fineweb-edu.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 124 M de parámetros en precisión completa (fp32) el modelo ocuparía del orden de 500 MB, y en fp16 alrededor de 250 MB, aunque estas cifras son estimaciones derivadas de la arquitectura, no datos publicados.
- GPU recomendadas: no se especifican; el modelo se ejecuta por defecto en CPU y admite `--device cuda` para GPU.
- Compatibilidad con GPU de consumo: por tamaño, cabría en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.), pero no se han publicado requisitos oficiales ni pruebas.
- Opciones de despliegue: exclusivamente mediante el repositorio de GitHub del autor (`cargo run --release -- generate-text`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `model.mpk` es nativo de Burn.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| llm-from-scratch (etherluminifer) | ~124 M (GPT-2 small) | 1024 | no disponible | Burn `.mpk` | Hugging Face + GitHub |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | safetensors / PyTorch | Hugging Face, `transformers` |
| GPT-2 medium (OpenAI) | 355 M | 1024 | MIT | safetensors / PyTorch | Hugging Face, `transformers` |
| Modelos GPT-2 reentrenados en Rust (varios autores) | variable | variable | variable | variable | Hugging Face |

La comparativa directa más pertinente es con GPT-2 small de OpenAI, del que este modelo replica la arquitectura. La diferencia principal es el ecosistema: GPT-2 small se integra en `transformers` y herramientas estándar, mientras que llm-from-scratch requiere compilación propia en Rust. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos.

## Limitaciones y advertencias

- Modelo de continuación de texto, no de instrucciones: no debe usarse como asistente conversacional ni para tareas que requieran seguir órdenes.
- Decodificación greedy por defecto, lo que produce salidas repetitivas y de baja diversidad.
- Entrenado únicamente en inglés; no soporta castellano ni otros idiomas.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Pérdida de validación de 3,4259, relativamente alta, coherente con un modelo pequeño entrenado una sola época; se esperan errores factuales y alucinaciones frecuentes.
- Licencia no especificada: no queda claro si se permite uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Formato de pesos propietario de Burn: no es portable a otras herramientas sin conversión manual, y el `config.json` incluye una ruta absoluta al tokenizador de la máquina de entrenamiento que debe corregirse antes de ejecutar.
- Requiere compilar el proyecto en Rust con LibTorch, lo que añade complejidad de despliegue frente a modelos en safetensors o GGUF.
- Proyecto de aprendizaje sin mantenimiento garantizado ni evaluación independiente; no se han publicado análisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/etherluminifer/llm-from-scratch
- Repositorio GitHub: https://github.com/thibthibaut/llm-from-scratch
- Framework Burn: https://burn.dev
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
