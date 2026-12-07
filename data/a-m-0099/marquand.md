# a-m-0099/marquand

## Resumen

Marquand es una familia de dos modelos de decisión de pequeno tamano derivados de Qwen3.5 y publicados por el desarrollador independiente a-m-0099. No son modelos generativos: reciben un estado (texto o JSON) y una pregunta con opciones fijas, y devuelven una distribucion de probabilidad sobre las letras de las opciones leyendo los logits de la primera posicion de respuesta, sin generar texto. Estan pensados como sustituto local de la API Jev (System One) de TypeSafe, de la que imitan el comportamiento mediante ajuste fino supervisado.

El repositorio contiene dos variantes: `marq-fast-2b` (basada en Qwen3.5-2B, 1.942.653.248 parametros reales en safetensors) y `marq-instant-0.8b` (basada en Qwen3.5-0.8B). Ambas se distribuyen en GGUF Q8_0 para llama.cpp, con los proyectores de vision originales de Qwen3.5 sin modificar, de modo que conservan capacidad multimodal de entrada. El proyecto es de caracter hobby, no esta afiliado a TypeSafe y su interes practico esta en ofrecer decisiones calibradas de baja latencia (69-130 ms por llamada de cinco preguntas en una RX 7700S) en hardware de consumo.

La relevancia actual es doble: por un lado, demuestra un patron de uso poco comun de los LLM, la clasificacion por lectura de logits en lugar de decodificacion autoregresiva; por otro, documenta el destilado de un servicio propietario hacia pesos abiertos Apache-2.0, lo que plantea cuestiones de licencia que el propio autor advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (atencion estandar y linear-attention) con adaptadores LoRA fusionados |
| Parametros totales | 1.942.653.248 (variante fast-2b); variante instant-0.8b: no disponible con precision |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens efectivos en entrenamiento (filas mas largas descartadas); contexto nativo de Qwen3.5: no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada); Q4/Q5/Q6 posibles via conversion propia, no verificadas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repo para el conteo de parametros |
| Modelos base | Qwen/Qwen3.5-2B y Qwen/Qwen3.5-0.8B |
| Vision | proyectores mmproj de Qwen3.5 sin entrenar (F16 para 2B, BF16 para 0.8B) |
| Modo de salida | softmax sobre logits de letras de opcion, sin generacion de texto |

## Arquitectura y entrenamiento

El modelo parte de los pesos de Qwen3.5 en sus variantes de 2B y 0.8B, que combinan capas de atencion completa con capas de linear-attention. Sobre esa base se aplico un LoRA de rango 32 y alpha 32 en todas las proyecciones de atencion, linear-attention y MLP, que posteriormente se fusiono en los pesos base y se exporto a GGUF en Q8_0. Solo se entrenaron los pesos del modelo de lenguaje: los proyectores de vision se mantienen intactos y funcionales.

El entrenamiento consistio en una sola pasada sobre 16.000 ejemplos (2B) y 24.000 ejemplos (0.8B), con learning rate 2e-4, acumulacion de gradiente de 16 pasos y precision bf16, ejecutado en una unica GPU RX 7700S mediante PyTorch ROCm. La funcion de perdida es una entropia cruzada suave entre la distribucion objetivo y las probabilidades del modelo sobre las letras de las opciones, usando exactamente el mismo prompt que en inferencia. El orden de las opciones se baraja en cada ejemplo para evitar que una letra concreta aprenda una respuesta. La mezcla de datos fue 70% filas `yuri_v3` de jev-distill-corpus-v3 (etiquetadas con las probabilidades del propio Jev 1.13), 15% filas `openjev_v2` del mismo corpus y 15% filas de razonamiento dificil de Open-Jev-v1.1 con etiquetas gold. JevBench no se uso en entrenamiento.

## Capacidades

- Clasificacion de estado y pregunta en un conjunto cerrado de opciones, devolviendo probabilidades calibradas sobre cada letra.
- Preguntas de si/no mediante dos opciones fijas (`true`/`false`), con enunciado configurable.
- Puntuacion ordinal sobre escalas: las opciones se listan de menor a mayor y se anade la instruccion de puntuar segun los niveles.
- Enrutamiento y triaje: elegir categoria entre opciones como facturacion o envio.
- Entrada multimodal: al conservar los proyectores de vision de Qwen3.5, puede procesar imagenes como parte del estado (no entrenado especificamente para ello).
- No soporta tool calling, function calling ni razonamiento multi-paso: no genera texto ni llamadas a herramientas.
- No soporta agentes autonomos; su papel es el de componente de decision dentro de un agente externo.
- Multilingue: no disponible; la model card declara solo ingles.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto del ticket como estado y una lista de categorias como opciones, el modelo devuelve la probabilidad de cada categoria; con 130 ms por llamada de cinco preguntas en una RX 7700S es viable en linea sobre CPU/GPU de consumo.
- Triaje de correo o mensajes: clasificar en opciones como urgente, normal o spam, aprovechando que la salida es una distribucion y permite fijar umbrales de confianza.
- Decisiones de NPC en videojuegos: el estado del mundo se serializa a JSON y el modelo elige entre acciones predefinidas; la variante instant-0.8b a 69 ms por llamada encaja en bucles de simulacion.
- Verificacion de afirmaciones (si/no): comprobar si un texto cumple una condicion con las opciones `true`/`false`, util en pipelines de validacion de contenido.
- Puntuacion ordinal de calidad: evaluar respuestas o resenas en una escala de niveles ordenados, obteniendo una distribucion sobre los niveles en lugar de una etiqueta unica.
- Guardarraíles y moderacion ligera: decidir si una peticion debe bloquearse o derivarse, con la ventaja de que las probabilidades permiten auditar el margen de decision.
- Clasificacion sobre capturas o imagenes: al mantener el proyector de vision, puede recibir una imagen como parte del estado para decisiones simples, aunque sin entrenamiento especifico en esa modalidad.

