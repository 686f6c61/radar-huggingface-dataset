# aflah/Qwen2.5-1.5B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-1.5B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario aflah (con referencias al proyecto Tool-Deference). El modelo se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, con el objetivo declarado de estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas.

Se trata de un modelo de 1.543.714.304 parametros, orientado a generacion de texto y tool calling, con licencia no disponible en los metadatos. Su relevancia radica en ser un artefacto de investigacion reproducible: receta completa publicada (epocas, learning rate, scheduler, atencion FlashAttention 2), codigo asociado en GitHub y una coleccion de checkpoints para analisis de errores en entornos de herramientas. No es un modelo de proposito general, sino una pieza experimental de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, decoder-only) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (contexto nativo de Qwen2.5-1.5B-Instruct: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,1 GB, checkpoint consolidado con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros. El ajuste es de parametros completos (full fine-tuning) en BF16, sin LoRA ni adaptadores, con 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador. La longitud maxima de secuencia es de 4.096 tokens, con packing desactivado, microbatch de 1 por GPU, acumulacion de gradientes de 16 pasos y tamano efectivo de batch de 16. Se usa learning rate de 1e-5 con scheduler coseno, weight decay de 0,1, atencion FlashAttention 2, gradient checkpointing y semilla 42. El entrenamiento se ejecuto en una sola GPU.

Los datos provienen de Tool-Deference/dolci-tool-use-10k-clean: 10.000 trayectorias limpias de uso de herramientas muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. El objetivo experimental del proyecto es medir la "deferencia" del modelo ante respuestas erroneas de herramientas, es decir, si el modelo acepta informacion incorrecta devuelta por una funcion en lugar de detectar el error. El checkpoint publicado es consolidado (no es un estado de entrenamiento fragmentado) e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat (hereda la plantilla de Qwen2.5-1.5B-Instruct).
- Tool calling / function calling: el entrenamiento se centra en trayectorias de uso de herramientas.
- Razonamiento multi-turno dentro de trayectorias de herramientas, con contexto de hasta 4.096 tokens.
- Capacidad de seguir instrucciones conversacionales heredada del modelo base Instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5 soporta varios idiomas, pero no se documenta en esta ficha).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre deferencia a herramientas: el modelo sirve para reproducir experimentos donde se inyectan respuestas erroneas de una herramienta y se mide si el asistente las acepta; su receta publicada y su bajo coste lo hacen adecuado para estudios controlados.
- Evaluacion de robustez en agentes: puede integrarse en pipelines de evaluacion de agentes de tool calling para comparar tasas de deteccion de errores frente al modelo base.
- Prototipado de asistentes con function calling en local: con 1,5B parametros y BF16, cabe en GPU de consumo y permite iterar sobre esquemas de herramientas sin coste de API.
- Generacion de codigo asistida por herramientas: el modelo puede emitir llamadas a funciones en tareas de CI/CD experimental, aunque su tamano lo limita a tareas sencillas.
- Analisis de errores en datasets de trayectorias: util como punto de partida para clasificar donde fallan los modelos al interpretar salidas de herramientas.
- Docencia y formacion: ejemplo reproducible de un pipeline SFT completo (datos, hiperparametros, evaluacion) para ensenar ajuste fino de modelos pequenos.
- Baseline en comparativas de tool calling: referencia de 1,5B para medir el efecto de tecnicas de mitigacion de errores en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB para pesos mas overhead de activaciones; con cuantizacion de 8 bits o 4 bits (no publicada, pero factible con herramientas estandar) bajaría a rangos de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas en BF16 y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera alta velocidad en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-SFT-Clean-Tool-Use | 1,54B | 4.096 en entrenamiento | SFT de tool calling para estudio de deferencia | no disponible | Hugging Face (83 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | no disponible en esta ficha | Instruct generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes de analisis de errores en herramientas | no disponible | Hugging Face (coleccion enlazada) |

La comparativa se limita al modelo base y a la coleccion del mismo proyecto, ya que no hay datos de rendimiento publicados para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Modelo de investigacion: su proposito es estudiar deferencia a errores de herramientas, no es un asistente de produccion validado.
- Riesgo de alucinacion y de aceptar salidas erroneas de herramientas: es precisamente el fenomeno que el proyecto busca medir.
- Contexto de entrenamiento limitado a 4.096 tokens; no hay evidencia de comportamiento fiable por encima de esa longitud.
- Idiomas soportados no documentados en esta ficha; el rendimiento multilingue no esta verificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base.
- Comunidad muy reducida (83 descargas, 0 likes) y fecha de creacion futura en los metadatos (2026-12-17), lo que sugiere un artefacto reciente o con metadatos anomalos.
- No se han publicado pesos cuantizados; el despliegue en entornos con poca VRAM requiere cuantizacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-1.5B-SFT-Clean-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
