# LuffyTheFox/Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF

## Resumen

Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF es una cuantizacion en formato GGUF (con pesos BF16) de un modelo derivado de la familia Qwen3.5, en su variante MoE de 35B de parametros totales y 3B activos (35B-A3B). El modelo procede de la cadena de derivaciones HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive, una version "uncensored" del Qwen3.5 multimodal original, y ha sido procesado por LuffyTheFox con un algoritmo propio denominado "Genesis", que aplica tecnicas de estadistica matematica sobre los tensores para reparar bloques corruptos, ajustar escalas y estabilizar el espectro de pesos sin reentrenar.

El modelo es relevante porque combina tres caracteristicas: arquitectura MoE con atencion hibrida (se observan tensores `ssm_conv1d`, `ssm_alpha`, `ssm_beta` y `ssm_out`, propios de capas de espacio de estados), soporte multimodal de imagen-texto (pipeline `image-text-to-text`) y una modificacion de pesos orientada a eliminar comportamientos de rechazo y mejorar la adherencia al system prompt. El repositorio ocupa 70,3 GB y contiene 34.660.610.688 parametros en pesos completos.

La propuesta del autor es que la "reparacion" de bloques nulos y desajustes de escala (con presupuesto de perturbacion inferior al 1% de la norma de Frobenius) hace que el modelo obedezca mejor las instrucciones del system prompt sin anadir conocimiento nuevo. Es un modelo experimental, no oficial, orientado a usuarios que necesitan inferencia local sin filtros de contenido y con control fino del comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas MoE y capas SSM (se infieren tensores `ssm_*` y `ffn_*_exps`), multimodal imagen-texto |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos en GGUF); no se documentan otras cuantizaciones en la informacion proporcionada |
| Idiomas soportados | ingles, chino, multilingue (segun tags de la model card; no hay lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer hibrido con mezcla de expertos (MoE): los tensores `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps` aparecen por bloque junto a tensores `ffn_*_shexp` (expertos compartidos), lo que confirma un diseno MoE con expertos compartidos y enrutador. Ademas, la presencia de tensores `ssm_conv1d`, `ssm_alpha`, `ssm_beta` y `ssm_out` en los bloques 0, 1 y 10 indica capas de espacio de estados (SSM) intercaladas con capas de atencion (`attn_qkv`, `attn_gate`, `attn_q`, `attn_k`, `attn_v`, `attn_output`). El modelo es multimodal: el pipeline declarado es `image-text-to-text`, por lo que integra un codificador de vision y proyeccion al espacio de texto.

El entrenamiento original corresponde a la familia Qwen3.5 de Alibaba, sobre la que HauhauCS aplico una modificacion "uncensored" (no se documentan detalles del dataset ni del metodo de alineacion en la informacion disponible). LuffyTheFox aplica despues el algoritmo "Genesis", una intervencion numerica sobre los bytes de los pesos que: rellena bloques nulos (por ejemplo, `blk.0.ffn_down_exps.weight` tenia un 41,4% de ceros y se rellenaron 111.244.814 elementos), corrige desajustes de escala (factores α entre 0,58 y 0,66 en `ssm_conv1d` de los bloques 36-38) y reduce la deriva de distribucion medida como distancia de Wasserstein W1 frente a tensores pares (de 0,0025 a 0,0009 en `blk.36.ssm_conv1d.weight`). El enrutador MoE se deja intacto deliberadamente por su fragilidad. La perturbacion se limita a un presupuesto del 1% de la norma de Frobenius. El autor cita el paper arXiv:2605.29843 como base parcial del metodo.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, chino y otros idiomas segun los tags).
- Razonamiento y matematicas (capacidades heredadas de la familia Qwen3.5; no hay benchmarks publicados en la informacion disponible).
- Generacion de codigo (heredada de la familia base; sin datos verificados en la ficha).
- Comprension de imagenes y respuesta en texto (`image-text-to-text`): el modelo acepta imagenes como entrada junto a texto.
- Modo "uncensored": pesos modificados para reducir rechazos y aumentar la adherencia al system prompt.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente local sin filtros de contenido: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo con GPU de 24 GB o mas, ofreciendo respuestas sin rechazos para investigacion de seguridad, red teaming o analisis de contenido sensible.
- Analisis de imagenes en entornos privados: al ser multimodal, permite describir, clasificar o extraer informacion de imagenes sin enviar datos a APIs externas, util en entornos con requisitos de confidencialidad.
- Evaluacion de tecnicas de reparacion de pesos: investigadores que estudian el efecto del algoritmo Genesis pueden comparar este modelo con el base HauhauCS para medir cambios en adherencia al system prompt y estabilidad numerica.
- Generacion de codigo asistida en local: con 3B parametros activos, la inferencia es rapida en GPU consumer; adecuado para autocompletado y generacion de scripts en pipelines de desarrollo sin conexion.
- Chat multilingue para atencion interna: soporta ingles y chino con calidad razonable; util para equipos distribuidos que necesitan un asistente propio sin coste por token.
- Experimentacion con MoE hibrido SSM+atencion: el modelo sirve como banco de pruebas para estudiar el comportamiento de arquitecturas hibridas con cuantizacion BF16 en GGUF.
- Prototipado de agentes conversacionales: aunque no se documenta tool calling, la ventana de contexto (no disponible) y el formato GGUF permiten integrarlo en frameworks de chat multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~70 GB de pesos, por lo que requiere al menos 80 GB de VRAM (A100 80GB, H100 80GB) o descarga a RAM del sistema con llama.cpp.
- GPU recomendadas: A100 80GB o H100 80GB para BF16 completo; en consumer GPU no cabe en BF16 (una RTX 4090 de 24 GB no puede cargar los 70 GB), salvo con cuantizaciones adicionales no documentadas en esta ficha.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF); vLLM y TGI no soportan GGUF de forma nativa, aunque podrian usarse con los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles; con 3B parametros activos se espera una velocidad de generacion alta en GPU, pero no hay mediciones publicadas.
- El repositorio ocupa 70,3 GB, por lo que el almacenamiento en disco debe contemplar ese tamano mas margen para el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF BF16 | MoE hibrido SSM+atencion, multimodal, pesos reparados con Genesis |
| HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B | no disponible | Apache 2.0 | safetensors (base) | Modelo base sin la reparacion Genesis; mismo linaje uncensored |
| Qwen3.5-35B-A3B (oficial) | 35B / 3B | no disponible | Apache 2.0 | safetensors | Version oficial con alineacion de seguridad estandar |
| no disponible | - | - | - | - | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "uncensored": los pesos han sido modificados para reducir rechazos, lo que implica mayor riesgo de generar contenido sensible, danino o inexacto sin advertencias; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La reparacion Genesis es una intervencion numerica no validada por terceros; no hay benchmarks que confirmen que la adherencia al system prompt mejora realmente ni que no se degrade el conocimiento del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo derivado con pesos alterados, la fiabilidad factual no esta verificada.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin medirla empiricamente.
- Idiomas: la lista detallada no esta disponible; los tags solo indican ingles, chino y multilingue, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la cadena de derivaciones pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar las licencias de HauhauCS y del Qwen3.5 original.
- El algoritmo Genesis rellena bloques nulos con valores derivados estadisticamente; aunque el autor afirma preservar el conocimiento, no hay evidencia independiente de que no se introduzcan artefactos.
- El enrutador MoE se deja intacto, pero los expertos reparados podrian alterar el equilibrio de carga del enrutamiento en produccion.
- Formato GGUF BF16: no es el formato mas eficiente para servidores; para despliegues con vLLM o TGI conviene usar los safetensors del modelo base.
- Repositorio de 70,3 GB: requiere infraestructura de almacenamiento y transferencia considerable.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive
- Perfil del autor del base: https://huggingface.co/HauhauCS
- Paper citado por el autor: https://arxiv.org/pdf/2605.29843
- Discord del autor: https://discord.gg/SZ5vacTXYf
