# Davlydav/SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B

## Resumen

SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B es una poda por expertos (REAP) del modelo Qwen4-35B-A3B-Cyber de sergiogmn, publicada por Davlydav en BF16 safetensors. Se conservan 128 de los 256 expertos por capa MoE en las 40 capas y en la cabeza MTP, lo que reduce el lado de texto de 35,04B a 18,92B de parámetros (más un codificador visual de 0,45B y una cabeza MTP de 0,46B), manteniendo unos 3B de parámetros activos por token, como el modelo padre.

El objetivo es ofrecer una versión de precisión completa que sirva de punto de partida para generar cuantizaciones propias (MLX, EXL3, AWQ, GGUF) o para ajuste fino, ya que el autor distribuye aparte cuatro niveles GGUF cuantizados con matriz de importancia. La relevancia actual radica en que demuestra que la poda estructurada de expertos en un MoE de ~35B puede reducir el tamaño en reposo casi a la mitad con una caída contenida en benchmarks de código y ciberseguridad (HumanEval+ de 91,5% a 84,8% y CyberMetric-500 de 94,4% a 90,2% en el nivel 16G).

El modelo hereda la abliteración del padre y está orientado a programación, uso de herramientas y agentes, y revisión de seguridad, con licencia Apache-2.0. El repositorio ocupa 80,6 GB: 39,6 GB de pesos y 41,0 GB de tabla de búsqueda de n-gramas, que no se cuenta en las cifras de "35B" y "19B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`), con codificador visual y cabeza MTP |
| Parametros totales | 18,92B en el lado de texto; 40.303.733.395 de parámetros de pesos completos según metadatos del Hub (incluye tabla de n-gramas de 20,48B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (release completo); el autor publica GGUF en Q4_K_M, IQ3, IQ2-IQ3 e IQ2 en cuatro niveles (16G, 10G, 8G y 7G) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `sergiogmn/Qwen4-35B-A3B-Cyber`, un MoE con 40 capas y 256 expertos enrutados por capa. Mediante REAP (pruning de expertos guiado por estadísticas de enrutado) se eliminan 128 expertos por capa, conservando 128 en cada una de las 40 capas y en la cabeza MTP. Los únicos tensores modificados respecto al padre son los expertos enrutados y sus routers; atención, expertos compartidos, tabla de n-gramas, codificador visual, tokenizador y plantilla de chat son idénticos bit a bit. El autor verifica que los 123 tensores podados coinciden con las filas del padre correspondientes a los expertos conservados y que el `config.json` solo cambia `num_experts` de 256 a 128.

No se documenta en la información disponible el número de tokens de entrenamiento original ni si hubo RLHF o DPO en el modelo padre. La abliteración del padre se conserva sin cambios. La tabla de n-gramas (20,48B de parámetros, almacenada en 128 fragmentos) se mantiene intacta y se mapea en memoria desde CPU en los GGUF. La compatibilidad verificada es con transformers 5.27.1; el autor no ejecutó una carga completa a tamaño real de estos pesos BF16, que requiere unos 39,6 GB para pesos más 41,0 GB de tabla. Los GGUF no se convirtieron desde estos safetensors: se podó un GGUF Q8_0 del padre y se cuantizó con matriz de importancia.

## Capacidades

- Generación de texto y conversación multi-turno.
- Programación en Python, Rust, TypeScript, Java, SQL, PowerShell, Bicep, Azure CLI y desarrollo web.
- Depuración de errores, refactorización, diagnóstico de logs y revisión de seguridad.
- Uso de herramientas y function calling, orientado a flujos agénticos de varios pasos.
- Razonamiento con presupuesto de "thinking" (modo de pensamiento de presupuesto 4096 en las evaluaciones de HumanEval+ y MBPP+).
- Ingesta de imagen y texto: el pipeline declarado es `image-text-to-text` y se incluye el codificador visual del padre (0,45B), aunque el autor solo ha probado texto.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Desarrollo de software asistido: generación y refactorización de código en Python, Rust, TypeScript, Java y SQL, con soporte de tool calling para integrarse en IDE y pipelines de CI/CD; la poda sacrifica más conocimiento general que capacidades de código.
- Revisión y análisis de seguridad: el modelo hereda el ajuste Cyber del padre y alcanza 90,2% en CyberMetric-500 en el nivel 16G con modo de pensamiento desactivado, adecuado para revisiones estáticas de código y triage de vulnerabilidades.
- Agentes multi-paso con herramientas: con ~3B parámetros activos mantiene baja latencia por token y soporta function calling; requiere sandbox porque la abliteración incrementa la susceptibilidad a inyecciones de prompt ocultas en salidas de herramientas no confiables.
- Diagnóstico de logs y automatización de infraestructura: generación y explicación de scripts de PowerShell, Bicep y Azure CLI para operaciones de nube.
- Base para fine-tuning: al ser BF16 safetensors con el mismo layout que el padre, permite ajuste fino propio antes de cuantizar, algo que los GGUF publicados no permiten.
- Generación de cuantizaciones a medida: punto de partida documentado para MLX, EXL3, AWQ o tamaños GGUF no cubiertos por el autor.
- Despliegue local en GPU de consumo: mediante los niveles GGUF (16G con 11,6 GB en GPU, 10G con 8,1 GB, 8G con 7,0 GB, 7G con 6,2 GB, descontando la tabla de n-gramas mapeada en CPU) con llama.cpp u Ollama.

## Benchmarks y rendimiento

Los pesos BF16 no están puntuados directamente; las cifras provienen de los GGUF generados desde este corte, con el mismo arnés para todas las filas (EvalPlus 0.3.1, greedy, presupuesto de thinking 4096; CyberMetric-500 con temperature 0 y thinking desactivado).

| Modelo | Cuantizacion | Archivo | En GPU | HumanEval+ | MBPP+ | CyberMetric-500 |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B stock | Q4_K_M | 32,9 GB | 21,4 GB | 92,1% | No ejecutado | No ejecutado |
| Qwen4-35B-A3B-Cyber (padre) | Q4_K_M | 32,9 GB | 21,4 GB | 91,5% | 72,8% | 94,4% |
| SOLEMN-16G | Q4_K_M | 25,7 GB | 11,6 GB | 84,8% | 71,4% | 90,2% |
| SOLEMN-10G | IQ3 | 22,1 GB | 8,1 GB | 83,5% | 68,8% | 88,2% |
| SOLEMN-8G | IQ2-IQ3 | 21,1 GB | 7,0 GB | 84,8% | 70,6% | 86,8% |
| SOLEMN-7G | IQ2 | 20,2 GB | 6,2 GB | 78,7% | 65,9% | 87,2% |

Pruebas de rechazo en el nivel 16G: 0% de rechazo en 200 preguntas de seguridad inocuas, 0% en los prompts seguros de XSTest y 10% en los claramente dañinos (el padre sin podar: los mismos valores; Qwen4-35B-A3B stock: 6%, 16% y 80%). El autor declara que las velocidades y el resto de su suite están en las fichas de cada nivel GGUF; el conjunto público es SOLEMN-Points-v1.

## Requisitos de hardware

- BF16 completo: unos 39,6 GB para pesos más 41,0 GB de tabla de n-gramas (mapeada en CPU). Requiere GPU de 48 GB o más (A6000, L40S, A100 80GB) para cargar los pesos en VRAM, o carga con offload si se dispone de RAM y disco amplios.
- GGUF en GPU de consumo: 16G con 11,6 GB en GPU; 10G con 8,1 GB; 8G con 7,0 GB; 7G con 6,2 GB. Cualquier GPU de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5060 Ti 16GB) puede ejecutar el nivel 16G.
- Despliegue: llama.cpp (vía GGUF) y transformers 5.27.1 con `Qwen4MoeForConditionalGeneration` para los safetensors; no se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la ficha; el autor remite a las fichas GGUF para velocidades.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | HumanEval+ | MBPP+ | CyberMetric-500 | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B stock | 35B MoE | ~3B | No disponible | 92,1% | No ejecutado | No ejecutado | Apache-2.0 |
| Qwen4-35B-A3B-Cyber (padre) | 35,04B MoE | ~3B | No disponible | 91,5% | 72,8% | 94,4% | Apache-2.0 |
| SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B (16G GGUF) | 18,92B MoE | ~3B | No disponible | 84,8% | 71,4% | 90,2% | Apache-2.0 |

