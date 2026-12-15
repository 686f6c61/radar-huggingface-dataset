# ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo yyyy614/Qwen3-14B-uncensored-abliterated, una variante "abliterated" (sin censura) del Qwen3-14B de Alibaba. Lo publica el usuario ggufvault y está pensado para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene 14.768.307.200 parámetros (14,77B), arquitectura Qwen3ForCausalLM y una ventana de contexto máxima de 40.960 tokens. Esta edición i1-GGUF emplea cuantizaciones no lineales IQ con protección de tensores de salida y embeddings en Q8_0, generadas con llama.cpp a partir de una matriz de importancia (imatrix) y un corpus de referencia denominado bartowski_v6.

Se distribuyen dos ficheros: IQ4_NL (9,17 GB, ~4,50 bpw) e IQ4_XS (8,78 GB, ~4,25 bpw), ambos orientados a equipos con entre 10 y 12 GB de VRAM o RAM disponible. Es relevante ahora porque permite ejecutar un modelo de 14B con contexto largo en GPU de consumo, con soporte nativo de tool calling mediante plantilla ChatML y etiquetas específicas de herramienta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parámetros totales | 14.768.307.200 (14,77B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw); tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | yyyy614/Qwen3-14B-uncensored-abliterated |
| Método de cuantización | imatrix (i1), perfil sota_protect, corpus bartowski_v6 |
| Tamaño del repositorio | 18,0 GB |
| Plantilla de chat | ChatML (`<|im_start|>`, `<|im_end|>`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3ForCausalLM, el modelo causal de la familia Qwen3, con 14,77B de parámetros. El repositorio no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo original Qwen3-14B y en la del modelo abliterated de yyyy614.

La innovación técnica de este repositorio es exclusivamente la cuantización: se han generado pesos GGUF con cuantización no lineal IQ (IQ4_NL e IQ4_XS) usando una matriz de importancia (imatrix) y un perfil de protección de tensores (`sota_protect`) sobre el corpus de referencia `bartowski_v6`, con tensores de salida y embeddings mantenidos en Q8_0. Según la model card, IQ4_NL supera a Q4_K_S con un tamaño similar. El modelo base es una variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante edición de pesos, lo que reduce las negativas del modelo a responder.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Razonamiento y respuesta multi-turno con ventana de hasta 40.960 tokens.
- Soporte de tool calling / function calling mediante bloque `<tools>` en el system prompt y salida `<tool_call>` con JSON; requiere `--jinja` en llama-server para el modo nativo.
- Capacidad de agentes y razonamiento multi-paso (heredada de Qwen3, aunque no documentada explícitamente en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored/abliterated": menor probabilidad de rechazo ante peticiones sensibles.
- Compatibilidad con endpoints OpenAI (`/v1`) vía llama-server.

## Casos de uso

- Asistente local de código en estación de trabajo: con 40.960 tokens de contexto y ~10,7 GB de VRAM en IQ4_XS, se puede cargar en una RTX 4080/4090 y usar como copiloto en IDE mediante llama-server con API compatible con OpenAI.
- Atención al cliente o chat multi-turno en local: la ventana de 40K permite mantener historiales largos sin truncar; el formato ChatML y el soporte de tool calling permiten integrar consultas a bases de datos o APIs internas.
- Automatización de agentes con herramientas: el bloque `<tools>` y la salida `<tool_call>` en JSON permiten orquestar llamadas a funciones desde llama-swap o Open WebUI.
- Procesamiento de documentos largos (resúmenes, extracción de entidades): 40K tokens cubren contratos, informes o expedientes de decenas de páginas en una sola pasada.
- Investigación sobre alineación y censura: la variante abliterated sirve para estudiar diferencias de comportamiento frente a Qwen3-14B original en tareas sensibles.
- Despliegue en equipos sin GPU dedicada: IQ4_XS (8,78 GB) puede ejecutarse en CPU con llama.cpp o en Apple Silicon con Metal, con contexto reducido (por ejemplo, 16K) para mantener velocidad aceptable.
- Prototipado offline y entornos air-gapped: al ser GGUF y ejecutarse con llama.cpp/Ollama, no requiere conexión a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~10,7 GB para IQ4_XS y ~11,2 GB para IQ4_NL (según la model card).
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para offload completo con contexto largo; A100/H100 para servidores; GPUs de 12 GB (RTX 3060 12GB, RTX 4070) pueden ejecutar IQ4_XS con contexto reducido o descarga parcial a RAM.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con IQ4_XS; en 8 GB no cabe el modelo completo y requeriría offload parcial a RAM (rendimiento muy degradado).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI (vía API OpenAI-compatible), llama-swap.
- Ajustes recomendados en la model card: `-ngl 99` para offload completo, `-c 32768` o `-c 16384` según memoria, `--jinja` para tool calling nativo, Flash Attention cuando esté soportado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-uncensored-abliterated-i1-GGUF (este) | 14,77B | 40.960 | IQ4_NL, IQ4_XS | other | Variante abliterated, GGUF i1 con imatrix |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | no disponible | safetensors (base) | other | Modelo base sin cuantizar |
| Qwen3-14B (original de Alibaba) | ~14,8B | 40.960 (según Qwen3) | múltiples | Apache 2.0 (según Qwen3) | Modelo oficial con alineación estándar |
| Otras cuantizaciones GGUF de Qwen3-14B (p. ej. Q4_K_M) | 14,77B | 40.960 | Q4_K_M, Q5_K_M, etc. | según base | Sin abliteration; calidad y licencia dependen del base |

Nota: los datos de Qwen3-14B original y de cuantizaciones alternativas no están en la información proporcionada y se indican solo como referencia de categoría; verificar en sus respectivas fichas.

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido sensible, ilegal o dañino; no es adecuada para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación propio de modelos de 14B, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- La licencia es "other" y no se detallan sus términos en la información disponible; es imprescindible revisar el archivo de licencia del modelo base antes de uso comercial.
- Los idiomas soportados no están documentados en esta ficha; no asumir multilingüismo sin verificar el modelo base.
- El contexto máximo es de 40.960 tokens, pero en la práctica con cuantización de 4 bits y GPU de 12 GB habrá que reducir el contexto o aceptar offload parcial.
- La cuantización IQ4_XS/IQ4_NL introduce pérdida de precisión frente a los pesos originales; para tareas de código o matemáticas exigentes, considerar cuantizaciones de mayor bits si hay memoria.
- No hay benchmarks publicados para esta cuantización concreta; el rendimiento real puede variar respecto al modelo base.
- El repositorio no tiene descargas ni likes, lo que impide validar su calidad por uso comunitario.
- Los tensores de salida y embeddings en Q8_0 mitigan parte de la pérdida, pero no la eliminan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF/resolve/main/Qwen3-14B-uncensored-abliterated.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF/resolve/main/Qwen3-14B-uncensored-abliterated.i1-IQ4_NL.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
