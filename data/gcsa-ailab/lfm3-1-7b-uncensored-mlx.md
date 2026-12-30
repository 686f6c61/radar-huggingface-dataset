# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX

## Resumen

LFM3-1.7B-Uncensored-MLX es un archivo comunitario publicado por GCSA-AiLab que contiene una familia de conversiones al formato MLX del modelo LiquidAI/LFM3-1.7B, un modelo de texto de 1,73 mil millones de parámetros disenado por Liquid AI para agentes locales y aplicaciones especializadas. El repositorio no distribuye un unico conjunto de pesos, sino cuatro variantes cuantizadas en MLX (4 bits, 6 bits, 8 bits y BF16) que el usuario debe descargar por separado.

La derivacion introduce cambios de tipo Abliterix en las proyecciones de atencion, lo que reduce de forma significativa el filtrado de seguridad y el comportamiento de rechazo del modelo original. Esa modificacion es precisamente el motivo por el que la model card recomienda su uso en entornos de investigacion, pruebas o entornos controlados, y desaconseja el despliegue directo en produccion o en aplicaciones comerciales de cara al publico.

El modelo hereda del original una arquitectura hibrida de 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, una ventana de contexto de 262.144 tokens compartida entre entrada y salida, y entrenamiento especifico para llamada a herramientas y salida estructurada. Su formato MLX lo orienta a despliegue en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global (especificacion del modelo base) |
| Parametros totales | 1,73B (especificacion del modelo base; no verificado en este repositorio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida (especificacion del modelo base) |
| Tipos de cuantizacion | MLX en 4 bits, 6 bits, 8 bits y BF16 |
| Idiomas soportados | El modelo base declara 16 idiomas; los metadatos de este repositorio listan zh y en |
| Licencia | LFM Open License v1.0 (campo `license: other` en el repo) |
| Formato de pesos | safetensors en formato MLX; repositorio de 7,7 GB incluyendo todas las variantes |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida que combina convoluciones cortas con compuerta y atencion en dos regimenes: ventana deslizante y atencion global. De las 24 capas, 13 son convoluciones cortas con compuerta, 5 usan atencion de ventana deslizante y 6 usan atencion global. Esta mezcla permite manejar una ventana de contexto de 262.144 tokens compartida entre entrada y salida con un coste computacional menor que un transformer de atencion completa equivalente. El modelo original fue entrenado especificamente para uso de herramientas y salida estructurada, de modo que puede extraer campos de una conversacion y generar argumentos conformes a la definicion de una funcion.

La variante publicada por GCSA-AiLab aplica cambios Abliterix sobre las proyecciones de atencion del modelo base. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original o en la derivacion. Tampoco se documenta el procedimiento exacto de abliteracion mas alla de la mencion a las proyecciones de atencion. El autor advierte explicitamente de que estos cambios pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo, y recomienda validar el formato exacto sobre la tarea concreta antes de usarlo.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte declarado de 16 idiomas en el modelo base.
- Llamada a herramientas y function calling: entrenado para generar argumentos que coinciden con una definicion de funcion.
- Salida estructurada: extraccion de campos a partir de conversaciones y generacion de datos con formato definido.
- Razonamiento multi-paso orientado a agentes locales, segun el diseno declarado por Liquid AI para el modelo original.
- Ventana de contexto larga de 262.144 tokens, adecuada para conversaciones y documentos extensos.
- Capacidad de ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.
- Comportamiento de rechazo reducido respecto al modelo base como consecuencia de los cambios Abliterix.

## Casos de uso

- Agentes locales en Apple Silicon: el formato MLX y las cuantizaciones de 4, 6 y 8 bits permiten ejecutar el modelo en Mac con memoria unificada, integrándolo en flujos de automatizacion personal o de laboratorio.
- Extraccion de campos de conversaciones: el entrenamiento en salida estructurada permite convertir transcripciones o chats en registros con esquema fijo, util en tareas de anotacion o ingestión de datos.
- Generacion de argumentos para function calling: el modelo puede actuar como planificador que emite llamadas conformes a definiciones de funciones en un pipeline de agentes.
- Prototipado de asistentes conversacionales multilingues: con soporte de chino e ingles y contexto de 256K, sirve para probar dialogos largos antes de invertir en un modelo mayor.
- Investigacion sobre seguridad y alineacion: al ser una derivacion con filtrado reducido, resulta util para estudiar comportamiento de rechazo, sesgos y eficacia de salvaguardas en entornos controlados.
- Evaluacion de cuantizacion en MLX: las cuatro variantes (4, 6, 8 bits y BF16) permiten medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.
- Ajuste fino de dominio en tareas de nicho: al ser un modelo de 1,73B, el coste de fine-tuning es bajo para terminologia y formatos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 7,7 GB porque agrupa las cuatro variantes; la model card recomienda descargar solo la variante necesaria.
- El formato es MLX, por lo que el despliegue natural es en hardware Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA en esta publicacion.
- Con 1,73B de parametros, las variantes de 4 y 6 bits son las mas ligeras y las mas adecuadas para equipos con memoria unificada limitada; BF16 requiere mas memoria y se reserva a equipos con mas recursos.
- No se proporcionan estimaciones de VRAM, latencia ni throughput en la informacion disponible.
- Opciones de despliegue: runtime MLX en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- La ventana de contexto usable depende del runtime y de la memoria disponible, segun advierte la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX (este) | 1,73B (base) | 262.144 tokens (base) | LFM Open License v1.0 | MLX safetensors (4/6/8 bits, BF16) | Derivacion comunitaria con cambios Abliterix; solo zh y en en metadatos |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | LFM Open License v1.0 | safetensors | Modelo original con salvaguardas intactas y 16 idiomas declarados |
| GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16 | 1,73B (base) | 262.144 tokens (base) | LFM Open License v1.0 | MLX BF16 | Misma derivacion sin cuantizacion, mayor huella de memoria |

No se dispone de datos de rendimiento comparado en la informacion proporcionada. Otras alternativas de la misma categoria (modelos de ~1,7B para agentes y function calling) no estan documentadas en las fuentes disponibles.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, entornos publicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad.
- No ha recibido optimizacion de seguridad rigurosa; el autor declina responsabilidad por las consecuencias de su uso.
- Se recomienda uso en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- Se aconseja monitorizacion en tiempo real de las salidas y revision manual cuando sea necesario.
- Los cambios Abliterix pueden alterar el comportamiento de rechazo y el formato de salida; hay que validar la variante concreta sobre la tarea antes de usarla.
- Los metadatos del repositorio solo declaran zh y en, aunque el modelo base declara 16 idiomas; el soporte real de otros idiomas en esta derivacion no esta verificado.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse antes de cualquier despliegue productivo.
- El recuento de parametros de 1,73B corresponde al modelo base y no se ha verificado en este repositorio.
- Riesgo de alucinacion propio de un modelo de 1,73B; no hay evaluaciones publicadas que lo cuantifiquen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX
- Variante 4 bits: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-4bit
- Variante 6 bits: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-6bit
- Variante 8 bits: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Variante BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/README_zh-CN.md
- Notas tecnicas en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/technical-en.md
- Notas tecnicas en chino: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/main/LICENSE
- Arbol de archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/tree/main
