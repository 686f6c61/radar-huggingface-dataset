# felixxaxs/smollm2-finetuned-chat-instruct-lora-adapters

## Resumen

Los adaptadores LoRA `felixxaxs/smollm2-finetuned-chat-instruct-lora-adapters` son un ajuste fino experimental del modelo base SmolLM2-135M de HuggingFaceTB, entrenado sobre la configuracion de conversaciones cotidianas del dataset SmolTalk. El autor lo publica como trabajo de curso (CSC413 HW10) y no como un modelo listo para produccion. Se distribuye unicamente como pesos LoRA (`lora_adapters.pt`) que deben cargarse sobre el SmolLM2-135M original.

El modelo base, SmolLM2-135M, es un transformer decoder-only de 135 millones de parametros con licencia Apache 2.0. Este checkpoint no incluye pesos fusionados ni formato GGUF: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta. Su relevancia es didactica: demuestra el flujo completo de ajuste fino con LoRA (rank 32, alpha 64) sobre siete modulos de atencion y MLP.

Dada la escasez de informacion publicada (sin benchmarks, sin pipeline declarado, sin datos de contexto), esta ficha marca explicitamente como "no disponible" todo aquello que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (SmolLM2-135M) |
| Parametros totales | 135M (modelo base); adaptadores LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican adaptadores en `lora_adapters.pt`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (adaptadores LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M es un transformer decoder-only de 135M de parametros. Sobre el se aplica un ajuste LoRA con rango 32 y alpha 64, dirigido a los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Los adaptadores se cargan con la implementacion LoRA del curso CSC413, no con la libreria PEFT estandar, lo que limita la portabilidad.

El entrenamiento consistio en una epoca sobre el split oficial de entrenamiento de la configuracion de conversaciones cotidianas de SmolTalk. La perdida de entropia cruzada en validacion fue de 1,01288 sobre 119 conversaciones. No se documenta el numero total de tokens vistos, la composicion exacta del dataset, ni si hubo RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste sobre SmolTalk.
- Seguimiento de instrucciones basicas de chat, limitado por el tamano del modelo base (135M).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentacion academica: reproducir el flujo de ajuste LoRA sobre un modelo pequeno para estudiar el efecto del rango y los modulos objetivo en la perdida de validacion.
- Prototipado de chatbots minimos: desplegar un asistente conversacional en ingles sobre hardware muy limitado, aceptando la calidad propia de un modelo de 135M.
- Pruebas de integracion de pipelines LoRA: validar la carga de adaptadores `.pt` con implementaciones propias antes de migrar a PEFT.
- Educacion en ajuste fino: usar el checkpoint como ejemplo de entrenamiento de una epoca sobre SmolTalk con perdida documentada.
- Evaluacion de olvido catastrofico: comparar el comportamiento del base frente al ajustado en tareas generales de lenguaje.
- Investigacion de robustez: medir la tasa de alucinacion de un modelo pequeno ajustado en conversaciones cotidianas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de entropia cruzada en validacion de 1,01288 sobre 119 conversaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el base de 135M; los adaptadores LoRA anaden una fraccion minima.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050 y superiores.
- Opciones de despliegue: al publicarse solo adaptadores `.pt`, requiere cargar el base SmolLM2-135M y aplicar los adaptadores con la implementacion CSC413 LoRA; no hay pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smollm2-finetuned-chat-instruct-lora-adapters | 135M (base) | no disponible | Apache 2.0 | Solo adaptadores LoRA |
| SmolLM2-135M | 135M | no disponible | Apache 2.0 | Pesos completos en safetensors |
| SmolLM2-135M-Instruct | 135M | no disponible | Apache 2.0 | Pesos completos, listo para chat |

## Limitaciones y advertencias

- Modelo experimental de trabajo de curso, sin validacion en produccion ni descargas registradas.
- Solo se publican adaptadores LoRA en `.pt`; no hay pesos fusionados ni GGUF, lo que complica el despliegue estandar.
- Requiere la implementacion LoRA del curso CSC413, no la API de PEFT.
- Solo soporta ingles.
- Riesgo elevado de alucinacion por el tamano reducido del modelo base.
- Sin datos de sesgos publicados.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no esta garantizada para ello.
- Contexto maximo no documentado; no asumir ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/felixxaxs/smollm2-finetuned-chat-instruct-lora-adapters
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
