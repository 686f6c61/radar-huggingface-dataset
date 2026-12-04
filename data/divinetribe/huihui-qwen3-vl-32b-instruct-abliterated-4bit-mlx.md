# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantización en 4 bits (MLX, safetensors) del modelo multimodal Qwen3-VL de 32B en su variante Instruct, sometido previamente a un proceso de "abliteration" por parte de huihui-ai. Lo publica el usuario divinetribe (Matt Macosko) y está pensado para ejecutar inferencia visión-lenguaje completamente en local sobre Apple Silicon, sin depender de la nube ni de claves de API. El resultado ocupa unos 17-19,6 GB en disco y está calibrado para funcionar con comodidad en un Mac de 32 GB de memoria unificada.

El modelo original Qwen3-VL es una familia densa de 32B parámetros con capacidad de entrada de texto e imagen y salida de texto, con una ventana de contexto de 262 000 tokens (256K nativos según el autor upstream). La abliteración proyecta fuera del modelo la dirección de rechazo (Arditi et al., 2024) para que no se niegue a responder ante consultas multimodales legítimas pero delicadas, algo relevante en investigación de seguridad, moderación de contenido o OCR de documentos poco convencionales.

La relevancia actual radica en que, según el autor, es la primera cuantización en formato MLX de un Qwen3-VL abliterado, cubriendo un hueco que las builds MLX no abliteradas (lmstudio-community, mlx-community) no ofrecían. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL densa, transformer multimodal (image-text-to-text) |
| Parámetros totales | 33 357 390 064 (~33,4B según safetensors) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262 000 tokens (256K nativos según upstream) |
| Tipos de cuantización | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (inglés, según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (mlx-4bit) |

## Arquitectura y entrenamiento

Se trata de una arquitectura transformer densa de la familia Qwen3-VL, con codificador visual integrado para procesar imágenes y texto de entrada. El modelo base Qwen3-VL-32B-Instruct fue entrenado por el equipo Qwen de Alibaba; la variante aquí publicada es una cuantización 4-bit affine con group size 64 realizada con mlx-vlm 0.4.4 sobre el checkpoint BF16 abliterado de huihui-ai. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, ya que la model card no los incluye.

La innovación técnica destacable es doble: por un lado, la abliteración mediante proyección de la dirección de rechazo (Arditi et al., 2024), que elimina el sesgo de negativa del modelo sin reentrenarlo; por otro, la cuantización MLX optimizada para Apple Silicon. Qwen3-VL sustituyó el T-RoPE por marcas de tiempo textuales explícitas, lo que permite el procesamiento de vídeo mediante ingesta fotograma a fotograma. La cuantización 4-bit reduce el peso a ~17 GB en disco, manteniendo la ventana de contexto completa.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (single-image y multi-image).
- Comprensión de vídeo mediante ingesta de fotogramas con marcas de tiempo textuales.
- OCR y extracción de texto de imágenes y documentos.
- Razonamiento visual: comparación de diagramas, resumen de capturas de pantalla múltiples.
- Conversación multi-turno con contexto largo (262K tokens).
- Capacidad de ejecución local en Apple Silicon sin conexión a la nube.
- Comportamiento "uncensored": no rechaza consultas legítimas pero delicadas gracias a la abliteración.
- Soporte de servidor local compatible con la API de OpenAI (`/v1/chat/completions`) con formato de mensajes de visión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado (en).

## Casos de uso

- **Atención al cliente con visión:** el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, aprovechando la ventana de 262K tokens para mantener contexto largo de la conversación y el historial de imágenes.
- **OCR de documentos sensibles:** digitalización y extracción de texto de documentos que no deben salir de la máquina (NDAs, historiales médicos, declaraciones selladas), evitando que las APIs de visión en la nube registren el contenido.
- **Investigación de seguridad y moderación de contenido:** la abliteración permite probar el modelo con entradas límite sin que el scaffolding de seguridad genere ruido, útil para evaluar clasificadores o sistemas de moderación.
- **Análisis de diagramas técnicos:** comparación de dos diagramas de arquitectura o esquemas mediante razonamiento multi-imagen, útil en revisión de diseño o documentación técnica.
- **Comprensión de vídeo local:** ingesta fotograma a fotograma con marcas de tiempo textuales para resumir o analizar contenido audiovisual sin subir el material a servicios externos.
- **Asistente de desarrollo en local:** integración en el stack claude-code-local para tareas de análisis de capturas de errores, revisión de interfaces o lectura de documentación escaneada, todo en el propio Mac.
- **Revisión de cumplimiento normativo:** análisis de documentos contractuales o legales con OCR local, manteniendo la confidencialidad y evitando la telemetría de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada:** ~17 GB en disco; el autor indica que funciona con comodidad en un Mac de 32 GB y con fluidez en 64 GB o más.
- **GPU recomendadas:** Apple Silicon (M-series) con memoria unificada de 32 GB o superior; óptimo en 64 GB+.
- **¿Cabe en GPU consumer?** No aplica a GPUs NVIDIA/AMD convencionales: es un formato MLX exclusivo para Apple Silicon. En Mac, sí cabe en modelos de 32 GB.
- **Opciones de despliegue:** mlx-vlm (Python), CLI `mlx_vlm.generate`, servidor local `mlx_vlm.server` compatible con OpenAI. No soporta vLLM, llama.cpp, Ollama ni TGI por ser formato MLX.
- **Latencia y throughput:** no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Modalidad | Disco | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen3-VL-32B abliterated 4bit MLX) | texto + imagen | ~17 GB | 4-bit MLX | Apache 2.0 | Abliterado, Apple Silicon |
| Qwen3-VL-32B-Instruct MLX (lmstudio-community / mlx-community) | texto + imagen | 3-bit a 8-bit | MLX | Apache 2.0 | No abliterado |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (divinetribe) | texto | ~75 GB | 8-bit MLX | Llama 3.3 | Solo texto, 96 GB+ Mac |
| gemma-4-31b-it-abliterated-4bit-mlx (divinetribe) | texto | ~17 GB | 4-bit MLX | Gemma | Solo texto, coding diario |
| Hermes-4-14B-abliterated-4bit-mlx (divinetribe) | texto | ~8 GB | 4-bit MLX | — | 16 GB Mac, tool use |

