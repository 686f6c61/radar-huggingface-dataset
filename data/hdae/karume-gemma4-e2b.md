# hdae/karume-gemma4-e2b

## Resumen

`hdae/karume-gemma4-e2b` es una conversión no oficial de los checkpoints `google/gemma-4-E2B-it` y `google/gemma-4-E4B-it` (y sus respectivos drafter heads `-assistant`) al formato de contenedor del runtime de inferencia WebGPU **Karume** (`.krm`, con manifiesto `karume.json` versión `karume/6`). El autor del repositorio es `hdae`, que no está afiliado ni respaldado por Google. La conversión se realizó con el exportador `karume/0.25.0` y no implica reentrenamiento ni ajuste fino: los pesos del decodificador de texto se conservan en bf16 sin modificar, mientras que los drafter heads se cuantizan a int8.

La relevancia de esta distribución radica en que permite ejecutar el decodificador de texto de Gemma 4 directamente en el navegador (WebGPU), en Node (con una implementación de WebGPU inyectada) y en Deno, con una interfaz de tipo "string in, string out". El tokenizador y el formato de chat viajan con los pesos, y el pipeline `chat()` renderiza turnos, codifica, muestrea y decodifica de forma incremental. La capacidad de contexto por defecto es de 4096 tokens, ampliable hasta 131072 (límite posicional declarado del modelo), con prefill en chunks de 768 filas por defecto.

