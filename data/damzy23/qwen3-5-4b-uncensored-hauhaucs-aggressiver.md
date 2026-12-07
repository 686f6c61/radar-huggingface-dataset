# Damzy23/Qwen3.5-4B-Uncensored-HauhauCS-Aggressiver

## Resumen

Qwen3.5-4B-Uncensored-HauhauCS-Aggressiver es un ajuste fino de tipo "uncensored" del modelo base Qwen3.5-4B de Alibaba Qwen, publicado por el usuario Damzy23 bajo el paraguas del proyecto HauhauCS. El objetivo declarado es eliminar los rechazos (refusals) del modelo original sin degradar sus capacidades, manteniendo intactos los datos y el comportamiento funcional del modelo base. Se distribuye exclusivamente en formato GGUF, lo que lo hace directamente utilizable en runtimes de inferencia local como llama.cpp, LM Studio, Jan o koboldcpp.

El modelo base Qwen3.5-4B es un transformer denso de 4.205.751.296 parametros (aproximadamente 4B) con 32 capas y una arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion softmax completa en una proporcion 3:1. Soporta una ventana de contexto nativa de 262K tokens, extensible a 1M mediante YaRN, y es nativamente multimodal (texto, imagen y video) gracias a un encoder de vision separado (mmproj).

La relevancia de esta ficha radica en dos factores: por un lado, documenta una arquitectura de nueva generacion (publicada el 2026-03-02) con soporte reciente en llama.cpp; por otro, ilustra el fenomeno de los modelos "desbloqueados" orientados a usos donde el filtrado del modelo base resulta limitante. El autor afirma 0 rechazos en 465 pruebas, aunque no aporta la metodologia ni el conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa en proporcion 3:1; 32 capas |
| Parametros totales | 4.205.751.296 (~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens nativo; extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles, chino y multilingue (el modelo base declara 201 idiomas y vocabulario de 248K) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye encoder de vision mmproj en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B original: un transformer denso de 32 capas que intercala bloques de atencion lineal Gated DeltaNet con bloques de atencion softmax completa en una proporcion 3:1. Esta hibridacion busca reducir el coste computacional y de memoria en contextos largos manteniendo la calidad de atencion global donde es necesaria. Incorpora soporte de multi-token prediction (MTP), una tecnica de decodificacion especulativa que acelera la generacion al predecir varios tokens por paso. El vocabulario es de 248K entradas, lo que explica su cobertura de 201 idiomas.

El ajuste fino de HauhauCS se presenta como "lossless": el autor afirma no haber modificado datasets ni capacidades, limitandose a eliminar los rechazos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras. La variante "Aggressive" aplica una eliminacion de rechazos mas agresiva que una eventual variante "Balanced". El modelo es nativamente multimodal: el encoder de vision se distribuye como archivo mmproj independiente (645 MB) y debe cargarse junto al GGUF principal para procesar imagenes y video.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto muy amplia (262K tokens nativos).
- Razonamiento con modo "thinking" por defecto (etiquetas think) y modo no-thinking configurable mediante parametros de muestreo distintos.
- Procesamiento multimodal nativo: entrada de imagenes y video mediante el encoder mmproj.
- Capacidades multilingues amplias: el modelo base declara 201 idiomas, con enfasis en ingles y chino.
- Soporte de multi-token prediction (MTP) para acelerar la decodificacion.
- Ausencia declarada de rechazos: el autor reporta 0/465 refusals en la variante Aggressive.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling, ni comportamiento agentico multi-paso.

## Casos de uso

- Asistente conversacional local sin filtrado: el modelo puede mantener dialogos multi-turno largos gracias a su contexto de 262K tokens, adecuado para usuarios que necesitan respuestas sin rechazos en entornos de investigacion o creativos.
- Analisis de documentos extensos: con 262K tokens de contexto (hasta 1M con YaRN) puede procesar libros, expedientes o bases de codigo completas en una sola pasada, resumiendo o extrayendo informacion.
- Procesamiento de imagenes y video en local: cargando el mmproj junto al GGUF, el modelo puede describir imagenes, extraer texto de capturas o analizar fotogramas de video en un runtime como llama.cpp o LM Studio.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido donde el filtrado del modelo base resulta limitante, aprovechando la eliminacion de rechazos declarada.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (2,6 GB) y Q6_K (3,3 GB) permiten ejecutar el modelo en GPUs de consumo y en CPU, facilitando prototipado rapido sin infraestructura dedicada.
- Traduccion y procesamiento multilingue: su vocabulario de 248K y cobertura de 201 idiomas lo hacen util para tareas de traduccion o normalizacion de texto en multiples lenguas, con especial solidez en ingles y chino.
- Investigacion sobre alineacion y seguridad: util como objeto de estudio para comparar el comportamiento de un modelo base frente a su version desbloqueada en tareas de evaluacion de rechazos y sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta "0/465 refusals" en la variante Aggressive, sin detallar el conjunto de evaluacion, la metodologia ni las metricas de capacidad empleadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en BF16, 4,5 GB en Q8_0, 3,5 GB en Q6_K y 3 GB en Q4_K_M (mas ~645 MB adicionales si se carga el encoder de vision).
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia y contexto completo; RTX 4090, RTX 3090 o RTX 4080 para uso local con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para cuantizaciones Q4_K_M a Q8_0; en 6 GB con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, LM Studio, Jan y koboldcpp para uso local; vLLM, SGLang o KTransformers para produccion y alto throughput (recomendado por los autores del modelo base).
- Latencia y throughput: no disponibles. El soporte de MTP deberia mejorar el throughput respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.
- Nota: al ser una arquitectura nueva (2026-03-02), es necesario usar una build reciente de llama.cpp para evitar incompatibilidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressiver | ~4B denso | 262K (1M YaRN) | Si (texto, imagen, video) | Apache 2.0 | GGUF | Sin rechazos declarados; sin benchmarks publicados |
| Qwen3.5-4B (base) | ~4B denso | 262K (1M YaRN) | Si | Apache 2.0 | Safetensors, GGUF | Modelo original con filtrado; referencia de capacidades |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | ~9B denso | No disponible | No disponible | Apache 2.0 (presumible) | GGUF | Variante mayor del mismo proyecto HauhauCS |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegues de cara al publico sin filtros adicionales.
- El autor advierte que el modelo puede anadir ocasionalmente un descargo de responsabilidad breve al final de una respuesta (por ejemplo, "esto es informacion general, no asesoramiento legal"), heredado del entrenamiento del modelo base; no es un rechazo, pero puede aparecer.
- Riesgo de alucinacion: como cualquier modelo de 4B, la precision factografica es limitada y no se han publicado evaluaciones que la cuantifiquen.
- La afirmacion "0/465 refusals" y "zero capability loss" no esta respaldada por una metodologia publica ni por benchmarks reproducibles.
- El modelo se distribuye solo en GGUF; no hay pesos en safetensors en el repo, lo que limita el reentrenamiento o el ajuste fino directo.
- El soporte de la arquitectura en herramientas es reciente; pueden aparecer bugs o comportamientos inconsistentes en versiones antiguas de llama.cpp.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el uso de un modelo desbloqueado en produccion conlleva responsabilidad legal sobre el contenido generado.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica ausencia de validacion comunitaria.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso, por lo que no deberia asumirse su disponibilidad en pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Damzy23/Qwen3.5-4B-Uncensored-HauhauCS-Aggressiver
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B del mismo proyecto: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Repositorio del autor HauhauCS: https://huggingface.co/HauhauCS
- Discord del proyecto: https://discord.gg/SZ5vacTXYf