La diferencia clave frente a las builds MLX no abliteradas de Qwen3-VL es la ausencia de rechazos; frente a los otros modelos abliterados del mismo autor, la ventaja es la modalidad visión-lenguaje, que ninguno de ellos ofrece.

## Limitaciones y advertencias

- **Sesgos:** la abliteración no es una mejora general de capacidades; puede alterar el comportamiento en dominios sensibles y no elimina sesgos subyacentes del modelo base.
- **Riesgo de alucinación:** como todo modelo generativo, puede inventar contenido, especialmente en OCR de imágenes de baja calidad o documentos ambiguos.
- **Idioma:** solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- **Licencia:** Apache 2.0 permite uso comercial, pero el usuario sigue sujeto a la licencia upstream de Qwen3-VL. La abliteración no otorga derechos adicionales.
- **Plataforma:** formato MLX exclusivo para Apple Silicon; no ejecutable en GPUs NVIDIA/AMD ni en entornos Linux/Windows convencionales.
- **Contexto:** aunque la ventana es de 262K tokens, el rendimiento real con contextos muy largos puede degradarse y el consumo de memoria crece con el contexto.
- **Producción:** no hay benchmarks publicados que permitan estimar throughput ni latencia; conviene validar en el hardware objetivo antes de desplegar.
- **Uso responsable:** el carácter "uncensored" exige políticas de uso claras y supervisión humana en aplicaciones expuestas a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Equipo Qwen: https://huggingface.co/Qwen
- huihui-ai: https://huggingface.co/huihui-ai
- divinetribe: https://huggingface.co/divinetribe
- Paper de abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- GitHub del autor: https://github.com/nicedreamzapp
- AirGap AI: https://nicedreamzwholesale.com/airgap/
