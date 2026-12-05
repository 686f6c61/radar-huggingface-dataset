# experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-dpo2-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v4.3-dpo2-GGUF es una compilación en formato GGUF de un fine-tune de LFM3-VL-2B de LiquidAI, orientada a la actuación como agente de interfaz gráfica en dispositivos Android. El modelo parte de la base experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes y ha sido publicado por el usuario experimentalmachines dentro de un proyecto de investigación sobre agentes móviles que operan a partir de capturas de pantalla. Resuelve el problema de traducir una captura de pantalla más un objetivo en lenguaje natural a una acción concreta sobre la interfaz (toques, deslizamientos, entrada de texto).

El modelo combina un backbone de lenguaje de aproximadamente 1.730 millones de parámetros con un proyector visual (mmproj) que procesa las capturas. La ventana de contexto configurada en las evaluaciones es de 8192 tokens, con un máximo de 1024 tokens por imagen, y el historial de texto se limita a 8 pasos. Está entrenado únicamente con demostraciones grabadas y nunca ha interactuado con un teléfono real durante el entrenamiento.

Es relevante ahora porque ejemplifica la tendencia de modelos pequeños y especializados (2B) para tareas de agente en el borde (edge), ejecutables en llama.cpp con cuantización de 4 bits y un tamaño de repositorio de 1,3 GB. No obstante, el propio autor lo marca explícitamente como modelo de desarrollo, conservado solo para reproducir resultados y no recomendado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + proyector visual), no disponible el detalle exacto |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio en las evaluaciones) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector visual (mmproj) |
| Idiomas soportados | Ingles |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-Q4_K_M.gguf y mmproj-LFM3-VL-2B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de LFM3-VL-2B de LiquidAI, que combina un modelo de lenguaje con una torre de visión y un proyector multimodal. El fine-tune no modificó la torre de visión: el fichero mmproj es idéntico al de LiquidAI/LFM3-VL-2B-GGUF. La conversión a GGUF se realizó con llama.cpp (commit cd959bae9) mediante convert_hf_to_gguf.py a F16 y posterior cuantización Q4_K_M con llama-quantize. El sufijo "dpo2" del nombre original sugiere una etapa de optimización por preferencias directas (DPO), aunque la model card no detalla la composición del dataset ni el número de tokens de entrenamiento. El entrenamiento se basó exclusivamente en demostraciones grabadas de interacción con la interfaz Android.

## Capacidades

- Generación de acciones sobre interfaz móvil a partir de una captura de pantalla y un objetivo en inglés.
- Comprensión de imagen a texto (pipeline image-text-to-text) con una captura por paso.
- Razonamiento multi-paso limitado a un historial de texto de 8 pasos.
- Formato de razonamiento compatible con deepseek (--reasoning-format deepseek en llama-server), lo que implica etiquetas think en la salida.
- Ejecución local en llama.cpp con soporte de aceleración por GPU (ngl 99).
- Interfaz conversacional (tag conversational).
- Compatible con endpoints (endpoints_compatible).
- No se documentan capacidades de tool calling genérico, código, matemáticas avanzadas ni audio.

## Casos de uso

- Investigación en agentes GUI móviles: reproducción de experimentos de control de pantalla Android con capturas de pantalla, usando los ficheros GGUF exactos sobre los que se ejecutaron las evaluaciones del autor.
- Automatización de pruebas de interfaz en emuladores: el modelo puede generar acciones de toque y deslizamiento sobre capturas de un emulador Android para validar flujos de UI en pipelines de CI, sin riesgo sobre dispositivos reales.
- Prototipado de asistentes de accesibilidad: traducir instrucciones en inglés a secuencias de acciones sobre la pantalla para usuarios con movilidad reducida, siempre con supervisión humana.
- Benchmarking de modelos pequeños multimodales: servir como referencia de 2B parámetros para comparar latencia y precisión en tareas de agente visual en el borde.
- Despliegue en hardware limitado: al caber en cuantización Q4_K_M con un repositorio de 1,3 GB, permite experimentar con agentes visuales en portátiles o dispositivos con poca VRAM.
- Generación de datos sintéticos de interacción: usar el modelo para producir trayectorias candidatas sobre capturas y filtrarlas posteriormente para ampliar datasets de entrenamiento de agentes.
- Educación y demostraciones: ilustrar el funcionamiento de un agente multimodal de extremo a extremo en un entorno controlado con llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados del proyecto en el repositorio de GitHub (docs/results.md), pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje en Q4_K_M ocupa aproximadamente 1 GB y el proyector visual en Q8_0 unos pocos cientos de MB; en total, cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o GPU de datacenter (A100, H100) para mayor throughput; también es viable en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de proyector multimodal mediante --mmproj; compatible con endpoints. No se documenta soporte explícito de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4.3-dpo2-GGUF | 1,73 B | 8192 | LFM Open License v1.0 | GGUF en Hugging Face | Modelo de desarrollo, no recomendado por el autor |
| LFM3-VL-2B (LiquidAI) | Aprox. 2 B | No disponible | LFM Open License v1.0 | Pesos originales y GGUF oficial | Base sin fine-tune para agente móvil |
| LFM3-VL-2B-MobileAgent (versión recomendada) | Aprox. 2 B | No disponible | LFM Open License v1.0 | Hugging Face | Versión estable que el autor recomienda en lugar de esta |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducir resultados y recomienda usar LFM3-VL-2B-MobileAgent.
- No debe operar de forma desatendida en un teléfono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en inglés y una captura por paso.
- Sin memoria más allá del historial de texto de 8 pasos.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un teléfono real durante el entrenamiento, lo que puede provocar un comportamiento deficiente ante estados de interfaz no vistos.
- Riesgo de alucinación en la interpretación de capturas y en la selección de acciones.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Idiomas limitados al inglés; no se garantiza un comportamiento correcto con instrucciones en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4.3-dpo2-GGUF
- Modelo base del fine-tune: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes
- Versión recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI (GGUF): https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
