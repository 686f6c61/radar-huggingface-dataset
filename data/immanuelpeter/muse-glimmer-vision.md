# immanuelpeter/Muse-Glimmer-Vision

## Resumen

Muse Glimmer Vision es un extractor de caracteristicas de imagen derivado del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario immanuelpeter en Hugging Face. No es un modelo generativo completo, sino un paquete que aísla y expone unicamente el Tower (codificador visual) y el Projector (adaptador de vision) del modelo base, con el objetivo de obtener representaciones de imagen de alta calidad sin cargar los pesos del modelo de lenguaje.

El componente Tower es un transformer visual de 50 capas con 1536 dimensiones ocultas, 16 cabezas de atencion y 8960 dimensiones intermedias, que procesa parches de 14x14 pixeles. La compresion de tokens se realiza mediante un pixel shuffle 2x2 sin parametros aprendidos, y el Projector mapea las representaciones resultantes de 6144 a 6656 dimensiones, que es el espacio de anchura del modelo de lenguaje del padre.

Su relevancia radica en que permite reutilizar el codificador visual de un modelo de 30B de forma independiente para tareas de extraccion de caracteristicas, recuperacion multimodal o pipelines de vision por computador, con un repositorio de 7,7 GB y licencia Apache 2.0. La validacion de paridad bit a bit con el checkpoint original en CPU y en BF16 sobre A100 refuerza su fiabilidad como componente extraido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visual (Tower) con Projector MLP; derivado de Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible (el recuento no esta verificado; el repo pesa 7,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (incluye USAGE_POLICY del modelo fuente) |
| Formato de pesos | safetensors (model.safetensors: 806 tensores; projector.safetensors: 3 tensores) |

## Arquitectura y entrenamiento

El modelo empaqueta dos componentes extraidos del checkpoint padre `meta-models/Muse-Glimmer-1.5-30B`. El Tower es un transformer visual de 50 capas, 1536 dimensiones ocultas, 16 cabezas de atencion, 8960 dimensiones intermedias y tamano de parche 14. La compresion de tokens utiliza un pixel shuffle 2x2 sin parametros aprendidos. El Projector consta de tres capas lineales sin sesgo: `Linear(6144, 4096)`, GELU, `Linear(4096, 4096)`, GELU, `Linear(4096, 6656)` y una `RMSNorm(6656)` sin escala. El modelo nativo `MuseGlimmerVisionModel` devuelve los tokens fusionados de anchura 6144, y `projector.py` los proyecta al espacio de 6656 del modelo de lenguaje.

No se ha realizado entrenamiento adicional: el proceso de exportacion lee los rangos del Tower y el Projector de `model-00012-of-00012.safetensors` del modelo padre, elimina los prefijos originales, preserva los pesos BF16 y extrae la seccion de imagen de la configuracion del procesador. La validacion de paridad compara los 806 tensores del Tower y los tres del Projector con el checkpoint padre mediante `torch.equal`, y las salidas fusionadas y proyectadas coinciden bit a bit en CPU y en BF16 sobre NVIDIA A100. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas de imagen (`image-feature-extraction`), devolviendo tokens fusionados de 6144 dimensiones o proyectados a 6656.
- Codificacion visual mediante transformer de 50 capas con atencion sobre parches de 14x14.
- Compresion espacial de tokens mediante pixel shuffle 2x2, que reduce el numero de tokens sin parametros adicionales.
- Integracion con la libreria `transformers` y compatible con endpoints.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Recuperacion de imagenes por similitud: usar los tokens proyectados de 6656 dimensiones como embeddings para busqueda vectorial en bases de datos de imagenes, aprovechando la fidelidad bit a bit respecto al modelo padre.
- Sistemas de recomendacion visual: extraer representaciones de productos o contenidos visuales para calcular similitud y alimentar motores de recomendacion sin cargar el modelo de lenguaje asociado.
- Clasificacion y etiquetado de imagenes: congelar el Tower y entrenar cabeceras ligeras sobre las caracteristicas extraidas para tareas de clasificacion especificas de dominio.
- Pipelines de vision por computador en produccion: sustituir el codificador visual completo del modelo multimodal por este componente aislado, reduciendo el consumo de memoria y la latencia en inferencia.
- Investigacion en representaciones multimodales: analizar y comparar las representaciones del Tower y del Projector con otras arquitecturas visuales, dado que la paridad con el modelo padre esta verificada.
- Moderacion de contenido visual: generar embeddings de imagenes para detectar contenido similar o no deseado mediante comparacion vectorial en un sistema de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la prueba de paridad bit a bit entre los 806 tensores del Tower y los tres del Projector con el checkpoint padre, con coincidencia de salidas en CPU y en BF16 sobre NVIDIA A100.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio pesa 7,7 GB en BF16, por lo que se requiere al menos ese orden de magnitud de memoria para cargar los pesos completos.
- GPU recomendadas: NVIDIA A100 (validado en BF16 segun la model card); no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del repositorio sugiere que no cabe en GPU de consumo de gama media sin cuantizacion, que no esta documentada.
- Opciones de despliegue: `transformers` (libreria nativa), con soporte de endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (extractores de caracteristicas visuales derivados de modelos multimodales).

## Limitaciones y advertencias

- El modelo no genera texto ni responde preguntas: es exclusivamente un extractor de caracteristicas visuales.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni riesgos de alucinacion (no aplica generacion).
- No se documentan limitaciones de contexto ni de idioma, aunque al ser un modelo de vision no procesa texto de forma nativa.
- La licencia Apache 2.0 permite uso comercial, pero se incluye la USAGE_POLICY del modelo fuente, que puede imponer restricciones adicionales que deben revisarse antes de desplegar en produccion.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir del tamano del repositorio sin validacion previa.
- Al ser un modelo derivado de un checkpoint padre, su comportamiento depende de la revision fijada del modelo base; cambios en el padre no se reflejan automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/immanuelpeter/Muse-Glimmer-Vision
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revision de pesos 1.0: https://huggingface.co/immanuelpeter/Muse-Glimmer-Vision/tree/bd2fdc6e2cbf709f18c2c8b65b2186440b202b5f
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/muse_glimmer.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/muse_glimmer.py
- Ejemplo de inferencia: examples/inference.py (referenciado en la model card)
- Licencia: LICENSE (incluida en el repositorio)
- Politica de uso: USAGE_POLICY.md (incluida en el repositorio)
