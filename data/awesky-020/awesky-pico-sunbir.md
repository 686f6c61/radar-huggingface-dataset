# awesky-020/awesky-pico-sunbir

## Resumen

awesky-pico-sunbir es un modelo de lenguaje ultraligero de tipo híbrido publicado por el usuario awesky-020 (Awesky AI, atribuido en la model card a K.M. Sunbir Islam) bajo licencia Apache 2.0. Según la información del repositorio, emplea una arquitectura de 16 capas que combina capas convolucionales con atención completa (etiquetada como `lfm2`, lo que sugiere una arquitectura de la familia LFM2), con una dimensión oculta de 1024 y una ventana de contexto declarada de 128K tokens.

El modelo cuenta con 392.232.704 parámetros totales según los metadatos del Hub y un vocabulario ampliado de 102.400 tokens en BF16, optimizado para inglés, bengalí, hindi, chino y matemáticas. La model card indica que se han eliminado los tokens de diacríticos europeos no ASCII, manteniendo el ASCII estándar y el fallback de bytes UTF-8.

Su relevancia radica en el formato: un modelo de menos de 400 millones de parámetros con contexto muy largo y soporte multilingüe (incluido bengalí e hindi) que puede ejecutarse en hardware muy modesto. No obstante, el repositorio no presenta resultados de benchmarks, datos de entrenamiento ni pipeline declarado, por lo que su calidad real no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de 16 capas (convolución + atención completa), familia `lfm2` |
| Parametros totales | 392.232.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (según model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/BF16) |
| Idiomas soportados | Inglés, bengalí, hindi, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida de 16 capas que alterna o combina capas convolucionales con capas de atención completa, con dimensión oculta de 1024 y vocabulario de 102.400 tokens. El tag `lfm2` sugiere que se basa en la arquitectura LFM2 (Liquid AI), caracterizada por mezclar operadores convolucionales y de atención para reducir el coste de inferencia en contextos largos. El vocabulario está optimizado para inglés, bengalí, hindi, chino y matemáticas, con poda de tokens de diacríticos europeos no ASCII y conservación del fallback de bytes UTF-8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el pipeline de la tarea en el Hub.

## Capacidades

- Generación de texto multilingüe en inglés, bengalí, hindi y chino.
- Razonamiento matemático, según el vocabulario optimizado declarado para matemáticas.
- Ventana de contexto larga declarada de 128K tokens, adecuada para documentos extensos.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito (etiquetas think).
- No se documenta capacidad de código.

## Casos de uso

- Procesamiento de documentos largos en inglés: con una ventana declarada de 128K tokens, el modelo podría resumir o extraer información de informes extensos en una sola pasada, aunque la calidad no está verificada por benchmarks.
- Aplicaciones multilingües para el sur de Asia: el soporte de bengalí e hindi lo hace candidato para chatbots o clasificación de texto en esos idiomas, donde los modelos pequeños suelen tener vocabularios insuficientes.
- Generación asistida de contenido matemático: el vocabulario optimizado para matemáticas permite tareas de resolución de problemas y explicación de pasos en entornos educativos.
- Despliegue en dispositivos con recursos limitados: con menos de 400 millones de parámetros, puede ejecutarse en CPU o en GPUs de consumo para prototipos de generación de texto en local.
- Traducción y normalización de texto entre inglés, bengalí, hindi y chino: útil como componente ligero en pipelines de preprocesamiento multilingüe.
- Experimentación académica en arquitecturas híbridas: al combinar capas convolucionales y de atención en 16 capas, sirve como base para estudiar eficiencia en contexto largo con presupuesto reducido.
- Filtrado y clasificación de texto en producción: su tamaño permite integrarlo como microservicio con baja latencia, siempre que se valide la calidad en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,8 GB para los pesos (el tamaño del repositorio es de 0,8 GB), más memoria para el KV cache; con contexto de 128K el KV cache puede crecer de forma significativa.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para contextos moderados; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para contextos cortos.
- Opciones de despliegue: al ser safetensors y arquitectura `lfm2`, se requiere soporte específico de la familia LFM2 (por ejemplo, transformers con la implementación correspondiente); no se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| awesky-pico-sunbir | 392 M | 128K (declarado) | Apache 2.0 | Hugging Face |
| LFM2 (Liquid AI) | No disponible | No disponible | No disponible | No disponible |
| Qwen2.5-0.5B | ~500 M | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360 M | 8K | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de rendimiento de awesky-pico-sunbir para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que la calidad real del modelo es desconocida.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO), lo que impide evaluar sesgos.
- Riesgo de alucinación no cuantificado; en modelos de este tamaño suele ser elevado.
- El contexto de 128K está declarado en la model card pero no verificado; el rendimiento en contextos largos puede degradarse.
- La poda de tokens de diacríticos europeos no ASCII puede afectar a idiomas como el español, el francés o el alemán, que no están declarados como soportados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentación técnica y de evaluación hace recomendable no desplegarlo en producción sin validación propia.
- No se confirma compatibilidad con los principales motores de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que puede complicar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/awesky-020/awesky-pico-sunbir
