# kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

BTL-4-ROCmFP4-STRIX_LEAN-GGUF es una cuantización en formato GGUF del modelo multimodal badtheorylabs/BTL-4, publicada por el usuario kingjones777. El modelo base es un transformer de arquitectura MoE con visión (clase Qwen3_5MoeForConditionalGeneration) de 40 capas, 256 expertos con 8 activos, dimensión oculta de 2048 y vocabulario de 248.320 tokens. El checkpoint original en bf16 ocupa 70,2 GB y el repo cuantizado pesa 19,5 GB.

La cuantización emplea el formato ROCmFP4 (4,29 BPW reales) y está optimizada específicamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). Según el autor, frente a una cuantización Q4_K_M de control (4,88 BPW) reduce el tamaño en disco un 12 % y mejora la velocidad de decodificación un 12 %, con calidad igual o superior en una evaluación interna de 10 puntos. Requiere un fork de llama.cpp con soporte ROCmFP4 (ROCmFPX) o el motor Super Roc; llama.cpp estándar no carga estos tipos de tensor.

Su relevancia radica en hacer viable un modelo MoE multimodal de ~35.000 millones de parámetros en un APU con memoria unificada de 128 GB, con decodificación de 77 tok/s y procesamiento de prompt de ~1.841 tok/s en el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (Qwen3_5MoeForConditionalGeneration), 40 capas, 256 expertos / 8 activos, hidden 2048 |
| Parametros totales | 34.660.610.688 (~34,7 mil millones) |
| Parametros activos | 8 de 256 expertos por token (cifra exacta no disponible) |
| Longitud de contexto | 131.072 tokens (configurado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0_ROCMFP4_STRIX_LEAN, 4,29 BPW reales); mmproj en f16 |
| Idiomas soportados | no disponible |
| Licencia | Hereda la licencia del modelo base badtheorylabs/BTL-4 (no disponible en la información proporcionada) |
| Formato de pesos | GGUF (llama.cpp con soporte ROCmFP4) + mmproj f16 para visión |

## Arquitectura y entrenamiento

El modelo base BTL-4 es un transformer de mezcla de expertos (MoE) con capacidad de visión, implementado en la clase Qwen3_5MoeForConditionalGeneration. Cuenta con 40 capas, 256 expertos de los que se activan 8 por token, dimensión oculta de 2048 y un vocabulario de 248.320 tokens. El checkpoint original en bf16 ocupa 70,2 GB y los pesos completos registrados en el Hub suman 34.660.610.688 parámetros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Un dato técnico relevante del checkpoint original es que declara mtp_num_hidden_layers: 0, es decir, no incluye tensores MTP (multi-token prediction), por lo que la decodificación especulativa no está disponible y cualquier flag de speculative decoding produce salida corrupta según advierte el autor de la cuantización. La cuantización ROCmFP4 se construyó con el fork ROCmFPX de llama.cpp y está afinada para el APU Strix Halo (gfx1151).

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 131.072 tokens.
- Razonamiento y modo "thinking" opcional, activable por petición mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Generación de código: el autor reporta 77,3 tok/s en prompts de código.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Soporte de agentes y razonamiento multi-paso (implícito en el soporte de tool calling).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), aunque el build Super Roc 0.20.0 medido no soporta visión; el repo incluye mmproj-BTL-4-f16.gguf, necesario para entrada de imagen.
- Caché de prompt eficiente: 6.962 de 6.986 tokens reutilizados en el segundo turno según las mediciones del autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: con 131.072 tokens de contexto y 77 tok/s de generación, el modelo puede mantener conversaciones largas con historial extenso sin salir del equipo, aprovechando la memoria unificada de 128 GB del Ryzen AI Max+ 395.
- Generación de código en local: los 77,3 tok/s medidos en prompts de código y el soporte de tool calling permiten integrarlo en flujos de autocompletado o revisión de código dentro de un IDE, con latencia interactiva aceptable.
- Agentes con llamadas a herramientas: el 7/8 de acierto en tool calling (requerido y automático) lo hace apto para pipelines de agentes que consultan APIs o ejecutan funciones, siempre que se validen las llamadas en producción.
- Procesamiento de documentos largos: la ventana de 131.072 tokens y el procesamiento de prompt a ~1.841 tok/s permiten resumir o extraer información de documentos extensos en segundos.
- Razonamiento con modo thinking: para tareas de análisis o matemáticas donde se requiera una cadena de razonamiento explícita, se puede activar el modo thinking por petición y desactivarlo en el resto de tráfico para ahorrar latencia.
- Despliegue en Lemonade o servidor local compatible con OpenAI: el repo está marcado como endpoints_compatible y el autor documenta su uso con Lemonade y con llama-server, lo que facilita integrarlo como backend de aplicaciones existentes.
- Análisis de imágenes (con caveats): el repo incluye el mmproj f16 y el pipeline es image-text-to-text, por lo que es adecuado para tareas de descripción o extracción de información de imágenes en builds que soporten visión; el build Super Roc medido no la soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones de rendimiento en hardware Ryzen AI Max+ 395 (128 GB, gfx1151, Super Roc 0.20.0):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1841,2 |
| Prompt tok/s (p8k) | 1870,3 |
| Generacion tok/s (p1k) | 77,21 |
| Generacion tok/s (p8k) | 70,14 |
| Generacion de codigo tok/s | 77,3 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por este build |
| Drafter | desactivado |

