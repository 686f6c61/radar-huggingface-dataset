# harness-hub/Qwen3.8-27B-opencode-adapted-GGUF

## Resumen

Qwen3.8-27B-opencode-adapted-GGUF es la distribución en formato GGUF del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted`, entrenado mediante aprendizaje por refuerzo dentro del arnés de evaluación OpenCode sobre el modelo base Qwen/Qwen3.8-27B. El adaptador está pensado para agentes de programación autónomos que operan sobre terminal y repositorios de código, y esta versión concreta lo empaqueta en F16 (unos 319 MB) para poder cargarse sobre los pesos GGUF del modelo base en llama.cpp mediante `--lora`.

La propuesta de valor es doble: mejora la precisión en tareas de ingeniería de software agéntica y, sobre todo, reduce drásticamente el coste por tarea. Según la model card, en SWE-bench Pro (hard 51) pasa del 35,3 % al 51,0 % (+15,7 puntos) y en Terminal-Bench 2.1 del 46,4 % al 52,4 % (+6,0 puntos), mientras consume aproximadamente una cuarta parte de los turnos del base en SWE-bench Pro y la mitad en Terminal-Bench 2.1. Además, con el modo de razonamiento desactivado iguala la precisión del base con esfuerzo `xhigh` generando entre 6 y 8 veces menos tokens, lo que resulta determinante en inferencia local.

Es relevante ahora porque permite desplegar un agente de código competitivo en hardware propio con llama.cpp y conectarlo a OpenCode vía API compatible con OpenAI, sin depender de un proveedor en la nube. Conviene tener en cuenta que el repositorio pesa solo 0,3 GB porque contiene únicamente el adaptador, no los pesos completos del modelo base, y que las métricas publicadas proceden de la evaluación en BF16 con vLLM, no de esta conversión GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8-27B; el repositorio contiene solo los pesos del adaptador |
| Parametros totales | 159.383.552 en el artefacto safetensors del repo (adaptador); el modelo base Qwen3.8-27B no se incluye |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue (`-c 65536`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Adaptador en F16; base recomendado en Q8_0 (por defecto) o Q4_K_M (menor, mayor deriva) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA F16 de ~319 MB); base en GGUF |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA convertido a GGUF con `convert_lora_to_gguf.py` de llama.cpp en precisión F16. Se aplica sobre los pesos del modelo base Qwen3.8-27B, que debe descargarse por separado (por ejemplo, `ggml-org/Qwen3.8-27B-GGUF`). El adaptador se entrenó sobre los pesos BF16 del base, de ahí la recomendación de usar cuantizaciones altas del base (Q8_0 como opción por defecto) para minimizar la deriva respecto a la distribución vista en entrenamiento.

El entrenamiento se realizó con aprendizaje por refuerzo dentro del arnés OpenCode, orientado a tareas agénticas de resolución de incidencias y uso de terminal. La evaluación reportada se hizo sirviendo el adaptador en BF16 con vLLM bajo el arnés OpenCode, con un intento por tarea, un presupuesto de 100 pasos, razonamiento desactivado y temperatura 0,8. El adaptador está entrenado sin modo de razonamiento: activarlo no mejora de forma significativa la precisión y multiplica por aproximadamente 6 los tokens generados. No se dispone de detalles sobre volumen de tokens de entrenamiento ni composición del dataset más allá de lo indicado.

## Capacidades

- Resolución autónoma de incidencias de software en repositorios: localización de fallos en tests y aplicación de parches.
- Operación sobre terminal: ejecución de comandos, lectura de salidas y encadenamiento de pasos dentro de un bucle agéntico.
- Razonamiento multi-paso con tool calling / function calling, integrable mediante API compatible con OpenAI.
- Integración nativa con OpenCode como proveedor local (`@ai-sdk/openai-compatible`).
- Eficiencia en número de turnos: menos interacciones por tarea resuelta que el modelo base.
- Modo de razonamiento (`enable_thinking`) disponible en el base, aunque desaconsejado para este adaptador por coste en tokens sin ganancia de precisión.
- Capacidades de visión y búsqueda web: no evaluadas con este adaptador; las sesiones que leían una imagen o pedían búsqueda web terminaban en ese punto durante la evaluación.

## Casos de uso

- Reparación automática de tests fallidos en CI: el adaptador puede recibir el fallo de `pytest`, inspeccionar el código y proponer un parche, reduciendo turnos frente al base y encajando en un pipeline que abra una pull request con la corrección.
- Agente de terminal para tareas de mantenimiento de repositorios: limpieza de dependencias, actualización de ficheros de configuración o migraciones de API, ejecutando comandos y verificando resultados dentro de un presupuesto de pasos acotado.
- Asistente de desarrollo en local sin conexión: al ejecutarse con llama.cpp sobre GGUF, permite un agente de código en una estación de trabajo sin enviar código propietario a servicios externos.
- Triaje de incidencias en un servidor de issues: dado un informe de error y el repositorio, el modelo reproduce el fallo, localiza el fichero afectado y redacta un diagnóstico con el parche propuesto.
- Automatización de tareas de refactorización acotadas: renombrados, extracción de funciones o sustitución de patrones obsoletos, con verificación mediante la suite de tests del proyecto.
- Evaluación comparativa de agentes en investigación: servir el adaptador con `llama serve` y medir tasas de resolución y consumo de tokens frente al base en arneses como SWE-bench o Terminal-Bench, con la ventaja de que el coste por intento es bajo en hardware propio.

## Benchmarks y rendimiento

Los datos proceden de la model card y corresponden al adaptador en BF16 servido con vLLM bajo OpenCode (un intento por tarea, 100 pasos, razonamiento desactivado, temperatura 0,8). No se ha reevaluado esta conversión GGUF con llama.cpp.

| Benchmark | Base Qwen3.8-27B | Con adaptador | Delta |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % | +15,7 puntos (11 tareas nuevas resueltas, 3 perdidas) |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % | +6,0 puntos (+13,6 en tareas no usadas para seleccionar el checkpoint, p = 0,035) |

Adicionalmente, con razonamiento desactivado el adaptador iguala la precisión del base con esfuerzo `xhigh` generando entre 6 y 8 veces menos tokens por tarea, y consume aproximadamente un cuarto de los turnos del base en SWE-bench Pro y la mitad en Terminal-Bench 2.1 en las tareas que ambos resuelven.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Qwen3.8-27B y de su cuantización. El adaptador en sí ocupa unos 319 MB adicionales.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; con base en Q4_K_M podría ser viable en GPUs de consumo de gama alta, pero no hay datos publicados.
- Despliegue: llama.cpp (`llama serve` con `--lora`), con contexto de 65.536 tokens en el ejemplo; cliente OpenCode mediante API compatible con OpenAI.
- Latencia y throughput: no disponibles; la model card solo indica la reducción de tokens generados (6-8× menos con razonamiento desactivado) como proxy de mejora en tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-GGUF (este) | Adaptador sobre base de 27B | 65.536 en ejemplo | Apache 2.0 | GGUF (LoRA) | +15,7 pts en SWE-bench Pro hard 51 y +6,0 en Terminal-Bench 2.1 frente al base |
| Qwen3.8-27B (base) | 27B | no disponible | no disponible | safetensors, GGUF | 35,3 % en SWE-bench Pro hard 51 y 46,4 % en Terminal-Bench 2.1 bajo el mismo arnés |
| Otros adaptadores agénticos de código | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- No reevaluado en GGUF: las métricas publicadas provienen de vLLM en BF16; una base cuantizada altera los resultados y esta conversión no se ha validado con llama.cpp.
- Razonamiento desactivado: el adaptador se entrenó sin thinking; activarlo no mejora de forma significativa la precisión y multiplica por ~6 los tokens.
- Visión y búsqueda web no evaluadas: las sesiones de OpenCode que leían imágenes o solicitaban búsqueda web terminaban en ese punto durante la evaluación.
- El repositorio no contiene los pesos completos del modelo base; es imprescindible descargar Qwen3.8-27B en GGUF aparte.
- Deriva por cuantización: Q4_K_M se aleja más del comportamiento aprendido que Q8_0.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base.
- Idiomas soportados: no disponibles; la evaluación se realizó solo con texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B antes de producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del base: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenCode: https://opencode.ai
