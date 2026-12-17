# DevQuasar/ibm-granite.granite-4.2-8b-RKNN

## Resumen

Conversión del modelo `ibm-granite/granite-4.2-8b` de IBM al formato RKNN3 de Rockchip, realizada por el usuario DevQuasar, para ejecutarse sobre coprocesadores NPU Rockchip RK182x (probado en RK1828). No se trata de un checkpoint genérico en safetensors o GGUF: solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` o `rknn3_llm_cli`) y requiere hardware específico.

El modelo base es un decoder-only denso de 8.000 millones de parámetros con 40 capas, cuantizado en W4A16 (group32) y dividido en dos etapas contiguas para repartirse entre dos tarjetas RK1828. La longitud de contexto compilada es de 32.768 tokens, aunque el modelo base soporta hasta 131.072. Es relevante porque permite desplegar un modelo de razonamiento de 8B en hardware de borde con NPU dedicada, sin GPU, a cambio de perder portabilidad y parte de la fidelidad numérica por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GraniteForCausalLM), 40 capas |
| Parametros totales | 8B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens compilados (el base soporta hasta 131.072) |
| Tipos de cuantizacion | W4A16, normal, group32; KV cache Int4_to_F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | RKNN3 propietario (`_seg0.rknn`/`_seg1.rknn` + `.weight`), embedding FP16 (`.embed.bin`), tokenizer en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 40 capas. Esta conversión no reentrena el modelo: aplica cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) con grupo de 32 y compila los grafos para la NPU RK1828 mediante RKNN3 Toolkit 1.1.0. Las 40 capas se reparten en 2 etapas contiguas (`_seg0` y `_seg1`), una por tarjeta, con la normalización final y la cabeza LM en la última etapa.

El modelo base incorpora modo de razonamiento: la plantilla de chat inicia el turno del asistente con etiquetas think y el modelo emite una cadena de pensamiento antes de la respuesta final. En `rkllm3-server` puede activarse `--reasoning-format deepseek` para separar el razonamiento en `message.reasoning_content`. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat Granite 4.2 (`<|im_start|>` / `<|im_end|>`).
- Modo de razonamiento con cadena de pensamiento explícita (etiquetas think) antes de la respuesta final.
- Razonamiento multi-paso y respuestas estructuradas por el formato de chat.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible; el pipeline es únicamente `text-generation`.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Rockchip: despliegue de un modelo de 8B en hardware embebido RK182x sin GPU, usando `rkllm3-server` con API compatible con OpenAI en local.
- Asistente conversacional local en kioscos o equipos industriales: el modelo gestiona diálogos multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos o documentos de referencia.
- Razonamiento asistido en el dispositivo: gracias al modo de razonamiento con etiquetas think, puede resolver problemas de lógica o matemáticas paso a paso antes de dar la respuesta, con el razonamiento separado en `reasoning_content`.
- Prototipado de agentes en hardware Rockchip: la API compatible con OpenAI permite integrarlo con frameworks cliente estándar que envíen peticiones HTTP a `rkllm3-server`.
- Evaluación de cuantización W4A16 en NPU: útil para medir la degradación de calidad frente al modelo base `granite-4.2-8b` en un entorno de borde.
- Generación de texto en entornos con requisitos de privacidad o sin conectividad: al ejecutarse localmente sobre NPU, los datos no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: dos módulos NPU Rockchip RK182x (probado en RK1828), 8 núcleos NPU por tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`: `librknn3_api`, `rkllm3-server`, `rknn3_llm_cli`).
- Toolkit de compilación: RKNN3 Toolkit 1.1.0.
- Reparto: pipeline de 2 etapas (`--stage-count 2`), una por tarjeta; el archivo `.weight` debe situarse junto a su `.rknn`.
- VRAM/GPU: no aplica; no se ejecuta en GPU ni en llama.cpp, Ollama, vLLM o TGI.
- `rknn3_llm_cli` solo admite modelos de una tarjeta; para el cascade de 2 tarjetas hay que usar `rkllm3-server` o el demo C++ multicard del model-zoo de RKNN3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| DevQuasar/ibm-granite.granite-4.2-8b-RKNN | 8B | 32.768 tokens compilados | RKNN3 / NPU RK182x (2 tarjetas) | No disponible |
| ibm-granite/granite-4.2-8b | 8B | Hasta 131.072 tokens | Safetensors / GPU o CPU | No disponible |
| Alternativas GGUF del mismo base | 8B | Según cuantización | GGUF / llama.cpp, Ollama | No disponible |

La diferencia principal frente al modelo base es el hardware objetivo y el contexto reducido a 32.768 tokens; frente a conversiones GGUF, esta versión no es portable a CPU o GPU y exige el runtime RKNN3.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir ligeramente del modelo original.
- Solo se ejecuta con el runtime RKNN3 de Rockchip; no es un GGUF ni un safetensors genérico.
- El contexto compilado es de 32.768 tokens; un contexto mayor (por ejemplo 49.152) no produjo salida correcta en el runtime cascade.
- En el cascade multicard de `rkllm3-server` con runtime 1.2.0, mantener un prefijo de sistema (`n_keep > 0`) produce salida degenerada; las peticiones con mensaje de sistema explícito no están soportadas en este despliegue.
- Licencia no disponible en la información proporcionada: verificar los términos del modelo base antes de uso comercial.
- Idiomas soportados no disponibles.
- Sesgos y riesgo de alucinación del modelo base: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/ibm-granite.granite-4.2-8b-RKNN
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Sitio del autor: https://devquasar.com
- Repositorio del autor (logo y recursos): https://github.com/csabakecskemeti/devquasar
