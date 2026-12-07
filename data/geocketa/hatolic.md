# geocketa/Hatolic

## Resumen

Hatolic es un modelo publicado en Hugging Face por el usuario geocketa bajo un repositorio de acceso restringido (gated). El repositorio tiene un tamaño de 8,6 GB, lo que sugiere un modelo de tamaño medio, probablemente en el rango de 7 a 14 mil millones de parámetros si los pesos están en precisión de 16 bits, aunque esta estimación no puede confirmarse porque no se ha publicado información técnica en la model card.

La información disponible es extremadamente limitada: no se especifican arquitectura, parámetros, longitud de contexto, idiomas soportados ni licencia. El repositorio no registra descargas y cuenta con un único "like", lo que indica que se trata de un modelo reciente, de nicho o en fase de prueba, sin tracción en la comunidad.

Dado que el acceso requiere aceptar condiciones en Hugging Face, cualquier evaluación práctica exige primero solicitar acceso al autor y revisar la model card completa una vez concedido. Esta ficha recoge únicamente los metadatos públicos verificables y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (tamaño de repo de 8,6 GB, compatible con un rango aproximado de 4 a 8 mil millones de parámetros en fp16, estimación no confirmada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el tamaño del repositorio es compatible con safetensors o binarios de PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. No hay datos en la información proporcionada sobre si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura híbrida con capas de estado o cualquier otra variante. Tampoco se conocen detalles sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado.

El tamaño del repositorio, 8,6 GB, es el único indicio técnico objetivo. Si los pesos estuvieran almacenados en fp16, ese volumen correspondería a un modelo de aproximadamente 4,3 mil millones de parámetros; si incluyera múltiples ficheros (por ejemplo, pesos más optimizador o variantes cuantizadas), el modelo base podría ser menor. Cualquier conclusión al respecto es especulativa y debe verificarse tras obtener acceso al repositorio.

## Capacidades

- No se ha publicado ninguna capacidad documentada del modelo.
- No hay información sobre generación de texto, razonamiento, código, matemáticas o visión.
- No se confirma soporte de tool calling ni de function calling.
- No se confirma soporte para agentes o razonamiento multi-paso.
- No se especifican capacidades multilingües ni idiomas cubiertos.
- No se documenta ningún modo especial (thinking mode, visión, audio u otros).

## Casos de uso

No es posible detallar casos de uso concretos y realistas sin conocer las capacidades, el contexto y la licencia del modelo. Cualquier propuesta de aplicación sería especulativa. Los únicos pasos razonables antes de plantear un caso de uso son:

- Solicitar acceso al repositorio en Hugging Face y revisar la model card completa una vez concedido.
- Verificar la licencia para confirmar si el uso comercial está permitido.
- Ejecutar una evaluación propia con un conjunto de prompts representativos del dominio objetivo, dado que no existen benchmarks publicados.
- Comprobar el formato de pesos y la compatibilidad con el stack de inferencia previsto (por ejemplo, transformers, vLLM o llama.cpp).
- Medir latencia y consumo de memoria en el hardware objetivo antes de comprometer un despliegue en producción.
- Validar el comportamiento multilingüe si el caso de uso requiere idiomas distintos del inglés, ya que no hay idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia orientativa basada solo en el tamaño del repositorio (8,6 GB), la inferencia en fp16 requeriría del orden de 10 a 12 GB de VRAM sumando pesos y caché KV para contextos moderados; esta cifra es una estimación y no un dato del autor.
- GPU recomendadas: no disponible. Sin conocer la arquitectura ni el contexto, no puede recomendarse un modelo de GPU concreto.
- Viabilidad en GPU de consumo: no confirmada. Si la estimación de tamaño se cumpliera, cabría en GPUs con 16 GB o más (por ejemplo, RTX 4080 o RTX 4090), pero no hay verificación.
- Opciones de despliegue: no disponible. No se confirma compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Sin datos de parámetros, contexto, licencia ni rendimiento, no es posible establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Ausencia total de documentación técnica: no hay model card con arquitectura, datos de entrenamiento ni evaluación.
- Licencia no especificada: no puede asumirse permiso para uso comercial ni para redistribución.
- Idiomas no declarados: riesgo de comportamiento deficiente fuera del idioma o idiomas reales de entrenamiento.
- Sin benchmarks: no hay evidencia publicada de calidad, lo que impide comparar con alternativas establecidas.
- Riesgo de alucinación y sesgos: desconocido, pero aplicable por defecto a cualquier modelo de lenguaje sin evaluación publicada.
- Madurez incierta: cero descargas y un único "like" sugieren un proyecto sin validación por parte de la comunidad; no se recomienda para producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/geocketa/Hatolic
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
