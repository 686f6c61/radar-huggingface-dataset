# kingjones777/Ornith-1.5-9B-ROCmFPX-AGENT-GGUF

## Resumen

Ornith-1.5-9B-ROCmFPX-AGENT-GGUF es una cuantización del modelo multimodal ornith-ai/Ornith-1.5-9B (8.953.803.264 parámetros), publicada por el usuario kingjones777 en formato GGUF y orientada específicamente a la inferencia sobre AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). El paquete ofrece tres variantes GGUF con tipos de tensor AMD-nativos (`Q8_0_ROCMFPX_AGENT`, `Q8_0_ROCMFPX` y `Q6_0_ROCMFPX_AGENT`) más un proyector multimodal `mmproj-Ornith-1.5-9B-BF16.gguf` de 0,92 GB, con un tamaño total de repositorio de 28,1 GB.

La relevancia de esta publicación es doble. Por un lado, expone una cuantización de 8 bits en torno a 8,4 bits por peso (BPW) pensada para maximizar la fidelidad en tool calling, con el head de salida (`output.weight`) mantenido en Q8_0 al estar `tie_word_embeddings` desactivado. Por otro, sus tipos de tensor ROCmFP4/ROCmFPX no existen en llama.cpp mainline, por lo que requiere un fork específico (ROCmFPX) o el motor Super Roc. Los datos de la model card indican procesamiento de prompt de 1642,2 tok/s (p1k) y generación de 24,16 tok/s en la configuración medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion (heredada del modelo base; el autor menciona capas feed-forward, atención y recurrentes en la composicion de cuantizacion) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion publicada) |
| Tipos de cuantizacion | `Q8_0_ROCMFPX_AGENT` (8,41 BPW), `Q8_0_ROCMFPX` (8,31 BPW), `Q6_0_ROCMFPX_AGENT` (7,57-7,58 BPW); norm y scales en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gguf`, `rocmfp4`, `rocmfpx`); proyector multimodal BF16 en GGUF |

## Arquitectura y entrenamiento

La ficha del repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base `ornith-ai/Ornith-1.5-9B`. Las cabeceras de los archivos cuantizados, según lo reportado por el autor, revelan la presencia de capas recurrentes además de capas de atención y feed-forward, lo que apunta a una arquitectura híbrida, aunque no se detalla el tipo concreto ni la proporción entre módulos. El modelo es multimodal con pipeline `image-text-to-text` y soporta un modo de razonamiento activable por petición (`chat_template_kwargs.enable_thinking`, es decir, etiquetas think en el chat template).

La innovación técnica de esta publicación es la cuantización en sí, más que el modelo. Las tres variantes usan los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` añadidos por el fork [ROCmFPX](https://github.com/charlie12345/ROCmFPX) de llama.cpp, con 8,25 bits para tensores ROCmFPX de 8 bits, 6,5 bits para los de 6 bits y 8,5 bits para Q8_0. La variante AGENT reserva más tensores de salida de atención a mayor precisión (Q8_0) para reducir el deterioro en tool calling. El autor advierte de que estos tipos de tensor no están en llama.cpp mainline y de que Hugging Face no los reconoce, por lo que la etiqueta calculada por el Hub puede mostrar otro número.

## Capacidades

- Generación multimodal de texto a partir de imágenes: el repositorio incluye `mmproj-Ornith-1.5-9B-BF16.gguf` y la medición publicada marca visión como "pass".
- Tool calling / function calling: la variante AGENT está optimizada para ello; en la prueba medida se reportan 7/8 llamadas a herramienta en modo required y 7/8 en modo auto.
- Razonamiento con modo thinking activable por petición, desactivado en los comandos de ejemplo (no se incluye un drafter especulativo, por lo que el beneficio del enrutado AGENT no puede demostrarse en esta configuración).
- Conversación multi-turno con ventana cargada de 131.072 tokens; la caché de prompt del turno 2 registró 6946 tokens en caché de 6985 de prompt.
- Generación de código: se reportan 24,3 tok/s como media de dos prompts de código.
- Compatibilidad con endpoints (flag `endpoints_compatible` en los metadatos del Hub) y uso a través de Lemonade, Super Roc y builds de llama.cpp con ROCmFPX.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agentes locales con tool calling en estación de trabajo AMD: la variante AGENT mantiene head y tensores de salida de atención en Q8_0, lo que la hace adecuada para bucles de agente donde un error de formato en la llamada a herramienta rompe la cadena; el coste es de unos 22 t/s de decodificación.
- Asistente multimodal de escritorio sobre Strix Halo: el par GGUF + mmproj permite procesar capturas o documentos escaneados sin salir de la GPU integrada, dentro de los 128 GB de memoria unificada de la plataforma.
- Procesamiento de contexto largo con caché de prompt: la ventana de 131.072 tokens y la reutilización de caché observada (6946 de 6985 tokens en el segundo turno) encajan con asistentes que reenvían un mismo documento en preguntas sucesivas.
- Generación de código en local para equipos con hardware AMD: los 24,3 tok/s medidos en prompts de código permiten autocompletado y refactorización interactiva, aunque no son suficientes para editor en tiempo real.
- Evaluación comparativa de cuantizaciones en GPUs AMD: al ofrecerse tres niveles con BPW conocidos (7,58, 8,31 y 8,41), el repositorio sirve para medir el efecto de la precisión en tool calling sobre una misma arquitectura.
- Despliegue experimental en otras GPUs AMD RDNA 3, RDNA 3.5 y RDNA 4 mediante el build de vista previa `amd-preview-1`, útil para equipos de I+D que necesiten validar los tipos ROCmFPX fuera de gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones propias del autor sobre Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2, una petición a la vez (2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3 s |
| Prompt tok/s (p1k) | 1642,2 |
| Prompt tok/s (p8k) | 1693,5 |
| Generacion tok/s (p1k) | 24,16 |
| Generacion tok/s (p8k) | 23,07 |
| Generacion de codigo tok/s | 24,3 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6946 / 6985 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Por variante, la model card reporta velocidad de decodificación de 22,13 t/s para `Q6_0_ROCMFPX_AGENT` (7,90 GiB), 22,00 t/s para `Q8_0_ROCMFPX` (8,67 GiB) y 22,16 t/s para `Q8_0_ROCMFPX_AGENT` (8,77 GiB). El autor indica que las tres variantes de 8 bits van a unos 22 t/s, aproximadamente el 60 % de la velocidad de las de 4 bits, y que `Q6_0_ROCMFPX_AGENT` no funcionan como nivel intermedio con 7,58 BPW.

## Requisitos de hardware

- Memoria unificada/VRAM: cada variante ocupa entre 7,90 y 8,77 GiB, más 0,92 GB de `mmproj-Ornith-1.5-9B-BF16.gguf` y el estado de una ventana de 131.072 tokens; el hardware de referencia dispone de 128 GB unificados.
- GPU principal soportada: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) con ROCm 7.13.0, entorno para el que se publican las velocidades.
- Otras GPU AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante `amd-preview-1`; no hay velocidades publicadas para estas chips.
- GPU NVIDIA o consumer: no se documenta soporte; el autor indica que un GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema a menor velocidad, sin datos de latencia.
- Motores de despliegue: Super Roc (comando `superroc serve`), Lemonade (`lemonade pull/chat`), y forks de llama.cpp con soporte ROCmFPX. No son compatibles con llama.cpp mainline, Ollama ni LM Studio según el propio autor.
- Parámetros de servidor recomendados en el ejemplo: `--context 131072`, `-t 0`, `--presence-penalty 0`, `--think off`.
- Throughput medido: 1642,2 tok/s de prompt a p1k, 23-24 tok/s de generación en una única petición; no hay datos de concurrencia ni de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-ROCmFPX-AGENT-GGUF (esta ficha) | 8,95 B, cuantizacion 7,58-8,41 BPW | 131.072 tokens | 1642,2 tok/s prompt; ~22-24 tok/s generacion en Strix Halo | Apache-2.0 | GGUF solo para builds ROCmFPX / Super Roc |
| Ornith-1.5-9B (modelo base, `ornith-ai/Ornith-1.5-9B`) | 8,95 B | No disponible | No disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Ornith-1.5-9B-GGUF (`ornith-ai/Ornith-1.5-9B-GGUF`) | 8,95 B | No disponible | No disponible | Apache-2.0 | GGUF para llama.cpp mainline |
| Terceros de la misma categoria (modelos multimodales de ~9 B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo base porque la información disponible no identifica ni aporta datos de modelos alternativos comparables. La diferencia práctica entre el GGUF de este repositorio y el GGUF principal de `ornith-ai` es la compatibilidad: la cuantización de kingjones777 exige tipos de tensor ROCmFPX y un motor que los soporte, mientras que el GGUF canónico funciona en llama.cpp estándar a costa de no aprovechar los formatos FP4/FP8 nativos de AMD.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no están en llama.cpp mainline; la model card avisa explícitamente de que los archivos no cargan en llama.cpp estándar, Ollama ni LM Studio.
- Etiquetado inexacto en Hugging Face: el Hub no reconoce estos tipos de tensor, por lo que la etiqueta de cuantización calculada por la plataforma puede diferir de la composición real, que debe leerse de las cabeceras de los archivos.
- Desventaja de velocidad documentada: las tres variantes de 8 bits rinden a unos 22 t/s frente a las de 4 bits, y la variante Q6_0_ROCMFPX_AGENT no ofrece un compromiso intermedio real con 7,57-7,58 BPW.
- Beneficio de AGENT no demostrado en esta configuración: el enrutado de mayor precisión para tool calling solo se manifiesta con un drafter especulativo, y este modelo no incluye ninguno; los datos de tool calls (7/8) son una prueba única del autor, no una evaluación sistemática.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe ni calidad en castellano sin probarla.
- Herencia del modelo base: los sesgos, tasas de alucinación y comportamiento del modelo original no se describen en el repositorio; al tratarse de una cuantización, estos riesgos se trasladan y pueden verse agravados por la pérdida de precisión.
- Evidencia limitada de despliegue: las cifras corresponden a una sola configuración (Ryzen AI Max+ 395, 128 GB, una petición a la vez); no hay datos de concurrencia, latencia p95 ni de VRAM dedicada.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del fork ROCmFPX y de Super Roc empleados para ejecutar los pesos; la model card acredita llama.cpp/ggml bajo MIT.
- Soporte de GPU NVIDIA y de consumo no documentado; el modelo depende de los kernels ROCm/ROCmFPX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-ROCmFPX-AGENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad en GPU AMD: https://github.com/kingjones30/superroc/issues/4
