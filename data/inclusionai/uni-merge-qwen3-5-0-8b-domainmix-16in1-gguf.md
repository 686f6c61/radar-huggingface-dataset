# inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicado por inclusionAI (grupo Ant Group). Se trata de un modelo de vision-lenguaje (VLM) de 772.845.888 parametros construido fusionando 16 especialistas de codigo abierto con licencia Apache-2.0 (LLM y MLLM, generales y verticales) sobre la base Qwen3.5-0.8B mediante la tecnica ModuleFit.

El modelo emplea una arquitectura hibrida GDN (Gated DeltaNet) mas atencion clasica, y se distribuye con proyectores visuales `mmproj` separados para entrada de imagen. La relevancia inmediata radica en que comprime capacidad multimodal y de dominio en menos de 1 GB en cuantizacion Q4_K_M, lo que permite ejecutar razonamiento de texto y comprension de imagen en equipos de borde, portatiles sin GPU dedicada o contenedores con memoria limitada.

El repositorio GGUF incluye cinco cuantizaciones del modelo de lenguaje (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) y dos versiones del proyector visual (F16 y BF16), con soporte verificado en llama.cpp, LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GDN (Gated DeltaNet) + atencion, vision-lenguaje (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 772.845.888 (aproximadamente 0,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio; los ejemplos de uso emplean `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (522 MiB), Q5_K_M (568 MiB), Q6_K (617 MiB), Q8_0 (795 MiB), BF16 (1,45 GiB); proyectores visuales F16 (196 MiB) y BF16 (198 MiB) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp); modelo base en BF16/safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, que combina capas GDN (Gated DeltaNet, un mecanismo de estado lineal de atencion) con capas de atencion clasica. Sobre esa base se aplica ModuleFit, un metodo de fusion de modelos que integra 16 especialistas Apache-2.0 (modelos de lenguaje y modelos de lenguaje-vision, tanto generalistas como verticales de dominio) en un unico conjunto de pesos. La model card remite al modelo BF16 original para la lista completa de expertos fusionados, las tablas de retencion/absorcion y el protocolo de evaluacion.

La publicacion asociada es "CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging" (arXiv:2612.38977), un metodo de fusion sin reentrenamiento. Los pesos GGUF se generaron con el script `convert_hf_to_gguf.py` de llama.cpp (gguf 0.19.0) y se cuantizaron con `llama-quantize` (llama.cpp 1.2.0); el autor indica que tanto la inferencia de texto como la multimodal (Q4_K_M + mmproj-F16) se probaron antes de la subida.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino, con soporte multilingue adicional.
- Comprension de imagen (image-text-to-text) mediante el proyector visual `mmproj`, para descripcion de imagenes, preguntas visuales y lectura de contenido grafico.
- Razonamiento y resolucion de problemas matematicos (los ejemplos de la model card incluyen una ecuacion de segundo grado resuelta paso a paso).
- Generacion de codigo y respuestas de tipo tecnico, heredadas de los especialistas fusionados.
- Capacidades de dominio especifico absorbidas de los 16 expertos verticales (la lista concreta no aparece en el repositorio GGUF).
- Compatibilidad con servidores OpenAI en llama.cpp (`/v1` via `llama-server`) y con clientes de chat en LM Studio y Ollama.
- Modo solo texto: el GGUF del lenguaje funciona sin `mmproj`, reduciendo aun mas el consumo.
- No se documentan en el repositorio soporte de tool calling ni modo de razonamiento explicito.

## Casos de uso

- Procesamiento de documentos en el borde: aplicar OCR asistido y extraccion de campos sobre escaneos o capturas en un portatil sin GPU, cargando Q4_K_M (522 MiB) mas `mmproj-F16` (196 MiB), con un total por debajo de 1 GB.
- Asistente visual offline para movil o dispositivo IoT: el par de GGUF cabe en memoria de un sistema con 2-4 GB de RAM y no requiere conexion externa, lo que sirve para descripcion de imagenes y respuesta a preguntas sobre fotos.
- Clasificacion y etiquetado de imagenes en lote: usar `llama-server` con `-ngl 99` y un endpoint compatible con OpenAI para ingestas de bajo volumen donde no se justifica un VLM de mayor tamano.
- Chatbot de atencion al cliente multilingue (ingles/chino) sobre CPU: el modelo atiende conversaciones en contexto de hasta 16.384 tokens segun el ejemplo de despliegue, con latencia aceptable para respuestas cortas.
- Tutoria matematica y educativa local: resolver ecuaciones y explicar pasos, como en el ejemplo de la model card, en entornos educativos sin acceso a la nube.
- Prototipado rapido en LM Studio u Ollama: una sola linea (`ollama run hf.co/inclusionAI/...`) permite evaluar capacidades multimodales e integrar el modelo en demos antes de invertir en un modelo mayor.
- Agente de escritorio para resumen de capturas y pantallas: combinando el GGUF de texto con el `mmproj`, se puede construir un asistente local que describe ventanas o imagenes del portapapeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF remite explicitamente al modelo BF16 original (inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1) para las tablas de retencion, absorcion y evaluacion, cuyos resultados no se reproducen aqui.

## Requisitos de hardware

- VRAM/VRAM equivalente: aproximadamente 522 MiB para Q4_K_M del modelo de lenguaje; unos 720 MiB si se anade `mmproj-F16` (196 MiB) para vision. Q8_0 mas proyector ronda 1,0 GB; BF16 mas proyector ronda 1,65 GB.
- GPU recomendadas: es un modelo de borde; funciona en cualquier GPU con 2-4 GB de VRAM. No requiere A100, H100 ni RTX 4090. Cabe sobradamente en RTX 3050 6 GB, GTX 1660, portatiles con GPU integrada y Apple Silicon.
- Cabe en consumer GPU y, con Q4_K_M, incluso en CPU pura: el ejemplo de la model card usa `-ngl 99` para offload completo, pero no es obligatorio.
- Opciones de despliegue: `llama-server` (API compatible con OpenAI y servidor multimodal), `llama-mtmd-cli` (multimodal CLI), `llama-cli` (solo texto), LM Studio (deteccion automatica de `mmproj-F16.gguf`) y Ollama (`ollama run hf.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF:Q4_K_M`).
- Latencia y throughput: no disponibles; el repositorio no proporciona mediciones. El contexto por defecto que se usa en los ejemplos es de 16.384 tokens (`-c 16384`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF (este) | 0,77 B | no disponible (ejemplos a 16.384) | Si (via `mmproj`) | Apache 2.0 | GGUF |
| SmolVLM-256M / SmolVLM-500M | 0,25-0,5 B | no disponible | Si | Apache 2.0 | safetensors/GGUF |
| Qwen2.5-VL-3B | 3 B | no disponible | Si | Apache 2.0 | safetensors |
| Llama 3.2-1B | 1,2 B | no disponible | No | llama 3.2 community | GGUF/safetensors |

Nota: no hay resultados de benchmarks en la informacion disponible para hacer una comparativa numerica rigurosa; la tabla refleja solo tamaño, licencia y disponibilidad multimodal, con los datos conocidos de los modelos de referencia.

## Limitaciones y advertencias

- El modelo esta fusionado a partir de 16 especialistas sin reentrenamiento: la retencion de capacidades de dominio puede ser desigual, y no se documentan metricas de absorcion en esta ficha.
- Posible riesgo de alucinacion, especialmente en tareas visuales con imagenes de baja resolucion o texto pequeno; no hay datos cuantitativos de fiabilidad.
- El alcance idiomatico principal es ingles y chino. El tag multilingue no garantiza calidad en castellano; conviene validar el uso en espanol antes de produccion.
- La idea de "16-en-1" no implica que el modelo alcance el rendimiento de cada especialista original; la fusion introduce compromisos.
- Sin `mmproj` el modelo no procesa imagenes: es un requisito descargarlo si se va a usar en modo multimodal.
- Orden de carga: el proyector debe corresponder al archivo de lenguaje elegido (F16/BF16 son compatibles con cualquier cuantizacion del lenguaje segun la model card).
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin marca registrada del autor.
- Repositorio recien publicado (26/12/2026), con 0 descargas y 0 likes: ecosistema de usuarios minimo y validacion externa practicamente nula.
- No se documentan capacidades de tool calling ni de agente multi-paso; no asumir compatibilidad con frameworks de agentes sin probarlo.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Modelo BF16 original: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub de la toolbox: https://github.com/inclusionAI/Uni-merge
- Articulo en arXiv (CalibFlow, arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- Coleccion de modelos Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Contacto del autor: mailto:yanhong.sjtu@gmail.com
