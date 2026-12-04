# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-OwnHistory-GGUF es una compilacion en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuacion de agentes sobre interfaces graficas de movil (GUI agents). El modelo parte de la familia LFM3-VL de Liquid AI, un modelo vision-lenguaje de aproximadamente 1.730 millones de parametros en safetensors, y lo especializa para interpretar capturas de pantalla de Android y decidir la siguiente accion en un flujo de automatizacion.

La relevancia de esta ficha concreta es acotada: se trata de un modelo de desarrollo (Dev) que el propio autor mantiene unicamente para reproducir resultados y que recomienda no usar en produccion, redirigiendo a la version principal LFM3-VL-2B-MobileAgent. El repositorio incluye dos ficheros: el modelo de lenguaje cuantizado a 4 bits (Q4_K_M) y el proyector de vision en Q8_0, heredado sin cambios del modelo base de Liquid AI, ya que el ajuste fino no modifico la torre de vision.

El contexto de uso es la inferencia local con llama.cpp sobre dispositivos moviles o equipos de bajos recursos, con una ventana de 8192 tokens, hasta 1024 tokens por imagen y un historial de texto limitado a 8 pasos. El modelo solo admite objetivos en ingles y una captura de pantalla por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LFM3-VL-2B) con torre de vision congelada y proyector multimodal |
| Parametros totales | 1.728.801.600 (aprox. 1,73 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio documentada); maximo 1024 tokens por imagen |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector de vision (mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y proyector de vision) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del base LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje de ~1,73 mil millones de parametros. La torre de vision y el proyector multimodal no se modificaron durante el ajuste fino: el repositorio reutiliza el mmproj-LFM3-VL-2B-Q8_0.gguf original de LiquidAI/LFM3-VL-2B-GGUF. El ajuste se aplico exclusivamente sobre la parte de lenguaje, entrenada a partir de demostraciones grabadas de interaccion con telefonos Android (el autor indica que el modelo nunca interactuo con un telefono real durante el entrenamiento).

El proceso de cuantizacion se realizo con llama.cpp en el commit cd959bae9, mediante convert_hf_to_gguf.py a F16 y posteriormente llama-quantize a Q4_K_M. El autor afirma que el mismo procedimiento reproduce el GGUF de la version principal byte a byte. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto e interpretacion de imagenes (image-text-to-text) para razonamiento sobre capturas de pantalla.
- Actuacion como agente GUI sobre Android: a partir de una captura decide la siguiente accion en el flujo de automatizacion.
- Procesamiento de historial de texto de hasta 8 pasos para mantener coherencia multi-turno en la tarea.
- Soporte de modo de razonamiento mediante formato deepseek (flag --reasoning-format deepseek en llama-server).
- Comprension de objetivos en ingles.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Reproduccion de experimentos: el proposito declarado del repositorio es servir como artefacto reproducible de las evaluaciones del autor; se usaria para volver a ejecutar los benchmarks publicados con exactamente los mismos ficheros.
- Investigacion en agentes GUI moviles: sirve como punto de partida para estudiar el comportamiento de un agente vision-lenguaje de 2B sobre capturas de Android en entornos controlados.
- Pruebas de inferencia local en llama.cpp: permite validar pipelines de llama-server con soporte multimodal (modelo + mmproj) en hardware modesto.
- Comparativa de cuantizaciones: util para medir el impacto de Q4_K_M frente a precisiones mayores en tareas de comprension de pantalla.
- Desarrollo de harnesses de evaluacion: al ser un modelo de desarrollo con resultados documentados, encaja en la construccion de arneses de benchmark para agentes moviles.
- Docencia y divulgacion: ejemplo de ajuste fino de un modelo vision-lenguaje pequeno para una tarea concreta, con trazabilidad completa de datos y procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la documentacion del proyecto (docs/results.md) para consultar los resultados con su fuente, pero no se incluyen cifras en la model card de este repositorio.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,3 GB; con Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector de vision, la inferencia cabe holgadamente en GPUs de 4-6 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en equipos con GPU integrada o incluso CPU por el tamano reducido.
- Despliegue recomendado: llama.cpp mediante llama-server, con los flags documentados por el autor (-c 8192, --image-max-tokens 1024, --reasoning-format deepseek, -np 1, -ngl 99).
- Despliegue alternativo: cualquier runtime compatible con GGUF y proyector multimodal (por ejemplo, Ollama si admite mmproj).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Orientado a ejecucion en movil: las etiquetas del repositorio (android, mobile-agent) y el tamano sugieren despliegue en dispositivo; el autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-OwnHistory-GGUF (este) | ~1,73 B | 8192 | en | LFM Open License v1.0 | GGUF | Modelo de desarrollo, no recomendado para uso real |
| LiquidAI/LFM3-VL-2B | ~1,73 B | no disponible | no disponible | LFM Open License v1.0 | safetensors / GGUF | Modelo base generalista vision-lenguaje |
| experimentalmachines/LFM3-VL-2B-MobileAgent | ~1,73 B | no disponible | en (presumible) | LFM Open License v1.0 | no disponible | Version principal recomendada por el autor |

La comparacion con alternativas de otros fabricantes (por ejemplo, modelos vision-lenguaje de 2B de otras familias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo mantiene solo para reproducibilidad y recomienda explicitamente no usarlo; la version principal es LFM3-VL-2B-MobileAgent.
- Riesgo en entornos reales: no debe dejarse actuar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo ingles: los objetivos deben formularse en ingles.
- Una captura por paso y memoria limitada al historial de texto de 8 pasos.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede provocar un comportamiento deficiente ante estados de interfaz no vistos.
- Riesgo de alucinacion en la interpretacion de capturas y en la eleccion de acciones, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia LFM Open License v1.0: es necesario revisar los terminos para uso comercial, ya que no es una licencia permisiva estandar (MIT/Apache) y se hereda del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory-GGUF
- Modelo base del ajuste fino: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-OwnHistory
- Version principal recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
