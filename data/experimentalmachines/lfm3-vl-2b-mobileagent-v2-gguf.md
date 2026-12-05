# experimentalmachines/LFM3-VL-2B-MobileAgent-v2-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v2-GGUF es una build en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource, un fine-tune de LiquidAI/LFM3-VL-2B orientado a la automatizacion de interfaces moviles Android. El modelo recibe capturas de pantalla junto con un objetivo en lenguaje natural y genera acciones de GUI (toques, deslizamientos, entrada de texto) para completar tareas en un telefono. Lo publica el proyecto ExperimentalMachines y esta pensado para ejecutarse en llama.cpp, incluyendo despliegues en dispositivos moviles.

El modelo parte de la familia LFM3-VL de Liquid AI, una arquitectura vision-lenguaje de aproximadamente 1.730 millones de parametros. Esta variante concreta es un modelo de desarrollo conservado para reproducir resultados, y el propio autor recomienda no usarlo en produccion, sino la version LFM3-VL-2B-MobileAgent. La build GGUF incluye el modelo de lenguaje cuantizado a Q4_K_M y un proyector visual Q8_0 sin modificar respecto al modelo base, ya que el fine-tune no toco la torre de vision.

Es relevante ahora porque demuestra que un agente de GUI movil de 2B puede servirse en llama.cpp con cuantizacion de 4 bits y una ventana de 8192 tokens, abriendo la puerta a agentes de telefono que corren localmente. No obstante, su estado experimental y su limitacion a objetivos en ingles y a un historial de 8 pasos acotan mucho su uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer) basada en LiquidAI/LFM3-VL-2B; incluye torre de vision y proyector multimodal |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio indicada (-c 8192) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector visual (mmproj) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | GGUF (LFM3-VL-2B-MobileAgent-Dev-MultiSource-Q4_K_M.gguf y mmproj-LFM3-VL-2B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de la familia LFM3-VL de Liquid AI, con aproximadamente 1,73B de parametros en total. La arquitectura combina un modelo de lenguaje con una torre de vision y un proyector multimodal que alinea las representaciones visuales con el espacio del lenguaje. El fine-tune se aplico sobre el modelo de lenguaje, mientras que el proyector visual (mmproj) se mantiene identico al de LiquidAI/LFM3-VL-2B-GGUF, lo que indica que la torre de vision no se entreno en esta variante.

El entrenamiento se realizo exclusivamente sobre demostraciones grabadas de interacciones con telefonos Android; el modelo nunca interactuo con un dispositivo real durante el entrenamiento. El dataset se denomina MultiSource y combina varias fuentes de datos, segun el nombre del modelo base. La build GGUF se genero con llama.cpp (commit cd959bae9) mediante convert_hf_to_gguf.py a F16 y posterior cuantizacion Q4_K_M con llama-quantize. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de capturas de pantalla de Android y generacion de acciones de GUI (toques, deslizamientos, entrada de texto).
- Ejecucion de tareas guiadas por un objetivo en lenguaje natural (en ingles), una captura por paso.
- Razonamiento multimodal imagen-texto en un unico paso, sin memoria mas alla de un historial de texto de 8 pasos.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: limitado a los 8 pasos de historial textual indicados.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: agente de GUI movil, entrada de imagen (screenshot), formato de razonamiento deepseek en llama-server (--reasoning-format deepseek).
- Sin soporte de audio ni de vision mas alla de capturas de pantalla.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el modelo puede recibir una captura de pantalla y un objetivo en ingles (por ejemplo, abrir ajustes y activar el modo avion) y generar la secuencia de toques y deslizamientos necesaria. Es adecuado por su entrenamiento especifico en capturas de Android.
- Pruebas de regresion de interfaces moviles: integrado en un pipeline de CI que lanza un emulador Android, captura pantallas y verifica que el agente completa flujos de navegacion basicos, gracias a su formato GGUF y su ejecucion en llama.cpp.
- Prototipado de asistentes de accesibilidad: el modelo puede traducir una instruccion verbal en ingles a acciones sobre la pantalla para usuarios con dificultades motoras, aunque su estado de desarrollo exige supervision humana.
- Investigacion en agentes de GUI: sirve como linea base reproducible para comparar tecnicas de agentes moviles, ya que el autor publica harness de evaluacion y resultados en su repositorio.
- Despliegue en dispositivo movil: al estar cuantizado a Q4_K_M y pesar aproximadamente 1,3 GB en el repositorio, puede ejecutarse en telefonos de gama alta con llama.cpp para experimentos de agente local sin conexion.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias de acciones sobre capturas para aumentar datasets de entrenamiento de agentes, siempre que se valide la calidad de las salidas.
- Demos educativas de vision-lenguaje: su tamano reducido y su formato GGUF permiten montar demostraciones de image-text-to-text en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (docs/results.md) para consultar los resultados de evaluacion, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje Q4_K_M ocupa aproximadamente 1,0-1,1 GB y el proyector visual Q8_0 unos 0,2-0,3 GB; en total, alrededor de 1,5 GB de memoria, mas el espacio para el contexto de 8192 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior permite cargar todas las capas en GPU (-ngl 99). Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM; tambien en telefonos de gama alta mediante llama.cpp.
- Opciones de despliegue: llama.cpp con llama-server (configuracion de referencia: -c 8192 --image-max-tokens 1024 --reasoning-format deepseek -np 1 -ngl 99), y por extension cualquier frontend compatible con GGUF (llama.cpp, Ollama si acepta el mmproj). vLLM y TGI no estan indicados en la informacion disponible para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v2-GGUF (este) | 1,73B | 8192 | GGUF | LFM Open License v1.0 | Fine-tune para agente de GUI Android; modelo de desarrollo |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | safetensors / GGUF | LFM Open License v1.0 | Modelo base vision-lenguaje; sin fine-tune para agentes moviles |
| experimentalmachines/LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | LFM Open License v1.0 | Version recomendada por el autor frente a este modelo de desarrollo |
| experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource | 1,73B | no disponible | safetensors | LFM Open License v1.0 | Modelo base del que deriva esta build GGUF |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducir resultados y recomienda explicitamente no usarlo; la version recomendada es LFM3-VL-2B-MobileAgent.
- Modelo de investigacion: no debe dejarse actuar sin supervision en un telefono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles y una unica captura por paso.
- Sin memoria mas alla de un historial de texto de 8 pasos, lo que limita tareas largas o con muchos pasos.
- Entrenado unicamente con demostraciones grabadas; nunca interactuo con un telefono real durante el entrenamiento, lo que puede provocar un comportamiento deficiente ante estados de pantalla no vistos.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la generacion de acciones incorrectas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia LFM Open License v1.0: conviene revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones.
- El proyector visual no se reentreno, por lo que la calidad de percepcion visual queda limitada por el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v2-GGUF
- Modelo base del fine-tune: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource
- Version recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo base de Liquid AI en GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Modelo base de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados de evaluacion: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