Esta distribución **no es multimodal**: aunque el checkpoint original incluye torres de visión y audio, aquí se han excluido y el modelo no acepta imágenes ni audio. Tampoco es legible por `transformers`, ya que utiliza un contenedor distinto con grafo embebido y un lector específico que implementa `gemma4/1`. El tamaño total del repositorio es de 38,3 GB, coherente con la inclusión de dos variantes (`e2b` y `e4b`) y sus drafter heads.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4), con drafter head de predicción multi-token para decodificación especulativa |
| Parametros totales | No disponible (los checkpoints base son `gemma-4-E2B-it` y `gemma-4-E4B-it`; el número exacto no se indica en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens por defecto; configurable entre la longitud de chunk en uso y 131072 (límite posicional declarado) |
| Tipos de cuantizacion | `bf16` y `bf16-fast` para el decodificador principal; `int8` para los drafter heads (incluidas capas lineales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Karume (`.krm`, secuencia de partes con grafo y descriptores en la primera parte); manifiesto `karume.json` (`karume/6`) |

## Arquitectura y entrenamiento

El modelo es un decodificador de texto transformer de la familia Gemma 4, extraído de los checkpoints `google/gemma-4-E2B-it` y `google/gemma-4-E4B-it`. La conversión no altera los pesos del decodificador principal (se mantienen en bf16) y reexpresa el grafo en el formato de contenedor de Karume. Los drafter heads (`gemma-4-E2B-it-assistant` y `gemma-4-E4B-it-assistant`), que implementan predicción multi-token para decodificación especulativa, se redistribuyen con su cabeza de salida dispersa por clusters sustituida por una proyección densa sobre el vocabulario completo, y con todos sus pesos cuantizados a int8, incluidas las capas lineales. Los drafter heads leen los estados key/value y la tabla de embeddings de su modelo principal en lugar de portar los suyos propios.

Cambios técnicos destacables respecto al checkpoint original: los embeddings por capa se han movido fuera del grafo a assets del contenedor, de modo que el host los recolecta y los entrega como entrada al grafo, manteniéndolos fuera del conjunto residente en GPU; el loader lee únicamente los rangos de vocabulario que una conversación toca realmente. Los cos/sin de RoPE se generan en el host por chunk a partir de los parámetros `rope` declarados, por lo que no se distribuye tabla de posiciones. La salida del grafo se ha restringido a los logits y estados ocultos de las filas seleccionadas. No hubo reentrenamiento ni ajuste fino. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y se remiten a las model cards upstream.

## Capacidades

- Generación de texto conversacional con formato de chat integrado en los pesos (`chat()` renderiza turnos, codifica, muestrea y decodifica incrementalmente).
- Decodificación especulativa mediante drafter heads de predicción multi-token (variantes `-assistant` incluidas en la distribución).
- Contexto largo configurable hasta 131072 tokens, con prefill en chunks de 768 filas por defecto.
- Ejecución en navegador vía WebGPU, en Node (con implementación de WebGPU inyectada) y en Deno.
- Interfaz "string in, string out" con lectura de fragmentos de texto a medida que se deciden.
- Carga selectiva de rangos de vocabulario por conversación (optimización de memoria en el loader).
- **No** soporta visión ni audio: las torres correspondientes del checkpoint original no están incluidas.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada (se remite a las model cards upstream).
- Capacidades multilingües: no disponible.

## Casos de uso

- **Chat en navegador sin backend**: el modelo se ejecuta íntegramente en el cliente mediante WebGPU, con tokenizador y formato de chat embebidos en los pesos. Es adecuado para aplicaciones que requieren privacidad de datos o funcionamiento offline, ya que la conversación no sale del dispositivo.
- **Asistentes embebidos en aplicaciones web de escritorio (Electron/Tauri) o Node**: el pipeline funciona en Node y Deno pasando una implementación de WebGPU, lo que permite integrar generación de texto en herramientas de línea de comandos o editores sin depender de APIs externas.
- **Prototipado rápido de interfaces conversacionales**: la API `chat()` con decodificación incremental facilita mostrar respuestas en streaming en UI web sin construir infraestructura de servidor.
- **Conversaciones con contexto largo**: con capacidad configurable hasta 131072 tokens, el modelo puede mantener hilos extensos o procesar documentos largos en una sola conversación, aunque el coste de prefill en chunks de 768 filas debe tenerse en cuenta.
- **Evaluación de decodificación especulativa en el cliente**: la inclusión de los drafter heads permite experimentar con predicción multi-token en entornos WebGPU y medir el impacto en latencia frente a la generación autorregresiva estándar.
- **Despliegue en entornos con restricciones de memoria**: los embeddings por capa como assets del contenedor y la carga selectiva de rangos de vocabulario reducen el conjunto residente en GPU, lo que resulta útil en dispositivos con VRAM limitada.
- **Investigación sobre runtimes de inferencia alternativos**: el formato `.krm` y el pipeline `gemma4/1` sirven como caso de estudio para comparar contenedores de inferencia frente a GGUF o safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repositorio ocupa 38,3 GB e incluye dos variantes (`e2b` y `e4b`) más sus drafter heads; los pesos del decodificador principal se distribuyen en bf16 y los drafter heads en int8. La VRAM real depende de la variante seleccionada y de la capacidad de contexto configurada.
- **GPU recomendadas**: no disponible en la información proporcionada. El runtime requiere WebGPU, por lo que es aplicable a GPUs con soporte WebGPU (navegadores basados en Chromium, Node con implementación WebGPU).
- **Compatibilidad con GPU de consumo**: no confirmada explícitamente; la arquitectura de carga selectiva de vocabulario y los embeddings fuera del grafo están diseñados para reducir el conjunto residente en GPU, lo que sugiere orientación a entornos de consumo, pero no se especifican modelos concretos.
- **Opciones de despliegue**: runtime Karume (navegador con WebGPU, Node con WebGPU inyectado, Deno). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI, ya que utiliza un contenedor propio con grafo embebido.
- **Latencia y throughput**: no disponible. El prefill se ejecuta en chunks de 768 filas por defecto (ampliable hasta 768 como cota superior del símbolo de chunk del grafo) y la decodificación puede usar los drafter heads para especulación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hdae/karume-gemma4-e2b` | No disponible (base E2B/E4B) | 4096 por defecto, hasta 131072 | Contenedor Karume (`.krm`), WebGPU | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E2B-it` | No disponible en la información | No disponible en la información | Checkpoint original (safetensors presumible, no confirmado) | Apache 2.0 | Hugging Face (oficial) |
| `google/gemma-4-E4B-it` | No disponible en la información | No disponible en la información | Checkpoint original | Apache 2.0 | Hugging Face (oficial) |

La comparativa con alternativas de otros autores (por ejemplo, distribuciones GGUF de Gemma 4 para llama.cpp) no está disponible en la información proporcionada. La diferencia principal frente a los checkpoints oficiales es el formato de contenedor y el runtime objetivo (WebGPU en navegador/Node/Deno frente a PyTorch/transformers), además de la exclusión de las torres de visión y audio y la cuantización int8 de los drafter heads.

## Limitaciones y advertencias

- **Conversión no oficial**: no está afiliada ni respaldada por Google; los usuarios deben remitirse a las model cards upstream para capacidades, limitaciones, uso previsto, evaluaciones y guía de seguridad.
- **Sin multimodalidad**: no incluye torres de visión ni audio; no acepta imágenes ni audio.
- **Incompatibilidad con el ecosistema estándar**: no es legible por `transformers` ni por los runtimes habituales (vLLM, llama.cpp, Ollama, TGI); requiere el pipeline Karume que implementa `gemma4/1`.
- **Contexto por defecto limitado**: 4096 tokens salvo que se configure una capacidad mayor; el límite declarado es 131072, pero el rendimiento con contextos muy largos no está documentado.
- **Idiomas no especificados**: la información disponible no detalla los idiomas soportados.
- **Riesgo de alucinación y sesgos**: no documentados en esta distribución; deben consultarse en las model cards de los modelos base.
- **Licencia**: Apache 2.0 según el repositorio, con enlace a la licencia de Gemma 4 de Google (`license_link`); conviene verificar los términos aplicables al uso comercial en la documentación upstream.
- **Madurez**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una distribución sin adopción verificada; no hay benchmarks publicados que avalen el rendimiento de la conversión.
- **Cuantización de drafter heads**: los drafter heads se han cuantizado a int8 (incluidas capas lineales) y su cabeza de salida dispersa se ha sustituido por una proyección densa, lo que puede afectar a la calidad de la decodificación especulativa respecto al original.
- **Pin de commit recomendado**: el ejemplo de uso del autor sugiere fijar un commit para builds reproducibles, ya que de lo contrario se sigue la rama `main`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdae/karume-gemma4-e2b
- Modelo base E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B-it
- Drafter E2B: https://huggingface.co/google/gemma-4-E2B-it-assistant
- Drafter E4B: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