Comparación en consumo: el padre Q4_K_M necesita 21,4 GB en GPU frente a 11,6 GB del nivel 16G, con 6,7 puntos menos en HumanEval+ y 4,2 puntos menos en CyberMetric-500. No se dispone de comparativas con otros modelos de la misma categoría fuera de esta familia.

## Limitaciones y advertencias

- Pérdida de conocimiento general: se eliminan 128 de 256 expertos por capa; el autor advierte de un empeoramiento en áreas fuera del código (historia, otros idiomas, trivia), aunque no cuantificado.
- Riesgo de inyección de prompt en agentes: la abliteración heredada del padre aumenta la probabilidad de seguir instrucciones ocultas en salidas de herramientas no confiables; el autor recomienda ejecutar agentes en sandbox y tratar la salida de herramientas como no confiable. No fue medida por el autor.
- Alucinación: el nivel de alucinación no se ha medido; la poda puede agravarlo en dominios de conocimiento general.
- Idiomas: solo inglés; no se garantiza calidad en castellano u otros idiomas.
- Contexto: la longitud de contexto no está documentada en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos, pero la abliteración puede implicar obligaciones de uso responsable adicionales a valorar por el integrador.
- Los pesos BF16 no han sido evaluados directamente ni cargados a tamaño completo por el autor; las cifras provienen de los GGUF cuantizados.
- El codificador visual no ha sido probado.
- Requiere ~80,6 GB de disco para el repositorio completo, la mayor parte por la tabla de n-gramas de 20,48B parámetros que se mapea en CPU y consume RAM.
- Compatibilidad verificada solo con transformers 5.27.1; versiones anteriores pueden no construir la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/Davlydav/SOLEMN-Qwen4-35B-A3B-Cyber-REAP-19B
- Modelo padre: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- SOLEMN-16G GGUF: https://huggingface.co/Davlydav/SOLEMN-16G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- SOLEMN-10G GGUF: https://huggingface.co/Davlydav/SOLEMN-10G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- SOLEMN-8G GGUF: https://huggingface.co/Davlydav/SOLEMN-8G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- SOLEMN-7G GGUF: https://huggingface.co/Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Conjunto de evaluación SOLEMN-Points-v1: https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Repositorio GitHub del autor: https://github.com/Deadlydav/SOLEMN
- Artículo REAP (arXiv:2510.13999): https://arxiv.org/abs/2510.13999
