# naazimsnh02/ministral3-8b-tamil-tn-lora

## Resumen

Ministral 3 8B Tamil TN es un adaptador LoRA sobre el modelo instructivo `mistralai/Ministral-3-8B-Instruct-2512-BF16` de Mistral AI, desarrollado por el usuario naazimsnh02 para una tarea muy concreta: la normalización de texto en tamil de cara a su uso en motores de síntesis de voz (TTS). El adaptador convierte cifras escritas (importes, porcentajes, fechas, horas, ordinales, años, unidades, rangos, números de teléfono o de tren, fracciones, marcadores deportivos y códigos como T20) en palabras en tamil hablado, siguiendo un estilo editorial unificado, sin alterar el resto de la frase.

El modelo se presentó a la competición White Circle Halo, en la pista `ft-mistral`, y su relevancia radica en el salto de calidad que consigue frente al modelo base en esta tarea específica: pasa del 11,9 % al 93,2 % de coincidencia exacta con el estilo en un conjunto de test congelado de texto real, manteniendo prácticamente intacta la capacidad general del modelo (GSM8K baja solo del 92,0 % al 91,7 %). El repositorio ocupa 0,6 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

La arquitectura subyacente es la del Ministral 3 8B Instruct, un transformer denso de 8.000 millones de parámetros con capacidades multimodales (el código de ejemplo usa `AutoModelForImageTextToText`), sobre el que se aplica un LoRA de rango 32 y alpha 64 en las proyecciones de atención y MLP. El adaptador está pensado para fusionarse con el modelo base antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral 3 8B Instruct) con adaptador LoRA r32/alpha 64 |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | Tamil (ta) para la tarea de normalizacion; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Ministral 3 8B Instruct mediante SFT (supervised fine-tuning) con LoRA de rango 32 y alpha 64, aplicado a las proyecciones de atención y MLP del modelo de lenguaje. El entrenamiento se realizó durante 2 épocas con una tasa de aprendizaje de 2e-4 en una única GPU H100, con un tiempo aproximado de 59 minutos. El adaptador resultante se fusiona con el modelo base (`merge_and_unload`) para la inferencia.

El conjunto de datos de entrenamiento consta de 16.000 filas sintéticas generadas a partir de un generador de plantillas: 12.456 frases portadoras en las que cada cifra se lee mediante código y se verifica con un validador de valores, más 1.820 filas de auto-repetición (self-replay) en las que el propio modelo base responde a indicaciones de chat y matemáticas para preservar su capacidad general. Los datos están publicados en el dataset `naazimsnh02/tamil-tn-data` y el código, la configuración y la evaluación se encuentran en `competition/tamil_tn/` del repositorio de envío. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Normalización de texto en tamil para TTS: convierte cifras escritas en palabras habladas con un estilo editorial unificado (importes en rupias, porcentajes, fechas, horas, ordinales, años, unidades de medida, rangos, números de teléfono, números de tren, fracciones, marcadores y códigos como T20).
- Preservación del contexto: solo transforma las cifras, sin alterar el resto de la frase original.
- Generación de texto general: conserva la capacidad conversacional y de razonamiento del modelo base, incluyendo matemáticas (GSM8K prácticamente intacto).
- Capacidades multimodales heredadas del modelo base (el código de ejemplo emplea `AutoModelForImageTextToText` y `AutoProcessor`).
- Soporte de plantilla de chat mediante `apply_chat_template` con mensaje de sistema que contiene la instrucción de la tarea.
- Generación determinista con decodificación greedy (`do_sample=False`).
- No se documentan capacidades de tool calling, agentes o multi-step reasoning específicas del adaptador.

## Casos de uso

- Síntesis de voz para lectura de noticias: el adaptador normaliza los importes, porcentajes y fechas que aparecen en textos periodísticos en tamil antes de pasarlos al motor TTS, garantizando una lectura natural y consistente de las cifras.
- Asistentes de voz para atención al ciudadano: convierte números de teléfono, códigos postales y horarios de oficina en palabras habladas, lo que permite que un sistema de respuesta por voz lea correctamente la información al usuario.
- Audiolibros y contenido educativo: transforma años, ordinales y unidades de medida presentes en materiales didácticos en tamil para que la narración sintética sea fluida y comprensible.
- Anuncios y avisos ferroviarios o de transporte: normaliza números de tren, horarios y códigos de andén para su locución automática en estaciones.
- Retransmisiones deportivas automatizadas: convierte marcadores, fracciones y códigos como T20 en palabras habladas, permitiendo generar locuciones de resultados en tamil.
- Preprocesado en pipelines de TTS en producción: se integra como etapa previa al motor de síntesis, fusionando el adaptador con el modelo base y aplicando decodificación greedy para obtener resultados deterministas y de baja latencia en una GPU H100.
- Normalización de documentos financieros: lee importes en rupias y porcentajes en informes o extractos para su conversión a audio accesible.

