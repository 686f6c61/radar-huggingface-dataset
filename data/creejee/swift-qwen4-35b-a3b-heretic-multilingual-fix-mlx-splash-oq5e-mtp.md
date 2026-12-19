# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen
Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp es una cuantizacion de 5 bits en formato MLX del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario CreeJee. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mezcla de expertos), segun indica la etiqueta qwen4_moe, y el pipeline declarado es image-text-to-text, lo que apunta a capacidades multimodales de entrada de imagen y texto.

La ficha se centra en una variante cuantizada orientada a ejecucion local en Apple Silicon mediante la libreria MLX, con un build denominado oQ5e-mtp y soporte de decodificacion especulativa por multi-token prediction (etiqueta mtp). El autor menciona ademas modificaciones propias bajo las etiquetas Heretic (44 writers), Baguvics v1.0 y LPFchan v3.2, sin documentar en detalle su funcionamiento en la informacion disponible.

La relevancia de esta publicacion es limitada: se trata de una cuantizacion derivada, con 0 descargas y 0 likes en el momento de la consulta, licencia Apache-2.0 y un tamano de repositorio de 42.0 GB. No se dispone de model card completa ni de resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen4_moe); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre sugiere 35B totales y A3B activos, sin verificar) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 5 bits (build oQ5e-mtp), formato MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 42.0 GB |

## Arquitectura y entrenamiento
El modelo base se etiqueta como qwen4_moe, lo que indica una arquitectura transformer con mezcla de expertos. El repositorio es una cuantizacion de 5 bits en MLX, denominada oQ5e-mtp, con soporte de multi-token prediction (mtp) segun las etiquetas. El autor describe el build como "Authentic 5-bit oQ5e-mtp MLX-Splash" con un tamano de aproximadamente 39.1 GiB completo y aproximadamente 24.7 GiB con "SSD N-gram Offload".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Las modificaciones propias del autor (Heretic con 44 writers, Baguvics v1.0, LPFchan v3.2) no estan documentadas en la informacion proporcionada, por lo que no es posible describir su efecto tecnico.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), segun la etiqueta del repositorio.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el nombre incluye "Multilingual", pero no se detallan los idiomas soportados.
- Decodificacion especulativa mediante multi-token prediction (etiqueta mtp).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso
- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion de 5 bits permiten ejecutar el modelo en equipos con memoria unificada de Apple, usando el build completo (~39.1 GiB) o la variante con SSD N-gram Offload (~24.7 GiB) para reducir el consumo de memoria.
- Prototipado de aplicaciones multimodal: al declarar el pipeline image-text-to-text, puede emplearse para tareas de descripcion de imagenes o preguntas sobre imagenes en entornos de desarrollo locales.
- Experimentacion con decodificacion especulativa: la etiqueta mtp permite evaluar el impacto de multi-token prediction en latencia y throughput dentro del ecosistema MLX.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la calidad de un build de 5 bits frente al modelo base ukisai/Swift-Qwen4-35B-A3B en tareas de generacion de texto.
- Chat conversacional local: el pipeline conversational permite integrarlo en interfaces de chat de escritorio para macOS sin depender de servicios en la nube.
- Investigacion sobre modificaciones de pesos: las etiquetas Heretic, Baguvics y LPFchan indican un modelo modificado, util para estudiar el efecto de ajustes personalizados sobre el comportamiento del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: aproximadamente 39.1 GiB para el build completo y aproximadamente 24.7 GiB con SSD N-gram Offload, segun la model card.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (memoria unificada).
- Compatibilidad con GPU consumer: no confirmada para GPUs NVIDIA; en Apple Silicon, el build completo requiere equipos con al menos ~40 GiB de memoria unificada y la variante con offload al menos ~25 GiB.
- Opciones de despliegue: libreria MLX (library_name: mlx); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp | No disponible (nombre sugiere 35B totales / ~3B activos) | No disponible | MLX safetensors 5 bits | Apache-2.0 | Hugging Face, 0 descargas |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos Qwen4 MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; al ser una cuantizacion de 5 bits, puede presentar degradacion respecto al modelo base.
- Limitaciones de contexto o idioma: no disponibles; el nombre sugiere soporte multilingue, pero no se especifican idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las modificaciones del autor (Heretic, Baguvics, LPFchan) no estan documentadas, por lo que conviene verificar su naturaleza antes de uso en produccion.
- Caveats para produccion: repositorio con 0 descargas y 0 likes; model card incompleta (el autor indica que el README unificado se sincronizara en la "final release pass"); las etiquetas de modificacion personalizada y el pipeline image-text-to-text no estan respaldados por documentacion tecnica detallada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
