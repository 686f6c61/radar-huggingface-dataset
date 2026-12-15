# kingjones777/Ornith-1.5-9B-ROCmFPX-AGENT-GGUF

## Resumen

Ornith-1.5-9B-ROCmFPX-AGENT-GGUF es una cuantización GGUF de 8 bits del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por el usuario kingjones777. Su particularidad no está en el modelo base, sino en el formato de cuantización: emplea tipos de tensor propietarios (Q8_0_ROCMFPX, Q4_0_ROCMFP4) introducidos por el fork ROCmFPX de llama.cpp, que añaden FP4 y FP8 nativos para GPUs AMD. Está optimizada específicamente para el APU AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) con 128 GB de memoria unificada y ROCm 7.13.0.

El modelo base tiene 8.953.803.264 parámetros (unos 9B), arquitectura híbrida Qwen3_5ForConditionalGeneration (24 capas gated-deltanet sobre 32 totales, hidden 4096, vocabulario 248.320) y una ventana de contexto declarada de 131.072 tokens. La variante AGENT (ftype 115) mantiene más tensores de atención y la cabeza de salida en Q8_0 para mejorar la fidelidad en tool calling, a costa de velocidad: ronda los 22 tok/s de generación frente a los ~37 tok/s (60% más) de las variantes de 4 bits.

