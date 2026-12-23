# BingXingXu/PHub-Qwen3.5-0.8B-Companion-GGUF

## Resumen
PHub-Qwen3.5-0.8B-Companion-GGUF es una version ajustada mediante LoRA del modelo Qwen3.5-0.8B, publicada por el usuario BingXingXu (proyecto PHub) para su uso en una aplicacion Android de acompanamiento conversacional en chino, orientada a respuestas breves durante partidas de videojuegos. El modelo base pertenece a la familia Qwen3.5 de Alibaba/Qwen, con 772.845.888 parametros y licencia Apache 2.0.

El ajuste se realizo mediante dos epocas de LoRA de texto (rango 8, alpha 16) sobre 106 ejemplos (46 pares de LCCC Base, 10 salidas de profesor y 50 ejemplos escritos por asistentes), supervisando unicamente la respuesta final. El adaptador se fusiono en las capas de lenguaje y los pesos se convirtieron a GGUF Q4_K_M con llama.cpp, sin incluir proyector de vision.

Es relevante como ejemplo de ajuste muy ligero y cuantizado para inferencia local en movil, aunque el propio autor lo describe como un piloto pequeno con calidad limitada. El repositorio ocupa 0,5 GB y el archivo principal pesa 547.313.824 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B; ajuste LoRA fusionado en capas de lenguaje) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 772.845.888 parametros. Sobre el se aplico un ajuste LoRA de texto con rango 8 y alpha 16 durante dos epocas, supervisando unicamente la respuesta final de cada ejemplo. El adaptador se fusiono en las capas de lenguaje y los pesos resultantes se convirtieron a GGUF Q4_K_M mediante llama.cpp. No se incluye proyector de vision, por lo que las capacidades multimodales del base no estan disponibles en este artefacto.

El conjunto de entrenamiento consta de 106 ejemplos: 46 pares curados de LCCC Base (Wang et al., 2020), 10 salidas de un modelo profesor y 50 ejemplos redactados por asistentes. El autor lo describe explicitamente como un piloto pequeno. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional en chino, orientada a respuestas cortas de acompanamiento.
- Respuesta a eventos de juego en el contexto de la aplicacion PHub para Android.
- Ejecucion local mediante llama.cpp en formato GGUF Q4_K_M.
- Compatible con endpoints (tag endpoints_compatible).
- No incluye vision ni proyector multimodal.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- El autor recomienda desactivar el modo de pensamiento (etiquetas think) durante el uso.
- Capacidades multilingues limitadas al chino segun los metadatos.

## Casos de uso
- Acompanamiento conversacional en Android: el modelo esta pensado para integrarse en la aplicacion PHub y generar respuestas breves en chino durante sesiones de juego, con ajustes de muestreo recomendados (temperatura 0,4, top-k 20, top-p 0,9, penalizacion de repeticion 1, penalizaciones de presencia y frecuencia 0).
- Respuesta a eventos de partida: el modelo puede generar comentarios cortos ante eventos del juego, usando el diccionario opcional de acompanamiento que proporciona la aplicacion.
- Prototipado de chatbots ligeros en movil: su tamano (0,5 GB en Q4_K_M) permite desplegarlo en dispositivos con recursos limitados mediante llama.cpp.
- Experimentacion con LoRA de bajo rango: sirve como referencia reproducible para ajustes rapidos sobre modelos de menos de 1.000 millones de parametros.
- Evaluacion de cuantizacion Q4_K_M: util para medir el impacto de la cuantizacion en un modelo pequeno de la familia Qwen3.5.
- Base para ajustes posteriores en dominio conversacional chino: puede actuar como punto de partida para ampliar el dataset y repetir el proceso de LoRA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB en Q4_K_M, segun el tamano del archivo (547.313.824 bytes) y el overhead de contexto.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada, y tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y en dispositivos moviles Android.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y en general cualquier runtime compatible con GGUF; Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PHub-Qwen3.5-0.8B-Companion-GGUF | 772.845.888 | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-0.8B (base) | 772.845.888 | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros ajustes GGUF de Qwen3.5-0.8B | no disponible | no disponible | no disponible | segun autor | Hugging Face |

La comparativa se limita al modelo base, del que este artefacto deriva. No se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias
- El autor advierte de que las respuestas pueden repetir al interlocutor, identificar mal al actor o malinterpretar la emocion.
- No debe usarse para informacion precisa del estado del juego ni para consejos criticos para la seguridad.
- Es un piloto pequeno: 106 ejemplos de entrenamiento, lo que limita la generalizacion.
- Solo soporta chino segun los metadatos; no hay evidencia de capacidades multilingues.
- No incluye vision ni proyector multimodal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de LCCC tienen sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El autor recomienda desactivar el modo de pensamiento (etiquetas think); su activacion puede degradar la calidad de las respuestas cortas.

## Enlaces
- Hugging Face: https://huggingface.co/BingXingXu/PHub-Qwen3.5-0.8B-Companion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset LCCC Base: https://huggingface.co/datasets/thu-coai/lccc
- Referencia LCCC (Wang et al., 2020): no disponible como enlace directo en la informacion proporcionada.
