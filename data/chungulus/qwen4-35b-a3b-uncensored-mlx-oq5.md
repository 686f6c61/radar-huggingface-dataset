# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ5

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ5 es una cuantización de 5 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. El modelo subyacente es una variante "uncensored" (sin los filtros de alineamiento habituales) de la familia Qwen4, con una arquitectura Mixture of Experts (MoE) de 35B parámetros nominales y aproximadamente 3B parámetros activos por token, según indica el sufijo A3B. El repositorio emplea la librería MLX de Apple y está pensado para ejecutarse en hardware Apple Silicon.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la generación Qwen4 en su variante sin censura, y por otro ilustra el ecosistema de cuantización MLX orientado a inferencia local en Mac. La conversión se realizó con la herramienta oMLX en modo streaming, conservando la cabeza MTP (multi-token prediction) nativa del modelo original, lo que permite decodificación especulativa integrada.

Los datos disponibles son escasos: el repositorio no incluye model card detallada, benchmarks ni información sobre idiomas o composición del dataset de entrenamiento. El peso real en safetensors es de 56.823.261.843 parámetros, superior al nominal de 35B, lo que sugiere que el recuento incluye tensores adicionales (posiblemente la cabeza MTP y componentes de visión, dado el pipeline image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B segun nombre |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (oQ5, cuantizacion mixta por tensor via oMLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), tal como indica el sufijo A3B del nombre: 35B parámetros totales con aproximadamente 3B activos por token. El pipeline declarado es image-text-to-text, lo que implica que el modelo incorpora un codificador visual y es capaz de procesar imágenes junto con texto. La model card menciona que la conversión conserva la cabeza MTP (multi-token prediction) nativa, una innovación orientada a la decodificación especulativa: el modelo predice varios tokens futuros en paralelo para acelerar la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La variante "Uncensored" del modelo base sugiere que se ha realizado un ajuste fino para eliminar o reducir los mecanismos de rechazo y alineamiento de seguridad, pero no se documenta el procedimiento. La cuantización oQ5 aplica precisiones mixtas por tensor, según indica el autor, y requiere oMLX con soporte para Qwen4 para cargar la cabeza MTP integrada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes y texto (image-text-to-text), lo que permite describir, analizar o razonar sobre contenido visual.
- Razonamiento y matemáticas: capacidades inferidas de la familia Qwen4, aunque no verificadas con benchmarks en este repositorio.
- Generación de código: esperable en la familia Qwen, sin datos específicos disponibles.
- Modo "uncensored": ausencia de filtros de rechazo en las respuestas, orientado a usos sin restricciones de contenido.
- Decodificación especulativa mediante cabeza MTP nativa.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Capacidades de agente y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización de 5 bits permiten ejecutar un modelo MoE de 35B en equipos con memoria unificada amplia, sin depender de GPU NVIDIA ni de servicios en la nube.
- Procesamiento de documentos con imágenes: gracias al pipeline image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinando texto e imagen en una sola pasada.
- Investigación sobre alineamiento y seguridad: la variante "uncensored" es útil para estudiar el comportamiento de modelos sin filtros, comparar respuestas con la versión alineada y analizar sesgos o riesgos.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material que los modelos alineados suelen rechazar, en un entorno local controlado.
- Prototipado de asistentes conversacionales: la ventana de contexto (no documentada) y el modo conversacional permiten construir demos multi-turno en local antes de migrar a infraestructura de producción.
- Evaluación de cuantización MLX: sirve como banco de pruebas para medir la degradación de calidad de oQ5 frente al modelo en precisión completa, especialmente en tareas multimodales y de razonamiento.
- Desarrollo con decodificación especulativa: la cabeza MTP conservada permite experimentar con aceleración de inferencia en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 41,9 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos, más overhead de activaciones y contexto.
- Hardware recomendado: Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). Con 48 GB podría intentarse con contexto reducido, pero no está garantizado.
- No es compatible con GPU NVIDIA ni con CUDA: la librería MLX es específica de Apple.
- Despliegue: requiere oMLX con soporte para Qwen4 para cargar la cabeza MTP. No es compatible directamente con llama.cpp, vLLM, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP debería mejorar el throughput respecto a una decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ5 | 35B nominales, ~3B activos | no disponible | Apache 2.0 | MLX safetensors 5 bits | Este modelo; uncensored, multimodal, MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; requiere más memoria |
| Modelos Qwen4 oficiales (variante alineada) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Con filtros de seguridad; benchmarks no disponibles en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los filtros de seguridad, lo que implica riesgo de generar contenido dañino, ofensivo o ilegal. No es apta para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que cuantifiquen este riesgo en esta variante.
- No se documentan los idiomas soportados ni la calidad en castellano; el comportamiento multilingüe es incierto.
- La longitud de contexto no está disponible, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- Requiere hardware Apple Silicon y la librería oMLX con soporte Qwen4; no es portable a otros stacks de inferencia sin reconversión.
- El recuento real de parámetros (56,8B) difiere del nominal (35B), lo que puede debersar problemas de memoria superiores a los esperados por el nombre.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede conllevar responsabilidades legales según la jurisdicción y el contenido generado.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; la calidad de la cuantización no está contrastada por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ5
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión del modelo base citada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
