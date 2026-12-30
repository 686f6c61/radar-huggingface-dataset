# luokelabs/Qwen3.5-4B-CoreAI-ANE

## Resumen

luokelabs/Qwen3.5-4B-CoreAI-ANE es una version cuantizada y compilada de Qwen/Qwen3.5-4B, publicada por Luoke Labs como release de investigacion, destinada a ejecutar el modelo en el Apple Neural Engine (ANE) mediante Core AI en macOS 27 e iOS 27. El modelo base combina 24 capas Gated DeltaNet con 8 capas de atencion completa con compuerta, empleando etiquetas think desactivadas por defecto en modo greedy.

El objetivo de esta release es demostrar la inferencia on-device sobre ANE con decodificacion especulativa basada en la propia capa MTP del modelo: dos programas ANE (modelo principal y borrador) que trabajan con arboles de tokens, de modo que el host confirma la ruta aceptada. En un Mac mini M6 de 32 GB el resultado es de 73,4 tok/s y 243 mJ por token, aproximadamente 1,85 veces mas rapido que sin borradores y con un 40-50% menos de energia por token; en un iPhone 17 Pro Max con A19 Pro alcanza 34,0 tok/s y 216 mJ por token.

Es relevante ahora porque muestra una alternativa realista de inferencia local para LLM en dispositivos Apple, superando a MLX 4-bit en GPU tanto en velocidad como en eficiencia energetica, con una calidad respecto a bf16 moderada: KL de 0,060 en WikiText-2 y 0,058 en Wikipedia en chino, con una concordancia top-1 del 89,0% y del 87,2% respectivamente. Al ser un release de investigacion no usado en produccion por su autor, no ofrece garantias de soporte ni actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas Gated DeltaNet + 8 capas de atencion completa con compuerta (base Qwen3.5-4B); cargada como programas Core AI para Apple Neural Engine |
| Parametros totales | 4B (según nombre de modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | KV de 2048 filas en el runtime ANE (prompt + respuesta) |
| Tipos de cuantizacion | GPTQ con LUT de 16 entradas por matriz y una escala por fila de salida; atencion k/v INT8 por canal; capas 0-15 INT8 por canal; embeddings en fp16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | Directorios tree_i8x16/ (modelo principal, 8 partes, 2.8 GB), mtp_h64k/ (borrador MTP, 289 MB) y embed_tokens_fp16.npy (248320 x 2560, fp16, 1.27 GB); requiere el runtime del repositorio luokelabs/qwen3.5-4b-ane |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es una arquitectura hibrida con 24 capas Gated DeltaNet y 8 capas de atencion completa con compuerta. Esta release no incorpora entrenamiento nuevo: cuantiza y compila el modelo base con GPTQ, con un LUT de 16 entradas por matriz y una escala por fila de salida, atencion k/v en INT8 por canal y las capas 0-15 en INT8 por canal. La calibracion se realizo con 16 muestras de WikiText-2, 16 de Wikipedia en chino y 32 filas de respuestas de chat generadas por el propio modelo bf16.

La innovacion principal es el esquema de decodificacion especulativa sobre ANE: las entradas llamadas tree_i8x16 con etiquetas t2, t8 y t12 aceptan un arbol de tokens en una sola llamada y devuelven las contribuciones de cada fila a los estados DeltaNet (kh, vn, cum), que el host agrega para la ruta confirmada; una entrada p64 gestiona el prefill. La capa MTP del modelo se compila por separado como segundo programa ANE (fc + una capa de atencion con compuerta + norma, INT8, con una cabeza sobre los 65.536 tokens mas frecuentes) y es la que propone el arbol. El modelo no incorpora datos de entrenamiento ni fases de RLHF o DPO declarados en esta release.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles, con plantilla de chat (chat_template.jinja heredada de Qwen/Qwen3.5-4B).
- Decodificacion especulativa nativa sobre ANE mediante la capa MTP, con arboles de tokens (t2, t8, t12) y confirmacion en host; la salida es el resultado greedy del modelo principal.
- Prefill dedicado en ANE (entrada p64) y contexto KV de hasta 2048 filas.
- Razonamiento segun la familia Qwen3.5 con etiquetas think, aunque en esta release se ejecuta con thinking desactivado.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni soporte multilingue adicional fuera de zh y en.
- Solo decodificacion greedy; no se han publicado opciones de muestreo en el runtime ANE.

## Casos de uso

- Asistente conversacional en iPhone: con 34,0 tok/s en el A19 Pro, 691 tok/s de prefill para 1900 tokens y un pico de memoria de 3,1-3,4 GB, es viable un chat local en el dispositivo sin salir a la nube.
- Asistente de escritorio en macOS: en un Mac mini M6 de 32 GB, con 73,4 tok/s de decodificacion y 243 mJ por token, es adecuado para sesiones de escritura, resumen y respuestas en un entorno con el contexto fijado en 2048 tokens.
- Prototipado de privacidad por diseno: al ejecutarse integramente en ANE, permite procesar texto sensible en chino o ingles sin transmitir datos fuera del dispositivo junto con el modelo.
- Investigacion en inferencia especulativa: los scripts de benchmark y el runtime abierto permiten reproducir y comparar ANE frente a MLX 4-bit en GPU, evaluando el impacto de MTP en velocidad, energia y calidad (KL 0,060 frente a bf16).
- Chat en chino o ingles en dispositivos Apple con baja latencia energica: con un 40-50% menos de energia por token frente a decodificacion sin borradores, es util para apps de memoria y bateria restringidas.
- Integracion de chat ligero en apps iOS/macOS: usando el runtime en Swift (ios/Sources/) se puede incorporar un modelo de 4B de forma local dentro de una app con plantilla de chat Qwen.
- Evaluacion comparativa de cuantizacion GPTQ para ANE: el repo incluye scripts de cuantizacion y benchmarks para analizar la degradacion de calidad con capas 0-15 en INT8 y KV en INT8.

## Benchmarks y rendimiento

| Escenario | Metrica | ANE + MTP | MLX 4-bit + MTP (mejor) | MLX 4-bit |
|---|---|---:|---:|---:|
| Mac mini M6 32 GB, 12 chats x 128 tokens | Concordancia con bf16 | 90,7% | 90,3% | 90,3% |
| Mac mini M6 | Decodificacion | 73,4 tok/s | 60,4 tok/s | 51,6 tok/s |
| Mac mini M6 | Decodificacion tras prompt de ~1700 tokens | 71,4 tok/s | 57,7 tok/s | 50,2 tok/s |
| Mac mini M6 | Energia neta por token | 243 mJ | 452 mJ | 395 mJ |
| Mac mini M6 | Memoria (incremento en el equipo) | 4,1 GB | no disponible | 3,8 GB |
| iPhone 17 Pro Max (A19 Pro), 12 chats | Decodificacion (ANE + MTP arbol 3-2-1) | 34,0 tok/s | no aplica | 13,9 tok/s |
| iPhone 17 Pro Max | Decodificacion sin borradores | 18,2 tok/s | no aplica | 13,9 tok/s |
| iPhone 17 Pro Max | Prefill (1900 tokens) | 691 tok/s | no aplica | 266 tok/s |
| iPhone 17 Pro Max | Energia neta por token sin cable | 216 mJ | no aplica | 583-614 mJ |
| iPhone 17 Pro Max | Pico de memoria de la app | 3,1-3,4 GB | no aplica | 4,8 GB |

Calidad del modelo frente a bf16, en modo greedy y thinking desactivado: KL de 0,060 en WikiText-2 y 0,058 en Wikipedia en chino, con top-1 del 89,0% y del 87,2% (MLX 4-bit, para comparar: KL de 0,079 y 0,074, con top-1 del 86,1% y del 84,2%).

## Requisitos de hardware

- Hardware probado: Mac mini M6 con 32 GB (macOS 27.0.1) e iPhone 17 Pro Max con A19 Pro (iOS 27.2). El autor indica que un M3 Pro no ejecuta el modelo en ANE; otros chips no estan probados.
- VRAM/memoria: incremento de 4,1 GB en el sistema en Mac frente a 3,8 GB con MLX 4-bit; en iPhone, pico de memoria de la app de 3,1-3,4 GB frente al limite de 6 GB del 17 Pro Max con el entitlement de memoria aumentada.
- Cabe en dispositivos Apple con ANE compatible, no en GPU consumer convencionales: el runtime no es CUDA ni requiere GPU de escritorio.
- Despliegue: Core AI sobre ANE, con runtime Python (tree_ane.py, mtp/mtp_ane.py) y Swift (ios/Sources/) del repositorio luokelabs/qwen3.5-4b-ane. La primera carga compila los programas para ANE (unos minutos, una vez por version de OS).
- Espacio en disco: mantener al menos 15 GB libres, ya que macOS expulsa programas compilados con poco espacio y la carga falla con nilError; el repo ocupa 4,6 GB.
- Latencia y throughput: 73,4 tok/s de decodificacion en Mac mini M6 y 34,0 tok/s en iPhone 17 Pro Max con arbol 3-2-1; prefill de 691 tok/s en el iPhone para 1900 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en M6 / iPhone | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| luokelabs/Qwen3.5-4B-CoreAI-ANE | 4B | 2048 filas KV | 73,4 tok/s / 34,0 tok/s, 243 / 216 mJ por token | Apache-2.0 | Hugging Face + repo GitHub |
| Qwen/Qwen3.5-4B (bf16) | 4B | no disponible | Referencia de calidad; no ejecuta en ANE | Apache-2.0 | Hugging Face |
| Qwen3.5-4B con MLX 4-bit | 4B | no disponible | 60,4 tok/s (con MTP) / 13,9 tok/s | Apache-2.0 (base) | Requiere runtime MLX |
| luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE | 0,8B | no disponible | No disponible | Apache-2.0 (base) | Hugging Face, sister release |
| luokelabs/Qwen3.5-9B-CoreAI-ANE | 9B | no disponible | No disponible | Apache-2.0 (base) | Hugging Face, sister release |

## Limitaciones y advertencias

- Release de investigacion de Luoke Labs: no se usa en sus productos y no hay garantias de soporte ni de actualizaciones.
- Compatibilidad de hardware muy restringida: solo probado en un Mac mini M6 de 32 GB (macOS 27.0.1) y un iPhone 17 Pro Max (iOS 27.2); el M3 Pro no lo ejecuta en ANE y otros chips y versiones de OS no han sido probados. Hay que ejecutar check.py en un chip o build nuevo.
- Contexto limitado: la historia KV es de 2048 filas entre prompt y respuesta, muy por debajo de modelos de 4B de la competencia orientados a contexto largo.
- Solo decodificacion greedy; no hay soporte documentado de muestreo, ni tool calling ni agentes.
- La cabeza borradora solo conoce 65.536 tokens: los tokens mas raros nunca se proponen; el modelo principal si puede generarlos.
- Riesgo de alucinacion no medido; la cuantizacion GPTQ con capas 0-15 en INT8 y KV en INT8 introduce perdida de calidad (concordancia con bf16 del 87-89%), insuficiente para tareas de alta precision como matematica exhaustiva o codigo critico.
- Idiomas limitados a chino e ingles; no se declara soporte de otros idiomas.
- Dependencia del runtime exacto del repositorio: las entradas de arbol devuelven contribuciones DeltaNet que el host debe agregar; no es un checkpoint portable a vLLM, llama.cpp ni Ollama.
- Licencia Apache-2.0 igual que Qwen/Qwen3.5-4B; se deben conservar LICENSE y NOTICE con la atribucion a Alibaba Cloud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-4B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de runtime, cuantizacion y benchmarks: https://github.com/luokelabs/qwen3.5-4b-ane
- Metodologia y tablas de resultados: https://github.com/luokelabs/qwen3.5-4b-ane/blob/main/docs/results.md
- Release hermana 0.8B: https://huggingface.co/luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE
- Release hermana 9B: https://huggingface.co/luokelabs/Qwen3.5-9B-CoreAI-ANE
