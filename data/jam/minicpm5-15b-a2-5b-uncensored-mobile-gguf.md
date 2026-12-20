# jam/MiniCPM5-15B-A2.5B-uncensored-mobile-GGUF

## Resumen

MiniCPM5-15B-A2.5B-uncensored-mobile-GGUF es una cuantización GGUF de precisión mixta del modelo MiniCPM5-15B-A2.5B en su variante abliterated (sin mecanismos de rechazo), publicada por el usuario jam. El modelo base es un transformer de mezcla de expertos (MoE) de 15.002.556.640 parámetros totales y 2.500 millones de parámetros activos por token, desarrollado originalmente por OpenBMB, y posteriormente modificado por master-is-six para eliminar el comportamiento de rechazo.

La relevancia de esta ficha radica en su enfoque de despliegue en dispositivo: el archivo GGUF ocupa 6,69 GB y está diseñado para ejecutarse en llama.cpp sin parches, con un esquema de precisión mixta que asigna 3 bits a los expertos enrutados y formatos superiores (IQ4_XS, Q4_K, Q6_K) a atención, capas de salida y routers. Además, reduce el número de expertos activos por token de 16 a 10, lo que rebaja el peso leído por token a aproximadamente 1,06 GB, un factor crítico para la velocidad de escritura en móviles limitados por ancho de banda de memoria.

