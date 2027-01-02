# maternion/SkyCUA-27B-UD-GGUF

## Resumen
SkyCUA-27B-UD-GGUF es un repositorio de cuantizaciones GGUF y adaptador LoRA para ejecutar SkyCUA-27B en llama.cpp. El modelo subyacente, SkyCUA-27B, está desarrollado por Accio-Lab y está orientado a computer-use y agentes GUI con visión e idioma (pipeline image-text-to-text). El repositorio lo publica maternion y se basa en Qwen3.8-27B, una arquitectura de 27.000 millones de parámetros según el nombre y la documentación del repositorio.

El problema que resuelve es permitir la inferencia local de un modelo visión-lenguaje especializado en interacción con interfaces gráficas, algo hasta ahora restringido a despliegues en la nube. La relevancia actual reside en que combina un modelo base Qwen3.8 con un LoRA específico de computer-use, y ofrece cuantizaciones UD (Unsloth Dynamic) ya fusionadas, además de un adaptador LoRA independiente y proyectores de visión, todo compatible con llama.cpp y con servidor OpenAI-compatible.

El repositorio ocupa 19,1 GB e incluye una cuantización UD-Q4_K_M de 16,56 GB, el adaptador LoRA F16 de 0,67 GB y los proyectores de visión BF16/F16 de 0,93 GB. Está bajo licencia Apache 2.0 y soporta únicamente inglés según los metadatos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3.8-27B); no se detalla en la información disponible |
| Parámetros totales | 27B (según nombre del modelo; no verificado en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantización | UD-Q4_K_M (Unsloth Dynamic); LoRA en F16; proyectores de visión en BF16 y F16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es Qwen3.8-27B, sobre el que se aplica un LoRA de computer-use con rango 64, alpha 128 y escala 2,0. En las cuantizaciones fusionadas UD, ese LoRA se integra sobre los pesos BF16 en FP32 y después se cuantiza a los tipos UD de Unsloth para Qwen3.8-27B usando el imatrix `imatrix_unsloth.gguf`. El repositorio también ofrece el adaptador LoRA independiente en F16 para aplicarlo en tiempo de ejecución con `--lora` o para fusionarlo localmente con `llama-export-lora`.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que los proyectores de visión son idénticos byte a byte a los de Unsloth y que los tensores objetivo del LoRA coinciden con los nombres de tensores de las cuantizaciones UD de Qwen3.8-27B (`attn_qkv`, `attn_gate`, `ffn_gate`/`up`/`down`, `attn_q`/`k`/`v`/`output`).

## Capacidades
- Generación de texto y razonamiento en inglés.
- Modalidad visión-lenguaje (image-text-to-text) mediante proyector de visión `mmproj`.
- Computer-use y agentes GUI: interacción con interfaces gráficas.
- Modo thinking de Qwen con parámetros de muestreo específicos (temp 1.0, top-p 0.95, top-k 20, min-p 0) y posibilidad de desactivarlo con `enable_thinking: false` y muestreo alternativo (temp 0.7, top-p 0.8, top-k 20, min-p 0, presence_penalty 1.5).
- Soporte de plantilla Jinja (`--jinja`) para chat.
- Control de LoRA por petición en `llama-server` con `--lora-init-without-apply` y el campo `lora` en el cuerpo de `/v1/chat/completions`.
- Servidor OpenAI-compatible con `/v1/chat/completions`, `/v1/models` y `/v1/health`.
- No se indica soporte de tool calling ni de agentes multi-paso fuera de lo que implica el caso computer-use.

## Casos de uso
- Automatización de escritorio local: usar el modelo con `llama-server` y el proyector de visión para analizar capturas de pantalla y decidir acciones sobre la interfaz, sin enviar datos a la nube, aprovechando la cuantización Q4_K_M de 16,56 GB.
- Agentes GUI en entornos de pruebas: ejecutar tareas repetitivas de navegación o relleno de formularios en máquinas con GPU consumer, usando el modo thinking desactivado para reducir latencia.
- Asistencia a personas con discapacidad visual: procesar imágenes de pantalla y describir o guiar la interacción con la GUI en inglés, con contexto de hasta 32.768 tokens.
- Investigación en computer-use: comparar el efecto del LoRA de SkyCUA frente al Qwen3.8 base aplicando `--lora` en tiempo de ejecución con `--lora-init-without-apply` y distintos valores de `scale`.
- Despliegue en pipelines de CI para pruebas de interfaz: levantar `llama-server` en un contenedor y exponer `/v1/chat/completions` para que los tests envíen capturas y reciban acciones.
- Evaluación de cuantizaciones UD: medir calidad y velocidad entre la versión fusionada UD-Q4_K_M y la base Qwen3.8 UD con LoRA en F16, verificando pérdidas de precisión por cuantización.
- Prototipado de asistentes de visión en local: integrar el proyector `mmproj-BF16.gguf` en aplicaciones llama.cpp para tareas image-text-to-text en inglés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: la cuantización UD-Q4_K_M ocupa 16,56 GB, más 0,93 GB del proyector de visión; se necesita aproximadamente 18-20 GB de VRAM para offload completo (`-ngl 99`).
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) con margen ajustado; tarjetas de 16 GB requerirán offload parcial o menor contexto.
- Cabe en GPU consumer de 24 GB (RTX 3090, 4090) con `-ngl 99` y contexto de 32.768 tokens; en 16 GB probablemente con offload parcial.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API OpenAI-compatible), y `llama-export-lora` para fusionar el LoRA localmente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SkyCUA-27B-UD-GGUF (este) | 27B | 32.768 tokens (según ejemplos) | Apache 2.0 | GGUF en Hugging Face |
| Accio-Lab/SkyCUA-27B (base) | 27B | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (unsloth/Qwen3.8-27B-GGUF) | 27B | no disponible | no disponible | GGUF en Hugging Face |

No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias
- Solo soporta inglés según los metadatos; no se garantiza calidad en otros idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.
- Riesgo de alucinación inherente a modelos de lenguaje; no se indica mitigación específica.
- El LoRA está pensado para computer-use; no se detallan capacidades fuera de ese dominio.
- Las cuantizaciones fusionadas UD ya incluyen el LoRA: no hay que pasar `--lora` con `SkyCUA-27B-UD-*`.
- La longitud de contexto de 32.768 tokens aparece en los comandos de ejemplo, no como especificación oficial.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8 y del proyector de Unsloth.
- El recuento de parámetros no está verificado según la ficha de Hugging Face; el tamaño de 27B se infiere del nombre y la documentación.
- Solo se ofrece una cuantización UD fusionada (Q4_K_M); la model card indica que se están añadiendo más niveles.

## Enlaces
- Repositorio GGUF: https://huggingface.co/maternion/SkyCUA-27B-UD-GGUF
- Modelo base SkyCUA-27B: https://huggingface.co/Accio-Lab/SkyCUA-27B
- Cuantizaciones de Qwen3.8-27B: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Referencia arXiv indicada en tags: arxiv:2612.48821
