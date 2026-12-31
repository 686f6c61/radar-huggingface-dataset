# harness-hub/Qwen3.8-Flash-Next-pi-adapted

## Resumen

`harness-hub/Qwen3.8-Flash-Next-pi-adapted` es un adaptador LoRA (formato PEFT) entrenado sobre el modelo multimodal `Qwen/Qwen3.8-Flash-Next` para funcionar como cerebro del agente de programación pi (de Earendil Works). El adaptador es único para los tres niveles de esfuerzo de razonamiento del modelo base (`low`, `medium` y `xhigh`) y se obtuvo mediante aprendizaje por refuerzo con TRL (GRPO y async-GRPO), aplicando una penalización de longitud escalada según el nivel de esfuerzo.

El problema que aborda es el coste en tokens y llamadas a herramientas de los agentes de código: en las evaluaciones publicadas bajo pi, el adaptador reduce un 20-30% los tokens de salida por intento resuelto en Terminal-Bench 2.1 y hasta un 26% en SWE-bench Pro, con menos llamadas a herramientas en los seis ajustes probados. El precio es una pérdida de precisión de 3 a 5 puntos en SWE-bench Pro, dentro del ruido estadístico pero consistente en signo.

Es relevante porque demuestra una receta reproducible de adaptación de un modelo grande (contexto de 256k tokens, pipeline image-text-to-text) a un arnés de agente concreto, con pesos LoRA de apenas 0,1 GB que se sirven sin fusionar en vLLM y que también se distribuyen en GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3.8-Flash-Next; el modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible para el adaptador (repo de 0,1 GB); no disponible para el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (256k), segun la configuracion de evaluacion |
| Tipos de cuantizacion | El adaptador se sirve en LoRA sin fusionar; existe una version GGUF Q8_0 fusionada y un LoRA GGUF en el repo auxiliar |
| Idiomas soportados | No disponible |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango máximo 32 (configurado con `--max-lora-rank 32` en vLLM) que se aplica sobre `Qwen/Qwen3.8-Flash-Next`, un modelo de la familia Qwen con soporte de entrada image-text-to-text y modo de razonamiento con esfuerzo configurable. El modelo base se sirve en BF16 con paralelismo de tensores 2 y paralelismo de expertos, y su plantilla de chat no tiene nivel `high`, solo `low`, `medium` y `xhigh`.

El entrenamiento se realizó con TRL usando GRPO y async-GRPO (etiquetas `grpo`, `async-grpo`, `trl`, `lora`, `agents`, `harbor`, `pi`, `harness-adapter`, `reasoning-effort`) sobre los tres niveles de esfuerzo simultáneamente, con una penalización de longitud escalada a cada esfuerzo. La evaluación se hizo bajo el arnés pi, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada y un límite de 100 pasos de agente, en sandboxes HF con acceso a internet, ejecutando 3 intentos por tarea y comparando base y adaptador emparejados por tarea. El número de tokens de entrenamiento, la composición del dataset y la existencia de RLHF/DPO adicionales no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo thinking controlable por esfuerzo (`low`, `medium`, `xhigh`); las etiquetas think se gestionan mediante el parser `qwen3` de vLLM.
- Resolución de tareas de agente de código en múltiples pasos: edición de ficheros, ejecución de comandos y verificación de tests en sandbox.
- Tool calling / function calling: vLLM con `--enable-auto-tool-choice` y parser `qwen3_coder`.
- Entrada multimodal image-text-to-text (pipeline declarado en la model card).
- Capacidad multilingüe: no disponible (los idiomas del modelo base no se listan).
- Adaptación específica al arnés pi: el mismo adaptador sirve para los tres niveles de esfuerzo, y cada petición puede sobrescribir el esfuerzo mediante `chat_template_kwargs`.
- Reducción de uso de herramientas: menos llamadas y menos tokens de salida por tarea resuelta a cambio de una ligera pérdida de precisión en SWE-bench Pro.

