# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario master-is-six y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture of Experts (MoE), orientado a generacion de texto, razonamiento, codigo, matematicas, vision, agentes y roleplay. El autor lo presenta como un modelo "post-entrenado" mediante SFT y RL, con un enfoque "uncensored" (sin censura) y una variante de referencia "enhanced".

El modelo declara 55.964.637.040 parametros totales segun los pesos en safetensors, aunque su denominacion comercial es "35B-A3B", lo que sugiere 35 mil millones de parametros con aproximadamente 3 mil millones activos por token (el dato exacto de parametros activos no se detalla en la informacion disponible). El repositorio ocupa 113,7 GB y esta disponible en formato safetensors para la libreria transformers. El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face.

Su relevancia radica en combinar un modelo base MoE multimodal con un post-entrenamiento orientado a eliminar restricciones de contenido, lo que lo hace atractivo para casos de roleplay, generacion creativa y experimentacion, pero tambien plantea caveats importantes de seguridad y cumplimiento. Los benchmarks declarados por el autor muestran resultados notables en IFEval, GSM8K, ARC-Challenge y HumanEval+, aunque no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, familia Qwen4 (qwen4_moe) |
| Parametros totales | 55.964.637.040 (segun safetensors) |
| Parametros activos | no disponible (denominacion "35B-A3B" sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (referencia a Q8_0 en benchmarks) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4 MoE de Alibaba (etiqueta qwen4_moe), un transformer con mezcla de expertos y capacidad multimodal image-text-to-text. La denominacion "35B-A3B" indica un diseno de aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, aunque los pesos reales en safetensors suman 55,96 mil millones de parametros, discrepancia que la informacion disponible no aclara. El modelo incorpora una etiqueta "mtp" (multi-token prediction), lo que sugiere decodificacion especulativa o prediccion multi-token como innovacion tecnica.

El post-entrenamiento declarado incluye SFT (supervised fine-tuning) y RL (reinforcement learning), con una variante "enhanced-reference" y un modo "uncensored" que elimina filtros de contenido del modelo base. Los benchmarks se reportan con "effort=off" y referencia Q8_0, lo que indica que las evaluaciones se realizaron sobre una version cuantizada a 8 bits con el modo de esfuerzo de razonamiento desactivado. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion de codigo (declarado en benchmarks HumanEval+ con Pass@1 del 90,24 % en Plus y 95,73 % en Base).
- Razonamiento matematico (GSM8K con 93,1 % de exact match estricto).
- Razonamiento cientifico (ARC-Challenge con 96,33 % de accuracy).
- Seguimiento de instrucciones (IFEval con 83,73 % de prompt-level strict accuracy).
- Capacidades de vision (pipeline image-text-to-text, modalidad multimodal).
- Soporte de agentes y tool calling (etiquetas "agent" y "coding").
- Roleplay y generacion creativa sin restricciones de contenido (enfoque "uncensored").
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento con "effort" configurable (los benchmarks usan effort=off).
- Prediccion multi-token (etiqueta "mtp").

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste "uncensored" permite conversaciones de personaje sin filtros de contenido, adecuado para plataformas de ficcion interactiva y juegos de rol textual donde el modelo base rechazaria ciertos temas.
- Generacion de codigo en produccion: con Pass@1 del 90,24 % en HumanEval+ y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests y revisar pull requests.
- Asistencia matematica y cientifica: sus resultados en GSM8K (93,1 %) y ARC-Challenge (96,33 %) lo hacen util para tutoria automatizada y resolucion de problemas paso a paso en entornos educativos.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas y documentos escaneados combinando vision y razonamiento textual en un solo modelo.
- Agentes autonomos multi-paso: las etiquetas "agent" y "coding" junto con tool calling permiten construir agentes que planifican, invocan herramientas y ejecutan tareas encadenadas.
- Generacion creativa sin restricciones: escritura de guiones, dialogos y contenido editorial donde se requiere libertad tematica, con la advertencia de que el operador debe asumir la moderacion.
- Experimentacion en investigacion: util para estudiar el efecto del post-entrenamiento RL/SFT sobre el comportamiento de un MoE multimodal y comparar con el modelo base Qwen4-35B-A3B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con referencia Q8_0 y effort=off:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (Full, N=541) | Prompt-Level Strict Accuracy | 83,73 |
| GSM8K (Full, N=1.319) | Exact Match (Strict) | 93,1 |
| ARC-Challenge (Full, N=1.172) | Accuracy | 96,33 |
| EvalPlus HumanEval+ (Full, N=164) | Pass@1 (Plus) | 90,24 |
| EvalPlus HumanEval+ (Full, N=164) | Pass@1 (Base) | 95,73 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 112 GB solo para pesos (55,96 mil millones de parametros), inviable en GPU consumer.
- VRAM estimada en cuantizacion Q8_0: alrededor de 56-60 GB, requiere GPU de 80 GB (A100, H100) o multiples GPU.
- VRAM estimada en cuantizacion Q4: alrededor de 28-32 GB, posible en una RTX 5090 (32 GB) o A6000 (48 GB) con margen limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU para precision completa.
- No cabe en GPU consumer de 24 GB (RTX 4090, 3090) salvo cuantizaciones muy agresivas con offloading a CPU, con latencia elevada.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama para cuantizaciones GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored | 55,96 B (MoE, ~3B activos) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (MoE, ~3B activos) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano MoE | no disponible | no disponible | no disponible | no disponible |

La comparacion de rendimiento con el modelo base u otros MoE de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de contenido, lo que puede generar respuestas inapropiadas, ofensivas o peligrosas; el operador debe implementar moderacion propia.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de verificacion independiente de los benchmarks.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue.
- Discrepancia entre la denominacion "35B-A3B" y los 55,96 mil millones de parametros reales en safetensors; conviene validar el consumo real de memoria antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir normativas de moderacion en determinadas jurisdicciones.
- Repositorio de 113,7 GB, lo que exige almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- IFEval (dataset): https://huggingface.co/datasets/google/IFEval
- GSM8K (dataset): https://huggingface.co/datasets/openai/gsm8k
- ARC-Challenge (dataset): https://huggingface.co/datasets/allenai/ai2_arc
- EvalPlus HumanEval+ (dataset): https://huggingface.co/datasets/evalplus/humanevalplus
