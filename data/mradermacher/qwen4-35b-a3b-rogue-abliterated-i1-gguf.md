# mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-Rogue-Abliterated, publicado por el usuario mradermacher. Se trata de una variante "abliterated" y "uncensored" del modelo base Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token. El modelo original lo desarrolla el equipo de Qwen (Alibaba), mientras que la variante Rogue-Abliterated procede del usuario italianconcerto, que aplico tecnicas de abliteration para eliminar los mecanismos de rechazo del modelo.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE eficiente (solo ~3B activos por token, lo que reduce el coste de inferencia), una ventana de contexto amplia propia de la familia Qwen, y un proceso de abliteration que elimina las capas de seguridad del modelo. El resultado es un modelo orientado a generacion de texto sin restricciones de contenido, con licencia Apache 2.0, disponible exclusivamente en formato GGUF para su uso con llama.cpp y derivados.

Esta publicacion concreta es una cuantizacion i1 (imatrix) que ofrece varios niveles de compresion (Q2_K, IQ3_M, Q4_K_S), lo que permite desplegar el modelo en hardware de consumo con perdidas controladas de calidad. El repositorio ocupa 145,1 GB e incluye el archivo imatrix para generar cuantizaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3B (indicado en el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M, i1-Q4_K_S (y otras variantes i1 disponibles en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo imatrix incluido) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que sigue el patron de eficiencia de la familia Qwen (similar a Qwen3-30B-A3B). La variante Rogue-Abliterated aplica tecnicas de abliteration sobre el modelo original: se identifican las direcciones de activacion asociadas al rechazo de peticiones y se proyectan fuera de los pesos, eliminando la capa de alineacion de seguridad sin reentrenar el modelo desde cero.

Sobre el entrenamiento original no se dispone de informacion detallada en la model card proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card de esta cuantizacion solo documenta el proceso de cuantizacion: se han generado cuantizaciones ponderadas con imatrix (i1) a partir del modelo de italianconcerto, con el objetivo de preservar la calidad en compresiones agresivas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y que i1-Q4_K_S es el punto optimo de tamano/velocidad/calidad. La model card menciona que el modelo es de vision, con archivos mmproj disponibles en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles, sin mecanismos de rechazo (uncensored/abliterated).
- Razonamiento multi-turno y conversacion de contexto largo (ventana exacta no disponible).
- Capacidad de vision: la model card indica que es un modelo de vision, con archivos mmproj en el repositorio estatico.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de contenido creativo sin restricciones: el proceso de abliteration elimina los rechazos, lo que permite generar narrativa, dialogos o escenarios que un modelo alineado rechazaria. Adecuado para escritura de ficcion adulta o guiones con tematicas sensibles.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas frente a la version original y analizar sesgos residuales tras la abliteration.
- Procesamiento de documentos con vision: al ser un modelo multimodal, puede extraer y resumir informacion de imagenes y documentos escaneados en ingles, usando los archivos mmproj del repositorio estatico.
- Despliegue en hardware de consumo: gracias a las cuantizaciones i1-Q2_K (25,7 GB) e i1-IQ3_M (28,2 GB), puede ejecutarse en GPUs con 24-32 GB de VRAM mediante llama.cpp, lo que facilita prototipado local sin infraestructura de datacenter.
- Generacion de codigo y texto tecnico en ingles: aunque no hay benchmarks publicados, la arquitectura MoE con 3B activos permite throughput alto en tareas de generacion de codigo, integrable en pipelines de CI/CD mediante llama.cpp server.
- Chat conversacional de dominio especifico: con contexto largo y sin rechazos, puede configurarse como asistente para dominios donde el modelo alineado bloquearia consultas legitimas (seguridad ofensiva, medicina, legal).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: i1-Q2_K ~25,7 GB; i1-IQ3_M ~28,2 GB; i1-Q4_K_S ~35,3 GB (tamanos de archivo; la VRAM necesaria es similar mas overhead de contexto).
- GPU recomendadas: A100 40GB, H100, RTX 6000 Ada (48GB) para cuantizaciones Q4; RTX 4090 (24GB) queda justa para Q2_K y requiere offloading parcial para IQ3_M y Q4_K_S.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24GB) con cuantizacion Q2_K y offloading parcial de capas a CPU; en GPUs de 32GB o mas (RTX 5090 si disponible) caben IQ3_M y Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama.cpp server (compatible con endpoints OpenAI). No compatible con vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput esperado es notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF (este) | ~56B (nominal 35B) | ~3B | no disponible | Apache 2.0 | GGUF | Abliterated, uncensored, vision |
| Qwen3-30B-A3B (referencia de familia) | 30,5B | 3,3B | 32K-128K | Apache 2.0 | safetensors, GGUF | Modelo alineado, sin abliteration |
| Qwen2.5-32B-Instruct | 32,5B | denso | 128K | Apache 2.0 | safetensors, GGUF | Denso, mas VRAM por token |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF | MoE con mas activos por token |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro. No apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion: la abliteration puede degradar la coherencia y aumentar la generacion de afirmaciones falsas, especialmente en cuantizaciones agresivas (Q2_K).
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; no asumir la ventana de la familia Qwen sin verificacion.
- Cuantizaciones Q2_K e IQ3_M introducen perdida de calidad medible; el autor recomienda IQ3_XXS sobre Q2_K y Q4_K_S como punto optimo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineacion traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- El modelo base Qwen4 no esta verificado en la informacion disponible; la nomenclatura "Qwen4" podria no corresponder a una release oficial de Alibaba, lo que anade incertidumbre sobre procedencia y calidad del entrenamiento original.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, sin evidencia de calidad mas alla de la model card del cuantizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/italianconcerto/Qwen4-35B-A3B-Rogue-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rogue-Abliterated-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Rogue-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
