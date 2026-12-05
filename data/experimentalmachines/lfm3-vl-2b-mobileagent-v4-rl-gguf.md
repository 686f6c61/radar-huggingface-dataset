# experimentalmachines/LFM3-VL-2B-MobileAgent-v4-RL-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-v4-RL-GGUF es una compilacion en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO, un fine-tune de LiquidAI/LFM3-VL-2B orientado a la actuacion como agente sobre interfaces graficas de telefonia movil (GUI agent para Android). El modelo parte de la familia LFM3-VL de Liquid AI, de arquitectura vision-lenguaje con aproximadamente 1.730 millones de parametros, y ha sido ajustado mediante demostraciones grabadas y aprendizaje por refuerzo (GRPO) para predecir la siguiente accion a partir de una captura de pantalla.

Resuelve el problema de automatizar interacciones con aplicaciones moviles a partir de instrucciones en lenguaje natural: el modelo recibe una captura de pantalla y un objetivo en ingles, y emite una accion estructurada (toque, deslizamiento, entrada de texto, etc.) que un controlador externo ejecuta sobre el dispositivo. Es relevante porque demuestra que un modelo de 2B puede operar como agente visual en un telefono, un escenario donde el coste de inferencia y el consumo energetico son criticos.

El autor lo marca explicitamente como modelo de desarrollo, conservado unicamente para reproducir resultados y no recomendado para uso general; la version recomendada es experimentalmachines/LFM3-VL-2B-MobileAgent. Los pesos se distribuyen en GGUF Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector visual, con una ventana de contexto de 8192 tokens en la configuracion de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer) basada en LiquidAI/LFM3-VL-2B; fine-tune con GRPO |
| Parametros totales | 1.728.801.600 (segun safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo de lenguaje) y Q8_0 (proyector visual) |
| Idiomas soportados | Ingles (objetivos en ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | GGUF (`LFM3-VL-2B-MobileAgent-Dev-GRPO-Q4_K_M.gguf`, `mmproj-LFM3-VL-2B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje de la familia LFM3 de Liquid AI. La torre de vision no fue modificada durante el ajuste: el proyector visual (`mmproj-LFM3-VL-2B-Q8_0.gguf`) es identico al del modelo base. El ajuste se aplico sobre el modelo de lenguaje, partiendo de experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO, que a su vez se entreno sobre demostraciones grabadas de interaccion con telefonos moviles y posteriormente se optimizo con GRPO (Group Relative Policy Optimization).

El entrenamiento se realizo exclusivamente sobre demostraciones grabadas; el modelo nunca interactuo con un telefono real durante el entrenamiento. La tarea consiste en, dado un objetivo en ingles y una captura de pantalla por paso, predecir la siguiente accion. El historial de texto se limita a 8 pasos, sin memoria mas alla de esa ventana. La conversion a GGUF se realizo con llama.cpp (commit `cd959bae9`), mediante `convert_hf_to_gguf.py` a F16 y posterior cuantizacion Q4_K_M. La configuracion de servicio de referencia usa `--image-max-tokens 1024`, `--reasoning-format deepseek` y `-ngl 99`.

## Capacidades

- Comprension de capturas de pantalla de interfaces moviles (image-text-to-text).
- Prediccion de acciones estructuradas sobre la GUI: toques, deslizamientos, entradas de texto y similares.
- Razonamiento de varios pasos limitado a un historial de 8 pasos de texto.
- Seguimiento de objetivos en lenguaje natural (en ingles).
- Formato conversacional compatible con endpoints.
- No se documenta soporte de tool calling ni function calling generico.
- No se documenta soporte multilingue: solo ingles.
- No se documentan capacidades de audio ni thinking mode explicito mas alla del formato de razonamiento `deepseek` usado en el servicio.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones a partir de capturas para validar flujos de UI en pipelines de QA, al ser un modelo de 2B desplegable en local.
- Reproduccion de resultados de investigacion: al ser un modelo de desarrollo, sirve para replicar las evaluaciones del proyecto con los mismos ficheros GGUF y la misma configuracion de llama.cpp.
- Prototipado de agentes GUI en dispositivos con recursos limitados: su tamano (repo de 1,3 GB en Q4_K_M) permite ejecucion en hardware modesto para experimentacion.
- Generacion de datos sinteticos de interaccion: puede producir trazas de acciones sobre capturas para aumentar datasets de entrenamiento de agentes moviles, siempre con supervision.
- Investigacion en aprendizaje por refuerzo para agentes visuales: sirve como punto de partida para estudiar el efecto de GRPO en tareas de GUI.
- Asistencia a usuarios en tareas repetitivas de navegacion movil en entornos controlados y con cuentas de prueba, nunca con cuentas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del proyecto (docs/results.md) sin incluir cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el modelo de lenguaje en Q4_K_M ocupa aproximadamente 1 GB y el proyector visual Q8_0 unos cientos de MB; en total cabe holgadamente en GPUs consumer con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--mmproj` para el proyector visual; compatible con endpoints. No se documenta soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4-RL-GGUF | 1,73 B | 8192 tokens | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | 1,73 B | no disponible | LFM Open License v1.0 | Hugging Face |
| experimentalmachines/LFM3-VL-2B-MobileAgent (recomendado) | 1,73 B | no disponible | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo marca como no recomendado y conservado solo para reproducir resultados; debe usarse la version LFM3-VL-2B-MobileAgent.
- Riesgo de seguridad: no debe dejarse actuar de forma desatendida sobre un telefono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en ingles y una captura de pantalla por paso.
- Memoria limitada a un historial de texto de 8 pasos; no mantiene contexto mas alla de esa ventana.
- Entrenado solo con demostraciones grabadas; nunca interactuo con un telefono real, lo que puede provocar fallos en estados de UI no vistos.
- Riesgo de alucinacion de acciones o elementos de interfaz inexistentes en la captura.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial antes de desplegar.
- No se documentan sesgos especificos, pero al entrenarse sobre demostraciones grabadas puede heredar sesgos de los datos de origen.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4-RL-GGUF
- Modelo base (GRPO): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO
- Version recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF de Liquid AI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
