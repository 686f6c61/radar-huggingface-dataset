# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generacion de codigo estetico: recibe una captura de pantalla y produce el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto). Lo publica el usuario independiente divinetribe, no Microsoft, y esta pensado exclusivamente para ejecucion local en Apple Silicon mediante la libreria mlx-vlm.

La particularidad tecnica de esta build es que solo el tower de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores `vision_tower.*` se mantienen en bfloat16, de modo que la ruta de imagen conserva su calidad. El resultado ocupa aproximadamente 34 GB en disco, frente al modelo completo en bf16, y mantiene intactos los configs de vision y del procesador.

El modelo base es un transformer multimodal de tipo Qwen3VLForConditionalGeneration con 33.357.390.064 parametros totales. Su relevancia actual radica en que permite ejecutar un modelo de 32B con vision de forma privada y offline en un Mac, sin claves de API ni telemetria, integrable en flujos como Claude Code Local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (vision tower + language tower) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en el language tower; bf16 en el vision tower |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal que combina un tower de vision con un tower de lenguaje. AesCode anade un entrenamiento especifico para generacion de codigo estetico con recompensas cross-modales desacopladas, segun el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

Esta build concreta no reentrena el modelo: aplica cuantizacion de 8 bits al language tower y preserva el vision tower en bfloat16. El autor verifica la integridad de la ruta de vision manteniendo los 351 tensores `vision_tower.*`, asi como `vision_config` y los configs del procesador. No se documentan innovaciones adicionales de decodificacion o atencion en la informacion disponible.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia (capturas de pantalla de slides, posters, dashboards, paginas de producto).
- Comprension de imagenes mediante el vision tower en bf16 (image-text-to-text).
- Auditoria de paginas web: SEO, marketing y accesibilidad, ademas de generacion de textos alternativos (alt-text) para imagenes.
- Generacion de texto y conversacion multi-turno.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- Ejecucion local offline sin claves de API ni telemetria.

## Casos de uso

- Recreacion de disenos a partir de capturas: se introduce una imagen de un slide o poster y el modelo devuelve un unico archivo HTML con CSS inline, util para prototipado rapido de interfaces.
- Auditoria SEO y de accesibilidad automatizada: el modelo analiza una captura de una pagina real e identifica jerarquia de encabezados, elementos de confianza y problemas de accesibilidad, como demuestra la prueba del autor sobre una pagina de producto.
- Generacion de alt-text para catalogos de e-commerce: dado un screenshot o imagen de producto, produce descripciones utilizables en atributos alt, reduciendo trabajo manual en equipos de contenido.
- Desarrollo asistido en local con Claude Code Local: el modelo se integra en el flujo de Claude Code ejecutandose en el propio Mac, sin enviar codigo ni capturas a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de dashboards y paginas de producto: a partir de un mockup en imagen, genera el marcado y los estilos base para iterar sobre ellos en el navegador.
- Trabajo offline en entornos restringidos: al no requerir API keys ni telemetria, encaja en equipos con conectividad limitada o politicas estrictas de fuga de datos.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo original microsoft/AesCode-32B, evaluado sobre 300 muestras de estilo infografia con puntuacion de correctitud en seguimiento de reglas y calidad visual. No son mediciones de esta cuantizacion concreta.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos de la version MLX 8-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 34 GB en disco; se necesita memoria unificada suficiente para cargar los pesos mas el overhead de inferencia, por lo que se recomienda un Mac con 48 GB o mas.
- GPU recomendadas: Apple Silicon de la serie M con memoria unificada amplia (M2/M3/M4 Max o Ultra). No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; no en GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm en Apple Silicon; el autor lo integra con Claude Code Local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit | 33,3B | no disponible | Codigo estetico multimodal, local en Mac | apache-2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-32B | 32B (nominal) | no disponible | Codigo estetico multimodal, precision completa | apache-2.0 | Hugging Face (Microsoft) |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | Vision-lenguaje general | no disponible | Hugging Face (Qwen) |

Frente al modelo original de Microsoft, esta build reduce el tamano a la mitad a costa de precision en el language tower, manteniendo el vision tower intacto. Frente al backbone Qwen3-VL-32B-Instruct, AesCode obtiene mejores resultados en la tarea especifica de generacion de codigo estetico (85.89 frente a 61.10 en la metrica del paper), pero no esta disenado como modelo de vision general.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado.
- La cuantizacion a 8 bits introduce perdida de precision: el autor advierte que no anade conocimiento ni garantiza la correctitud de la salida.
- Riesgo de alucinacion en la generacion de codigo y en las auditorias de paginas: los resultados deben revisarse antes de usarse en produccion.
- La evaluacion de calidad visual y correctitud proviene del paper del modelo original, no de esta cuantizacion; no hay leaderboard independiente que liste AesCode.
- Dependencia exclusiva de Apple Silicon y de mlx-vlm: no es portable a ecosistemas CUDA ni a servidores con GPU NVIDIA.
- Requiere hardware con memoria unificada elevada (del orden de 48 GB o mas) para cargar los aproximadamente 34 GB de pesos.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-32B-Instruct y del finetune de Microsoft antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base de Microsoft: https://huggingface.co/microsoft/AesCode-32B
- Backbone Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Mas modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
