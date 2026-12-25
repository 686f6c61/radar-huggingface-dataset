# ggufvault/VibeThinker-3B-GGUF

## Resumen

VibeThinker-3B-GGUF es la edición cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 B) orientado a generación de texto, razonamiento matemático, código e instrucciones, distribuido bajo licencia MIT. Su linaje parte de Qwen/Qwen2.5-Coder-3B, lo que explica el uso de la arquitectura Qwen2ForCausalLM y una plantilla de chat de tipo ChatML.

El paquete GGUF está pensado para despliegue local en runtimes de inferencia en CPU y GPU, concretamente llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se ofrecen cuantizaciones estáticas K-Quant en cuatro variantes (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus mixto de chat, herramientas, código y cadenas de razonamiento. La ventana de contexto anunciada es de 131.072 tokens.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 3 B con contexto muy largo en hardware de consumo, con integración directa mediante plantilla Jinja2 y soporte de llamada a herramientas. El repositorio acumula más de tres mil descargas y fue actualizado el 24 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer de tipo causal) |
| Parámetros totales | 3.085.938.688 (≈3,09 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en un repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF, generado con llama.cpp; plantilla de chat ChatML embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer causal decoder-only con mecanismo de atención estándar y una ventana máxima de 131.072 tokens. El modelo base es WeiboAI/VibeThinker-3B, cuyo linaje upstream es Qwen/Qwen2.5-Coder-3B, de modo que la arquitectura y el tokenizador provienen de esa familia. El repositorio GGUF no documenta detalles adicionales sobre el preentrenamiento ni sobre etapas de ajuste como RLHF o DPO.

La información disponible sobre "entrenamiento" corresponde al proceso de cuantización: se emplea conversión estática K-Quant mediante llama.cpp con el corpus de calibración bartowski_v6, descrito como un híbrido de chat, herramientas, código y cadena de pensamiento. La composición declarada combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Los parámetros de calibración son 40 fragmentos de 512 tokens, aproximadamente 20.480 tokens en total. La plantilla Jinja2 de ChatML, de 2.426 caracteres, se copia del modelo base y queda embebida en el GGUF.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, con plantilla de chat ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento matemático y resolución de problemas de tipo GSM8K, según la composición del corpus de calibración.
- Generación y edición de código, coherente con su linaje Qwen2.5-Coder-3B y con datos de instrucciones de Python en el corpus.
- Soporte de llamada a herramientas y funciones mediante bloques `<tools>` y `<tool_call>` con argumentos en JSON.
- Flujos de múltiples pasos con respuestas de herramienta encapsuladas en `<tool_response>`.
- Razonamiento evaluado en la categoría GPQA según las etiquetas del repositorio.
- Capacidad multilingüe limitada al inglés según el campo de idiomas.
- Ejecución local en cuantizaciones de 8, 6, 5 y 4 bits con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de código: integrar el GGUF en LM Studio o llama.cpp para autocompletar y explicar fragmentos de Python en una estación de trabajo sin conexión, aprovechando el linaje Qwen2.5-Coder-3B y las cuantizaciones Q4_K_M o Q5_K_M.
- Tutor de matemáticas: usar la plantilla ChatML sin herramientas para resolver problemas tipo GSM8K paso a paso, con la cadena de razonamiento que sugiere el nombre VibeThinker y el corpus de calibración.
- Agente con herramientas: invocar el modelo en Ollama con el bloque `<tools>` para que emita llamadas JSON en `<tool_call>` y consuma resultados en `<tool_response`, útil en automatizaciones internas de consulta y cálculo.
- Análisis de documentos largos: el contexto de 131.072 tokens permite pasar contratos, informes o registros extensos en una sola llamada para resumir o extraer campos concretos en inglés.
- Chatbot de atención interna en Una sola máquina: desplegar con Open WebUI y Ollama sobre una GPU de consumo, gestionando conversaciones multiturno con historial largo.
- Pipeline de CI/CD para revisión de código: usar la variante Q8_0 en un contenedor con llama.cpp y prompts de revisión estructurada, priorizando fidelidad numérica sobre velocidad.
- Selección automática de tareas en prototipos de investigación: evaluar prompt engineering y plantillas de herramientas antes de escalar a modelos mayores, gracias al bajo coste de ejecución de 3 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye etiquetas como gpqa, math, code y reasoning, pero no contiene puntuaciones numéricas por benchmark ni comparativas medidas.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: la cifra concreta por archivo no está publicada en el texto disponible. Como referencia de orden de magnitud para un modelo de 3,09 B, Q8_0 rondaría 3,5-4 GB, Q6_K unos 3 GB, Q5_K_M unos 2,5-2,8 GB y Q4_K_M unos 2-2,3 GB, además del espacio para la caché KV, que crece con el contexto hasta 131.072 tokens.
- GPU recomendadas: no se indican modelos confirmados en la documentación. Por tamaño, cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4090, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con 6 GB o más de VRAM con Q5_K_M o Q4_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según el repositorio. La plantilla está marcada como lista para `--jinja`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VibeThinker-3B-GGUF (este) | 3,09 B | 131.072 tokens | MIT | Cuantizaciones K-Quant estáticas, ChatML con herramientas |
| Qwen/Qwen2.5-Coder-3B | 3,1 B | 32.768 tokens en la versión estándar | Apache 2.0 (familia Qwen2.5) | Modelo de código de referencia, linaje upstream |
| WeiboAI/VibeThinker-3B | 3,09 B | 131.072 tokens según este repositorio | MIT | Modelo base sin cuantizar, pesos originales |

Los datos de rendimiento comparado no están disponibles. Las filas de Qwen2.5-Coder-3B y WeiboAI/VibeThinker-3B reflejan únicamente información de identificación derivada del propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; el modelo está marcado solo en inglés, lo que limita su uso fuera de ese idioma.
- Riesgo de alucinación: inherente a un modelo de 3 B; no hay evaluaciones publicadas de factualidad.
- Idiomas: el campo de idiomas declara únicamente `en`, por lo que no se debe asumir buen rendimiento en castellano.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones heredadas del linaje Qwen2.5-Coder-3B por si hubiera obligaciones adicionales de atribución.
- Cuantización: las variantes Q4_K_M y Q5_K_M introducen pérdida de precisión; no hay métricas publicadas de degradación por archivo, por lo que conviene validar la tarea concreta antes de producción.
- Contexto: aunque se anuncia 131.072 tokens, la calidad en ventanas muy largas no está verificada en la documentación y exige memoria proporcional para la caché KV.
- Margen de error del corpus de calibración: solo ~20.480 tokens con 40 fragmentos, lo que puede afectar la fidelidad de las cuantizaciones bajas en dominios no representados.
- Compatibilidad: la plantilla requiere soporte de Jinja en el runtime (llama.cpp con `--jinja`, versiones recientes de Ollama o LM Studio).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Repositorio de variantes iQuants: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
