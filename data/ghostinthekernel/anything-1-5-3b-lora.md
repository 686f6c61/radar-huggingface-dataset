# ghostinthekernel/Anything-1.5-3B-LoRA

## Resumen

Anything-1.5-3B-LoRA es un ajuste fino mediante LoRA del modelo saidutta69/Qwen2.5-Coder-3B-Instruct-heretic, que a su vez deriva del Qwen2.5-Coder-3B-Instruct de Alibaba. Lo publica el usuario ghostinthekernel en Hugging Face bajo licencia Apache 2.0. El modelo se presenta como un adaptador LoRA entrenado con Unsloth, la libreria de optimizacion de entrenamiento que acelera el fine-tuning de modelos transformer.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only denso) y el sesgo hacia generacion de codigo de la familia Qwen2.5-Coder, pero la model card no aporta informacion sobre el dataset de ajuste, los hiperparametros del entrenamiento ni las capacidades especificas que se pretendian mejorar con el LoRA. El repositorio ocupa 0,3 GB, un tamano coherente con un adaptador LoRA mas los ficheros de configuracion, y no con un modelo completo.

Su relevancia practica es limitada por la ausencia de documentacion y de benchmarks, pero resulta interesante como ejemplo de fine-tuning ligero sobre un modelo de codigo de 3.000 millones de parametros que cabe en GPU de consumo. La etiqueta "heretic" en el modelo base sugiere un ajuste orientado a reducir rechazos o restricciones de alineamiento, aunque no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 3.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el Qwen2.5-Coder-3B-Instruct base soporta hasta 32.768 tokens, segun documentacion de Alibaba, no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible en el repositorio; al ser pesos safetensors de LoRA, admite fusion y posterior cuantizacion a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | Ingles (segun etiqueta del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre saidutta69/Qwen2.5-Coder-3B-Instruct-heretic, que a su vez es un ajuste del Qwen2.5-Coder-3B-Instruct. La arquitectura subyacente es la de Qwen2: un transformer decoder-only con atencion por query-key-value agrupada (GQA), normalizacion RMSNorm y activacion SwiGLU. El entrenamiento del adaptador se realizo con Unsloth, lo que segun la model card permitio entrenar "2x mas rapido" que una implementacion estandar, aunque no se detalla el hardware utilizado.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o rejection sampling. Tampoco se documentan innovaciones tecnicas propias del ajuste. La etiqueta "heretic" del modelo base apunta a un fine-tuning orientado a reducir el comportamiento de rechazo (refusal) tipico de los modelos alineados, pero no hay detalles publicados sobre como se aplico ni con que datos.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del Qwen2.5-Coder-3B-Instruct.
- Razonamiento basico y resolucion de problemas de programacion de complejidad baja o media.
- Relleno de codigo (fill-in-the-middle) y completado en linea, si el ajuste no lo ha degradado.
- Soporte de tool calling y function calling heredado del modelo base instruct de Qwen2.5, no verificado en este ajuste.
- Capacidades multilingues limitadas: la etiqueta del repositorio solo declara ingles, aunque el modelo base soporta mas idiomas.
- No se documenta modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Asistente de autocompletado en editores de codigo: el modelo, con 3.000 millones de parametros, puede desplegarse en local para sugerir lineas y funciones en tiempo real, con latencia baja en GPU de consumo.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede proponer casos de prueba en Python, JavaScript u otros lenguajes, aprovechando su entrenamiento sobre repositorios publicos.
- Explicacion de codigo heredado: el modelo puede resumir funciones y describir su comportamiento, util para documentar bases de codigo sin comentarios.
- Traduccion entre lenguajes de programacion: conversiones sencillas entre Python, JavaScript y similares, con revision humana posterior.
- Prototipado de scripts y utilidades CLI: generacion rapida de scripts de automatizacion para tareas de administracion de sistemas o procesamiento de ficheros.
- Experimentacion en investigacion sobre alineamiento: al derivar de un modelo "heretic", sirve como caso de estudio para analizar como el fine-tuning ligero modifica las tasas de rechazo, con las cautelas eticas correspondientes.
- Base para nuevos ajustes LoRA: al ser un adaptador pequeno (0,3 GB), puede fusionarse y reutilizarse como punto de partida para fine-tunings especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no hay datos que permitan comparar el rendimiento del ajuste con el del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 6-7 GB para los pesos del modelo fusionado, mas overhead de activaciones y cache KV.
- Cuantizacion a 8 bits: aproximadamente 3,5-4 GB de VRAM.
- Cuantizacion a 4 bits (GGUF Q4_K_M): aproximadamente 2-2,5 GB de VRAM, lo que permite ejecucion en GPUs de consumo con 4 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para despliegues con concurrencia alta.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en fp16 y en tarjetas con 4 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI tras fusionar los pesos, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anything-1.5-3B-LoRA | 3.000 M | No disponible (base: 32.768) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16.000 M (2.400 M activos, MoE) | 128.000 tokens | DeepSeek License | Hugging Face |

El ajuste de ghostinthekernel no aporta datos publicos de rendimiento que permitan situarlo frente al Qwen2.5-Coder-3B-Instruct original; en la practica, su interes radica en el comportamiento modificado del ajuste "heretic" mas que en mejoras medibles de capacidad.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinacion en la generacion de codigo: el modelo puede producir APIs inexistentes o fragmentos que no compilan.
- El ajuste "heretic" del modelo base puede reducir los rechazos ante peticiones problematicas, lo que aumenta el riesgo de generar contenido inapropiado o inseguro; no se recomienda su uso directo en produccion sin filtros adicionales.
- Idiomas: la etiqueta solo declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se confirma que el ajuste conserve la ventana de 32.768 tokens del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base "heretic" puede tener condiciones adicionales no documentadas en este repositorio.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- El repositorio contiene solo el adaptador LoRA; es necesario cargar el modelo base para utilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ghostinthekernel/Anything-1.5-3B-LoRA
- Modelo base: https://huggingface.co/saidutta69/Qwen2.5-Coder-3B-Instruct-heretic
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
