# Anon170/LFM3-1.7B-RP

## Resumen

LFM3-1.7B-RP es un ajuste fino (fine-tune) del modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por el usuario Anon170 y publicado en Hugging Face. Se trata de un modelo especializado en roleplay y chat de personajes en inglés, construido mediante la fusión de un adaptador LoRA de rango 16 sobre el modelo base. No es un asistente instructivo general, sino una herramienta orientada a la interpretación de personajes y conversaciones narrativas multi-turno.

El modelo conserva la arquitectura LFM3 (Liquid Foundation Model 3) del modelo base, con 1.728.801.536 parámetros totales y un tamaño de repositorio de 3,5 GB. La característica más destacable es su ventana de contexto: la arquitectura soporta hasta 262.144 tokens, y el autor reporta estabilidad en el seguimiento de personaje y estado de la escena hasta aproximadamente 251.000 tokens en pruebas multi-turno.

El modelo es relevante en el nicho de modelos pequeños para roleplay ejecutables en local, ya que combina un tamaño reducido (1,7B) con un contexto extremadamente largo y un ajuste específico sobre datos de conversaciones de rol. Se distribuye con licencia lfm1.0 (marcada como "other" en la model card) y está disponible únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid Foundation Model 3), transformer con implementación propia `Lfm3ForCausalLM` |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 262.144 tokens (arquitectura); punto óptimo práctico 16k–32k |
| Tipos de cuantizacion | pesos publicados en fp16 safetensors; conversión a GGUF documentada (f16); otras cuantizaciones no documentadas |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors (fp16, 286 tensores) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base, un modelo de la familia LFM3 de Liquid AI. El checkpoint incluye su propia implementación `Lfm3ForCausalLM`, por lo que requiere `trust_remote_code=True` para cargarse con transformers. La arquitectura soporta ventanas de contexto de hasta 262.144 tokens, lo que constituye su rasgo técnico más distintivo frente a modelos de tamaño similar.

El ajuste se realizó mediante supervisión fine-tuning (SFT) con un adaptador LoRA de rango 16 y alpha 16, aplicado a todas las capas lineales, durante 1 época. El conjunto de datos fue `huggkurz/qwen35-rp-sft-packed`, con aproximadamente 9.168 conversaciones de roleplay y una partición de validación fija de 96 filas. La longitud máxima de entrenamiento fue de 6.144 tokens. El entrenamiento se ejecutó sobre 2× T4 en modo DDP. No se aplicó RLHF, DPO ni alineamiento de seguridad. El adaptador se fusionó en fp16, que es el formato publicado. Se documenta una limpieza de datos que incluye eliminación de etiquetas de hablante iniciales, normalización de `.*` al inicio de párrafo y descarte de 8 filas malformadas.

## Capacidades

- Generación de texto conversacional orientada a roleplay e interpretación de personajes, en inglés.
- Conversaciones multi-turno con seguimiento de estado de escena y persona estable hasta aproximadamente 251.000 tokens.
- Recuperación de información factual dentro de contexto largo, estable hasta aproximadamente 244.000 tokens.
- Emisión de JSON sintácticamente válido de forma fiable; la adherencia a esquema no es fiable solo con el prompt y requiere decodificación restringida por gramática.
- Emisión del formato nativo de llamada a herramientas `<tool_call><function=...><parameter=...>`, con selección correcta de herramienta en las pruebas del autor.
- Manejo del token literal `{{user}}` en el texto, que se emite tal cual salvo que se sustituya en tiempo de servicio.
- No dispone de conciencia de la fecha actual; es necesario proporcionar fechas en el prompt.

## Casos de uso