## Casos de uso

- Agente de código local con pi: el caso de uso principal. Se levanta vLLM con `--enable-lora`, se registra el adaptador como módulo `flash-pi` y se apunta `~/.pi/agent/models.json` al endpoint OpenAI-compatible; el adaptador está entrenado específicamente para este arnés.
- Reducción de coste en pipelines de resolución de incidencias: para tareas de terminal y reparación de bugs, el adaptador recorta un 20-30% los tokens de salida y un 13-24% las llamadas a herramientas por intento resuelto, lo que abarata el bucle de agente.
- Automatización de pruebas en CI: el modelo puede ejecutar comandos, leer trazas y proponer parches dentro de un sandbox, usando el nivel `medium` para tareas rutinarias y `xhigh` para fallos difíciles.
- Despliegue en entornos con recursos limitados mediante llama.cpp: el repo GGUF con Q8_0 fusionado y LoRA GGUF permite servir el agente sin GPU de datacenter y sin el stack vLLM.
- Evaluación comparativa de arneses de agente: el adaptador y su receta de GRPO multi-esfuerzo sirven como referencia reproducible para medir el impacto de la penalización de longitud en Terminal-Bench 2.1 y SWE-bench Pro.
- Clasificación y triaje con entrada de imagen y texto: el pipeline image-text-to-text permite adjuntar capturas de errores o diagramas de fallo junto con el log para que el agente oriente la depuración en el siguiente paso.

## Benchmarks y rendimiento

| Benchmark | Esfuerzo | avg@3: base → adaptador | Diferencia [IC 95%] | Tokens de salida por intento resuelto | Llamadas a herramientas por intento resuelto | Tareas (evaluadas / ambos resuelven) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 76,9% → 72,5% | −4,3 [−9,4; +0,4] | 16,4k → 11,4k (0,70×) | 24 → 18 (0,76×) | 85 / 69 |
| Terminal-Bench 2.1 | medium | 70,2% → 70,5% | +0,4 [−5,8; +7,0] | 15,1k → 12,1k (0,80×) | 24 → 21 (0,87×) | 86 / 69 |
| Terminal-Bench 2.1 | xhigh | 74,3% → 75,9% | +1,6 [−3,6; +6,4] | 19,5k → 14,3k (0,73×) | 26 → 20 (0,78×) | 83 / 70 |
| SWE-bench Pro (hard 51) | low | 85,0% → 81,7% | −3,3 [−9,2; +2,0] | 31,7k → 23,4k (0,74×) | 57 → 42 (0,73×) | 51 / 46 |
| SWE-bench Pro (hard 51) | medium | 75,2% → 71,2% | −3,9 [−11,1; +3,3] | 21,8k → 21,3k (0,98×) | 45 → 39 (0,86×) | 51 / 43 |
| SWE-bench Pro (hard 51) | xhigh | 86,0% → 80,7% | −5,3 [−13,3; +2,7] | 38,5k → 29,0k (0,75×) | 64 → 50 (0,79×) | 50 / 46 |

