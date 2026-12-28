# baskervilleandco/meeting-summary

## Resumen

`baskervilleandco/meeting-summary` es una cuantización en 4 bits del modelo `google/gemma-4-E4B-it` de Google DeepMind, publicada por baskervilleandco en formato MLX (safetensors) y orientada a la generación de resúmenes de reuniones en inglés. El modelo se distribuye como parte de la aplicación de escritorio para macOS "Is This On?", que lo descarga durante la instalación y lo ejecuta de forma local en Macs con Apple silicon. No se ha realizado ningún entrenamiento adicional: las únicas modificaciones son la conversión a MLX, la reducción de precisión a 4 bits (4,2 GB de repositorio) y la eliminación de las partes de imagen y sonido, con lo que el modelo solo procesa texto.

La relevancia práctica de esta ficha es doble: por un lado, sirve como ejemplo de una cuantización de uso específico (resumen de reuniones) empaquetada dentro de una aplicación de consumo; por otro, permite evaluar si conviene usar el artefacto cuantizado del autor o partir del modelo base oficial de Google, que mantiene las capacidades multimodal y un soporte más amplio de despliegue. La licencia Apache 2.0 y la naturaleza de ajuste puramente cuantizado facilitan la auditoría y la reutilización.

La información publicada por el autor es muy limitada: la model card no detalla arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; al derivar de `google/gemma-4-E4B-it` se corresponde con la arquitectura Transformer de la familia Gemma 4 (detalles exactos no disponibles) |
| Parametros totales | No disponible (la model card no declara recuento de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Únicamente 4 bits (formato MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |
| Libreria | `mlx` |
| Tarea (pipeline) | `text-generation`; etiquetado con `summarization` |
| Modelo base | `google/gemma-4-E4B-it` (relación: cuantizado) |
| Tamaño del repositorio | 4,2 GB |
| Modalidades | Solo texto (se excluyeron imagen y audio) |
| Autor | baskervilleandco |

## Arquitectura y entrenamiento

El autor declara explícitamente que **no ha entrenado ni fine-tuneado el modelo**. El proceso de publicación consistió en tres operaciones: conversión de los pesos a MLX para ejecución en Apple silicon, cuantización a 4 bits hasta un repositorio de 4,2 GB y eliminación de los componentes de visión e audio del modelo base, dejando únicamente text-to-text. Por tanto, el comportamiento arquitectónico y de entrenamiento heredado es el de `google/gemma-4-E4B-it`, cuyos detalles concretos de número de capas, dimensiones de atención, composición del dataset de preentrenamiento o uso de RLHF/DPO no aparecen en la documentación proporcionada y se marcan como no disponibles.

No se documentan innovaciones técnicas propias del autor: no hay decodificación especulativa adicional, no hay destilación ni poda más allá de la cuantización, ni se indica ninguna modificación de la tokenización o del vocabulario. La única característica funcional destacable es que el modelo está especializado de hecho en resumen de reuniones a través del uso (y probablemente de un prompt de sistema dentro de la aplicación), no mediante ajuste de pesos.

## Capacidades

- Generación de texto orientada a resumir transcripciones o notas de reuniones en inglés.
- Generación de texto conversacional (el artefacto hereda el pipeline `conversational` del modelo base).
- Salida únicamente de texto: no procesa imágenes ni audio, pese a que el modelo base sí dispone de esas modalidades.
- Funciona como generador de texto genérico, aunque sin fine-tuning que refuerce tareas distintas del resumen.
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma del modelo.
- Sin modos especiales documentados (thinking mode, visión, audio, etc.).

## Casos de uso

- **Resumen automático de reuniones en local dentro de una app de escritorio**: es el caso de uso principal y para el que se publicó; la aplicación "Is This On?" descarga el modelo durante la instalación y lo ejecuta en el Mac, permitiendo generar resúmenes sin enviar transcripciones a un servicio en la nube, lo que reduce riesgos de privacidad.
- **Actas y puntos de acción en herramientas de productividad**: integrado en una app de toma de notas, el modelo recibe la transcripción y devuelve un resumen con decisiones y tareas pendientes; el formato MLX y el tamaño de 4,2 GB permiten ejecutarlo en portátiles con chip Apple.
- **Asistentes de reuniones para equipos pequeños con requisito de no salida de datos**: al correr íntegramente en el dispositivo, encaja en entornos donde la política prohíbe subir grabaciones o transcripciones a proveedores externos.
- **Preprocesado en pipelines de análisis de reuniones**: puede actuar como primera capa que condensa transcripciones largas en resúmenes estructurados antes de pasarlos a otro sistema (por ejemplo, un generador de informes o un buscador semántico), ahorrando tokens y coste en la etapa posterior.
- **Prototipado rápido en entornos Apple**: el formato MLX y el ecosistema `mlx` permiten cargar el modelo con unas pocas líneas de código en un Mac para validar un flujo de resumen antes de invertir en despliegue GPU en servidor.
- **Aplicaciones de notas y dictado**: la propia model card menciona su uso en una app de dictado, notas de reuniones y voces, por lo que sirve para enriquecer la transcripción con un resumen generado al finalizar la sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluación de calidad de resúmenes (ROUGE, BERTScore u otras), y tampoco hay comparativa con el modelo base en precisión completa.

## Requisitos de hardware

- **Aceleración**: requiere Apple silicon; la librería indicada es `mlx`, por lo que la ejecución no está soportada en GPUs NVIDIA o AMD con este artefacto concreto.
- **Tamaño en disco**: 4,2 GB de repositorio, correspondiente a pesos en 4 bits y safetensors MLX.
- **VRAM/memoria unificada**: no se publica una cifra concreta; con 4,2 GB de pesos en 4 bits, la carga en memoria en Apple silicon será del orden de varios GB, pero el dato exacto se marca como no disponible.
- **Equipos recomendados**: Macs con chip de la serie M (Apple silicon); no disponible la lista específica de chips probados ni la latencia medida.
- **Opción de servidor GPU**: no disponible para este artefacto; para despliegue en NVIDIA convendría usar el modelo base oficial o una cuantización GGUF/AWQ equivalente, no publicada aquí.
- **Opciones de despliegue**: `mlx` (librería nativa de Apple), y presumiblemente el stack `mlx-lm`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Uso previsto | Rendimiento publicado |
|---|---|---|---|---|---|---|
| `baskervilleandco/meeting-summary` | No disponible | No disponible | MLX, 4 bits | Apache 2.0 | Resumen de reuniones en inglés | No disponible |
| `google/gemma-4-E4B-it` (modelo base) | No disponible | No disponible | Safetensors, precisión completa | Apache 2.0 | Texto e imagen/audio | No disponible en la información proporcionada |
| Otras cuantizaciones MLX de Gemma 4 E4B | No disponible | No disponible | MLX, 4 bits | Apache 2.0 (heredada) | Texto genérico | No disponible |

La comparación relevante es contra el propio modelo base: la versión de baskervilleandco reduce tamaño (4,2 GB en 4 bits), retira las capacidades de imagen y audio y se orienta a un caso de uso en una app de escritorio, mientras que el original conserva la multimodalidad y las modalidades completas. No se dispone de datos para comparar rendimiento ni parámetros exactos de ninguna de las dos y otras alternativas de la misma categoría (modelos pequeños de resumen) no se han identificado en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo **puede omitir detalles o equivocarse**, y recomienda verificar los datos importantes contra la transcripción original. Riesgo real de alucinación en nombres, fechas, cifras o acuerdos.
- Solo admite **inglés**; el resumen en castellano u otros idiomas no está soportado de forma documentada.
- Las capacidades de imagen y audio fueron eliminadas frente al modelo base, por lo que no sirve para tareas multimodales.
- Modelo cuantizado a 4 bits: es previsible una degradación de calidad respecto a la precisión completa del modelo base, aunque no se ha publicado ninguna evaluación que lo cuantifique.
- Licencia Apache 2.0: uso comercial permitido, con obligación de conservar el aviso de licencia y el cumplimiento de las condiciones del modelo base de Google; el autor aclara que "Is This On?" no está afiliado ni respaldado por Google.
- Al ser un artefacto para `mlx`, no es portable a GPUs NVIDIA o AMD sin una conversión previa.
- La model card no documenta longitud de contexto, número de parámetros ni datos de entrenamiento, lo que dificulta la evaluación técnica rigurosa en producción.
- Repositorio sin descargas ni likes en el momento de la consulta y publicado el mismo día de la ficha, por lo que no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- Si se incorpora a un producto, conviene asumir que los resúmenes pueden contener errores y diseñar una interfaz que obligue a la verificación humana.

## Enlaces

- [Hugging Face: baskervilleandco/meeting-summary](https://huggingface.co/baskervilleandco/meeting-summary)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Aplicación Is This On?](https://isthison.ai)
- Paper, repositorio de código, demo o blog del autor: no disponibles en la informacion proporcionada.
