# mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo denso Qwen3.8-27B-RP-Uncensored-Abliterated, publicado por el usuario master-is-six y cuantizado por mradermacher. Segun la model card, se trata de un modelo de 27B parametros de arquitectura densa y naturaleza multimodal (VLM) orientado a roleplay, escritura creativa e integracion con frontends tipo SillyTavern, con las capas de rechazo eliminadas mediante tecnicas de abliteration (zero-refusal / dual-mode-uncensored). El repositorio contiene unicamente los pesos cuantizados en GGUF generados con imatrix, no el modelo original.

La ficha tecnica disponible es muy escasa: la model card del cuantizador se limita a listar los tipos de cuantizacion, el modelo base y los agradecimientos, sin detallar arquitectura interna, datos de entrenamiento, contexto maximo ni resultados de benchmarks. Los parametros reales declarados en safetensors ascienden a 26.895.998.464 (aproximadamente 26,9 mil millones), lo que confirma el tamano de 27B indicado en el nombre. La licencia declarada es Apache 2.0 y los idiomas soportados segun metadatos son ingles y chino.

La relevancia de esta publicacion es acotada: se trata de un derivado cuantizado de un modelo de nicho (roleplay sin censura) publicado en diciembre de 2026, con cero descargas en el momento de la consulta. Resulta util para quienes quieran ejecutar localmente un modelo de 27B orientado a conversacion creativa sin restricciones de contenido, pero no debe confundirse con un modelo oficial de la familia Qwen ni asumirse ninguna relacion con Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (declarado "dense" en los tags); multimodal / VLM segun la model card, sin detalle de vision encoder |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B, dato de safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K (11,2 GB) e imatrix; la model card lista ademas los tipos generados: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 / imatrix); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags del repositorio, que indican "dense" (transformer denso, no mezcla de expertos) y "multimodal" / "vlm". El modelo base es master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated, un derivado de la familia Qwen3.8 sometido a un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y a un post-entrenamiento orientado a roleplay. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio concreto es el uso de cuantizacion con imatrix (importance matrix) en el esquema i1 de ikawrakow, que mejora la calidad de las cuantizaciones de baja precision frente a las estaticas. El autor indica que las cuantizaciones estaticas equivalentes estan en un repositorio separado y que los ficheros mmproj para la parte de vision, si existen, se encuentran en ese repositorio estatico, no en este.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis declarado en roleplay y escritura creativa.
- Modo "zero-refusal" / "dual-mode-uncensored": el modelo ha sido abliterado para minimizar rechazos, con un modo dual de comportamiento segun los tags.
- Capacidad multimodal (VLM) declarada en los tags y en la model card, aunque los ficheros de proyeccion visual (mmproj) no estan en este repositorio.
- Soporte multilingue limitado a ingles y chino segun los metadatos.
- Uso previsto con frontends de rol (SillyTavern) y pipelines conversacionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Roleplay conversacional local: el modelo esta disenado para mantener personajes y narrativa multi-turno en frontends como SillyTavern; su naturaleza abliterada evita rechazos que romperian la inmersion en tramas de ficcion adulta.
- Escritura creativa asistida: generacion de relatos, dialogos y continuaciones narrativas sin las restricciones tipicas de los modelos alineados, adecuado para autores que trabajan generos sensibles.
- Prototipado de chatbots de personaje: integracion en aplicaciones de entretenimiento conversacional donde se requiere consistencia de persona y baja tasa de respuestas evasivas.
- Experimentacion en investigacion sobre alineacion y abliteration: permite estudiar el comportamiento de un modelo con la direccion de rechazo eliminada frente a su version original, en entornos controlados.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q2_K (11,2 GB) permiten ejecutar un modelo de 27B en GPU consumer con VRAM suficiente, algo inviable con los pesos completos en fp16.
- Generacion de datos sinteticos de dialogo: util para crear corpus conversacionales de dominio creativo o de personaje, con la advertencia de revisar el contenido generado.
- Inferencia con vision (si se descargan los mmproj del repositorio estatico): descripcion de imagenes en contextos narrativos o de rol, aunque la informacion sobre esta capacidad es minima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion i1-Q2_K ocupa 11,2 GB en disco; en inferencia se requiere VRAM similar mas el overhead de contexto. Las cuantizaciones superiores (Q4_K_M, Q5_K_M, Q6_K) escalan proporcionalmente hasta acercarse a los 51,1 GB del repositorio completo.
- GPU recomendadas: para Q2_K, una RTX 3090 o RTX 4090 (24 GB) permite cargar el modelo con contexto amplio; para cuantizaciones Q4 o superiores conviene una A100 40/80 GB o H100.
- Cabe en GPU consumer: si, al menos la cuantizacion i1-Q2_K en GPUs de 16-24 GB; las cuantizaciones Q4_K_M y superiores requieren 24 GB o mas y pueden necesitar offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo base usa transformers. No se confirma soporte de vLLM o TGI para estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF (este) | 26,9B denso | No disponible | Roleplay sin censura, GGUF imatrix | Apache 2.0 | Hugging Face (mradermacher) |
| Qwen3.8-27B-RP-Uncensored-Abliterated (base) | 26,9B denso | No disponible | Roleplay sin censura, safetensors | Apache 2.0 | Hugging Face (master-is-six) |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B MoE (3B activos) | No disponible | Abliterated, GGUF | No disponible | Hugging Face (mradermacher) |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | 9B | No disponible | Uncensored, GGUF estatico | No disponible | Hugging Face (mradermacher) |

La comparativa se limita a derivados del mismo cuantizador y familia, ya que no se dispone de datos de rendimiento que permitan contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: eliminados los mecanismos de rechazo, puede generar contenido ofensivo, sexual explicito, violento o ilegal; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo elevado de alucinacion: al tratarse de un derivado post-entrenado para creatividad y sin datos de evaluacion, la fiabilidad factual no esta garantizada.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede planificar el uso en conversaciones largas sin verificar empiricamente el limite.
- La parte multimodal depende de ficheros mmproj alojados en otro repositorio; sin ellos, la funcionalidad de vision no esta operativa.
- Licencia Apache 2.0 declarada, pero el modelo base es un derivado no oficial de la familia Qwen3.8; conviene verificar la procedencia y los terminos de los pesos originales antes de un uso comercial.
- Cero descargas y un solo like en el momento de la consulta: sin validacion de la comunidad, la calidad de las cuantizaciones no esta contrastada.
- El repositorio ocupa 51,1 GB; descargar cuantizaciones grandes requiere planificar el almacenamiento y el ancho de banda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-RP-Uncensored-Abliterated-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del cuantizador: https://github.com/mradermacher