Notas de lectura de los resultados: avg@3 es la media de tasa de resolución sobre 3 ejecuciones en las tareas evaluadas en las 3 para ambos modelos; el intervalo es un bootstrap sobre tareas. La dispersión entre ejecuciones es de unos ±3 puntos en ambos benchmarks, por lo que diferencias de ese orden son ruido. Los tokens de salida incluyen razonamiento.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero la inferencia requiere cargar el modelo base `Qwen/Qwen3.8-Flash-Next` en BF16; los parámetros totales del modelo base no están disponibles en la información, por lo que no se puede dar una cifra exacta de VRAM.
- La configuración de referencia usa `--tensor-parallel-size 2` y `--enable-expert-parallel`, es decir, dos GPUs con capacidad de expert parallelism (perfil de datacenter tipo A100/H100 o superior).
- Visión general recomendada: A100 80 GB u H100 por GPU en configuración de 2 GPUs; no hay datos que confirmen viabilidad en una sola GPU consumer con contexto completo de 262.144 tokens y hasta 64k tokens de salida.
- En consumer GPU solo es razonable a través de la variante GGUF Q8_0 del repo auxiliar, con contexto y cuantización reducidos; no hay cifras de VRAM publicadas para ese caso.
- Opciones de despliegue: vLLM 0.34.0 con transformers 5.22.2 (LoRA sin fusionar, parser de herramientas `qwen3_coder`, parser de razonamiento `qwen3`, `--mamba-cache-mode align`), y llama.cpp con GGUF fusionado y LoRA GGUF.
- Latencia y throughput: no disponibles. Sí se conocen los presupuestos operativos usados en evaluación: 256k tokens de contexto, hasta 64k tokens de salida por llamada y 100 pasos de agente por intento, con 1 h por intento en Terminal-Bench 2.1 y 2 h en SWE-bench Pro (hard 51).

## Comparativa con modelos similares

| Modelo | Rol | Licencia | Contexto | Rendimiento en Terminal-Bench 2.1 / SWE-bench Pro (hard 51) con pi | Uso de tokens por intento resuelto |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | Modelo base multimodal | qwen-community-1.0 | 262.144 tokens en la eval | 76,9% / 85,0% (low), 70,2% / 75,2% (medium), 74,3% / 86,0% (xhigh) | Referencia (16,4k-38,5k tokens) |
| harness-hub/Qwen3.8-Flash-Next-pi-adapted | LoRA sobre el base | qwen-community-1.0 | 262.144 tokens | 72,5% / 81,7% (low), 70,5% / 71,2% (medium), 75,9% / 80,7% (xhigh) | 0,70×-0,98× |
| Alternativas de otros modelos o adaptadores del mismo tamano | — | No disponible | No disponible | No disponible | No disponible |

La única comparación publicada con datos es contra el propio modelo base bajo el mismo arnés y los mismos ajustes; no hay resultados de modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión consistente en SWE-bench Pro (hard 51): −3,3 / −3,9 / −5,3 puntos en `low` / `medium` / `xhigh`. Todos los intervalos al 95% incluyen cero, pero los tres signos son negativos.
- El ahorro de tokens es desigual: en SWE-bench Pro con esfuerzo `medium` el ratio es 0,98×, prácticamente nulo.
- Ruido entre ejecuciones de ±3 puntos en ambos benchmarks; conclusiones de diferencias menores no son fiables.
- El adaptador está entrenado y evaluado para el arnés pi con vLLM en BF16 con LoRA sin fusionar; el comportamiento fuera de ese arnés o con el LoRA fusionado y cuantizado en GGUF no está documentado.
- La plantilla de chat del base no tiene nivel `high`: solo `low`, `medium` y `xhigh`.
- Diferencias de entorno (sandboxes HF con acceso a internet, 100 pasos máximos, presupuestos de tiempo por intento) afectan a los resultados; reproducirlos requiere replicar esa configuración.
- Licencia `qwen-community-1.0` (etiquetada como `other`): revisar el texto enlazado en el repo base antes de uso comercial o redistribución; hay restricciones de la familia Qwen que no se detallan en la información disponible.
- Sesgos, riesgos de alucinación específicos y cobertura de idiomas no están documentados en la información proporcionada.
- Repo recién publicado (creado el 2026-12-29, actualizado el 2026-12-30) con 0 descargas y 3 likes: madurez de producción limitada.
- Los fallos de infraestructura del sandbox se reintentaron hasta 3 veces y los intentos no completados se excluyeron en ambos lados; los timeouts del agente cuentan como fallo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Qwen3.8-Flash-Next-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Versión GGUF del adaptador: https://huggingface.co/harness-hub/Qwen3.8-Flash-Next-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Blog sobre la receta multi-esfuerzo: https://huggingface.co/blog/qwen4-harness-adapters
