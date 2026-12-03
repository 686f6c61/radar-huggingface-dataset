# mu2solutions/Molmo2-4B-GGUF

## Resumen

Molmo2-4B-GGUF es la conversión al formato GGUF del modelo multimodal Molmo2-4B desarrollado por el Allen Institute for AI (Ai2), publicada por Mu2 Solutions. Se trata de un modelo de imagen-a-texto que combina un codificador visual SigLIP con un backbone de texto Qwen3-4B de 4.411.475.456 parámetros totales, bajo licencia Apache 2.0. El modelo base es completamente abierto, incluyendo pesos y datos de entrenamiento según la política de Ai2.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de 4B en llama.cpp, un runtime de inferencia local ampliamente adoptado. Sin embargo, la conversión presenta una limitación crítica: el soporte de la arquitectura visual de Molmo2 no está integrado en el repositorio upstream de llama.cpp (verificado en la build 12359, sin coincidencias de `molmo2` en el árbol de fuentes). Los archivos solo cargan en el fork experimental de Mu2, publicado en GitHub bajo licencia MIT.

El repositorio incluye dos ficheros: un cuantizado Q4_K_M del texto (2,72 GB) y un proyector visual en F16 (881 MB), que deben cargarse conjuntamente. La verificación realizada por el autor confirma que la generación visual funciona en el modelo de 4B, aunque el proceso de codificación visual es lento en CPU sin extensiones F16C (unos 8 minutos por vista de 378x378 en un Intel i3-2100, frente a 0,6 s en una Intel Arc A770).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: SigLIP ViT + proyector de cross-attention con pooling + backbone de texto Qwen3 (`qwen3`) |
| Parametros totales | 4.411.475.456 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (texto), F16 (proyector visual) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); MIT (runtime y conversor del fork) |
| Formato de pesos | GGUF (texto cuantizado + mmproj separado) |

## Arquitectura y entrenamiento

Molmo2-4B es un modelo multimodal compuesto por tres bloques: un codificador visual SigLIP ViT, un proyector de cross-attention con pooling (con tensores separados `mm.pool.k` y `mm.pool.v` y una fila `mm.image_patch_add` precalculada) y un backbone de texto basado en Qwen3-4B. La conversión a GGUF se realizó desde la revisión `042abfa7a388` de `allenai/Molmo2-4B` (congelada el 2026-01-23), empleando el conversor HF-to-GGUF de llama.cpp junto con el conversor visual de Molmo2 de Mu2 (commit `c3d25ece9`). El mmproj contiene 315 tensores e incluye la plantilla de chat embebida desde el repositorio de origen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio GGUF no los detalla. La innovación técnica destacable en esta publicación no está en el modelo en sí, sino en la adaptación del grafo visual de Molmo2 para llama.cpp, que requirió un diseño específico de disposición de tokens de imagen documentado en el fork.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text): descripción de contenido visual, lectura de texto en imágenes y respuesta a preguntas sobre la imagen.
- Comprensión visual multimodal mediante el codificador SigLIP y el proyector de cross-attention.
- Generación de texto conversacional con plantilla de chat embebida.
- Soporte de inferencia local mediante `llama-mtmd-cli` del fork de Mu2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en pipelines locales: el modelo puede generar descripciones textuales de fotografías o capturas usando `llama-mtmd-cli` con el cuantizado Q4_K_M y el mmproj F16, adecuado para entornos sin conectividad o con requisitos de privacidad.
- Lectura de texto en imágenes (OCR semántico): la verificación del autor demuestra que el modelo identifica correctamente letras, colores y disposición en un logotipo corporativo, lo que lo hace útil para extraer información de carteles, etiquetas o documentos escaneados.
- Asistencia accesible: generación de descripciones de imágenes para usuarios con discapacidad visual, ejecutable en hardware de gama baja gracias al tamaño reducido del cuantizado (2,72 GB) y a la licencia Apache 2.0 sin restricciones.
- Procesamiento por lotes de imágenes en servidores con GPU: el codificador visual se acelera drásticamente con GPU (0,6 s por vista en Intel Arc A770 frente a 8 minutos en CPU antigua), lo que permite clasificar o anotar grandes volúmenes de imágenes.
- Prototipado e investigación en visión-lenguaje: al ser un modelo completamente abierto con pesos Apache 2.0, sirve como base para experimentos académicos sobre alineación visión-texto sin costes de licencia.
- Integración en aplicaciones de escritorio o edge: el tamaño del cuantizado Q4_K_M (2,72 GB) y el proyector (881 MB) permiten desplegar el modelo en equipos con recursos limitados, siempre que se use el fork de llama.cpp con soporte Molmo2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el cuantizado de texto ocupa 2,72 GB y el proyector 881 MB, por lo que se requiere al menos ~3,6 GB de memoria para cargar ambos ficheros, más overhead del runtime y de la caché KV.
- GPU recomendadas: Intel Arc A770 verificada por el autor (0,6 s por vista de 378x378 en codificación visual). No se especifican A100, H100 ni RTX 4090 en la información disponible.
- CPU: el autor verificó funcionamiento en un Intel i3-2100 sin F16C, con codificación visual de ~490.705 ms (unos 8 minutos) por vista de 378x378. Una CPU moderna con F16C reduce drásticamente este tiempo.
- Cabe en GPU de consumo: sí, por tamaño de pesos (menos de 4 GB en Q4_K_M + F16 mmproj), aunque no se detallan modelos concretos de consumo más allá de la Arc A770.
- Opciones de despliegue: `llama-mtmd-cli` del fork `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936` (basada en la build upstream `b11936`). No es compatible con builds estándar de llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput: codificación visual de 0,6 s/vista en Intel Arc A770 y ~8 min/vista en i3-2100 sin F16C. No se proporcionan datos de throughput de generación de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Soporte llama.cpp upstream |
|---|---|---|---|---|---|
| Molmo2-4B (esta ficha) | 4.411.475.456 | No disponible | Apache 2.0 | Sí (Q4_K_M + mmproj F16) | No (requiere fork de Mu2) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El soporte de Molmo2 no está en el repositorio upstream de llama.cpp (verificado en la build 12359); los archivos solo cargan en el fork experimental `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936`. Esto implica dependencia de un fork no oficial para producción.
- La generación visual está sin resolver en el modelo de 8B según el autor; solo se verificó en 4B y O-7B.
- La codificación visual en CPU sin F16C es extremadamente lenta (~8 minutos por vista de 378x378), lo que la hace inviable para uso interactivo en hardware antiguo.
- Proyectores F16 anteriores con layout fusionado `mm.pool.kv` no cargan en el soporte actual; deben reemplazarse por la versión corregida.
- Puede aparecer una advertencia al cargar sobre el token `</s>` que no es de tipo control y se sobrescribe; el autor la califica de cosmética.
- Riesgo de alucinación: no documentado explícitamente en la información disponible, pero inherente a modelos generativos multimodales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0 sin restricciones adicionales para uso comercial de los pesos; el código del fork es MIT. No se identifican restricciones comerciales en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mu2solutions/Molmo2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo2-4B
- Fork de llama.cpp con soporte Molmo2: https://github.com/MuataSr/llama.cpp (rama `molmo2-frozen-b11936`)
- Notas sobre disposición de tokens de imagen: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/molmo2-image-token-layout.md
- Documentación de compilación del fork: `docs/build.md` en el árbol del fork
