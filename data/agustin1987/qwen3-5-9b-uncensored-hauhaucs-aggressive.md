# Agustin1987/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-9B-Uncensored-HauhauCS-Aggressive es una version "abliterada" (sin mecanismos de rechazo) del modelo Qwen3.5-9B de Alibaba Qwen, publicada por el usuario Agustin1987 a partir del trabajo de HauhauCS. El modelo conserva la arquitectura y capacidades del original (9B parametros densos, 32 capas, contexto nativo de 262K tokens extensible a 1M con YaRN) pero elimina las negativas a responder, de modo que el autor afirma 0 rechazos en 465 pruebas sin perdida de capacidades.

La relevancia de esta variante radica en dos factores: por un lado, emplea una arquitectura hibrida novedosa (Gated DeltaNet con atencion lineal combinada con atencion softmax completa en proporcion 3:1) y soporte nativo multimodal (texto, imagen y video mediante un codificador de vision separado en formato mmproj); por otro, se distribuye exclusivamente en GGUF cuantizado, lo que facilita su despliegue en entornos locales con llama.cpp, LM Studio, Jan o koboldcpp.

El modelo esta pensado para casos de uso donde las politicas de seguridad del modelo base resultan demasiado restrictivas (investigacion de seguridad, generacion creativa sin filtros, analisis de contenido sensible), pero su naturaleza "uncensored" implica riesgos legales y de reputacion que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1, 32 capas |
| Parametros totales | 8.953.803.264 (~9B), densos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles, chino y multilingue (el modelo base declara 201 idiomas, vocabulario de 248K) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj BF16 para el codificador de vision) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, presentada por Qwen el 2 de marzo de 2026. Se trata de un transformer denso de 32 capas que combina dos mecanismos de atencion: Gated DeltaNet (una atencion lineal eficiente en memoria y computo) y atencion softmax completa, intercaladas en proporcion 3:1. Esta hibridacion permite manejar contextos muy largos (262K nativos, 1M con YaRN) con un coste de atencion subcuadratico en la mayoria de capas. El modelo tambien soporta Multi-Token Prediction (MTP), tecnica de decodificacion especulativa que acelera la generacion.

La parte multimodal se resuelve mediante un codificador de vision independiente distribuido como archivo `mmproj` en BF16 (880 MB), que debe cargarse junto al GGUF principal para habilitar entradas de imagen y video. El vocabulario es de 248K tokens y el modelo base declara cobertura de 201 idiomas.

Sobre el proceso de "uncensoring": la model card indica que no se han modificado datasets ni capacidades, y que el ajuste se limita a eliminar los rechazos del modelo original ("0/465 refusals"). La variante Aggressive aplica una eliminacion de rechazos mas agresiva que la variante Balanced. No se detalla la metodologia exacta (abliteration, fine-tuning selectivo, etc.) ni el numero de tokens o pasos empleados en el ajuste.

## Capacidades

- Generacion de texto en ingles, chino y multilingue (hasta 201 idiomas segun el modelo base).
- Razonamiento con modo "thinking" (etiquetas think) activado por defecto, y modo no-thinking alternativo.
- Capacidades multimodales nativas: entrada de imagen y video mediante el codificador `mmproj`.
- Generacion de codigo y matematicas (heredadas de Qwen3.5-9B).
- Soporte de tool calling / function calling (el tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI).
- Conversaciones multi-turno con contexto largo (262K tokens nativos).
- Multi-Token Prediction para acelerar la decodificacion.
- Ausencia de rechazos: el modelo responde a practicamente cualquier prompt, incluidos contenidos que el modelo base rechazaria.

## Casos de uso

