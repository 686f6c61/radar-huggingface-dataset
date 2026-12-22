# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF

## Resumen

`ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1-GGUF (iMatrix) generadas por ggufvault a partir de `huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2`, una variante "abliterated" (eliminación de direcciones de rechazo) del modelo instructivo Qwen2.5-7B-Instruct de Alibaba Cloud. El modelo resultante conserva la arquitectura Qwen2ForCausalLM con 7.615.616.512 parámetros (7,62 B) y una ventana de contexto de 32 768 tokens.

La relevancia de este repositorio es práctica: ofrece pesos GGUF cuantizados con cuantizaciones no lineales IQ4_NL e IQ4_XS, calibradas con el corpus híbrido `bartowski_v6` (chat multi-turno, tool calling, razonamiento matemático y código), listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI en hardware de consumo. La variante "abliterated" está orientada a usos donde el filtrado de rechazo del modelo original resulta limitante, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con protección de tensores de salida/embedding en Q8_0); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | chino (zho), inglés (eng), francés (fra), español (spa), portugués (por), alemán (deu), italiano (ita), ruso (rus) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2 con 7,62 B de parámetros, plantilla de chat ChatML y ventana de contexto de 32 768 tokens. Sobre ese modelo, huihui-ai aplicó una técnica de "abliteration" (v2) que modifica los pesos para suprimir la dirección de rechazo aprendida durante el ajuste por instrucciones, produciendo un modelo menos restrictivo en respuestas.

Las cuantizaciones de este repositorio se generaron con llama.cpp mediante cuantización iMatrix (i1-GGUF) con protección de tensores (`sota_protect`) y protección en Q8_0 de las capas de embedding y salida. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (aproximadamente 20 480 tokens de calibración). La plantilla Jinja2 de chat está embebida en el campo `tokenizer.chat_template` del GGUF y es compatible con `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K y cadena de pensamiento).
- Generación y comprensión de código (corpus de calibración con instrucciones de Python).
- Tool calling / function calling mediante etiquetas `<tool_call>` y bloque `# Tools` en el prompt de sistema.
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de 32 768 tokens.
- Capacidades multilingües en 8 idiomas (chino, inglés, francés, español, portugués, alemán, italiano y ruso).
- Comportamiento "abliterated": menor probabilidad de rechazo ante solicitudes que el modelo original rechazaría.
- Parámetros de muestreo por defecto del modelo fuente: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.05`.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32 768 tokens de contexto, suficiente para incluir historial extenso, base de conocimiento y catálogo de productos en el prompt de sistema.
- Generación de código en producción: el soporte de function calling con etiquetas `<tool_call>` permite integrarlo en pipelines de CI/CD para generar parches, escribir tests o invocar herramientas externas desde un agente.
- Asistentes locales con Ollama o LM Studio: las cuantizaciones IQ4_XS e IQ4_NL reducen el peso a unos pocos GB, permitiendo ejecutar el modelo en portátiles con GPU de consumo sin conexión a internet.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin filtrado de rechazo y comparar respuestas frente al Qwen2.5-7B-Instruct original.
- Procesamiento de documentos largos en español, francés, alemán, italiano o ruso: la ventana de 32 K tokens y el soporte multilingüe permiten resumir, extraer entidades o responder preguntas sobre contratos y manuales.
- Agentes de automatización de tareas con herramientas: el modelo puede encadenar llamadas a funciones (búsqueda, cálculo, acceso a APIs) en flujos multi-paso dentro de un orquestador como Open WebUI.
- Generación de contenido creativo sin restricciones editoriales: útil en entornos de escritura donde el filtrado del modelo instructivo original resulta demasiado conservador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 y 5 GB para IQ4_XS/IQ4_NL (7,62 B a ~4-4,5 bits por peso), más overhead de contexto KV; el repositorio completo ocupa 9,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM usando IQ4_XS/IQ4_NL; con Q8_0 se requiere aproximadamente 8-9 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los K-quants estándar están en `ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF | 7,62 B | 32 768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,62 B | 32 768 | Apache 2.0 | Safetensors (modelo fuente) |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32 768 | Apache 2.0 | Safetensors y GGUF oficiales |
| ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF | 7,62 B | 32 768 | Apache 2.0 | GGUF (K-quants estándar) |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo del modelo original; puede producir contenido sensible, ofensivo o inseguro que el Qwen2.5-7B-Instruct estándar bloquearía. No es apto para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 7,62 B; verificar salidas en aplicaciones críticas.
- Las cuantizaciones IQ4_XS e IQ4_NL introducen pérdida de precisión frente a los pesos originales en safetensors; para tareas sensibles a precisión conviene usar Q8_0 o el modelo fuente.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo abliterated puede incumplir políticas de contenido de plataformas o jurisdicciones.
- El soporte multilingüe está declarado para 8 idiomas; el rendimiento en idiomas distintos del inglés y el chino puede ser inferior.
- La ventana de 32 768 tokens es la del modelo base; el contexto efectivo puede degradarse en los extremos de la ventana.
- El repositorio no incluye benchmarks publicados; no hay evidencia cuantitativa del impacto de la abliteración ni de la cuantización iMatrix en tareas concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