## Benchmarks y rendimiento

| Modelo | JevBench (231 items) | Facil /48 | Estandar /72 | Dificil /111 | Llamada de 5 preguntas |
|---|---|---|---|---|---|
| marq-fast-2b | 163 | 48 | 63 | 52 | 130 ms |
| Qwen3.5-2B sin entrenar | 148 | 48 | 49 | 51 | 132 ms |
| marq-instant-0.8b | 147 | 48 | 55 | 44 | 69 ms |
| Qwen3.5-0.8B sin entrenar | 127 | 47 | 38 | 42 | 141 ms |
| Jev 1.13 (referencia) | 200 | no disponible | no disponible | no disponible | no disponible |

Latencia medida en una RX 7700S (8 GB) con el backend Vulkan de llama.cpp, con un estado de aproximadamente 200 tokens y cinco preguntas. En 300 filas reservadas etiquetadas por el propio Jev, la concordancia con la respuesta top de Jev paso del 47% al 80% en el 2B y del 36% al 80,7% en el 0.8B.

## Requisitos de hardware

- VRAM estimada: unos 2,1 GB para `marq-fast-2b-Q8_0.gguf` y unos 0,8 GB para `marq-instant-0.8b-Q8_0.gguf`; sumar 0,7 GB si se carga el proyector de vision del 2B.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o mas, incluidas GTX 1650, RTX 3050, RX 6600 y superiores.
- GPU recomendadas para produccion: cualquier GPU con soporte llama.cpp; el autor solo valido AMD + Linux con backend Vulkan (RX 7700S). No hay datos publicados para A100, H100 o RTX 4090.
- Despliegue: llama.cpp es el unico runtime probado; Ollama o servidores compatibles con GGUF deberian funcionar pero no estan verificados. La via recomendada es el CLI `marq serve` del proyecto Marquand, que gestiona prompt, lectura de letras y calibracion.
- Latencia: 130 ms (2B) y 69 ms (0.8B) por llamada de cinco preguntas en RX 7700S; throughput no disponible.
- CPU: no hay mediciones publicadas; por tamano, ambos modelos son viables en CPU con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marq-fast-2b | 1,94 B | 1024 tokens efectivos | Clasificacion por logits, destilado de Jev | Apache-2.0 | GGUF en HF |
| marq-instant-0.8b | ~0,8 B | 1024 tokens efectivos | Clasificacion por logits, destilado de Jev | Apache-2.0 | GGUF en HF |
| Qwen3.5-2B (base) | 2 B | no disponible | LLM generativo multimodal | Apache-2.0 | HF |
| Jev 1.13 (System One, TypeSafe) | no disponible | no disponible | Decision como servicio | Propietaria | API |

La comparacion relevante es contra el modelo base sin ajustar, que obtiene 148 frente a 163 en JevBench con el mismo coste de latencia, y contra el servicio propietario Jev, que sigue por delante (200 frente a 163) especialmente en el tramo dificil. No se conocen otros modelos abiertos de clasificacion por lectura de logits con los que comparar directamente.

## Limitaciones y advertencias

- Son modelos pequenos y mucho mas debiles que Jev en tareas que requieren razonamiento real; el tramo dificil de JevBench es donde mas se nota la diferencia.
- No generan texto: cualquier uso que espere una respuesta redactada fallara. La salida es una distribucion sobre letras de opcion.
- Dependen de un formato de prompt exacto (plantilla de chat de Qwen3.5 con etiquetas think vacias y lectura de logits en la primera posicion); desviarse de el degrada o invalida la salida.
- Solo probados con llama.cpp en AMD + Linux; no hay validacion en CUDA, macOS ni entornos de produccion a gran escala.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion estructural: al ser clasificadores, el fallo se manifiesta como una asignacion de probabilidad erronea, potencialmente con alta confianza, no como texto inventado.
- Licencia de los datos: las etiquetas `yuri_v3` se generaron llamando a la API de TypeSafe; el autor advierte de revisar los terminos de TypeSafe antes de un uso comercial. Los pesos son Apache-2.0, igual que las bases Qwen3.5.
- Proyecto hobby sin afiliacion con TypeSafe AI; no hay garantias de mantenimiento ni soporte.
- Las filas de mas de 1024 tokens se descartaron en entrenamiento, por lo que estados largos no estan cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-m-0099/marquand
- Repositorio del proyecto Marquand: https://github.com/a-m-0099/marquand
- Dataset jev-distill-corpus-v3: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Dataset Open-Jev-v1.1: https://huggingface.co/datasets/ZefanCai/Open-Jev-v1.1
- Proyector de vision del 0.8B (lmstudio-community): https://huggingface.co/lmstudio-community/Qwen3.5-0.8B-GGUF
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
