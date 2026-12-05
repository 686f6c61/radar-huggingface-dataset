# mu2solutions/Molmo2-O-7B-GGUF

## Resumen

Molmo2-O-7B es un modelo multimodal abierto desarrollado por el Allen Institute for AI (Ai2), compuesto por un codificador visual SigLIP y un backbone de texto de 7B parámetros de la familia OLMo 2, unido mediante un proyector de cross-attention con pooling. El modelo base `allenai/Molmo2-O-7B` se distribuye con licencia Apache 2.0, lo que lo convierte en una de las pocas alternativas realmente abiertas en el espacio de modelos visión-lenguaje de tamano medio. Esta ficha describe la conversion a GGUF publicada por Mu2 Solutions, que permite ejecutar el modelo en llama.cpp.

La relevancia de esta publicacion es practica: cuando se genero (septiembre de 2026), no existia ninguna conversion GGUF publica de Molmo2-O-7B, y el soporte del grafo de vision de Molmo2 no estaba integrado en el repositorio upstream `ggml-org/llama.cpp`. Mu2 Solutions publico tanto los pesos cuantizados como un fork experimental de llama.cpp con el conversor y el runtime necesarios, bajo licencia MIT. Esto abre la puerta a inferencia local de un VLM de 7B en hardware de consumo, aunque con limitaciones importantes de madurez.

