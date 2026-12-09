# hamzah0asadullah/Schauspieler-1B

## Resumen

Schauspieler-1B es un ajuste fino (finetune) del modelo Qwen3.5-0.8B orientado exclusivamente a roleplay conversacional. Lo desarrolla hamzah0asadullah, un autor individual que lo entrena sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, un corpus de fichas de personaje y conversaciones de rol. El modelo resuelve el problema de generar diálogo in-character coherente con una ficha de personaje en formato ChatML, una tarea en la que los modelos base pequenos suelen desviarse del personaje o romper el formato.

El interés practico está en su tamano: 752 millones de parámetros reales (a pesar del nombre "1B") que caben en cualquier GPU de consumo con cuantización de 4 bits, y que se pueden servir en local para experimentar con roleplay sin depender de APIs. El entrenamiento se hizo en una única AMD RX 7900 XT durante unas 26 horas y tres épocas, con una longitud de contexto de aproximadamente 10 240 tokens durante el ajuste.

Es relevante ahora porque demuestra que un finetune de rol de bajo coste sobre un modelo base pequeno puede alcanzar una precisión de token razonable en evaluación (de ~0,5 a ~0,7 de accuracy media) y publicarse con licencia Apache 2.0. No obstante, es un modelo de nicho: fuera del roleplay su utilidad es limitada y no se han publicado benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ~10 240 tokens usados en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible en la model card (compatible con GGUF por el endpoint koboldcpp; safetensors en FP/BF16 en el repo) |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB); conversión a GGUF disponible vía el endpoint koboldcpp del autor |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 (tag `qwen3_5_text`), tomado como base en su variante de 0.8B y ajustado mediante finetune supervisado. No hay indicios de RLHF ni DPO en la información disponible; el entrenamiento se describe como un finetune estándar sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, que contiene fichas de personaje y conversaciones de rol. Se usó formato ChatML con un estilo de prompt específico (system con ficha de personaje, turnos de assistant y user con acciones entre asteriscos).

El entrenamiento se realizó durante aproximadamente 26 horas en tres épocas sobre una AMD RX 7900 XT, con una longitud de contexto de alrededor de 10 240 tokens. La métrica reportada es la precisión media de token en evaluación, que pasó de ~0,5 a ~0,7. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas adicionales como decodificación especulativa o atención lineal. El autor menciona que una versión sobre LFM3-1.7B está en desarrollo.

## Capacidades

- Generación de texto conversacional orientada a roleplay multi-turno.
- Interpretación de fichas de personaje en formato ChatML (personalidad, descripción, escenario, etiquetas).
- Mantenimiento de formato de rol con acciones entre asteriscos y diálogo en texto plano.
- Soporte de plantillas con `{{user}}` para identificar al interlocutor.
- Capacidad multilingüe limitada: el dataset y la model card declaran únicamente inglés.
- Razonamiento y matemáticas: no garantizados; el autor advierte que el dataset solo cubre roleplay y que el razonamiento "puede o no funcionar".
- Tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Roleplay conversacional local: el modelo se puede cargar con transformers o koboldcpp y usarse para mantener conversaciones in-character con una ficha de personaje en el system prompt, aprovechando su contexto de ~10 240 tokens para escenarios largos.
- Prototipado de videojuegos narrativos: integrar el modelo como motor de diálogo de NPCs en un juego indie, ya que su tamano permite ejecutarlo en la misma máquina del jugador con cuantización baja.
- Investigación sobre finetuning de rol: servir como referencia reproducible de un ajuste de bajo coste (26 h en una GPU de consumo) sobre un base pequeno, para comparar técnicas de entrenamiento.
- Evaluación de datasets de roleplay: usar el modelo como baseline para medir la calidad de Gryphe/Sonnet3.5-Charcard-Roleplay frente a otros corpus de fichas de personaje.
- Demos y pruebas de concepto de chat con personajes: desplegarlo en un endpoint compatible con OpenAI (el autor ofrece uno en AI Horde) para validar flujos de conversación sin infraestructura propia.
- Generación de diálogo para escritura creativa: producir borradores de escenas de ficción con un personaje definido, revisando y editando la salida posteriormente.
- Chatbot de acompanamiento en local con privacidad: al ejecutarse en hardware propio, permite conversaciones de rol sin enviar datos a terceros, aunque con las limitaciones de calidad de un modelo de 752 M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la precisión media de token en evaluación durante el entrenamiento (~0,5 a ~0,7), que no es comparable con benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, unos 1,5 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits, por debajo de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16 con contexto moderado; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en practicamente cualquier GPU moderna de consumo, incluida la RX 7900 XT usada para el entrenamiento.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/GGUF, koboldcpp (usado por el autor para el endpoint), y servidores compatibles con la API de OpenAI como el de AI Horde. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schauspieler-1B | 752 M | ~10 240 (entrenamiento) | Roleplay (finetune de Qwen3.5-0.8B) | Apache 2.0 | Hugging Face, AI Horde |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Propósito general | no disponible en la información | Hugging Face |
| LFM3-1.7B (versión WIP del autor) | ~1,7 B | no disponible | Roleplay (en desarrollo) | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parametros, contexto declarado y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para roleplay: el razonamiento, las matemáticas y el código no están garantizados y probablemente degradados respecto al base.
- Solo inglés declarado: el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea pobre.
- Riesgo de alucinación y de salida fuera de personaje, especialmente con fichas de personaje largas o contradictorias.
- Sesgos: el dataset de fichas de personaje puede contener estereotipos de género, edad o rol social; no se documenta ningún filtrado.
- Dependencia de un estilo de prompt concreto (ChatML con ficha de personaje y acciones entre asteriscos): otros formatos pueden degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que conviene verificar antes de desplegar en producción.
- El endpoint ofrecido por el autor puede estar caído de forma intermitente; no es una infraestructura de producción.
- No hay información sobre cuantizaciones oficiales ni sobre el contexto nativo máximo del base, por lo que el contexto efectivo en producción puede diferir de los ~10 240 tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamzah0asadullah/Schauspieler-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Demo del autor: https://chat.xetute.com/
- Endpoint compatible OpenAI en AI Horde: https://oai.aihorde.net/v1/chat/completions
- Apoyo al autor: https://ko-fi.com/hamzah0asadullah
