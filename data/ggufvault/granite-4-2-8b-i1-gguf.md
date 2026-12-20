# ggufvault/granite-4.2-8b-i1-GGUF

## Resumen

`ggufvault/granite-4.2-8b-i1-GGUF` es una cuantización GGUF en formato `IQ4_NL` del modelo `ibm-granite/granite-4.2-8b` de IBM, generada con llama.cpp y calibrada mediante iMatrix. El modelo base es un transformer causal de 8.791.592.960 parámetros (8,79B) con arquitectura `GraniteForCausalLM`, ventana de contexto de 131.072 tokens y licencia Apache 2.0, pensado para generación de texto conversacional, razonamiento con modo thinking y tool calling.

La relevancia de esta ficha radica en que el repositorio empaqueta el modelo en un formato ejecutable localmente con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de infraestructura de servidor. La plantilla de chat ChatML (estilo Qwen, compatible con thinking) va embebida en el propio GGUF, junto con los tensores de salida y embeddings protegidos en `Q8_0` para reducir la degradación típica de las cuantizaciones de 4 bits.

El modelo cubre ocho idiomas (inglés, alemán, español, francés, japonés, portugués, árabe y checo) y está etiquetado como conversacional, con soporte explícito de tool calling y razonamiento. El repositorio tiene un tamaño de 5,5 GB y, en el momento de la consulta, registra 0 descargas y 0 likes, por lo que se trata de una cuantización reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer causal, familia Granite 4.2) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | `IQ4_NL` (cuantización no lineal compacta con protección `Q8_0` en tensores de salida y embeddings); calibración iMatrix |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Granite 4.2 de IBM, con 8,79B de parámetros en precisión completa y una ventana de contexto de 131.072 tokens. La model card del repositorio cuantizado no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF, DPO o ajuste por preferencias; todos esos datos deben consultarse en la ficha del modelo base `ibm-granite/granite-4.2-8b`, no incluida en la información proporcionada.

La innovación técnica de este repositorio concreto es la cuantización: se aplica el método `IQ4_NL` (cuantización no lineal de 4 bits de llama.cpp) con calibración iMatrix, que ajusta los factores de cuantización por capa usando estadísticas de activación. Además, los tensores de embeddings y de salida se mantienen en `Q8_0` para preservar la fidelidad del vocabulario y de la cabeza de lenguaje. La plantilla de chat ChatML (Qwen / Thinking-Ready) está embebida en el campo `tokenizer.chat_template` del GGUF (9.013 caracteres, copiada de `ibm-granite/granite-4.2-8b`), con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML embebida.
- Razonamiento explícito mediante modo thinking, controlable con los parámetros `enable_thinking`, `low_effort` y `reasoning_effort` de la plantilla Jinja.
- Tool calling / function calling con formato estructurado `<tool_call>` y serialización JSON de herramientas en el bloque `<tools>`.
- Razonamiento multi-paso y uso en flujos de agentes, gracias al soporte de tool calling y a la ventana de 131.072 tokens.
- Capacidad multilingüe en ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Conversación con historial largo: la plantilla incluye la opción `truncate_history_thinking` para recortar el razonamiento de turnos anteriores y ahorrar contexto.
- No se documentan capacidades de visión, audio ni generación de imágenes en la información disponible.

## Casos de uso

- Asistente local de atención al cliente: el modelo puede sostener conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite arrastrar el historial completo de una sesión sin truncar, y la plantilla ChatML embebida simplifica la integración en un backend de chat.
- Agente con herramientas en estación de trabajo: el soporte nativo de `<tool_call>` con argumentos JSON permite conectar el modelo a APIs internas (calendario, correo, bases de datos) ejecutándolo con Ollama o llama.cpp sin depender de la nube.
- Generación y revisión de código en local: con 8,79B de parámetros y cuantización `IQ4_NL` cabe en GPUs de consumo, lo que lo hace apto para autocompletado y revisión de parches en entornos con requisitos de privacidad.
- Razonamiento con modo thinking para análisis técnico: los parámetros `reasoning_effort` y `low_effort` permiten activar cadenas de razonamiento largas para depuración de problemas complejos o desactivarlas para respuestas rápidas.
- Procesamiento de documentos largos en varios idiomas: la ventana de 131.072 tokens y el soporte de ocho idiomas permiten resumir contratos, informes o documentación técnica multilingüe en una sola pasada.
- Despliegue en LM Studio o Jan para prototipado: al ser un GGUF con plantilla embebida, un desarrollador puede cargarlo y probar prompts y herramientas sin escribir código de servidor.
- Integración en Open WebUI como backend conversacional: el formato GGUF y la compatibilidad con la API de Ollama permiten exponer el modelo como endpoint compatible con interfaces de chat autoalojadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,5 GB en disco en `IQ4_NL`; en ejecución hay que sumar la caché KV, que con 131.072 tokens de contexto puede crecer de forma significativa según la configuración de llama.cpp.
- GPU recomendadas: no se especifican en la información disponible; por tamaño de pesos, una GPU con 8 GB o más de VRAM debería poder cargar el modelo en `IQ4_NL` con contexto moderado.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o superiores (por ejemplo, gama RTX 4060/4070/4090) si se limita la longitud de contexto; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/granite-4.2-8b-i1-GGUF` | 8,79B | 131.072 | Apache 2.0 | GGUF (`IQ4_NL`) | Cuantización iMatrix de Granite 4.2 8B, con tool calling y thinking |
| `ibm-granite/granite-4.2-8b` | 8,79B | 131.072 | Apache 2.0 | safetensors (modelo base) | Modelo original en precisión completa; requiere más VRAM |
| `ibm-granite/granite-4.1-8b-base` | no disponible | no disponible | no disponible | no disponible | Linaje upstream citado en la model card |
| Alternativas de 7-9B en GGUF (por ejemplo, familias Llama o Qwen) | ~7-9B | variable | variable | GGUF | No se aportan datos concretos en la información disponible |

La comparativa con modelos de otras familias no puede completarse con datos verificados: la información proporcionada solo cubre el modelo Granite 4.2 8B y su linaje upstream.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado por IBM sobre datos web y corporativos, es razonable esperar sesgos de idioma y de dominio, pero no hay evidencia concreta en la ficha.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto o idioma: aunque la ventana es de 131.072 tokens, el rendimiento en contextos muy largos no está verificado; el soporte multilingüe se declara para ocho idiomas, sin métricas por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar los términos del modelo base `ibm-granite/granite-4.2-8b` por si añaden condiciones adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la cuantización `IQ4_NL` no ha sido validada por la comunidad; la degradación frente al modelo en precisión completa no está medida; la plantilla de chat y el formato de tool calling (`<tool_call>`, `<tools>`) deben respetarse estrictamente para evitar respuestas malformadas.
- El repositorio está etiquetado con `library_name: transformers`, pero el artefacto es GGUF; para cargarlo con la librería `transformers` haría falta un runtime compatible con GGUF o convertir de nuevo los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Linaje upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