Su relevancia es acotada pero clara: es una de las pocas opciones de inferencia local multimodal de 9B con contexto de 128K pensada para hardware AMD Strix Halo, un nicho que hasta ahora dependía de cuantizaciones genéricas. El precio es una dependencia estricta de un fork no oficial de llama.cpp.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen35`), híbrida con capas gated-deltanet; 32 capas, hidden 4096, vocabulario 248.320 |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargado y verificado en la medición del autor) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111), Q8_0_ROCMFPX_AGENT (ftype 115), Q6_0_ROCMFPX_AGENT (ftype 114), además de otras variantes citadas en la model card: 106 STRIX_LEAN, 104 FAST_COHERENT, 102 COHERENT; tipos de tensor ROCmFP4/ROCmFPX (no presentes en llama.cpp mainline) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`), con proyector de visión `mmproj-Ornith-1.5-9B-BF16.gguf` (921.704.416 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Qwen3.5: 32 capas, de las cuales 24 son gated-deltanet (atención lineal con decaimiento) y el resto atención estándar, con dimensión oculta 4096 y un vocabulario de 248.320 tokens. El checkpoint contiene 427 tensores y `tie_word_embeddings` es `false`, por lo que `output.weight` es un tensor independiente y puede cuantizarse con un tipo distinto al de los embeddings; el autor lo aprovecha para "proteger la cabeza" manteniéndola en Q8_0 o Q6_K.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras etapas de alineamiento. Sí se documenta que `config.json` declara `mtp_num_hidden_layers: 1`, pero los safetensors publicados no contienen pesos MTP y el GGUF convertido carece de la clave `nextn_predict_layers`: no hay cabeza de borrador ni decodificación especulativa disponible. La cuantización se realizó desde `ornith-ai/Ornith-1.5-9B-GGUF` → `Ornith-1.5-9B-BF16.gguf` (17.920.696.768 bytes), verificado byte a byte contra el Hub, sin reconversión desde safetensors.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 131.072 tokens.
- Capacidad multimodal de entrada imagen-texto (`pipeline_tag: image-text-to-text`), con proyector de visión BF16 incluido; el autor reporta "Vision: pass" en sus pruebas.
- Tool calling / function calling: la variante AGENT reporta 7/8 en tool calls requeridos y 7/8 en modo automático.
- Modo de razonamiento opcional mediante `chat_template_kwargs.enable_thinking` (etiquetas think), desactivado por defecto en el comando de ejemplo.
- Uso orientado a agentes y razonamiento multi-paso, según la etiqueta `agent` del repo.
- Caché de prompt: en la segunda vuelta se reutilizaron 6.946 de 6.985 tokens de prompt.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de código local en un Ryzen AI Max+ 395: con ~24 tok/s de generación de código y 128K de contexto, el modelo puede mantener el repositorio completo en ventana y responder consultas sobre él sin salir del equipo.
- Agente con tool calling sobre servicios locales: la variante AGENT (ftype 115) prioriza la fidelidad de las llamadas a herramientas (7/8 en las pruebas del autor), adecuada para pipelines de automatización que invocan APIs internas.
- Análisis de documentos e imágenes en un flujo de trabajo offline: el proyector de visión permite pasar capturas, diagramas o PDFs renderizados junto con texto, útil en entornos con requisitos de privacidad.
- Procesamiento de conversaciones largas de atención al cliente: la ventana de 131K tokens y la caché de prompt (6.946/6.985 tokens reutilizados en el segundo turno) reducen el coste de mantener historiales extensos.
- Evaluación e investigación de cuantizaciones ROCmFP4/FPX: el repo sirve como banco de pruebas para medir el impacto de los tipos de tensor propietarios de ROCmFPX frente a cuantizaciones estándar en gfx1151.
- Despliegue en estaciones de trabajo AMD con memoria unificada: al no requerir VRAM dedicada, el modelo cabe en los 128 GB del APU y permite servir una API compatible con endpoints (`endpoints_compatible`) en local.
- Generación asistida en modo thinking bajo demanda: activando el razonamiento por petición se pueden resolver tareas de varios pasos manteniendo el modo rápido para consultas triviales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento en hardware concreto (Ryzen AI Max+ 395, 128 GB, ROCm 7.13.0, Super Roc 0.20.2, una petición a la vez, 2 warm-ups descartados, mediana de 5 ejecuciones, 300 tokens):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3 s |
| Prompt processing (p1k) | 1642,2 tok/s |
| Prompt processing (p8k) | 1693,5 tok/s |
| Generación (p1k) | 24,16 tok/s |
| Generación (p8k) | 23,07 tok/s |
| Generación de código | 24,3 tok/s (media de 2 prompts) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Caché de prompt (turno 2) | 6946 / 6985 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Drafter (decodificación especulativa) | off |

Decodificación por variante (mediana de 5 ejecuciones, mismo prompt):

| Variante | ftype | Tamano | BPW | Decode (tok/s) |
|---|---|---|---|---|
| Q6_0_ROCMFPX_AGENT | 114 | 7,90 GiB | 7,58 | 22,13 |
| Q8_0_ROCMFPX | 111 | 8,67 GiB | 8,31 | 22,00 |
| Q8_0_ROCMFPX_AGENT | 115 | 8,77 GiB | 8,41 | 22,16 |

## Requisitos de hardware

- VRAM/memoria: las variantes de 8 bits ocupan entre 7,90 y 8,77 GiB de pesos, más el proyector de visión BF16 (0,86 GiB) y la caché KV para 131K tokens; el autor las ejecuta en 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) con ROCm 7.13.0. No se documenta soporte en NVIDIA ni en otras GPU AMD.
- GPU de consumo: no cabe esperar ejecución en RTX 4090 u otras GPU consumer con el stack indicado, porque los tipos de tensor ROCmFP4/ROCmFPX solo existen en el fork ROCmFPX de llama.cpp.
- Despliegue: Super Roc (motor local del autor, `superroc serve`), Lemonade (`lemonade pull Ornith-1.5-9B-ROCmFPX-AGENT`) y cualquier build de llama.cpp con soporte ROCmFPX. No carga en llama.cpp mainline, Ollama ni LM Studio.
- Latencia y throughput: ~1.642–1.693 tok/s de prompt processing y ~22–24 tok/s de generación en el hardware medido; las variantes de 4 bits son aproximadamente un 60% más rápidas según el autor.
- Decodificación especulativa: no disponible; no hay drafter publicado ni pesos MTP en el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-ROCmFPX-AGENT (este) | ~9B | 131.072 | GGUF ROCmFPX (8 bits) | Apache-2.0 | Solo Strix Halo / fork ROCmFPX; multimodal; ~22 tok/s |
| ornith-ai/Ornith-1.5-9B-GGUF | ~9B | 131.072 | GGUF estándar | Apache-2.0 | Modelo base sin cuantización ROCmFPX; compatible con llama.cpp mainline |
| ornith-ai/Ornith-1.5-9B | ~9B | 131.072 | safetensors | Apache-2.0 | Pesos originales; requiere conversión o servidor compatible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia estricta de un fork no oficial de llama.cpp (ROCmFPX): los archivos no cargan en llama.cpp mainline, Ollama ni LM Studio, lo que complica el despliegue en producción y la reproducibilidad.
- Hardware muy específico: las mediciones y la optimización se refieren exclusivamente a AMD Strix Halo (gfx1151); no hay datos de rendimiento en otras plataformas.
- Sin decodificación especulativa: el modelo declara `mtp_num_hidden_layers: 1` pero no incluye pesos MTP, y no hay drafter GGUF publicado; la ventaja de las variantes AGENT no puede demostrarse en este repo.
- Las variantes de 8 bits son aproximadamente un 60% más lentas que las de 4 bits (~22 tok/s frente a ~37 tok/s); Q6_0_ROCMFPX_AGENT (7,58 BPW) no es un punto intermedio real.
- La "protección de cabeza" no es automática: el autor advierte que un nombre de ftype no garantiza que `output.weight` quede en precisión alta y que debe verificarse en el archivo.
- Riesgo de alucinación y sesgos: no disponible; no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinación.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe más allá de lo que indique el modelo base.
- Licencia Apache-2.0: permite uso comercial, pero la licencia del fork ROCmFPX y de las herramientas asociadas debe verificarse por separado.
- Tool calling imperfecto: 7/8 en las pruebas del autor, es decir, una de cada ocho llamadas puede fallar en el formato o la selección de herramienta.
- El repo ocupa 28,1 GB por incluir múltiples variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-ROCmFPX-AGENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
