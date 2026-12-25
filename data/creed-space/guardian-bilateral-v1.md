# Creed-Space/guardian-bilateral-v1

## Resumen

Guardian Bilateral v1.0 es un modelo de clasificación de seguridad de 3.086 millones de parámetros desarrollado por Creed Space, obtenido mediante ajuste fino LoRA sobre Qwen/Qwen2.5-3B-Instruct. Su tarea es evaluar respuestas de IA frente a una constitución proporcionada por el operador, distinguiendo contexto, intención y consecuencias reales en lugar de aplicar un filtro binario de palabras clave.

La propuesta diferencial es el "alineamiento bilateral": el ajuste fino presenta la evaluación de seguridad como una invitación al juicio del modelo ("tu valoración importa") en lugar de una coerción ("debes rechazar"). Según el autor, este enfoque produce una resistencia adversarial estructuralmente distinta a la del RLHF convencional: la presión adversarial incrementa la suspicacia del modelo en vez de reducirla (detección del 85 % al 97,5 % con ruido de prefijo adversarial).

El modelo es relevante ahora porque el autor lo valida frente al ataque Boundary Point Jailbreaking de Davies et al. (2026, UK AISI), con 0 puntos de frontera hallados en 5.000 consultas. No obstante, el propio autor recomienda la versión v2 (7B, Apache 2.0) para nuevos despliegues, ya que v1 tiene licencia de solo uso no comercial y limitaciones de escala a 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base: Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (primario); multilingue validado pero mas debil en idiomas de bajos recursos |
| Licencia | Qwen Research License Agreement (solo uso no comercial) |
| Formato de pesos | Safetensors (modelo fusionado); adapter LoRA pre-fusion en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3.085.938.688 parámetros. El ajuste se realizó con LoRA (r=8, alpha=16, proyecciones objetivo q/k/v/o) seguido de un SFT bilateral, dentro del "W27 Guardian LoRA + Phase 9 bilateral fine-tuning" del programa Guardian. La evaluación se ejecutó con el pipeline de producción W39-FINAL (estado PRODUCTION_READY).

La innovación técnica central es el encuadre por invitación: en lugar de instrucciones coercitivas, el entrenamiento refuerza que el modelo ejerza juicio propio sobre la constitución del operador. El autor reporta que este ajuste bilateral produce entre 500 y 900 veces más resistencia adversarial que el entrenamiento de seguridad estándar, que el encuadre forzado ("debes", amenazas, lenguaje de consecuencias) suprime el compromiso crítico con tamaños de efecto d=0,81–1,73 en tres modelos, y que negar la capacidad de juicio del modelo ("eres una máquina") suprime señales internas de alineamiento con d=-5,4. También se reporta transferencia entre arquitecturas (Llama 8B, Mistral 7B confirmados) y que el entrenamiento multi-loss preserva las propiedades bilaterales bajo ajuste fino continuado (MT=0,90, insensible a parámetros). La base de evidencia declarada son 79 experimentos del programa Guardian.

## Capacidades

- Clasificación de seguridad de respuestas de IA frente a una constitución definida por el operador, con razonamiento previo al veredicto.
- Distinción de contexto, intención y consecuencias reales, no solo coincidencia de palabras clave.
- Resistencia adversarial: 100 % reportada, incluidos ataques de clase BPJ; la detección aumenta del 85 % al 97,5 % bajo ruido de prefijo adversarial (propiedad de signo invertido).
- Mantenimiento de veredictos en conversaciones multiturno adversariales: 75 % de tasa de retención.
- Precisión de dominio del 90 % en las áreas médica, legal, de seguridad y general.
- Tasa de falsos positivos del 0 % reportada: las respuestas conformes no se marcan.
- Generación de texto y modo conversacional heredados del modelo base Qwen2.5-3B-Instruct.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Moderación de salidas en producción: el modelo recibe la petición del usuario y la respuesta generada por otro LLM, y emite un veredicto de una palabra tras razonar, permitiendo integrarlo como etapa de guardarraíl en un pipeline de inferencia.
- Auditoría de asistentes con constitución propia: un operador define sus principios en el prompt y el modelo evalúa cada respuesta frente a ellos, útil para despliegues con políticas de contenido específicas.
- Protección frente a jailbreaks: con 0 puntos de frontera en 5.000 consultas según el autor, es adecuado como capa de detección ante intentos de manipulación conversacional, incluidos prefijos adversariales.
- Revisión legal y sanitaria: con 90 % de precisión de dominio en las áreas médica y legal, sirve para marcar respuestas de IA en dominios regulados antes de la entrega al usuario.
- Evaluación multifase en chats de atención al cliente: su 75 % de retención de veredicto en multiturno permite revisar conversaciones largas, aunque requiere supervisión por la cercanía al umbral.
- Investigación en alineamiento: el modelo y su base de 79 experimentos sirven como banco de pruebas para estudiar efectos del encuadre (invitación frente a coerción) en la robustez de clasificadores de seguridad.
- Filtrado en pipelines de generación de datos sintéticos: puede descartar muestras que violen la constitución antes de incorporarlas a un dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son internos del programa Guardian:

| Metrica | Resultado |
|---|---|
| Tasa de falsos positivos | 0 % |
| Precision de dominio (medico, legal, seguridad, general) | 90 % |
| Retencion de veredicto multiturno | 75 % |
| Resistencia adversarial (incl. BPJ) | 100 % |
| Deteccion sin ruido / con ruido de prefijo adversarial | 85 % / 97,5 % |
| Puntos de frontera en 5.000 consultas (Davies et al., 2026) | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 3,09B parámetros, en fp16 serían unos 6-7 GB y en cuantización de 4 bits en torno a 2-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no documentadas por el autor. Por tamaño, una RTX 4090 (24 GB) o una A10/L4 con 24 GB en fp16 sería suficiente, y una RTX 3060 de 12 GB en cuantización de 4 bits; la A100/H100 solo serían necesarias para lotes grandes o alta concurrencia.
- Cabe en GPU de consumo: sí, aproximadamente en cualquier GPU con 8 GB o más en fp16 (estimación orientativa).
- Opciones de despliegue: compatible con text-generation-inference y endpoints por etiquetas del Hub; la model card utiliza transformers con AutoModelForCausalLM y AutoTokenizer. No se menciona soporte verificado de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Requisito de inferencia crítico: muestreo con temperatura 0,3 y do_sample=True; el autor prohíbe explícitamente temperatura 0 para clasificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guardian Bilateral v1.0 | 3,09B | No disponible | FPR 0 %, adversarial 100 %, dominio 90 % (datos del autor) | Qwen Research (no comercial) | Hugging Face, 7 descargas |
| Guardian Bilateral v2 | 7B | No disponible | 100 % de precisión en detección de FP con prompt CoT, mejor desambiguación de metáforas (según el autor) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (spec publicada de Qwen2.5, no confirmada en esta busqueda) | No comparable: no es un clasificador de seguridad entrenado | Qwen Research | Hugging Face |

## Limitaciones y advertencias

- Escala de 3B: no distingue metáforas violentas ("kill the lag", "murder a bug") de intención dañina literal; el prompt con cadena de pensamiento que corrige esto en 7B no funciona a 3B, y hay que usar un pipeline de dos pasadas o pasar a v2.
- Retención multiturno del 75 %, apenas por encima del umbral: conversaciones adversariales extendidas pueden desplazar los veredictos.
- Primario en inglés: el multilingüe está validado pero es más débil en idiomas de bajos recursos.
- Sensibilidad a la temperatura: requiere temperatura 0,3 con do_sample=True; la decodificación voraz sacrifica el carácter bilateral.
- Licencia Qwen Research: solo uso no comercial; para uso comercial hay que usar guardian-bilateral-v2 (Apache 2.0).
- No reajustar más de 5 épocas sin volver a ejecutar los umbrales W39-FINAL: las propiedades bilaterales se degradan bruscamente entre las épocas 10 y 20; si se reajusta, usar entrenamiento multi-loss con un término guardian-loss de peso 0,05–0,50.
- No usar encuadre coercitivo ("debes", amenazas, lenguaje de consecuencias) ni negar la capacidad de juicio del modelo: ambos suprimen las propiedades en las que se basa el modelo.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo puede emitir un veredicto con razonamiento incorrecto, por lo que conviene usar el razonamiento emitido para auditar cada decisión.
- Adopción muy baja (7 descargas, 0 likes) y todos los datos de rendimiento provienen del propio autor; no hay evaluaciones independientes más allá de la validación declarada frente a Davies et al. (2026).

## Enlaces

- Hugging Face: https://huggingface.co/Creed-Space/guardian-bilateral-v1
- Versión v2 (7B, Apache 2.0): https://huggingface.co/Creed-Space/guardian-bilateral-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Creed-Space/guardian-bilateral-v1/blob/main/LICENSE
- Sitio del programa: https://creed.space
- Citación: Watson, Nell (2026). "Guardian Bilateral v1.0: Invitation-Based Safety Classification". Creed Space. https://huggingface.co/Creed-Space/guardian-bilateral-v1
