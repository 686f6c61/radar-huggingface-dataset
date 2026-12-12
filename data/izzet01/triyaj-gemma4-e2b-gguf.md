# izzet01/triyaj-gemma4-e2b-gguf

## Resumen

triyaj-gemma4-e2b-gguf es un modelo derivado de Gemma 4 (variante E2B, orientada a eficiencia) publicado por el usuario izzet01 en Hugging Face. Se distribuye exclusivamente en formato GGUF, listo para su uso con llama.cpp y llama-cpp, y ha sido afinado y convertido con la herramienta Unsloth. Segun los tags del repositorio, se trata de un modelo vision-language, es decir, acepta entradas de imagen ademas de texto, y se ofrece en dos ficheros: un Q4_K_M para el modelo de lenguaje y un F16-mmproj para el proyector multimodal.

El modelo cuenta con 4.647.450.147 parametros totales, lo que lo situa en la gama de 4-5 mil millones, un tamano pensado para inferencia en hardware de consumo. El repositorio ocupa 4,4 GB, coherente con una cuantizacion Q4_K_M mas el proyector en F16. La model card es muy escueta: no detalla la composicion del dataset de ajuste fino, el numero de tokens de entrenamiento, la licencia ni los idiomas soportados, por lo que buena parte de las especificaciones habituales quedan como "no disponible".

La relevancia de esta ficha es doble: por un lado, documenta un modelo multimodal pequeno y cuantizado que puede ejecutarse localmente con llama.cpp; por otro, advierte de las limitaciones de trazabilidad de un repositorio con cero descargas y cero likes, sin licencia declarada y con informacion tecnica minima, lo que exige cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, variante E2B); vision-language con proyector multimodal |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); ficheros `gemma-4-E2B-it.Q4_K_M.gguf` y `gemma-4-E2B-it.F16-mmproj.gguf` |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Gemma 4 en su variante E2B y ha sido afinado y convertido a GGUF mediante Unsloth. El repositorio incluye un proyector multimodal separado (`F16-mmproj`), lo que confirma una arquitectura vision-language en la que un codificador de imagen se conecta al modelo de lenguaje a traves de dicho proyector. El tag "vision-language-model" y la instruccion de usar `llama-mtmd-cli` para modelos multimodales refuerzan esta interpretacion.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.). El unico dato de proceso es que el entrenamiento se realizo "2x mas rapido" con Unsloth, segun el propio autor.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Procesamiento de imagenes: el modelo es vision-language y requiere el fichero `F16-mmproj` para entrada multimodal.
- Inferencia local mediante llama.cpp, con soporte del flag `--jinja` para plantillas de chat.
- Uso con `llama-cli` para texto y `llama-mtmd-cli` para multimodal.
- Compatibilidad declarada con endpoints (tag "endpoints_compatible").
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional local: al ser un GGUF de ~4,6 GB en Q4_K_M, puede ejecutarse en un portatil con GPU de consumo y ofrecer respuestas de chat sin conexion, usando `llama-cli` con `--jinja`.
- Descripcion de imagenes en local: con el proyector mmproj y `llama-mtmd-cli`, se puede pasar una imagen y obtener una descripcion textual, util para etiquetado o accesibilidad en entornos sin nube.
- Prototipado de pipelines multimodales: sirve para validar integraciones de vision-lenguaje antes de invertir en modelos mayores, dado su bajo coste de inferencia.
- Educacion e investigacion: permite experimentar con modelos Gemma 4 ajustados en aulas o laboratorios con hardware limitado.
- Pruebas de integracion con llama.cpp: util para verificar plantillas Jinja, formato GGUF y flujo multimodal en una aplicacion propia.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M permite inferencia en CPU, aunque con latencia mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 3-4 GB (el repo completo son 4,4 GB incluyendo el mmproj en F16); se estiman unos 4-5 GB de VRAM para inferencia comoda con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; tambien cabe en GPUs de 8 GB con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (con la salvedad de que no soporta ficheros mmproj separados y requiere crear un modelo unificado desde el Modelfile), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| triyaj-gemma4-e2b-gguf | 4.647.450.147 | no disponible | no disponible | GGUF | Vision-language, ajuste con Unsloth |
| Gemma 3 4B IT (referencia) | ~4B | 128K (segun familia Gemma 3) | Gemma Terms of Use | safetensors, GGUF | Modelo base de Google, ampliamente documentado |
| Qwen2.5-VL 3B (referencia) | ~3B | 32K (segun familia) | Apache 2.0 | safetensors, GGUF | Vision-language con licencia permisiva |

Nota: los datos de los modelos de referencia corresponden a sus familias publicas y pueden variar; no se dispone de comparacion directa de rendimiento con este modelo concreto.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible contactar con el autor o consultar la licencia del modelo base Gemma 4 antes de usarlo en produccion.
- Repositorio sin traccion: cero descargas y cero likes, lo que reduce la validacion comunitaria y la confianza en el ajuste fino.
- Model card minima: no se documentan dataset de ajuste, idiomas, contexto ni evaluaciones, lo que dificulta reproducir o auditar el modelo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones que lo cuantifiquen.
- Sesgos: no documentados; al derivar de Gemma 4, puede heredar sesgos del modelo base, pero no hay informacion especifica.
- Limitaciones de contexto e idioma: desconocidas; no se garantiza un rendimiento multilingue.
- Compatibilidad con Ollama: los ficheros mmproj separados no son soportados directamente, lo que obliga a crear un modelo unificado.
- Fecha de creacion futura en los metadatos (2026-12-12): conviene verificar la autenticidad y vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/izzet01/triyaj-gemma4-e2b-gguf
- Unsloth (herramienta de ajuste y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