Comparación interna de cuantizaciones (Ryzen AI Max+ 395, 124 GB, gfx1151):

| Build | Tamano | BPW real | Decode | Calidad /10 |
|---|---:|---:|---:|---:|
| Q4_0_ROCMFP4_STRIX_LEAN | 17,32 GiB | 4,29 | +12 % | 9 |
| Q4_K_M (control) | 19,71 GiB | 4,88 | base | 8 / 8 |

El autor advierte de que la cuantización Q3_0_ROCMFPX, anunciada como 3,50 BPW, mide en realidad 4,45 BPW reales, más grande que LEAN.

## Requisitos de hardware

- VRAM/memoria: el archivo principal ocupa 17,32 GiB; el repo completo 19,5 GB. En Strix Halo se usa memoria unificada (GGML_HIP_ENABLE_UNIFIED_MEMORY=1). En GPUs con menos memoria que el modelo, algunas capas se mantienen en memoria del sistema a menor velocidad.
- GPU objetivo: AMD Ryzen AI Max+ 395 / Strix Halo (gfx1151). Hay un build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- No cabe en GPUs de consumo convencionales de 24 GB o menos en su totalidad; requeriría offload parcial a memoria del sistema.
- Opciones de despliegue: Super Roc (motor propio del autor), fork ROCmFPX de llama.cpp (llama-server con flags -ngl 999 -fa on -dio --no-warmup --jinja -c 32768 --parallel 1), Lemonade (configurando llamacpp.rocm_bin=/opt/superroc/lemonade). llama.cpp estándar no carga estos tipos de tensor.
- Latencia y throughput: 20 s de carga, 1.841-1.870 tok/s de prompt y 70-77 tok/s de generación en Ryzen AI Max+ 395 con una petición a la vez.
- Advertencia: no usar flags de decodificación especulativa/MTP; el modelo base no tiene tensores MTP y el resultado sería basura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTL-4 ROCmFP4 STRIX_LEAN (este) | ~34,7 mil millones (MoE, 8/256 activos) | 131.072 | 77 tok/s gen, 1.841 tok/s prompt en Strix Halo; calidad 9/10 interna | Hereda la de badtheorylabs/BTL-4 (no disponible) | GGUF ROCmFP4, requiere fork ROCmFPX o Super Roc |
| BTL-4 Q4_K_M (control del autor) | ~34,7 mil millones | 131.072 | Baseline; calidad 8/10 interna | Hereda la del base | GGUF estándar (llama.cpp) |
| BTL-4 Q4_0_ROCMFP4_STRIX (hermana) | ~34,7 mil millones | 131.072 | +11,4 % sobre Q4_K_M; calidad 10/10 = 10/10 | Hereda la del base | GGUF ROCmFP4, 17,39 GiB, 4,31 BPW |
| BTL-4 base (badtheorylabs) | ~34,7 mil millones | no disponible | no disponible | no disponible | bf16, 70,2 GB |

No se dispone de comparativas con modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia: hereda la del modelo base badtheorylabs/BTL-4, cuya licencia no está disponible en la información proporcionada; verificar antes de uso comercial.
- Visión no soportada en el build Super Roc 0.20.0 medido, pese a que el repo incluye mmproj y el pipeline es image-text-to-text.
- No usar decodificación especulativa/MTP: el modelo base declara mtp_num_hidden_layers: 0 y un flag de spec carga sin error pero genera salida corrupta.
- La cuantización Q3 de esta familia es engañosa: Q3_0_ROCMFPX anuncia 3,50 BPW pero mide 4,45 BPW reales, más grande que LEAN; comprobar siempre el BPW real con --dry-run.
- Requiere un fork específico de llama.cpp (ROCmFPX) o Super Roc; llama.cpp estándar no carga los tipos de tensor ROCmFP4.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Rendimiento medido con una sola petición a la vez; el throughput concurrente no está documentado.
- Tool calling con 7/8 de acierto: conviene validar las llamadas en producción.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks académicos publicados.
- En GPUs con menos memoria que el modelo, el offload a memoria del sistema reduce la velocidad de forma no cuantificada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/kingjones777/BTL-4-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/badtheorylabs/BTL-4
- Build hermana STRIX: https://huggingface.co/kingjones777/BTL-4-Q4_0_ROCMFP4_STRIX-GGUF
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