- Chat de personajes en local: el modelo está ajustado específicamente sobre conversaciones de rol y puede mantener una persona coherente en sesiones multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento conversacional ejecutadas en hardware de consumo.
- Narrativa interactiva de larga duración: gracias a su contexto de hasta 262.144 tokens, puede sostener una historia con muchos turnos y un estado de escena extenso sin perder el hilo, con un punto óptimo de 16k–32k tokens para velocidad.
- Prototipado de agentes conversacionales con personaje: su capacidad de emitir el formato nativo de tool call permite integrarlo en flujos donde el personaje necesita consultar herramientas, pasando las definiciones en el system prompt.
- Generación de JSON en pipelines: al emitir JSON válido de forma fiable, puede usarse para estructurar respuestas narrativas o metadatos de escena, siempre con decodificación restringida por gramática cuando se exija un esquema concreto.
- Investigación sobre modelos pequeños de roleplay on-device: su tamaño de 1,7B y su licencia permiten experimentar con ajustes posteriores y conversiones a GGUF para estudiar comportamiento en dispositivos.
- Base para fine-tuning adicional: al publicarse los pesos fusionados en fp16 y documentarse el proceso LoRA, sirve como punto de partida para especializaciones posteriores en otros estilos o personajes.
- Despliegue con llama.cpp: la model card documenta la conversión a GGUF y el servicio con `llama-server`, lo que facilita su uso en entornos locales sin GPU dedicada de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para los pesos, más overhead de activaciones y caché KV; el contexto largo incrementa notablemente el consumo de memoria.
- En cuantización de 8 bits o inferior (si se convierte), el modelo podría caber en GPUs de consumo con 6–8 GB, aunque no se documentan cuantizaciones distintas de f16.
- GPU recomendadas: el autor entrenó sobre 2× T4; para inferencia, una RTX 4090 o superior permite fp16 con contexto amplio, mientras que GPUs con 8–12 GB pueden servir para contextos moderados.
- Cabe en GPU de consumo en fp16 con contexto moderado (16k–32k); para contextos cercanos a 262k se requiere memoria considerable para la caché KV.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp mediante `convert_hf_to_gguf.py` y `llama-server` con plantilla BOS, y potencialmente otros runners compatibles con GGUF.
- Parámetros de servicio validados: `max_tokens=448`, `stop=["<|im_end|>"]`, `temperature` 0,5–0,6, `top_p=0,9`, `top_k=50`, `repeat_penalty=1,1`, manteniendo el BOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-RP | 1,73B | 262.144 | Roleplay (LoRA SFT) | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,73B | 262.144 | Modelo base | lfm1.0 | Hugging Face |
| Alternativas de roleplay de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparaciones de rendimiento con otros modelos de roleplay en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: es intencionadamente sin censura y puede generar contenido NSFW, sesgado o inapropiado. No debe usarse en aplicaciones donde la salida sin filtrar sea inaceptable.
- No está pensado para preguntas factuales ni para uso crítico de seguridad; el riesgo de alucinación es alto en ese tipo de tareas.
- Solo soporta inglés; no se documenta capacidad multilingüe.
- La adherencia a esquemas JSON no es fiable solo con el prompt; requiere decodificación restringida por gramática.
- La plantilla ChatML simple no renderiza el parámetro `tools` de OpenAI; las definiciones de herramientas deben pasarse en el system prompt o usar una plantilla con soporte de herramientas.
- No tiene conciencia de la fecha actual; hay que proporcionar fechas explícitamente.
- En contextos extremos (alrededor de 244k tokens o más) puede aparecer una ligera contaminación de estilo o tema, y el rendimiento es más lento.
- La combinación de `temperature=1.0`, `top_p=1.0` y ausencia de penalización por repetición provoca deriva y bucles; `max_tokens=220` trunca una fracción importante de respuestas naturales.
- La licencia lfm1.0 ("other") impone condiciones para uso comercial; es necesario revisar el archivo LICENSE y cumplir con la licencia del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anon170/LFM3-1.7B-RP
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/huggkurz/qwen35-rp-sft-packed
- Archivo de licencia: LICENSE (referenciado en el repositorio del modelo)
- Muestras de salida: samples.md y samples.jsonl (incluidos en el repositorio del modelo)
- Plantillas de chat: chat_template.jinja y chat_template_bos.jinja (incluidas en el repositorio del modelo)