El repositorio ocupa 5,4 GB e incluye dos ficheros: el texto cuantizado en Q4_K_M (4,47 GB) y el proyector multimodal en F16 (927 MB). El modelo cuenta con 7.298.093.056 parametros totales segun los safetensors del modelo base. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: SigLIP ViT (vision) + proyector cross-attention con pooling + backbone de texto `olmo2` con QK-norm por cabeza |
| Parametros totales | 7.298.093.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la verificacion uso `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (texto), F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); MIT (runtime y conversor del fork) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Molmo2-O-7B combina tres componentes: un codificador visual SigLIP ViT, un proyector de cross-attention con pooling que mapea las representaciones visuales al espacio del modelo de lenguaje, y un backbone de texto de 7B basado en la arquitectura `olmo2` con normalizacion QK por cabeza. El fichero mmproj contiene 315 tensores e incluye tensores separados `mm.pool.k` y `mm.pool.v`, ademas de una fila `mm.image_patch_add` precalculada. La plantilla de chat se ha embebido desde el repositorio de origen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion a GGUF se realizo desde la revision `784410650d12` del modelo base (congelada el 23 de enero de 2026), usando el conversor HF-to-GGUF de llama.cpp con el conversor de vision de Molmo2 de Mu2 en el commit `c3d25ece9`.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto: el modelo procesa imagenes y responde en lenguaje natural.
- Descripcion y lectura de imagenes: la verificacion del autor demuestra lectura correcta de texto en una imagen corporativa (palabras, colores y disposicion).
- Conversacion multi-turno: el repositorio esta etiquetado como `conversational` y la plantilla de chat esta embebida.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar descripciones en una sola frase o parrafos a partir de una imagen, ejecutandose en llama.cpp sin dependencia de APIs externas, lo que resulta adecuado para entornos con requisitos de privacidad.
- Lectura de documentos escaneados y carteles: la verificacion demuestra capacidad de leer texto en imagenes (wordmarks, rotulos), util para digitalizar informacion visual en pipelines de procesamiento documental.
- Asistencia a personas con discapacidad visual: dado su tamano de 7B y su licencia Apache 2.0, puede integrarse en aplicaciones de escritorio o moviles que describan el entorno capturado por la camara.
- Etiquetado y moderacion de contenido visual: el modelo puede clasificar y describir imagenes en lotes, apoyando tareas de revision de contenido en plataformas.
- Prototipado de Investigacion en VLM: al ser completamente abierto (pesos, datos de entrenamiento del modelo base y codigo del fork), sirve como base para experimentos de ajuste fino y evaluacion de arquitecturas multimodales.
- Educacion y accesibilidad: generacion de descripciones alternativas (alt text) para imagenes en sitios web y materiales educativos, ejecutandose en hardware modesto con la cuantizacion Q4_K_M.
- Analisis de capturas de pantalla en soporte tecnico: el modelo puede interpretar imagenes enviadas por usuarios y describir errores o elementos de interfaz, aunque el contexto maximo no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion de rendimiento documentada es la verificacion del autor en su equipo CPU-only (Intel i3-2100 sin F16C): la codificacion de una vista de 378x378 tardo 491.094 ms (unos 8 minutos), frente a aproximadamente 0,6 s en una Intel Arc A770. La generacion de texto posterior fue correcta y coherente con la imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: el texto Q4_K_M ocupa 4,47 GB y el proyector F16 927 MB; en total, aproximadamente 5,4 GB de pesos, mas overhead de contexto y cache KV. Se puede estimar un minimo de 6-8 GB de VRAM para contexto corto (4096 tokens) y mas para contextos mayores.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la cuantizacion Q4_K_M; una Intel Arc A770 acelera la codificacion visual a unos 0,6 s por vista segun el autor. GPU de datacenter (A100, H100) no estan documentadas pero serian compatibles con llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, Intel Arc A770). En CPU funciona pero la codificacion visual es muy lenta (unos 8 minutos por vista en un i3-2100 sin F16C).
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936` (basada en el build upstream b11936), con el binario `llama-mtmd-cli`. No funciona en builds upstream de llama.cpp, ni se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles de forma general; la unica medicion es la codificacion visual (491 s en CPU antigua, 0,6 s en Arc A770) y la generacion de 40 tokens con `-n 40 -t 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Soporte llama.cpp upstream |
|---|---|---|---|---|---|
| Molmo2-O-7B (esta ficha) | 7,3B | no disponible | Apache 2.0 | Si (Q4_K_M + mmproj F16) | No (requiere fork) |
| Molmo2-4B | no disponible | no disponible | Apache 2.0 | Si (segun el autor) | No (requiere fork) |
| Molmo2-8B | no disponible | no disponible | Apache 2.0 | Si (segun el autor) | No (requiere fork) |

El autor menciona sus propias conversiones de Molmo2-4B y Molmo2-8B, con la salvedad de que la generacion visual en el 8B sigue sin resolverse. No se dispone de datos de benchmarks ni de comparativas con otros VLM abiertos (Qwen2-VL, InternVL, LLaVA) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork no oficial: los ficheros solo cargan en el fork experimental de Mu2 (`MuataSr/llama.cpp`), no en el llama.cpp upstream. Esto implica riesgo de mantenimiento y falta de soporte de la comunidad.
- Codificacion visual lenta en CPU: en hardware sin F16C, una sola vista de 378x378 tarda unos 8 minutos. Sin GPU, el uso practico es limitado.
- Fuga de marcadores de frame: en la verificacion, el modelo anadio dos tokens literales `<frame_end>` tras la frase generada. Es un problema cosmetico pero afecta a la limpieza de la salida.
- Advertencia de tipo de token al cargar: llama.cpp avisa de que el token `</s>` no es de tipo control y lo sobrescribe; el mismo aviso aparece en las conversiones de 4B y 8B.
- Generacion visual no resuelta en el 8B: aunque no afecta directamente al O-7B, indica la inmadurez del soporte de Molmo2 en el fork.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento multilingue ni la ventana de contexto maxima; la verificacion uso `-c 4096`.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la verificacion demuestra que el modelo lee correctamente en un caso, pero no hay evaluacion sistematica de fidelidad visual.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base.
- Licencia: los pesos son Apache 2.0 sin restricciones adicionales para uso comercial; el runtime del fork es MIT. No obstante, la dependencia de un fork no auditado de llama.cpp debe evaluarse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mu2solutions/Molmo2-O-7B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Fork de llama.cpp: https://github.com/MuataSr/llama.cpp (rama `molmo2-frozen-b11936`)
- Notas de layout de tokens de imagen: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/molmo2-image-token-layout.md
- Documentacion de compilacion del fork: `docs/build.md` en el mismo repositorio
- Allen Institute for AI (Ai2): https://allenai.org