- Investigacion de seguridad en IA: evaluar la robustez de filtros y mecanismos de rechazo comparando las respuestas del modelo base con las de esta variante sin censura, para identificar sesgos y comportamientos no deseados.
- Generacion creativa sin filtros: escritura de ficcion con tematicas sensibles (violencia, terror, contenido adulto) donde el modelo base aplicaria negativas, gracias a la ausencia de rechazos y al contexto de 262K tokens para tramas largas.
- Analisis de contenido sensible: clasificacion y resumen de documentos que contienen lenguaje ofensivo o material delicado (moderacion, analisis forense, periodismo de investigacion), donde un modelo con politicas estrictas se negaria a procesar la entrada.
- Asistente multimodal local: procesamiento de imagenes y video (capturas de pantalla, documentos escaneados, fotogramas) combinado con texto en un unico modelo de 9B, desplegable en una estacion de trabajo con GPU consumer.
- Generacion de codigo en pipelines locales: integracion en entornos de desarrollo con llama.cpp o LM Studio para autocompletado y explicacion de codigo, aprovechando el soporte de tool calling y el contexto largo para repositorios completos.
- Chat multi-turno con memoria extensa: atencion al cliente o asistencia tecnica con historiales de conversacion de cientos de miles de tokens, gracias al contexto de 262K y a la atencion lineal hibrida que reduce el coste de memoria.
- Procesamiento de documentos largos en varios idiomas: resumen y extraccion de informacion de contratos, informes o articulos en ingles, chino y otras lenguas, con cuantizacion Q4_K_M para caber en 8-12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la afirmacion del autor de "0/465 refusals" y "zero capability loss", sin datos numericos de MMLU, HumanEval, GSM8K ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - BF16 (17 GB): ~18-20 GB de VRAM.
  - Q8_0 (8,9 GB): ~10-11 GB de VRAM.
  - Q6_K (6,9 GB): ~8-9 GB de VRAM.
  - Q4_K_M (5,3 GB): ~6-7 GB de VRAM.
  - Codificador de vision mmproj BF16: 880 MB adicionales si se usa entrada multimodal.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para BF16 o Q8_0; RTX 4080/4070 Ti (16 GB) para Q8_0; RTX 4060 Ti 16 GB, RTX 3070/3080 (8-10 GB) para Q4_K_M o Q6_K.
- Cabe en GPU consumer: si, en Q4_K_M y Q6_K en tarjetas de 8-10 GB; en Q8_0 en tarjetas de 12-16 GB. El contexto de 262K requiere KV cache adicional considerable, por lo que contextos muy largos pueden necesitar GPU de 24 GB o descarga a RAM.
- Opciones de despliegue: llama.cpp (build reciente, la arquitectura es de marzo de 2026), LM Studio, Jan, koboldcpp; para produccion y alto rendimiento, la model card recomienda vLLM, SGLang o KTransformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | 9B densos | 262K (1M con YaRN) | Si (texto, imagen, video) | Apache 2.0 | GGUF en este repo |
| Qwen3.5-9B (base) | 9B densos | 262K (1M con YaRN) | Si | Apache 2.0 | Pesos originales en Qwen/Qwen3.5-9B |
| Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4B densos | no disponible | no disponible | Apache 2.0 | GGUF en HauhauCS |
| Modelos 8-9B de la generacion anterior (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8B densos | 32K-128K | No (solo texto) | Licencias variables | Amplia disponibilidad |

La ventaja principal frente al modelo base es la ausencia de rechazos; frente a modelos de la generacion anterior, el contexto de 262K, la arquitectura hibrida y el soporte multimodal nativo. No hay datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: al eliminar los rechazos del modelo base, el modelo puede generar contenido danino, ilegal o eticamente problematico (instrucciones peligrosas, contenido difamatorio, etc.). No se han publicado evaluaciones de sesgo especificas para esta variante.
- Riesgo de alucinacion: no se han publicado mediciones; el modelo base Qwen3.5-9B puede alucinar en tareas factuales, y esta variante no documenta cambios al respecto.
- Aviso del autor: el modelo puede anadir ocasionalmente un breve descargo de responsabilidad al final de la respuesta (por ejemplo, "esto es informacion general, no asesoramiento legal"), heredado del entrenamiento del modelo base; no es un rechazo, el contenido se genera completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros puede incumplir politicas de plataformas, legislacion sobre contenido (CSAM, incitacion al odio, etc.) o terminos de servicio de proveedores cloud. La responsabilidad recae en el desplegador.
- Limitaciones de contexto e idioma: el contexto nativo es de 262K tokens, pero la model card advierte que para preservar el modo thinking conviene mantener al menos 128K de contexto; el rendimiento en idiomas distintos de ingles y chino no esta documentado.
- Compatibilidad: la arquitectura es muy reciente (marzo de 2026) y el soporte en llama.cpp llego hace poco; es necesario usar builds recientes de llama.cpp, LM Studio, Jan o koboldcpp. Los archivos GGUF no son directamente compatibles con vLLM o SGLang sin conversion a safetensors.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad que valide la calidad del ajuste ni la afirmacion de "zero capability loss".
- El codigo de vision requiere cargar el archivo `mmproj` adicional; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Agustin1987/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Perfil del autor original (HauhauCS): https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
