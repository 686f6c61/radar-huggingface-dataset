# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF es la distribucion en formato GGUF del ajuste fino que el desarrollador independiente experimentalmachines ha realizado sobre el modelo vision-lenguaje LiquidAI/LFM3-VL-2B. El objetivo del modelo es actuar como agente de interfaz grafica (GUI agent) en telefonos Android: recibe una captura de pantalla y un objetivo en lenguaje natural, y emite la siguiente accion a ejecutar sobre la pantalla. El modelo base es un vision-lenguaje de aproximadamente 1.730 millones de parametros (1.728.801.600 segun los pesos en safetensors), con licencia LFM Open License v1.0 heredada de LiquidAI.

Esta publicacion concreta es una version de desarrollo, conservada unicamente para reproducir los resultados de las evaluaciones del autor; la propia model card desaconseja su uso y remite a la version no-Dev del modelo. Se distribuye en dos ficheros GGUF: el modelo de lenguaje cuantizado en Q4_K_M y el proyector visual en Q8_0, este ultimo sin modificar respecto al original de LiquidAI porque el ajuste fino no toco la torre de vision. El repositorio ocupa 1,3 GB y esta pensado para ejecutarse con llama.cpp, incluido en dispositivos moviles.

La relevancia de la ficha es doble: por un lado documenta un caso practico de ajuste fino con DPO sobre un modelo de 2B para control de interfaz movil; por otro, sirve de ejemplo de como empaquetar un modelo multimodal pequeno para inferencia local en telefonos, un nicho donde el contexto de 8.192 tokens y la cuantizacion a 4 bits son determinantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base LFM3-VL-2B de LiquidAI); torre de vision congelada y proyector multimodal |
| Parametros totales | 1.728.801.600 (segun pesos en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de servicio documentada (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector visual (mmproj) |
| Idiomas soportados | Ingles (objetivos en ingles; unico idioma declarado) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B, un vision-lenguaje de LiquidAI con aproximadamente 1.730 millones de parametros. El ajuste fino de experimentalmachines se realizo sobre el modelo completo, pero dejo intacta la torre de vision: el fichero `mmproj-LFM3-VL-2B-Q8_0.gguf` es identico al publicado por LiquidAI. El entrenamiento se hizo exclusivamente sobre demostraciones grabadas de interaccion con telefonos Android; el autor indica explicitamente que el modelo nunca interactuo con un telefono en vivo durante el entrenamiento. El sufijo "DPOStopMistakes" sugiere una fase de optimizacion por preferencias directas (DPO) orientada a reducir errores concretos, aunque la informacion disponible no detalla el dataset ni los hiperparametros de esa fase.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` (F16) seguida de `llama-quantize Q4_K_M`, usando el commit `cd959bae9` de llama.cpp. El autor afirma que el mismo procedimiento reproduce el GGUF de la version principal byte a byte. La configuracion de servicio documentada es `llama-server` con `-c 8192`, `--image-max-tokens 1024`, `--reasoning-format deepseek`, `-np 1` y `-ngl 99`, lo que indica soporte de formato de razonamiento tipo deepseek en el servidor y offload completo a GPU.

## Capacidades

- Generacion de acciones de interfaz a partir de una captura de pantalla y un objetivo en lenguaje natural (image-text-to-text).
- Razonamiento de un solo paso: el modelo observa una captura y emite la siguiente accion, sin planificacion multi-paso autonoma.
- Memoria limitada a un historial de texto de 8 pasos; no mantiene estado mas alla de esa ventana.
- Comprension de capturas de pantalla de Android con hasta 1.024 tokens de imagen por paso.
- Formato de razonamiento compatible con `--reasoning-format deepseek` en llama.cpp.
- No documentado: soporte de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Reproduccion de evaluaciones: el proposito declarado del modelo es reproducir los resultados del benchmark del autor; se usaria cargando los mismos ficheros GGUF y la misma configuracion de `llama-server` documentada.
- Investigacion en agentes GUI moviles: sirve como linea base de 2B parametros para comparar tecnicas de ajuste fino y DPO en tareas de control de pantalla Android.
- Pruebas de inferencia local en telefono: al ocupar 1,3 GB en Q4_K_M y caber en llama.cpp, permite validar latencia y consumo en hardware movil antes de desplegar un modelo mayor.
- Generacion de datos sinteticos de interaccion: el modelo puede producir acciones candidatas sobre capturas para ampliar datasets de entrenamiento de agentes, siempre con revision humana.
- Docencia y demostraciones: ejemplo compacto de pipeline completo (vision encoder congelado, proyector multimodal, LLM cuantizado) para explicar arquitecturas vision-lenguaje.
- Evaluacion de cuantizacion: comparar Q4_K_M frente al modelo en safetensors para medir la perdida de precision en tareas de percepcion de pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del repositorio del proyecto, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para los pesos en Q4_K_M mas el proyector Q8_0; con contexto de 8.192 tokens y cache KV, el consumo real es superior y depende del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para offload completo; el autor usa `-ngl 99` (todas las capas en GPU).
- Cabe en GPU de consumo: si, en tarjetas de gama media y alta (por ejemplo, RTX 3060 en adelante) y en GPUs integradas de telefonos de gama alta mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), y cualquier runtime compatible con GGUF que soporte modelos multimodales; no se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF (este) | 1,73B | 8.192 tokens | Imagen + texto | LFM Open License v1.0 | Desarrollo, no recomendado |
| LFM3-VL-2B-MobileAgent (misma familia) | 1,73B | No disponible | Imagen + texto | LFM Open License v1.0 | Version recomendada por el autor |
| LiquidAI/LFM3-VL-2B (base) | 1,73B | No disponible | Imagen + texto | LFM Open License v1.0 | Modelo base generalista |
| LiquidAI/LFM3-VL-2B-GGUF (base cuantizado) | 1,73B | No disponible | Imagen + texto | LFM Open License v1.0 | Base cuantizada oficial |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducibilidad y recomienda no usarlo; la version valida es LFM3-VL-2B-MobileAgent.
- Riesgo de seguridad: no debe operar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo acepta objetivos en ingles; no se declara soporte de castellano ni de otros idiomas.
- Una sola captura por paso y sin memoria mas alla de los 8 pasos de historial de texto.
- Entrenado solo con demostraciones grabadas, nunca con interaccion en vivo; puede fallar ante estados de pantalla no vistos.
- Riesgo de alucinacion de elementos de interfaz no presentes en la captura; requiere validacion de las acciones antes de ejecutarlas.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- No hay datos publicados de benchmarks ni de latencia que permitan estimar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes-GGUF
- Modelo base del ajuste: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes
- Version recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF oficial de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
