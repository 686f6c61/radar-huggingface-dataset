# marcosremar2/bonsai2-2b-ptbr-npc

## Resumen

Ternary Bonsai 2 2B · PT-BR NPC es un ajuste fino (fine-tune) del modelo ternario de Prism ML, derivado a su vez de Qwen/Qwen3.5-2B, especializado en interpretar personajes no jugadores (NPC) en portugués de Brasil para un videojuego de aprendizaje de idiomas. Lo publica el usuario marcosremar2 en Hugging Face y su propósito es acotado: conversaciones de rol con un panadero, un camarero o un vendedor de playa que mantienen el personaje, recuerdan lo que el estudiante dijo antes y responden en un máximo de dos frases cortas.

El interés está en su relación entre tamaño y despliegue: los pesos son ternarios (∈ {−1, 0, +1}) con una escala FP16 por grupo de 128 y una rotación de Walsh–Hadamard fija, lo que da un GGUF de 319 MB en la variante con vocabulario recortado a 24.000 tokens y un consumo aproximado de 430 MB de RAM con contexto de 2.048 tokens, suficiente para un móvil.

El modelo se destila de un profesor Qwen3.5-4B con LoRA sobre diálogos de rol en portugués y se entrena con cuantización consciente del entrenamiento (QAT). La licencia es Apache 2.0 y el repositorio incluye el GGUF de producción, los pesos en formato MLX, las 60 conversaciones de evaluación y el código de entrenamiento, exportación y recorte de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo Qwen3.5: 24 capas, 6 bloques de (3 Gated DeltaNet + 1 Gated Attention); pesos ternarios con escala FP16 por grupo de 128 y rotación Walsh–Hadamard fija |
| Parametros totales | No disponible (el modelo base se denomina 2B; el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (configuración de referencia de la model card) |
| Tipos de cuantizacion | Ternaria 1.58-bit (PTQ1_0 en GGUF); formato MLX 2-bit en elRepo base |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (PTQ1_0) y safetensors/MLX (carpeta `mlx/`) |
| Vocabulario | 248.320 tokens en la versión completa; 24.000 en la versión de producción (R24) |
| Tamaño del repo | 2,3 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2-2B-mlx-2bit |

## Arquitectura y entrenamiento

La arquitectura procede de Qwen/Qwen3.5-2B: 24 capas organizadas en 6 bloques de 3 capas Gated DeltaNet más 1 capa Gated Attention, con un vocabulario original de 248.320 tokens. Prism ML convierte esa pila en un modelo ternario con pesos en {−1, 0, +1}, una escala FP16 por grupo de 128 y una rotación de Walsh–Hadamard fija; PrismML no publica su método de entrenamiento. El autor verifica la carga comparando los pesos PrismML en PyTorch con la referencia MLX (divergencia KL media de ~8e-5 y mismo token top-1 en el 98–100 % de los casos).

El ajuste a NPC se hace por destilación: primero un profesor Qwen3.5-4B con LoRA (r 64, α 128), 3.000 pasos, LR 1e-4 y 1 h 53 en una A100; después el estudiante con cuantización consciente del entrenamiento, en el que cada peso ternario mantiene una copia latente en precisión completa y su escala de grupo, redondeando en la pasada hacia adelante y pasando el gradiente directamente. La pérdida combina 0,5 × entropía cruzada y 0,5 × KL hacia adelante al profesor, solo sobre los tokens del NPC, durante 6.000 pasos × 8 conversaciones (~1,3 épocas), LR 2e-5 y 3 h 49 en una A100; la pérdida media por 1.000 pasos baja de 4,02 a 0,79. Los datos —no publicados— son 37.509 conversaciones: 13.277 diálogos de las actividades del juego, 20.000 conversaciones de rol en portugués, 3.200 diálogos de servicio generados desde tarjetas de personaje y 1.032 conversaciones de memoria destiladas. La variante R24 recorta el vocabulario a 24.000 tokens combinando los 256 bytes, todos los tokens de los datos de entrenamiento con su cierre de merges BPE y los tokens más frecuentes de 20.000 artículos de la Wikipedia portuguesa.

## Capacidades

- Generación de texto conversacional en portugués de Brasil con personaje fijo (panadero, camarero, vendedor de playa).
- Consistencia de rol: evita declararse una inteligencia artificial y responde dentro del personaje definido en el prompt de sistema.
- Respuestas breves: limitado en entrenamiento a un máximo de dos frases cortas.
- Memoria conversacional dentro de la ventana de 2.048 tokens: recuerda datos dichos antes en la conversación.
- Percibe correcciones del estudiante, aunque con fiabilidad limitada.
- No incluye tool calling, function calling ni modo de razonamiento activado; la model card recomienda desactivar el pensamiento con etiquetas think y `--reasoning-budget 0`.
- No es multimodal: sin visión ni audio.
- Multilingüe únicamente en el sentido de que el vocabulario del modelo base es amplio; el ajuste está orientado a portugués de Brasil.

## Casos de uso

- Personajes no jugadores en un videojuego de aprendizaje de idiomas: el modelo mantiene a un panadero o camarero en conversación multi-turno y recuerda pedidos dichos antes; encaja por su peso (319 MB) y su consumo (~430 MB de RAM), apto para ejecución local junto al cliente del juego.
- Práctica de conversación de portugués en móvil: la versión R24 cabe en memoria de teléfono y responde en dos frases, lo que permite diálogos cortos de práctica con un personaje concreto.
- Simulación de atención al cliente en escenarios de servicio: los 3.200 diálogos de servicio de la tarjeta de personaje sirven de base para practicar interacciones de pedido, reclamación o pago con un interlocutor que no sale del personaje.
- Evaluación de técnicas de cuantización ternaria: el repositorio incluye el código de exportación, el recorte de vocabulario y las conversaciones de prueba, por lo que sirve como banco reproducible para medir degradación de calidad frente al modelo de precisión completa.
- Investigación en destilación de profesor a estudiante cuantizado: la combinación de LoRA en el profesor, QAT con copia latente y KL combinada con entropía cruzada está documentada paso a paso con hiperparámetros y tiempos.
- Prototipado de agentes de rol con memoria limitada: el patrón de conversaciones de memoria destiladas (1.032 en el conjunto de datos) es reutilizable para tareas de recordatorio de datos en diálogo.
- Pruebas de despliegue en entornos sin GPU: con llama.cpp y el runtime compatible (PrismML-Eng/llama.cpp, commit 6447906) se puede servir con CPU y RAM plana si se desactivan caché de prompt y checkpoints de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí ofrece resultados de evaluación propia sobre conversaciones: en la reproducción estricta de desarrollo de R24, 170 de 200 respuestas superan todas las comprobaciones, con idioma correcto en el 98 %, sentido en el 89 %, rol de personaje en el 97,5 %, rol en 27 de 40 y recuerdo directo en 8 de 48. En una comparación fría frente a R22, 169/200 frente a 166/200 resultó no concluyente (intervalo del 95 % de la diferencia emparejada: −0,5 a +3,8 puntos porcentuales). El autor advierte que estos resultados de desarrollo no establecen superioridad sobre el archivo de producción ni disponibilidad para estudiantes.

## Requisitos de hardware

- VRAM/RAM estimada: ~430 MB de RAM con el GGUF de 319 MB y contexto de 2.048 tokens; ~620 MB con el GGUF de 429 MB y vocabulario completo.
- Repo completo: 2,3 GB en disco si se descargan también los pesos MLX y los datos de evaluación.
- Cabe en cualquier GPU de consumo; el caso de referencia es ejecución en móvil o CPU. No hay cifras de VRAM para GPU.
- Opciones de despliegue: llama.cpp con el fork PrismML-Eng/llama.cpp (commit 6447906) en modo `llama-server`; pesos MLX según el `PACK-RUNTIME.md` del repo base. No se documentan vLLM, Ollama ni TGI para el tipo PTQ1_0.
- Ajustes de latencia y estabilidad: la model card recomienda `-c 2048 -np 1 --cache-ram 0 -ctxcp 0` para mantener la RAM plana en conversaciones largas, y muestreo con `--temp 0 --repeat-penalty 1.15 --repeat-last-n 256 --dry-multiplier 0.8 --dry-base 1.75 --dry-allowed-length 2`; con decodificación greedy simple el modelo se repite en el 23 % de las conversaciones, y con penalización de repetición más DRY baja al 7 %.
- Throughput y latencia medidos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| bonsai2-2b-ptbr-npc (este) | ~2B sin verificar | 2.048 | GGUF PTQ1_0 / MLX | Apache 2.0 | Ternario, rol en pt-BR, 319 MB |
| prism-ml/Ternary-Bonsai-2-2B | ~2B sin verificar | no disponible | GGUF / MLX | Apache 2.0 | Base ternaria sin ajuste de rol |
| Qwen/Qwen3.5-2B | 2B | no disponible | safetensors | Apache 2.0 | Base original, pesos en precisión completa |
| Qwen3.5-4B (profesor) | 4B | no disponible | safetensors | no disponible | Usado como profesor en destilación |

No hay datos de benchmarks comparativos publicados entre estas variantes en la información disponible; la única comparación empírica documentada es la del propio R24 frente a R22, con resultado no concluyente.

## Limitaciones y advertencias

- Puede inventar hechos, olvidar una cancelación o producir portugués incorrecto; el autor recomienda mantener comprobaciones deterministas y respuestas de reserva activadas.
- El recall directo es bajo: 8 de 48 en la evaluación de desarrollo; la memoria depende de la ventana de 2.048 tokens.
- La evaluación se hizo con un estudiante simulado por script; el rendimiento en voz extremo a extremo y la calidad en conjunto congelado están sin verificar.
- Los resultados de R24 son de desarrollo y no demuestran superioridad sobre el archivo de producción ni idoneidad para estudiantes.
- El modelo no está pensado como asistente general: está ajustado a personajes concretos y a respuestas de dos frases, por lo que un uso fuera de ese molde puede degradar rápido.
- Requiere un runtime compatible con el tipo ternario PTQ1_0; no funciona en llama.cpp estándar.
- Se recomienda desactivar explícitamente el modo de pensamiento (etiquetas think) y ajustar el muestreo, o el modelo se repite en casi una de cada cuatro conversaciones.
- Licencia Apache 2.0 con el aviso de PrismML incluido en `NOTICE.txt`; el uso comercial está permitido por Apache 2.0, pero conviene revisar el aviso del proveedor del formato ternario.
- Los datos de entrenamiento no se han publicado, lo que limita la reproducibilidad exacta del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosremar2/bonsai2-2b-ptbr-npc
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- GGUF base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Runtime llama.cpp compatible: https://github.com/PrismML-Eng/llama.cpp
- Artículos citados: arXiv:2402.17764 (BitNet b1.58), arXiv:2502.02631, arXiv:1308.3432, arXiv:1503.02531 (destilación de conocimiento), arXiv:2106.09685 (LoRA), arXiv:2305.15020, arXiv:2306.05685 (LLM-as-a-judge)
