# 2005yuan/New_alignment

## Resumen

New_alignment es un checkpoint de inferencia publicado por el usuario 2005yuan que implementa un modelo de seguimiento visual (tracking) para robótica y navegación encarnada, construido sobre el modelo de lenguaje Qwen3-0.6B. El modelo no procesa imágenes directamente: recibe instrucciones en lenguaje natural junto con secuencias de características visuales preextraídas de 1536 dimensiones y predice ocho waypoints 3D en formato (x, y, yaw). Está pensado como cabecera de planificación de trayectorias dentro de un pipeline de navegación visual, no como un modelo de propósito general.

El repositorio contiene los pesos fusionados del LM Qwen3, un proyector de tracking, una cabeza de predicción de waypoints, los activos del tokenizador y un wrapper personalizado de Transformers que requiere `trust_remote_code=True`. El modelo tiene 607.765.659 parámetros en formato safetensors y ocupa 2,4 GB en el repositorio. La relevancia es acotada: se trata de un experimento de investigación de un autor individual, sin descargas ni likes, con licencia sin definir y sin benchmarks publicados, por lo que no debe confundirse con un modelo listo para producción.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face. Cualquier dato no presente en esa información se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con proyector de tracking y cabeza de waypoints |
| Parametros totales | 607.765.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el formato de historial usa 124 tokens de historial y 64 tokens de frame actual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible (las instrucciones de ejemplo están en inglés) |
| Licencia | no disponible para el checkpoint; el Qwen3-0.6B base es Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y le añade un proyector que mapea características visuales de 1536 dimensiones al espacio del modelo de lenguaje, más una cabeza de predicción que produce ocho waypoints de tres componentes (x, y, yaw). El wrapper personalizado gestiona dos flujos de entrada: `coarse_tokens` con sus índices temporales `coarse_tidx` (historial) y `fine_tokens` con `fine_tidx` (frame actual). Para el formato de historial de 31 frames se pasan 124 tokens (cuatro por slot) con índices temporales de 0 a 30 repetidos cuatro veces por slot, junto con 64 tokens del frame actual.

El checkpoint publicado es una fusión de pesos de inferencia: incluye los pesos del LM, el proyector y la cabeza de waypoints, pero excluye el estado del optimizador, el estado del RNG, los datos de entrenamiento y las rutas locales de la máquina. También omite los tensores de la vista temporal que sí estaban en el checkpoint de entrenamiento, porque la ruta de entrada texto-frame no usa ese módulo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Predicción de ocho waypoints 3D (x, y, yaw) a partir de instrucciones de texto y características visuales preextraídas.
- Seguimiento de instrucciones en lenguaje natural del tipo "follow the person".
- Procesamiento de historial temporal de 31 frames mediante tokens coarse con índices temporales.
- Integración con Transformers mediante `AutoModel.from_pretrained` y `trust_remote_code=True`.
- No incluye codificador de imagen: requiere características visuales de 1536 dimensiones ya extraídas.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Navegación visual en robots móviles: el modelo recibe el historial de características visuales y una instrucción como "follow the person" y devuelve una secuencia de ocho waypoints que un planificador de bajo nivel puede ejecutar.
- Seguimiento de personas en entornos interiores: útil para robots de servicio que deben mantener una distancia de seguimiento, con la ventana de historial de 31 frames para suavizar la trayectoria.
- Investigación en embodied AI: sirve como baseline para experimentos de predicción de trayectorias condicionada por lenguaje sobre el backbone Qwen3-0.6B.
- Prototipado de pipelines de navegación: al separar la extracción visual del modelo, permite sustituir el codificador de características sin reentrenar la cabeza de waypoints.
- Evaluación de políticas de imitación: la salida de ocho waypoints es un formato compacto para comparar políticas de conducción y seguimiento en simulación.
- Docencia y reproducción de experimentos: el repositorio incluye tokenizador, wrapper y pesos fusionados, lo que facilita reproducir la inferencia en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 607,8 M de parámetros, en bf16 se requieren aproximadamente 1,2 GB solo para pesos; en fp32, unos 2,4 GB. Añadiendo activaciones y el wrapper, un entorno de 4-6 GB de VRAM es suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o baja latencia, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 6 GB o más.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la vía documentada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la cabeza de waypoints personalizada probablemente requiera el wrapper original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| New_alignment (2005yuan) | 607,8 M | no disponible | Tracking con waypoints 3D | no disponible | Hugging Face, 0 descargas |
| Qwen3-0.6B | 0,6 B | no disponible en esta ficha | LM generativo | Apache-2.0 | Hugging Face, ampliamente usado |
| ViNT / NoMaD (referencias de navegación visual) | no disponible | no disponible | Navegación visual | no disponible | Repositorios de investigación |

La comparación con alternativas de tracking visual queda limitada porque no se dispone de datos de rendimiento del modelo ni de una model card detallada de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Licencia sin definir: el autor indica que el propietario del repositorio debe establecerla antes de una publicación pública; el uso comercial es jurídicamente incierto.
- Sin benchmarks ni métricas de validación publicadas: no hay evidencia cuantitativa de calidad de las trayectorias predichas.
- Requiere características visuales preextraídas de 1536 dimensiones: no es un modelo autónomo de visión-lenguaje y depende de un codificador externo no incluido.
- Riesgo de alucinación y trayectorias inválidas fuera de la distribución de entrenamiento, especialmente con instrucciones no vistas.
- El formato de entrada es rígido (124 tokens de historial, 64 del frame actual, índices temporales concretos); un uso incorrecto produce salidas sin sentido.
- Repositorio con 0 descargas y 0 likes: no hay comunidad que valide el funcionamiento ni reporte errores.
- El código personalizado exige `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditarlo antes de usarlo en producción.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/2005yuan/New_alignment
- Qwen3-0.6B (modelo base): https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
