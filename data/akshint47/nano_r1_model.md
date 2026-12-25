# Akshint47/Nano_R1_Model

## Resumen

Nano_R1_Model es un ajuste fino de Qwen2.5-3B-Instruct realizado por Akshint47 mediante GRPO (Group Relative Policy Optimization) con LoRA sobre el conjunto de entrenamiento de GSM8K. El modelo sigue la estela de DeepSeek-R1 en la idea de reforzar el razonamiento paso a paso en modelos pequenos sin necesidad de trazas etiquetadas, usando recompensas basadas en reglas que premian la respuesta correcta y el cumplimiento de un formato XML concreto.

El modelo parte de la version cuantizada en 4 bits de Qwen2.5-3B-Instruct cargada con Unsloth, y se entrena con 150 pasos de GRPO, 8 generaciones por prompt y LoRA de rango 64. Su objetivo es resolver problemas aritmeticos de primaria al estilo GSM8K con razonamiento explicito, y sirve como caso de estudio reproducible de RL aplicado a modelos de 3B parametros.

Es relevante porque demuestra que un ajuste fino relativamente barato (150 pasos, LoRA, 4 bits) puede aportar mas de 10 puntos de precision estricta en GSM8K respecto al modelo base, con el codigo, el cuaderno de entrenamiento y el de evaluacion publicados en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste LoRA sobre base cuantizada en 4 bits |
| Parametros totales | No disponible (modelo base Qwen2.5-3B-Instruct; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; en el ejemplo de uso se configura `max_seq_length=1024` |
| Tipos de cuantizacion | Base cargada en 4 bits (bnb-4bit) durante el entrenamiento; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-3B-Instruct (transformer decoder-only con atencion por ventanas y RoPE, propio de la familia Qwen2) cargado en 4 bits con Unsloth y adaptado mediante LoRA de rango 64 y alpha 64. El entrenamiento usa GRPO con el `GRPOTrainer` de TRL y vLLM para la generacion, con 150 pasos, 8 generaciones por prompt, longitud maxima de prompt de 256 tokens y de completion de 200 tokens, batch size 1, acumulacion de gradiente 1, learning rate 5e-6 con schedule coseno y 10% de warmup, y optimizador `adamw_8bit`.

Las recompensas son cinco funciones basadas en reglas: correccion (hasta 2.0 puntos si la respuesta extraida coincide con la de GSM8K), entero (0.5 si la respuesta es un numero entero), formato estricto (0.5 si el layout XML coincide exactamente, incluidos saltos de linea), formato suave (0.5 si aparecen los bloques de razonamiento y respuesta) y recuento XML (0.5 con credito parcial por etiqueta correcta y pequena penalizacion por texto extra). El autor documenta un problema conocido: las dos recompensas de formato usan regex sin `re.DOTALL`, por lo que no capturan salidas multilinea; la recompensa de formato suave practicamente nunca se activa y la estricta solo paga cuando el razonamiento cabe en una linea. Ninguna recompensa premia la etiqueta de cierre de razonamiento, lo que explica su baja tasa de aparicion.

## Capacidades

- Generacion de texto en ingles con razonamiento paso a paso orientado a problemas aritmeticos.
- Resolucion de problemas verbales de matematicas de primaria al estilo GSM8K.
- Salida estructurada con etiquetas XML de razonamiento y de respuesta (etiquetas reasoning y answer), aunque la etiqueta de cierre de razonamiento se omite con frecuencia.
- Ajuste fino por RL con recompensas basadas en reglas (GRPO), reproducible con el codigo publicado.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de pensamiento extendido mas alla del formato XML.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Evaluacion de tecnicas de RL para modelos pequenos: el modelo sirve como referencia reproducible para comparar GRPO con LoRA frente a otros metodos de ajuste en tareas de razonamiento aritmetico, gracias al codigo y los cuadernos publicados.
- Investigacion educativa sobre recompensas basadas en reglas: permite estudiar como el diseno de funciones de recompensa (correccion, formato, entero) afecta al comportamiento del modelo, incluidos los fallos de formato documentados.
- Prototipado de asistentes de matematicas escolares: puede resolver problemas verbales de primaria con explicacion paso a paso, adecuado para demos y entornos de bajo coste computacional.
- Generacion de datos sinteticos de razonamiento: las trazas de razonamiento producidas pueden usarse como material de partida para entrenar o evaluar otros modelos, siempre revisando el formato de salida.
- Analisis de formatos estructurados en salidas de LLM: el caso de la etiqueta de cierre de razonamiento ausente es un ejemplo practico para disenar parsers robustos que extraigan la respuesta del bloque answer.
- Banco de pruebas de inferencia en 4 bits: util para medir latencia y calidad de modelos de 3B cuantizados en GPU de consumo en tareas de matematicas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test completo de GSM8K (1.319 preguntas), con el mismo prompt, decodificacion greedy y limite de 512 tokens para ambos modelos. Los valores no estan verificados de forma independiente.

| Modelo | Precision estricta | IC 95% | Precision laxa |
|---|---|---|---|
| Qwen2.5-3B-Instruct (base) | 72,3% | ±2,4 | 73,4% |
| Nano_R1_Model | 82,6% | ±2,0 | 83,2% |

- Ganancia de +10,3 puntos en precision estricta.
- Comparacion emparejada: el modelo ajustado acierta 193 preguntas que el base falla, y el base acierta 57 que el ajustado falla (test de signos, p ≈ 2e-18).
- Precision estricta: exige que el numero final aparezca dentro de la etiqueta answer y coincida con la referencia. Precision laxa: usa el ultimo numero de la respuesta si no hay etiquetas.

Formato de salida:

| Modelo | Contiene etiqueta de cierre answer | Contiene etiqueta de cierre reasoning | Longitud media de respuesta |
|---|---|---|---|
| Base | 96,8% | 96,1% | 275 tokens |
| Nano_R1_Model | 97,8% | 39,3% | 299 tokens |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El modelo base es de 3B parametros y se carga en 4 bits en el ejemplo de uso (`load_in_4bit=True`), lo que en la practica suele situar la inferencia en el rango de 2 a 4 GB de VRAM, pero esta cifra no la proporciona el autor.
- GPU recomendadas: no disponibles en la informacion. Por tamano, deberia caber en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en cuantizacion de 4 bits, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers con Unsloth (`FastLanguageModel`) segun el ejemplo oficial; el tag `text-generation-inference` sugiere compatibilidad con TGI. No se documentan instrucciones para llama.cpp, Ollama ni vLLM en inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nano_R1_Model | Base 3B (Qwen2.5-3B-Instruct) | No disponible (ejemplo con 1024) | 82,6% estricta (autor) | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens segun documentacion de Qwen2.5 (no en la informacion proporcionada) | 72,3% estricta (mismo protocolo del autor) | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en la informacion | No disponible en la informacion | MIT (segun documentacion publica, no en la informacion) | Hugging Face |

La comparativa se limita al modelo base, del que se tienen datos directos en la model card. No se dispone de resultados de otros modelos bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- El modelo esta entrenado solo en ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion en problemas fuera del dominio GSM8K o de mayor dificultad; el autor excluye explicitamente su uso en decisiones de alto riesgo (financieras, medicas, legales o de seguridad).
- La etiqueta de cierre de razonamiento solo aparece en el 39,3% de las respuestas; los parsers que esperen la estructura completa de razonamiento y respuesta fallaran en muchas salidas. Se recomienda extraer la respuesta del bloque answer.
- Los fallos de formato tienen origen conocido en el entrenamiento: las recompensas de formato usan regex sin `re.DOTALL` y ninguna premia la etiqueta de cierre de razonamiento.
- La precision declarada (82,6%) no esta verificada de forma independiente y procede del propio autor.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo se entrena con 4 bits y LoRA, por lo que su comportamiento puede diferir del de un ajuste completo en precision nativa.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y de dominio descritas siguen aplicando en produccion.
- Solo se documentan 150 pasos de entrenamiento y un conjunto de datos reducido (GSM8K train), lo que limita la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Akshint47/Nano_R1_Model
- Repositorio GitHub (codigo, cuaderno de entrenamiento y evaluacion): https://github.com/Akshint0407/Nano-R1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Version base cargada en 4 bits: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia (arxiv:2501.12948): https://arxiv.org/abs/2501.12948