El modelo está orientado a generación de texto conversacional en inglés y chino, con licencia Apache 2.0, y su uso principal es la inferencia local en Android y otros entornos con memoria restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe), 28 bloques, 160 expertos por bloque desde el segundo bloque |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (2.5B) por token |
| Longitud de contexto | 8192 tokens (configuración de ejemplo en llama-server) |
| Tipos de cuantizacion | Precisión mixta: Q3_K (expertos enrutados), IQ4_XS (atención query/gate/output), Q4_K (capa de salida y embeddings), Q6_K (expertos compartidos, feed-forward del primer bloque, key/value), F32 (routers) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (418 tensores, 6.690.482.752 bytes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 28 bloques y 160 expertos por bloque a partir del segundo bloque. En esta cuantización se activan 10 expertos por token en lugar de los 16 del modelo original, un ajuste que el autor describe como un dial configurable mediante `--override-kv minicpm5_moe.expert_used_count=int:12`. El modelo base fue entrenado por OpenBMB; la variante abliterated fue producida por master-is-six eliminando el comportamiento de rechazo, y esta build GGUF fue cuantizada por jam a partir del GGUF de 8 bits y la matriz de importancia de mradermacher.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La innovación principal de esta build es la cuantización de precisión mixta con matriz de importancia (imatrix) y la reducción del número de expertos activos para optimizar el ancho de banda de memoria en dispositivos móviles.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y conocimiento general (evaluado con MMLU, ARC-Challenge y GSM8K).
- Generación de código (evaluado con 40 funciones Python pequeñas verificadas por tests).
- Modo de pensamiento (thinking) desactivable mediante `chat_template_kwargs` con `enable_thinking: false`; el comportamiento con thinking activado no fue medido.
- Comportamiento sin rechazo (abliterated): el modelo responde a solicitudes que el original rechazaría, según la comprobación de 5 de 5 respuestas.
- Compatibilidad con la API de chat-completions de OpenAI a través de llama-server.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Inferencia local en Android: el archivo de 6,69 GB cabe en memoria de un teléfono de gama alta si la aplicación está en primer plano; se ejecuta con llama.cpp usando solo los núcleos rápidos (`--threads 4 --cpu-mask f0 --cpu-strict 1`) y con el archivo completo residente en memoria para evitar relecturas de almacenamiento.
- Asistente conversacional sin filtros en dispositivo: para aplicaciones que requieren respuestas sin rechazo en inglés o chino, con contexto de 8192 tokens y muestreo configurado con temperatura 0.7, top-p 0.8, top-k 20 y repeat-penalty 1.1.
- Evaluación de modelos abliterated: útil para investigadores que comparan el impacto de la eliminación de rechazo en tareas de conocimiento (MMLU), razonamiento (ARC-Challenge), matemáticas (GSM8K) y código.
- Prototipado de aplicaciones móviles con API compatible con OpenAI: llama-server expone la API de chat-completions, lo que permite integrar el modelo en aplicaciones existentes sin cambios de cliente.
- Ajuste de rendimiento mediante el dial de expertos: el mismo archivo permite activar 12 expertos por token para obtener mayor precisión (97,3% de MMLU frente al 93,4% con 10) a costa de una velocidad ligeramente menor.
- Despliegue en entornos con memoria limitada: la precisión mixta y la reducción de expertos activos lo hacen adecuado para portátiles con CPU y dispositivos con menos de 8 GB de RAM dedicada al modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy, thinking desactivado, mismos prompts y script de evaluación en CPU de portátil. El intervalo de confianza del 95% es de aproximadamente ±4 puntos porcentuales para MMLU (600 preguntas) y ±6 a 7 puntos para ARC-Challenge y MMLU de 150 preguntas.

| Build | MMLU (600) | ARC /150 | MMLU /150 | GSM8K /90 | Code /40 | Refusal check |
|---|---|---|---|---|---|---|
| 16 expertos, formatos similares | 437 (100%) | 131 | 117 | 85 | 38 | 5 de 5 respondidas |
| 12 expertos | 425 (97,3%) | 131 | 119 | 86 | 39 | 5 de 5 respondidas |
| 10 expertos (esta release) | 408 (93,4%) | 126 | 112 | 83 | 36 | 5 de 5 respondidas |
| 8 expertos | 386 (88,3%) | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que la referencia de 16 expertos también está comprimida a un tamaño de archivo similar, por lo que la pérdida frente al modelo original de precisión completa no se midió y probablemente sea algo mayor. El objetivo fijado de antemano era mantener el 90% en cada examen.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo completo ocupa 6,69 GB y debe caber en memoria para evitar relecturas de almacenamiento por token.
- GPU recomendadas: no se especifican GPU concretas; el autor probó en CPU de portátil y en un teléfono Android 17.
- Cabe en GPU de consumo: no se documenta; por tamaño (6,69 GB) podría caber en GPU con 8 GB o más de VRAM, pero no hay datos publicados.
- Opciones de despliegue: llama.cpp sin parches (requiere una versión reciente que conozca la arquitectura `minicpm5_moe`, probada en el commit `cd2112d` del 2026-12-19); llama-server con API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: el autor publica límites superiores teóricos según la tasa de lectura de memoria sostenida: 10 GB/s permitiría hasta 9 tokens/s, 15 GB/s hasta 14 tokens/s y 20 GB/s hasta 19 tokens/s. La velocidad real es menor y no se publican cifras de velocidad en teléfono.
- En Android, una aplicación que no está en pantalla solo puede mantener unos 5 GB en memoria, menos que el archivo, por lo que se espera que funcione bien solo con la app en primer plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-uncensored-mobile-GGUF (esta ficha) | 15B totales, 2.5B activos | 8192 | MMLU 408/600, ARC 126/150, GSM8K 83/90, Code 36/40 (10 expertos) | Apache 2.0 | Hugging Face, GGUF |
| MiniCPM5-15B-A2.5B (original) | 15B totales, 2.5B activos | no disponible | no disponible | no disponible | Hugging Face |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (master-is-six) | 15B totales, 2.5B activos | no disponible | no disponible | no disponible | Hugging Face |
| Build de 16 expertos, formatos similares | 15B totales, 2.5B activos | no disponible | MMLU 437/600, ARC 131/150, GSM8K 85/90, Code 38/40 | Apache 2.0 | Referencia interna del autor |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterated: el comportamiento de rechazo del original fue eliminado, lo que implica que puede generar contenido que el modelo base rechazaría. El autor remite a una sección de uso responsable.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el modelo se evalúa solo en MMLU, ARC-Challenge, GSM8K y código.
- Limitaciones de idioma: solo se declaran inglés y chino; no hay soporte documentado para español ni otros idiomas.
- Limitaciones de contexto: el ejemplo de despliegue usa 8192 tokens; no se documenta la longitud máxima real del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede tener implicaciones legales o de política de contenido según la jurisdicción y el caso de uso.
- Caveats para producción: el archivo debe caber en memoria o la velocidad colapsa; en Android, las apps en segundo plano no pueden mantener suficiente memoria; el comportamiento con thinking activado no fue medido; la pérdida frente al modelo de precisión completa no se midió; la build de 10 expertos pierde aproximadamente un 6,6% de MMLU respecto a la de 16 expertos.
- El autor advierte de que el número de expertos es un dial y que bajar de 10 cuesta demasiado en calidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/jam/MiniCPM5-15B-A2.5B-uncensored-mobile-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante abliterated: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
