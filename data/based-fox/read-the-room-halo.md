# based-fox/read-the-room-halo

## Resumen

RTR-LLM (Read the Room) es un adaptador LoRA de moderación para Discord entrenado sobre el modelo base Ministral 3 3B Instruct (BF16) de Mistral AI. Lo desarrolla el usuario based-fox (equipo liderado por @water-bear86) para la competición White Circle Halo, con el objetivo de que un modelo de 3.000 millones de parámetros tome decisiones de moderación contextuales en lugar de aplicar reglas rígidas: distinguir una broma permitida de una situación en la que ya se ha pedido a alguien que pare.

El adaptador se distribuye como repositorio PEFT (9,4 MB) y se aplica sobre el modelo base, con un peso combinado de aproximadamente 7,74 GB en BF16. La tarea se formula como una elección entre cuatro acciones (A: permitir, B: comprobar en privado, C: intervenir, D: escalar) evaluando únicamente los puntajes de siguiente token para esas cuatro opciones. Es relevante como ejemplo de ajuste fino de bajo coste (rank-8 LoRA, dos épocas, una H100) para tareas de clasificación contextual de moderación, y por su documentación transparente de fallos y metodología.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia del base Ministral 3 3B Instruct); adaptador LoRA de rango 8 sobre el modelo base |
| Parámetros totales | No disponible para el adaptador (9,4 MB de pesos LoRA); el modelo base es de 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Ministral 3 3B Instruct (BF16) de Mistral AI, un transformer decoder-only de 3.000 millones de parámetros. El ajuste fino se realizó con LoRA de rango 8 durante dos épocas usando Halo 1.3.1 sobre una única GPU H100 en Modal. El conjunto de entrenamiento son 366 intercambios ficticios (dataset `based-fox/read-the-room-halo`), cada uno con cuatro claves de respuesta correspondientes a las acciones A/B/C/D. No se utilizaron mensajes reales de Discord.

La innovación metodológica clave es la formulación de la moderación como una decisión de cuatro opciones evaluada mediante puntajes de siguiente token sobre las etiquetas A, B, C y D, en lugar de generación libre. Esto permite medir de forma determinista la preferencia del modelo y comparar sistemáticamente versiones del adaptador. El autor indica que el mismo autor escribió los casos de entrenamiento y de prueba, y que no se ha probado en un servidor en vivo.

## Capacidades

- Clasificación contextual de mensajes de chat en cuatro acciones de moderación (permitir, comprobar en privado, intervenir, escalar).
- Distinción entre bromas permitidas y situaciones en las que ya se ha pedido a alguien que pare.
- Evaluación de contexto conversacional multi-turno (el ejemplo de Gil y Hal con versiones alternativas del mismo intercambio).
- Salida restringida a las cuatro etiquetas A/B/C/D mediante puntajes de siguiente token.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación automatizada de servidores de Discord: el modelo evalúa cada mensaje en su contexto conversacional y elige entre permitir, comprobar en privado, intervenir o escalar, evitando falsos positivos sobre bromas entre usuarios.
- Filtrado de acoso coordinado en comunidades: la opción D (escalar) permite derivar a moderadores humanos los casos que el modelo identifica como planes organizados, aunque el autor advierte de que esta es una de sus debilidades conocidas.
- Sistemas de "aviso privado" previo a la sanción: la opción B permite enviar un mensaje privado al usuario antes de intervenir públicamente, reduciendo la escalada innecesaria.
- Investigación sobre moderación contextual: el repositorio incluye un scorer reproducible (`evaluate.zip` con SHA-256 documentado) para comparar adaptadores sobre el mismo conjunto de 80 intercambios.
- Evaluación de robustez de clasificadores de moderación: el método de puntajes de siguiente token sobre cuatro etiquetas sirve como banco de pruebas para medir la degradación en tareas fuera de dominio (el autor reporta una caída de 21/24 a 19/24 en un cuestionario no relacionado).
- Despliegue local en entornos con recursos limitados: el runner en Python (`python -m rtr_llm demo`) descarga el adaptador de 9,4 MB y el base de 7,74 GB, permitiendo probar el comportamiento en una máquina con GPU consumer.

## Benchmarks y rendimiento

Evaluación sobre 80 intercambios ficticios en 32 grupos; un punto solo se otorga si el modelo acierta todas las versiones del grupo.

| Modelo | Aciertos | Grupos completos |
|---|---|---|
| Ministral stock | 20–22/80 | 1/32 |
| Primer adaptador | 57–58/80 | 14–15/32 |
| RTR-LLM | 73/80 | 25/32 |

Otros datos reportados: en una muestra de ChatMod Bench, el modelo permitió 11 de 76 mensajes marcados como accionables. En un cuestionario no relacionado, la puntuación cayó de 21/24 a 19/24 respecto al base. Los resultados se obtuvieron en tres órdenes distintos de los mismos intercambios.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 9,4 MB; el modelo base BF16 requiere aproximadamente 6–7 GB de VRAM para inferencia (peso combinado reportado de 7,74 GB).
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia basta una GPU con 8–16 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB (p. ej., RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: runner propio en Python (`python -m rtr_llm demo`); al ser un adaptador PEFT sobre Ministral, es desplegable con vLLM, TGI o llama.cpp si se convierte el base a GGUF y se fusiona el adaptador (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTR-LLM (LoRA sobre Ministral 3 3B) | 3B base + LoRA r8 | No disponible | 73/80, 25/32 grupos | Apache 2.0 | Hugging Face (PEFT) |
| Ministral 3 3B Instruct (stock) | 3B | No disponible | 20–22/80, 1/32 grupos | Apache 2.0 | Hugging Face |
| Primer adaptador del equipo | 3B base + LoRA | No disponible | 57–58/80, 14–15/32 grupos | No disponible | No disponible |

No se dispone de comparativas con otros modelos de moderación en la información proporcionada.

## Limitaciones y advertencias

- El mismo autor escribió los casos de entrenamiento y de prueba, por lo que los resultados pueden estar sesgados hacia el conjunto de evaluación.
- No se ha probado en un servidor de Discord en vivo.
- Dos fallos conocidos: permitió que alguien siguiera usando un apodo no deseado y trató un plan de acoso coordinado como un incidente rutinario.
- En ChatMod Bench permitió 11 de 76 mensajes marcados como accionables, lo que indica una tasa de falsos negativos relevante.
- Degradación en tareas fuera de dominio: la puntuación en un cuestionario no relacionado bajó de 21/24 a 19/24.
- Solo soporta inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral tiene su propia licencia que debe respetarse.
- La longitud de contexto y los tipos de cuantización no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/based-fox/read-the-room-halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/based-fox/read-the-room-halo
- Demo interactiva (Feel the Room): https://feel-the-room-halo.lovable.app/
- Space de replay: https://huggingface.co/spaces/based-fox/read-the-room-halo
- Runner local (GitHub): https://github.com/water-bear86/RTR-LLM
- Repositorio de entrenamiento (rama read-the-room): https://github.com/water-bear86/halo/tree/read-the-room
- ChatMod Bench: https://huggingface.co/datasets/henny52/chatmod-bench