## Benchmarks y rendimiento

Coincidencia exacta con el estilo editorial (valores = cada cifra leída con el valor correcto), media de 3 semillas de evaluación, decodificación greedy:

| Conjunto | Elementos | Base | Ajustado |
|---|---|---|---|
| Test congelado de texto real (Sangraha y Wikipedia no vista) | 798 | 11,9 % | 93,2 % (valores 97,9 %) |
| Test de Wikipedia en tamil real (wildtest) | 150 | 8,2 % | 98,7 % (valores 99,3 %) |
| Conjunto de desarrollo de texto real fresco | 497 | 10,3 % | 95,6 % |
| Sintético, plantillas y dominios reservados | 1.400 | 5,7 % | 98,5 % |
| GSM8K test completo (capacidad general) | 1.319 | 92,0 % | 91,7 % |

Comparativa de referencia en el test congelado con prompt corto: Kimi K3.1 Pro 78,4 %, Qwen3.8-2.4T-A95B 70,6 %, GLM-5.3 68,2 %, gemma-4-31B-it 64,7 % y gpt-oss-120b 45,4 %. Con la guía de estilo completa y cinco ejemplos: Kimi K3.1 Pro 96,1 %, GLM-5.3 88,5 %, Qwen3.8-2.4T-A95B 88,0 %, gemma-4-31B-it 80,5 % y gpt-oss-120b 64,2 %.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB, pero requiere cargar el modelo base Ministral 3 8B Instruct en bfloat16, lo que implica aproximadamente 16 GB de VRAM para los pesos.
- Entrenamiento validado en una única GPU H100 (unos 59 minutos).
- GPU recomendadas para inferencia: H100 o A100 para mayor throughput; una RTX 4090 (24 GB) puede alojar el modelo base en bfloat16, aunque con margen ajustado para el contexto.
- Cabe en GPU de consumo de gama alta con 24 GB o más; en GPUs con menos VRAM sería necesaria cuantización, no documentada en la información disponible.
- Despliegue mediante la librería `peft` y `transformers`: cargar el modelo base con `AutoModelForImageTextToText`, aplicar `PeftModel.from_pretrained` y fusionar con `merge_and_unload`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ni cifras de latencia o throughput.
- La decodificación greedy (`do_sample=False`) con `max_new_tokens=256` es la configuración empleada en la evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea (test congelado, prompt corto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Tamil TN (este adaptador) | 8.000 M (base) | No disponible | 93,2 % | Apache 2.0 | Hugging Face (adaptador LoRA) |
| Kimi K3.1 Pro | No disponible | No disponible | 78,4 % (96,1 % con guía completa) | No disponible | No disponible |
| Qwen3.8-2.4T-A95B | 2,4 T totales / 95 B activos | No disponible | 70,6 % (88,0 % con guía completa) | No disponible | No disponible |
| GLM-5.3 | No disponible | No disponible | 68,2 % (88,5 % con guía completa) | No disponible | No disponible |
| gemma-4-31B-it | 31.000 M | No disponible | 64,7 % (80,5 % con guía completa) | No disponible | No disponible |
| gpt-oss-120b | 120.000 M | No disponible | 45,4 % (64,2 % con guía completa) | No disponible | No disponible |

## Limitaciones y advertencias

- Un modelo de frontera con la guía de estilo completa (Kimi K3.1 Pro) sigue siendo más preciso en texto fresco, aunque con mucha mayor latencia y coste.
- La mayoría de los errores restantes se concentran en formatos poco frecuentes: decimales con espacio (como 3. 4), cadenas de dígitos mixtas y fórmulas.
- Los guiones y barras inclinadas cuyo significado depende del contexto pueden normalizarse de forma incorrecta.
- Las horas en formato de 24 horas se leen tal cual, sin convertirlas a formato de 12 horas.
- El gold de texto real fue redactado por modelos DeepSeek y arbitrado por revisores de IA con comprobaciones automáticas de valor y copia, no por un lingüista tamil.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos del adaptador; al conservar la capacidad general del modelo base, hereda sus posibles sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Ministral 3 8B Instruct.
- El adaptador está especializado en tamil para normalización TTS; su uso fuera de esa tarea depende de la capacidad general del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naazimsnh02/ministral3-8b-tamil-tn-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/naazimsnh02/tamil-tn-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Código, configuración y evaluación: `competition/tamil_tn/` en el repositorio de envío (no se proporciona URL directa)
- Competición White Circle Halo, pista `ft-mistral` (no se proporciona URL directa)
