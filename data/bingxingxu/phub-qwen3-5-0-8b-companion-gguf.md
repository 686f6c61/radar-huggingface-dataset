# BingXingXu/PHub-Qwen3.5-0.8B-Companion-GGUF

## Resumen

PHub-Qwen3.5-0.8B-Companion-GGUF es un ajuste fino experimental en LoRA de texto sobre Qwen3.5-0.8B, orientado a conversacion de acompanamiento en juegos y «companion» en chino (zh). Lo publica el usuario BingXingXu bajo el prefijo del proyecto PHub, y se distribuye unicamente en formato GGUF Q4_K_M para su ejecucion con llama.cpp en Android mediante descarga bajo demanda de ficheros individuales.

El modelo hereda la arquitectura y los 772.845.888 parametros del Qwen3.5-0.8B base, pero el ajuste se limita a un adaptador LoRA de rango 8 y alpha 16 entrenado durante dos epocas y fusionado en las capas del lenguaje. El repositorio (1,6 GB) contiene tres variantes cuantizadas (V2, V3 y V4) de aproximadamente 547 MB cada una, identificadas por tamano y SHA-256 para su verificacion en cliente. Solo admite entrada de texto: no hay proyector de vision pese a que el modelo base sea multimodal.

Su relevancia es acotada: no es un modelo generalista, sino un piloto de nicho para respuestas cortas y conversacionales en chino dentro de la aplicacion PHub Android. La propia model card advierte que se trata de un experimento pequeno con riesgos conocidos de repeticion de interlocutor, confusion de actores y errores en terminologia de juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B base, no especificado en detalle) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, via llama.cpp) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 1,6 GB |
| Tamano de fichero (V2/V3/V4) | 547.313.824 / 547.313.888 / 547.313.888 bytes |
| Version base | Qwen/Qwen3.5-0.8B (commit 2fc06364715b967f1860aea9cf38778875588b17) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y aplica un ajuste fino con LoRA de texto (rango 8, alpha 16) durante dos epocas sobre las capas del lenguaje. Tras fusionar el adaptador, los pesos se convierten a GGUF Q4_K_M con llama.cpp. No se incluye proyector de vision, por lo que el modelo resultante es exclusivamente de texto.

Los datos varian por version. La V2 es un piloto pequeno con 106 ejemplos (46 pares curados de LCCC Base, 10 salidas de profesor y 50 de asistente), supervisando solo la respuesta final. La V3 incorpora 32 dialogos de entrenamiento multi-turno con acciones dinamicas, y la V4 amplia a 2.084 dialogos multi-turno de entrenamiento mas 86 de validacion, con material de LCCC, reescrituras, salidas de profesor y ejemplos escritos a mano, empleando un adaptador de segunda ronda. No se reportan volumenes de tokens ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino, en respuestas breves y reactivas.
- Dialogo multi-turno orientado a acompanamiento en partidas de juego (V3 y V4).
- Emision de acciones dinamicas experimentales (marcadores de accion), aunque la propia card advierte que pueden ser invalidos.
- Memoria de personaje y continuacion de conversacion (mejorada en V4, segun la card).
- Uso con tasa de muestreo recomendada: temperatura 0,4, top-k 20, top-p 0,9, repeticion 1, existencia/frecuencia 0.
- Recomendacion de desactivar el razonamiento extendido (etiquetas think) en uso normal.
- No soporta vision pese al modelo base; no se indica soporte de tool calling ni function calling.
- Solo idioma chino: no hay evidencia de capacidades multilingues.

## Casos de uso

- Integracion en PHub Android como motor local de respuestas cortas: el APK descarga un unico GGUF de ~547 MB, verifica tamano y SHA-256, y ejecuta inferencia con llama.cpp sin servidor remoto.
- Reacciones a eventos de juego: el modelo (especialmente V4) responde a los eventos del juego con comentarios y marcadores de accion, adecuado para interactividad de baja latencia en el dispositivo.
- Chat de acompanamiento de bajo coste: con menos de 800 millones de parametros en Q4_K_M cabe en memoria de movil y consumo limitado, apto para sesiones conversacionales en chino.
- A/B testing interno entre versiones: el repositorio conserva V2, V3 y V4 para comparar calidad y estabilidad, util en una evaluacion de producto.
- Dataset base para experimentos de ajuste: al ser Apache-2.0 y derivar de Qwen3.5-0.8B, sirve como punto de partida para quienes quieran repetir el ajuste y evaluar tecnicas de LoRA conversacional.
- Pruebas de despliegue en llama.cpp: el paquete permite validar pipelines GGUF Q4_K_M en entornos sin GPU dedicada y sin conectividad.
- Evaluacion de seguridad y alucinacion en chatbots de nicho: la card documenta fallos concretos (confusion de actor, terminologia de juego), util para disenar tests de robustez antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe los conjuntos de entrenamiento y validacion y emite advertencias cualitativas tras revisiones humanas.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; el fichero Q4_K_M ocupa 547.313.824 bytes (~522 MiB), de modo que la inferencia cabe en un presupuesto de alrededor de 1 GB de memoria RAM o VRAM sumando activaciones y contexto.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion local en Android mediante llama.cpp, no se documentan pruebas en GPU.
- Caben en GPU de consumo: si, por tamano cabe en practicamente cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) que soporte llama.cpp con CUDA, aunque no hay pruebas publicadas.
- Despliegue: llama.cpp (formato nativo GGUF), y teoricamente cualquier runtime GGUF compatible; Ollama y vLLM no estan documentados con este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PHub-Qwen3.5-0.8B-Companion-GGUF | 772.845.888 | no disponible | Apache-2.0 | GGUF (Q4_K_M), tres versiones | Ajuste LoRA en chino, solo texto, experimental |
| Qwen/Qwen3.5-0.8B (base) | mismo (deriva de el) | no disponible en la informacion | no disponible | Hugging Face | Modelo base multimodal (incluye vision); companion elimina el proyector |
| no disponible | | | | | No se han encontrado otros modelos equivalentes en la informacion aportada |

## Limitaciones y advertencias

- Es un piloto muy pequeno: la V2 se entrena con 106 ejemplos y la V4 con 2.084 dialogos; la generalizacion fuera de ese dominio es incierta.
- Riesgo alto de alucinacion y de errores en el estado de juego: la card recomienda explicitamente no confiar en el modelo para estado de juego preciso ni para consejos de seguridad.
- Sesgos y comportamientos defectuosos documentados: sobreuso de apodos, confusion entre interlocutores, identidad de actor incorrecta, incomprension de emociones y emision de marcadores de accion invalidos.
- Limitacion de idioma: solo chino (zh); no hay soporte multilingue documentado ni capacidades de vision, pese al base.
- Dependencia del muestreo recomendado (temperatura 0,4, top-k 20, top-p 0,9) y consejo de desactivar el razonamiento extendido; con otros parametros no se garantiza calidad.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene confirmar compatibilidad de la licencia del modelo base Qwen3.5-0.8B, no detallada en la informacion disponible.
- Distribucion exclusiva en GGUF Q4_K_M: no se ofrecen pesos safetensors ni otras cuantizaciones; los ficheros deben verificarse por SHA-256 en el cliente.
- Uso en produccion desaconsejado sin evaluacion propia; la model card indica explicitamente que se pruebe segun el escenario real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BingXingXu/PHub-Qwen3.5-0.8B-Companion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset LCCC: https://huggingface.co/datasets/thu-coai/lccc
- Referencia LCCC (Wang et al., 2020): citada en la model card; enlace directo no disponible
