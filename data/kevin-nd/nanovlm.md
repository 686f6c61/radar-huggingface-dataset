# kevin-nd/nanoVLM

## Resumen

nanoVLM es un modelo de vision-lenguaje (VLM) minimalista desarrollado por el usuario kevin-nd, derivado del modelo base nanoVLM-222M de lusxvr. Su proposito principal es servir como plataforma de experimentacion e investigacion: toda la arquitectura y la logica de entrenamiento caben en aproximadamente 750 lineas de codigo en PyTorch puro, lo que lo convierte en una referencia didactica para entender como se construye y entrena un VLM multimodal desde cero.

El modelo combina un codificador de imagen basado en ViT (SigLIP-B/16-224-85M) con un modelo de lenguaje causal ligero (SmolLM2-135M), dando lugar a un total de 222.119.648 parametros. Esta arquitectura de dos torres conectadas es la habitual en los VLM modernos, pero aqui se reduce al minimo imprescindible para mantener la legibilidad del codigo y la viabilidad del entrenamiento en hardware modesto.

Es relevante ahora como punto de partida para quienes quieren modificar la arquitectura, experimentar con estrategias de alineamiento vision-lenguaje o estudiar el pipeline completo de un modelo multimodal sin la complejidad de un sistema de produccion. No esta pensado como modelo de uso general, sino como banco de pruebas reproducible con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM de dos torres: ViT SigLIP-B/16-224-85M (vision) + SmolLM2-135M (lenguaje causal) |
| Parametros totales | 222.119.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

nanoVLM sigue un diseno clasico de VLM de dos torres: un codificador visual ViT SigLIP-B/16-224-85M que procesa imagenes de 224x224 en parches de 16x16, y un decoder de lenguaje causal SmolLM2-135M que genera texto condicionado a los tokens visuales proyectados. La conexion entre ambas torres se realiza mediante una proyeccion que mapea las representaciones visuales al espacio de embeddings del modelo de lenguaje. La implementacion completa, incluyendo el codigo de entrenamiento, ocupa aproximadamente 750 lineas de PyTorch puro.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El enfasis del proyecto esta en la simplicidad y la trazabilidad del codigo, no en optimizaciones de rendimiento.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) mediante el pipeline declarado.
- Descripcion de imagenes y respuesta a preguntas visuales basicas, limitada por el tamano del modelo de lenguaje subyacente (135M parametros).
- Procesamiento de imagenes de 224x224 con el codificador SigLIP-B/16.
- Capacidades multilingues: no documentadas; dependen del modelo SmolLM2-135M base.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision avanzada, audio: no disponible.

## Casos de uso

- Investigacion y docencia sobre arquitecturas VLM: el modelo sirve para estudiar linea a linea como se conecta un codificador visual con un decoder de lenguaje, gracias a sus ~750 lineas de codigo en PyTorch puro.
- Prototipado rapido de pipelines multimodales: al ser un modelo de 222M parametros, permite iterar en local sobre tareas de image-to-text sin infraestructura pesada.
- Experimentacion con estrategias de alineamiento vision-lenguaje: investigadores pueden modificar la proyeccion entre torres o el esquema de congelacion de pesos y reentrenar en GPU de consumo.
- Base para fine-tuning en dominios acotados: con licencia MIT, se puede ajustar sobre datasets pequenos de descripcion de imagenes medicas, industriales o de producto.
- Generacion de descripciones automaticas de imagenes en entornos de bajo recursos: su tamano permite desplegarlo en dispositivos con poca VRAM para tareas de captioning simple.
- Benchmark de referencia para comparar tecnicas de entrenamiento: sirve como linea base reproducible frente a variantes modificadas del propio codigo.
- Educacion en despliegue de modelos multimodales: util para demostrar el flujo completo desde safetensors hasta inferencia con la libreria `nanovlm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,45 GB solo para pesos (222M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: la model card indica el uso de la libreria `nanovlm` con `VisionLanguageModel.from_pretrained("kevin-nd/nanoVLM")`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanoVLM (kevin-nd) | 222M | no disponible | MIT | Hugging Face |
| nanoVLM-222M (lusxvr) | 222M | no disponible | no disponible | Hugging Face (modelo base) |
| SmolVLM-256M (Hugging Face) | ~256M | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| moondream2 | ~1.9B | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, licencia y disponibilidad porque no hay datos de rendimiento publicados para nanoVLM en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion.
- Capacidad limitada por el decoder de 135M parametros: razonamiento, conocimiento factual y generacion long-form son debiles.
- Riesgo elevado de alucinacion en descripciones de imagenes y respuestas a preguntas visuales.
- Sesgos: no documentados, pero heredados de los datos de entrenamiento de SigLIP y SmolLM2, no auditados en esta variante.
- Idiomas: no especificados; el rendimiento fuera del ingles puede ser pobre.
- Longitud de contexto: no documentada, lo que impide planificar casos de uso con entradas largas.
- Sin soporte documentado de tool calling ni de modos de razonamiento extendido.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones y garantias hace desaconsejable su uso en entornos regulados sin validacion propia.
- Dependencia de la libreria `nanovlm` y del repositorio de GitHub para la carga; no hay integracion estandar con ecosistemas como transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin-nd/nanoVLM
- Modelo base nanoVLM-222M: https://huggingface.co/lusxvr/nanoVLM-222M
- Repositorio GitHub: https://github.com/huggingface/nanoVLM
- Especificacion de model cards: https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
- Guia de model cards: https://huggingface.co/docs/hub/model-cards
