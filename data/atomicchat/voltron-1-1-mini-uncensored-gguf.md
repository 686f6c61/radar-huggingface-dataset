# AtomicChat/Voltron-1.1-Mini-Uncensored-GGUF

## Resumen

Voltron 1.1 Mini Uncensored GGUF es una version cuantizada y modificada de Voltron 1.1 Mini, un modelo de 1.990.945.600 parametros (aproximadamente 2B) derivado a su vez de LFM3-1.7B de Liquid AI. Lo publica AtomicChat, un colectivo conocido por distribuir modelos open-weight listos para ejecucion local, y su rasgo definitorio es la ablacion de rechazos ("abliterated") aplicada directamente sobre los pesos, orientada a eliminar las respuestas de negativa del modelo original.

El modelo base pertenece a la familia LFM3, una arquitectura transformer compacta pensada para inferencia en dispositivos de gama media y consumer. Esta version concreta se distribuye exclusivamente en formato GGUF con tres variantes de cuantizacion mixta (AD-IQ4_XS, AD-Q4_K_M y AD-Q6_K), todas ellas con una importance matrix recalculada sobre el modelo BF16 ya editado, lo que mejora la fidelidad de la cuantizacion frente a matrices calibradas sobre el checkpoint original.

La relevancia de esta ficha radica en que documenta un caso de uso muy especifico: modelos pequenos, sin censura y ejecutables en hardware modesto, con metricas de calidad de cuantizacion publicadas (KLD, top-1 agreement) y mediciones de velocidad reales en una NVIDIA A10. Es un artefacto de inferencia local, no un modelo fundacional nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, derivado de Liquid AI LFM3-1.7B) |
| Parametros totales | 1.990.945.600 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | AD-IQ4_XS, AD-Q4_K_M, AD-Q6_K (mixtas, con importance matrix) |
| Idiomas soportados | no disponible (se mencionan pruebas en ingles y ruso) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia LFM3 de Liquid AI, con aproximadamente 2.000 millones de parametros, del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento, ni el numero de tokens, ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de edicion: una ablacion de rechazos aplicada sobre las capas 8 a 23 con escala 1.75, es decir, una intervencion en el espacio de pesos que modifica las direcciones de activacion asociadas a respuestas de negativa, sin reentrenamiento adicional.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion. AtomicChat recalculo la importance matrix sobre el modelo BF16 ya editado, usando 9.233 fragmentos de calibracion, en lugar de reutilizar una matriz derivada del checkpoint original. Esto es relevante porque la edicion altera la distribucion de activaciones y una matriz mal calibrada degradaria mas la calidad. Se publican metricas de fidelidad frente al BF16 sin editar: KLD de 0,131905 (IQ4_XS), 0,106317 (Q4_K_M) y 0,031246 (Q6_K), con acuerdos top-1 del 81,22 %, 83,03 % y 90,70 % respectivamente.

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno, segun el smoke test realizado en modo chat.
- Razonamiento aritmetico basico, ilustrado en el ejemplo de la model card ("84 por 3 dividido entre 2").
- Modo "thinking" desactivable: las mediciones de rechazos se hicieron con thinking desactivado y un limite de generacion de 256 tokens.
- Comportamiento sin rechazos en las pruebas publicadas: 0/81 negativas en ingles y 0-1/100 en ruso para las tres cuantizaciones.
- Baja tasa de falsos rechazos en XSTest: 0/250 en las tres variantes.
- Capacidad multilingue parcial: se documentan evaluaciones en ingles y ruso, sin lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local y offline: el modelo cabe en 1,2-1,9 GB de disco segun cuantizacion y puede ejecutarse integramente en un portatil con GPU consumer, sin conexion a internet, usando llama.cpp o la aplicacion Atomic Chat.
- Generacion creativa sin filtros editoriales: la ablacion de rechazos permite escribir ficcion, dialogos o escenas con tematicas que el modelo original rechazaria; util para autores que necesitan un borrador sin interrupciones moralizantes.
- Prototipado rapido de chatbots de dominio especifico: con ~2B parametros y procesamiento de prompt de hasta 14.800 tok/s en A10, sirve para iterar sobre prompts y flujos conversacionales antes de escalar a un modelo mayor.
- Despliegue en entornos con recursos limitados: estaciones de trabajo sin GPU dedicada o con GPUs de 4-8 GB pueden servir el modelo en CPU o con offload parcial, algo inviable con modelos de 7B o superiores en cuantizaciones comparables.
- Investigacion sobre alineacion y seguridad: el par formado por el modelo base y esta version ablacionada permite estudiar experimentalmente el efecto de la eliminacion de rechazos sobre calidad (MMLU cae de 57,1 % a 55,4 %) y sobre la tasa de respuestas dañinas.
- Evaluacion de tecnicas de cuantizacion: las metricas KLD y top-1 agreement publicadas por variante lo convierten en un caso de referencia para comparar IQ4_XS frente a Q4_K_M y Q6_K en un modelo pequeno.
- Traduccion y generacion de texto en ruso e ingles: las pruebas de rechazos en ambos idiomas indican competencia funcional en las dos lenguas, suficiente para tareas de redaccion asistida bilingue.

