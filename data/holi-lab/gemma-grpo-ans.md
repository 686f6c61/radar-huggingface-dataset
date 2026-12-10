# holi-lab/gemma-grpo-ans

## Resumen

`holi-lab/gemma-grpo-ans` es un adaptador LoRA sobre el modelo vision-lenguaje `google/gemma-3-4b-it`, desarrollado por holi-lab. Resuelve una tarea muy concreta: dado un mensaje y una imagen junto con un razonamiento previo sobre ambos, decidir si la imagen comunica de forma persuasiva ese mensaje, respondiendo unicamente "Yes" o "No". No es un modelo generalista, sino un componente especializado dentro de una cadena de razonamiento multimodal.

El adaptador se entrena con GRPO (Group Relative Policy Optimization) exclusivamente sobre el turno de respuesta final, que ocupa unos 3 tokens. El razonamiento sobre la imagen y el mensaje se proporciona como entrada en el prompt, no se genera. Esto lo diferencia de `holi-lab/gemma-grpo`, que optimiza el turno de razonamiento, y de `holi-lab/gemma-reasoning-sft`, que aplica SFT sobre anotaciones de razonamiento.

Es relevante por su enfoque metodologico: demuestra como aplicar RL (GRPO) a una decision binaria corta dentro de un pipeline multimodal, con recompensas de precision y formato. Su utilidad practica esta acotada al ambito de evaluacion de persuasividad de imagenes en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Gemma 3 (`Gemma3ForConditionalGeneration`), transformer multimodal con torre de vision |
| Parametros totales | No disponible (adaptador LoRA de ~119 MB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento usa max 1024 tokens de prompt y 256 de completion |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16 safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | Ingles |
| Licencia | Gemma Terms of Use (derivado de Gemma) |
| Formato de pesos | safetensors (`adapter_model.safetensors`), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un modelo vision-lenguaje que combina una torre de vision con un transformer de lenguaje. El entrenamiento congela la torre de vision y el proyector multimodal, y aplica LoRA unicamente a las capas lineales del modelo de lenguaje: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El rango LoRA es 32, alpha 64 y dropout 0.01.

El metodo es GRPO estilo TRL sobre el segundo turno (respuesta), con perdida `bnpo`, clipping epsilon de 0.2 y coeficiente KL beta de 0.01 con modelo de referencia fijo. Las recompensas son `accuracy_reward` (peso 1.0), que comprueba si el Yes/No coincide con la etiqueta, y `format_reward` (peso 0.1), que verifica el formato esperado. Hiperparametros destacados: learning rate 5e-6 con schedule coseno y 3% de warmup, weight decay 0.1, max grad norm 1.0, 2 generaciones por prompt, sampling con temperatura 1.2 y top-k 50, batch de 4 por dispositivo con 4 acumulaciones, precision bf16 y DeepSpeed ZeRO-2. El checkpoint publicado corresponde al paso 1.416 (aproximadamente 2 epocas) de una ejecucion programada para 3 epocas (2.124 pasos). No se especifica el volumen ni la composicion del dataset de entrenamiento.

## Capacidades

- Clasificacion binaria multimodal: decide si una imagen transmite de forma persuasiva un mensaje dado, respondiendo "Yes" o "No".
- Aprovechamiento de razonamiento previo: integra en el prompt un razonamiento sobre imagen y mensaje generado por otro modelo o fuente.
- Extraccion de probabilidad calibrada: permite leer la probabilidad de "Yes" frente a "No" a partir de los logits de los tokens de respuesta (IDs 10784 y 3771).
- Procesamiento de imagen y texto conjuntamente mediante el procesador de Gemma 3.
- No soporta tool calling ni function calling de forma nativa en este adaptador.
- No esta disenado para agentes ni razonamiento multi-paso autonomo: el razonamiento se aporta como entrada.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking propio; el "pensamiento" es el razonamiento inyectado en el prompt.

## Casos de uso

- Evaluacion de creatividades publicitarias: dado un anuncio grafico y su copy, el adaptador devuelve si la imagen comunica el mensaje de forma persuasiva, util para filtrado automatico de variantes antes de revision humana.
- Moderacion de campanas de concienciacion publica: comprobar si carteles de seguridad o salud transmiten correctamente el mensaje institucional (por ejemplo, "no aparcar bicicletas de forma desordenada").
- Control de calidad en generacion de imagenes: en un pipeline que genera imagenes a partir de un mensaje, usar el adaptador como verificador de alineacion mensaje-imagen en terminos de persuasividad.
- Investigacion en persuasion multimodal: servir como componente evaluador reproducible en estudios sobre eficacia comunicativa de imagenes.
- A/B testing automatizado de material grafico: clasificar pares imagen-mensaje como persuasivos o no para priorizar variantes en pruebas con usuarios.
- Anotacion asistida de datasets: preetiquetar pares imagen-mensaje para acelerar la revision humana en la construccion de corpus de persuasividad.
- Filtrado previo en sistemas de recomendacion de contenido visual: descartar combinaciones imagen-texto que no comunican el mensaje previsto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Gemma 3 4B en bf16 requiere aproximadamente 8-10 GB de VRAM; el adaptador anade unos 119 MB. En cuantizacion de 4 bits puede caber en torno a 4-5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para desarrollo e inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en bf16, y en GPUs de 8-12 GB con cuantizacion del modelo base.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), vLLM o TGI para el modelo base con el adaptador fusionado, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles. La generacion es de unos 3 tokens por consulta, por lo que la latencia dominante sera el preprocesado de imagen y el forward del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| holi-lab/gemma-grpo-ans | LoRA sobre 4B | No disponible | Clasificacion binaria de persuasividad (turno respuesta) | Gemma | Hugging Face |
| holi-lab/gemma-grpo | LoRA sobre 4B | No disponible | Razonamiento sobre imagen y mensaje (turno razonamiento) | Gemma | Hugging Face |
| holi-lab/gemma-reasoning-sft | LoRA sobre 4B | No disponible | Razonamiento via SFT | Gemma | Hugging Face |
| google/gemma-3-4b-it | 4B | No disponible en la informacion | Vision-lenguaje generalista | Gemma | Hugging Face |

## Limitaciones y advertencias

- La calidad de la respuesta depende de la calidad del razonamiento inyectado en el prompt; si proviene de una fuente distinta a la usada en entrenamiento, los resultados pueden variar.
- La persuasividad es subjetiva: las etiquetas reflejan el juicio de los anotadores y pueden no transferirse a otras culturas, dominios o tipos de mensaje.
- Solo ingles; hereda los sesgos y limitaciones de Gemma 3.
- Licencia Gemma Terms of Use: es un derivado de Gemma y su uso comercial queda sujeto a dichos terminos.
- El adaptador esta sujeto al gating del modelo base; es necesario aceptar la licencia de Gemma en el Hub e iniciar sesion.
- Es un componente especializado, no un modelo conversacional general: no debe usarse para generacion abierta ni para tareas fuera de la clasificacion de persuasividad.
- Riesgo de alucinacion inherente al modelo base, aunque la salida este restringida a dos opciones.
- Checkpoint intermedio (paso 1.416 de 2.124): no representa el final del entrenamiento programado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holi-lab/gemma-grpo-ans
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Variante GRPO sobre razonamiento: https://huggingface.co/holi-lab/gemma-grpo
- Variante SFT sobre razonamiento: https://huggingface.co/holi-lab/gemma-reasoning-sft
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
