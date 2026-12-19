# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo abliterado Huihui-Qwen3.6-27B-abliterated, publicado por el usuario divinetribe. Se trata de un derivado de la familia Qwen3.6 (arquitectura `qwen3_5`) de 27.000 millones de parámetros, orientado a inferencia local en Apple Silicon mediante la librería `mlx-lm`. El trabajo de abliteración —eliminación de la dirección de rechazo— corresponde a huihui-ai; divinetribe se limita a la conversión y cuantización para chips Apple.

El modelo ocupa aproximadamente 15,2 GB en disco, lo que lo sitúa como una opción viable para Mac con 32 GB de memoria unificada, sin necesidad de nube ni claves de API. La cuantización emplea 4 bits con tamaño de grupo 64 en MLX. La licencia declarada es Apache 2.0 y el único idioma listado es inglés.

Su relevancia radica en que ofrece un modelo de 27B con rechazos suprimidos ejecutable en hardware de consumo Apple, pensado para integrarse en stacks de agentes locales como claude-code-local, que expone una API compatible con Anthropic sobre MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 (`qwen3_5`), transformer |
| Parametros totales | 27B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Huihui-Qwen3.6-27B-abliterated, un Qwen3.6 de 27B parámetros cuya arquitectura se identifica en la model card como `qwen3_5`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta variante es la abliteración: una modificación de pesos que suprime la dirección de rechazo aprendida por el modelo, de modo que deja de negarse ante peticiones benignas pero controvertidas. Esta intervención no incrementa las capacidades del modelo, solo modifica su comportamiento de rechazo.

La conversión a MLX 4-bit se realizó con `mlx-lm`, aplicando cuantización de 4 bits con grupo de 64. El resultado es un checkpoint de safetensors de aproximadamente 15,2 GB, listo para ejecutarse en Apple Silicon mediante `mlx_lm.generate`.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta multi-turno (pipeline `text-generation`, tag `conversational`).
- Comportamiento sin rechazos ante peticiones benignas pero controvertidas, gracias a la abliteración.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Integración como backend de agentes locales a través de servidores compatibles con la API de Anthropic (stack claude-code-local).
- Soporte de tool calling, agentes multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo puede ejecutarse como backend de un agente tipo Claude Code mediante claude-code-local, apuntando la variable `MLX_MODEL` al repositorio, lo que permite flujos de edición de código sin salida a la nube.
- Desarrollo de agentes autónomos en Apple Silicon: al integrarse en un servidor MLX nativo con API compatible con Anthropic, sirve para tareas multi-paso sobre el sistema de archivos local, evaluadas en el leaderboard Agent-12 del autor.
- Experimentación con modelos sin censura en investigación: útil para estudiar el efecto de la abliteración en el comportamiento del modelo y en la calidad de las respuestas, comparando frente al Qwen3.6 original.
- Prototipado de aplicaciones de texto en local: con ~15 GB de huella cabe en un Mac de 32 GB, lo que permite desarrollar y probar aplicaciones conversacionales sin coste de API ni latencia de red.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, los datos no abandonan la máquina, adecuado para documentos sensibles en inglés.
- Evaluación comparativa de cuantizaciones: como build 4-bit de referencia, permite medir la degradación de calidad frente al modelo abliterado en precisión completa en tareas de generación y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,2 GB de pesos en 4-bit; se recomienda un Mac con 32 GB de memoria unificada para dejar margen de trabajo.
- GPU recomendadas: Apple Silicon (Mac con 32 GB o más); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac Apple Silicon de 32 GB; no aplica a RTX 4090 ni similares por el formato MLX.
- Opciones de despliegue: `mlx-lm` (`python -m mlx_lm.generate`), servidor MLX compatible con API de Anthropic del stack claude-code-local. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | 27B | no disponible | MLX 4-bit | apache-2.0 | Hugging Face (1.101 descargas) |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | 27B | no disponible | safetensors (precisión completa) | apache-2.0 | Hugging Face (modelo base) |
| Qwen3.6-27B original | 27B | no disponible | safetensors | apache-2.0 | no disponible en la información |

La diferencia clave frente al modelo base de huihui-ai es el formato y la cuantización: esta build reduce la huella a ~15 GB para Apple Silicon, mientras que el original está en precisión completa. Frente al Qwen3.6 sin abliterar, la diferencia es el comportamiento de rechazo suprimido.

## Limitaciones y advertencias

- La abliteración suprime la dirección de rechazo; no es una mejora de capacidades y puede aumentar la probabilidad de respuestas inapropiadas o dañinas si no se aplican salvaguardas externas.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; como cualquier LLM de 27B, puede generar contenido incorrecto.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto: no disponible; no se puede asumir una ventana concreta.
- Licencia: Apache 2.0 declarada, pero el autor recuerda que se sigue sujeto a la licencia upstream de Qwen; conviene verificar términos para uso comercial en producción.
- Formato MLX: no es portable a GPU NVIDIA ni a stacks estándar como vLLM o llama.cpp sin reconversión.
- La cuantización 4-bit puede degradar la calidad respecto al modelo en precisión completa; no hay benchmarks que cuantifiquen esa pérdida.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Librería MLX: https://github.com/ml-explore/mlx
- Colección Abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
