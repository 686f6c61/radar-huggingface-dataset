# experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly-GGUF

## Resumen

Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly-GGUF es la distribucion en formato GGUF del modelo experimental Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly, desarrollado por ExperimentalMachines. Se trata de un modelo multimodal de tipo image-text-to-text afinado especificamente para actuar como agente de control de interfaces graficas en Android: recibe capturas de pantalla del telefono junto con un objetivo en lenguaje natural y produce la siguiente accion de interfaz. El modelo parte de la base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 752 millones de parametros (752.393.024 segun los pesos en safetensors), y hereda su licencia Apache-2.0.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es viable ejecutar un agente de GUI movil en hardware modesto gracias a su tamano reducido y a la cuantizacion Q4_K_M. Por otro, el propio autor lo marca explicitamente como modelo de desarrollo conservado unicamente para reproducir resultados, y recomienda en su lugar LFM3-VL-2B-MobileAgent. Es, por tanto, una pieza de interes para investigadores que quieran replicar evaluaciones de agentes moviles, no un modelo para produccion.

El repositorio GGUF incluye dos ficheros: el modelo de lenguaje cuantizado a 4 bits (Q4_K_M) y el proyector de vision en F16 (mmproj), generados con llama.cpp en el commit cd959bae9. El contexto de servicio indicado en la model card es de 8192 tokens, y el entrenamiento se limita a objetivos en ingles, una captura por paso y un historial de texto de 8 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.5-0.8B con proyector de vision) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector de vision) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal construido sobre Qwen3.5-0.8B. La parte de lenguaje conserva la arquitectura del modelo base Qwen, mientras que la entrada visual se procesa mediante un proyector de vision independiente que se distribuye como fichero mmproj en F16. El pipeline declarado es image-text-to-text, de modo que el modelo combina una captura de pantalla con el objetivo textual para generar la siguiente accion sobre la interfaz. El contexto de servicio es de 8192 tokens.

En cuanto al entrenamiento, la model card indica que el modelo se entreno exclusivamente con demostraciones grabadas y que nunca interactuo con un telefono real durante el entrenamiento. El historial de texto se limita a 8 pasos y se emplea una sola captura por paso. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor mantiene un repositorio de proyecto (lfm3-mobile-agent) con los constructores de datos, los arneses de benchmark y todos los resultados con su fuente, que es el lugar adecuado para consultar los detalles metodologicos.

## Capacidades

- Control de interfaz de Android: dado un objetivo en ingles y una captura de pantalla, genera la siguiente accion sobre la GUI.
- Comprension de capturas de pantalla (image-text-to-text) mediante proyector de vision dedicado.
- Razonamiento de corto alcance sobre el estado de la pantalla, limitado a un historial de 8 pasos.
- Generacion de texto conversacional en ingles (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Ejecucion local en llama.cpp mediante llama-server con soporte de mmproj.
- No se documenta soporte de tool calling generico, agentes multi-paso largos, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproduccion de experimentos: cargar el GGUF con el mmproj en llama.cpp para replicar exactamente las evaluaciones publicadas por el autor, ya que estos son los ficheros sobre los que se ejecutaron dichos benchmarks.
- Investigacion en agentes de GUI movil: usar el modelo como linea base ligera para comparar estrategias de percepcion y accion sobre capturas de Android frente a modelos mayores como LFM3-VL-2B-MobileAgent.
- Pruebas de automatizacion de UI en entornos de laboratorio: ejecutar el agente sobre emuladores Android sin cuentas reales para validar flujos de navegacion basicos.
- Docencia y divulgacion: demostrar en un portatil o en una GPU de consumo como un modelo de menos de mil millones de parametros puede interpretar una pantalla y proponer acciones, gracias a la cuantizacion Q4_K_M.
- Desarrollo de arneses de evaluacion: integrar el modelo en pipelines que midan la tasa de acierto de acciones predichas frente a demostraciones grabadas, con el historial de 8 pasos como unidad de contexto.
- Despliegue de bajo coste en prototipos: servir el modelo con llama-server en `-c 8192` para experimentar con interfaces conversacionales que reciban imagenes de pantalla en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del proyecto (docs/results.md) para consultar los resultados con su fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0.7 GB; con cuantizacion Q4_K_M del modelo de lenguaje y proyector F16, la inferencia cabe holgadamente en menos de 2 GB de memoria, aunque la cifra exacta no esta disponible.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM es suficiente por tamano; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano del repositorio (0.7 GB) y la cuantizacion a 4 bits; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` y `-c 8192`, segun el ejemplo de la model card. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly-GGUF | 752.393.024 | 8192 tokens | Apache-2.0 | Modelo de desarrollo, no recomendado | Version GGUF para llama.cpp |
| LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | Recomendado por el autor | Alternativa sugerida en la model card |
| Qwen/Qwen3.5-0.8B | 0.8B (aprox.) | no disponible | Apache-2.0 | Modelo base generalista | Sin afinado para control de GUI movil |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducir resultados y no lo recomienda para uso real; sugiere LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de seguridad: no debe dejarse actuar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo objetivos en ingles; no se documenta soporte multilingue.
- Una unica captura por paso y memoria limitada al historial de texto de 8 pasos.
- Entrenado solo con demostraciones grabadas, nunca con interaccion en un telefono real, lo que puede provocar un comportamiento divergente ante estados de pantalla no vistos.
- Riesgo de alucinacion en la prediccion de acciones no presente en la informacion disponible de forma explicita, pero inherente a un modelo de este tamano y a la tarea.
- Licencia Apache-2.0 heredada de Qwen/Qwen3.5-0.8B, lo que permite uso comercial segun los terminos de dicha licencia, aunque el estado de desarrollo del modelo desaconseja su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo base (no GGUF): https://huggingface.co/experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly
- Alternativa recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