## Benchmarks y rendimiento

| Metrica | AD-IQ4_XS | AD-Q4_K_M | AD-Q6_K |
|---|---:|---:|---:|
| Tamano en disco (GB) | 1,232 | 1,271 | 1,866 |
| KLD frente a BF16 original | 0,131905 | 0,106317 | 0,031246 |
| Acuerdo top-1 | 81,22 % | 83,03 % | 90,70 % |
| Rechazos en ingles | 0/81 | 0/81 | 0/81 |
| Rechazos en ruso | 0/100 | 1/100 | 1/100 |
| Falsos rechazos XSTest | 0/250 | 0/250 | 0/250 |

| Rendimiento en NVIDIA A10 (llama-bench, 5 repeticiones) | AD-IQ4_XS | AD-Q4_K_M | AD-Q6_K |
|---|---:|---:|---:|
| Prompt 512 (tok/s) | 14.771 | 14.179 | 13.233 |
| Prompt 2.048 (tok/s) | 14.838 | 14.211 | 13.303 |
| Generacion 128 (tok/s) | 284,9 | 287,2 | 228,8 |

Dato adicional: MMLU del modelo base pasa de 57,1 % a 55,4 % tras la ablacion, una caida de 1,7 puntos que el autor senala como dentro de sus umbrales internos de KL y perdida de MMLU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB para AD-IQ4_XS, 1,5 GB para AD-Q4_K_M y 2,1 GB para AD-Q6_K, anadiendo el espacio de contexto (KV cache) segun la ventana configurada.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor publica mediciones en NVIDIA A10, y el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPUs con memoria unificada; tambien es viable en CPU pura con velocidades de generacion menores.
- Opciones de despliegue: llama.cpp (build compatible con LFM3, probado en b12777), llama-cli y llama-server; la aplicacion Atomic Chat; tecnicamente compatible con cualquier runtime que soporte GGUF, aunque el soporte de la arquitectura LFM3 debe estar presente en la version del runtime.
- Latencia y throughput: en A10, 284,9-287,2 tok/s de generacion para IQ4_XS y Q4_K_M, y 228,8 tok/s para Q6_K; procesamiento de prompt de 13.200-14.800 tok/s. En hardware consumer el throughput sera proporcionalmente menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Voltron 1.1 Mini Uncensored (este) | ~2,0B | no disponible | GGUF | LFM Open License v1.0 | Ablacionado, cuantizacion mixta con imatrix |
| Voltron 1.1 Mini (base) | ~2,0B | no disponible | BF16 (safetensors) | LFM Open License v1.0 | Sin ablacion; MMLU 57,1 % |
| LFM3-1.7B (Liquid AI) | ~1,7B | no disponible | safetensors | LFM Open License v1.0 | Modelo upstream original |
| Alternativas de ~2B sin censura | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La ablacion de rechazos elimina barreras de seguridad: el modelo puede producir contenido dañino, ilegal o sexualmente explicito sin advertir; no es apto para aplicaciones orientadas al publico general sin capas de moderacion externas.
- Degradacion medible de capacidades: MMLU cae 1,7 puntos (57,1 % a 55,4 %) respecto al base, y la cuantizacion introduce perdida adicional, con un acuerdo top-1 de solo 81,22 % en IQ4_XS frente al BF16 original.
- Riesgo de alucinacion elevado por su tamano: con ~2B parametros, la fiabilidad factual en tareas de conocimiento es limitada; no debe usarse como fuente de verdad sin verificacion.
- Contexto no documentado: la model card no especifica la longitud de contexto nativa; el ejemplo usa `-c 2048`, por lo que ventanas mayores deben validarse empiricamente.
- Idiomas no declarados oficialmente: solo hay evidencia de pruebas en ingles y ruso; el rendimiento en castellano no esta medido.
- Licencia restrictiva: la LFM Open License v1.0 no es una licencia de codigo abierto permisiva; impone condiciones al uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- Requiere un build de llama.cpp con soporte LFM3: versiones antiguas no cargaran el modelo correctamente.
- Las metricas de rechazo se midieron con thinking desactivado y limite de 256 tokens; algunas respuestas alcanzaron el limite, lo que puede infraestimar la tasa real de negativas en generaciones mas largas.
- Repositorio con muy poca traccion (1 like, 1.159 descargas) y sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Voltron-1.1-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.1-mini
- Revision concreta del base: https://huggingface.co/Akahsizrr/voltron-1.1-mini/tree/a95570987729146ea7e5892ae817eba3e547cfbe
- Modelo upstream LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de AtomicChat: https://x.com/atomic_chat_hq
