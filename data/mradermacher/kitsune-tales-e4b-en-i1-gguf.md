# mradermacher/Kitsune-Tales-E4B-EN-i1-GGUF

## Resumen
Kitsune-Tales-E4B-EN-i1-GGUF es la recopilación de cuantizaciones GGUF (método i1 con imatrix) creada por mradermacher sobre el modelo whoashish115/Kitsune-Tales-E4B-EN, un ajuste fino LoRA orientado a escritura creativa, novelas ligeras, fantasía y estética anime. El modelo base se etiqueta como perteneciente a la familia "gemma4" y fue entrenado con un dataset sintético inglés (whoashish115/Kitsune-Tales-EN-Fantasy-SFT). El objetivo es especializar un modelo de tamaño E4B en generación narrativa estilizada en inglés.

La relevancia de este repositorio es de tipo práctico: mradermacher publica más de 25 variantes de cuantización (desde 3,4 GB en IQ1_S hasta 6,3 GB en Q6_K) que permiten ejecutar el modelo en GPUs de consumo mediante llama.cpp y herramientas compatibles. La model card indica además que se trata de un modelo con capacidades de visión, aunque los archivos mmproj se alojan en el repositorio estático.

La ficha debe leerse con cautela: la información pública disponible es escasa y procede casi por completo de la model card del cuantizador, sin datos verificados de arquitectura, longitud de contexto ni benchmarks. El recuento de descargas (2.627) y el tamaño del repositorio (111,0 GB) son los únicos indicadores de uso disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como familia "gemma4"; el repositorio es únicamente una cuantización GGUF del modelo base) |
| Parámetros totales | no disponible (el nombre "E4B" sugiere escala ~4B, dato no confirmado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también estática en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo imatrix incluido para crear cuantizaciones propias) |

## Arquitectura y entrenamiento
No se ha publicado información detallada sobre la arquitectura interna del modelo base. La model card solo indica que el original es un adaptador LoRA (whoashish115/Kitsune-Tales-E4B-EN) ajustado sobre un modelo etiquetado como "gemma4", orientado a creative-writing, light-novel, fantasy y anime. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

El único dato de entrenamiento disponible es el dataset declarado, whoashish115/Kitsune-Tales-EN-Fantasy-SFT, descrito en las etiquetas como datos sintéticos en inglés. Este repositorio en concreto no modifica los pesos más allá de la cuantización: mradermacher ha aplicado cuantización i1 con matriz de importancia (imatrix), generando variantes desde 3,4 GB hasta 6,3 GB. Todos los archivos GGUF son compatibles con llama.cpp y con el ecosistema estándar de inferencia local.

## Capacidades
- Generación de texto creativo en inglés, especialmente narrativa de fantasía, novelas ligeras y estilo anime.
- Continuación y expansión de historias con consistencia estilística (el ajuste está entrenado explícitamente para escritura creativa).
- Capacidad de visión declarada en la model card del cuantizador (el mmproj correspondiente se distribuye en el repositorio estático), si bien no se detalla el alcance de dicha capacidad.
- Conversación multirrondo (etiqueta "conversational").
- Compatible con endpoints y librería transformers según los metadatos.
- No hay evidencia publicada de tool calling, function calling, razonamiento matemático o generación de código.

## Casos de uso
- Redacción y publicación de novelas ligeras: el ajuste LoRA está entrenado sobre datos de fantasía y light-novel, por lo que es adecuado para generar capítulos, diálogos y descripciones con un registro estilizado en inglés.
- Plataformas de ficción interactiva y juegos de rol por texto: las variantes GGUF de 4-6 GB permiten desplegar el modelo en local con baja latencia para narrar turnos de historia.
- Asistencia creativa para guionistas y worldbuilding: generación de personajes, lore y tramas secundarias en inglés con el estilo que el ajuste refuerza.
- Chatbots temáticos de personajes anime/fantasy: la etiqueta conversational y el tono del dataset lo hacen razonable para diálogos con esos personajes.
- Prototipado en estaciones de trabajo sin GPU de servidor: las cuantizaciones Q4_K_M (5,4 GB) y Q4_K_S (5,3 GB) recomendadas por el autor caben en GPUs de consumo.
- Evaluación de cuantizaciones de calidad frente a tamaño: el repositorio incluye imatrix y variantes desde IQ1 a Q6_K, útil para experimentar con el compromiso calidad/VRAM en un modelo de escritura creativa.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse en local con llama.cpp, los textos generados no salen del entorno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada según el archivo: IQ1_S ~3,4 GB; IQ2_M ~3,9 GB; Q3_K_M ~4,9 GB; IQ4_XS ~5,1 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,8 GB; Q6_K ~6,3 GB (más overhead de contexto).
- GPU recomendadas: no hay datos publicados del autor; por rango de tamaño, GPUs de consumo con 8 GB o más (RTX 4060/4070, RTX 3060 12 GB) pueden ejecutar Q4_K_S/Q4_K_M; tarjetas de trabajo como A100/H100 no tienen sentido para un modelo de este tamaño, pero son compatibles si se requiere.
- Cabe en GPUs de consumo: sí, con las cuantizaciones de 3,4-5,4 GB. Es necesario dejar margen para el contexto y el archivo mmproj de visión.
- Opciones de despliegue: llama.cpp, Ollama, cascadas estándar de GGUF (p. ej., LM Studio). Compatible con transformers en el modelo base original. Para TGI o vLLM se recomendaría usar los pesos originales no cuantizados, no disponibles en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kitsune-Tales-E4B-EN-i1-GGUF (este) | ~3,4-6,3 GB según cuantización | no disponible | apache-2.0 | GGUF en HF |
| Kitsune-Tales-E4B-EN-GGUF (versión estática de mradermacher) | rangos similares | no disponible | apache-2.0 | GGUF en HF |
| Kitsune-Tales-E4B-EN (modelo base LoRA) | no disponible | no disponible | apache-2.0 | HF |
| Gemma 2 2B / Gemma 3 4B (familia base de referencia) | ~2-4B parámetros | 8K-128K según versión | Gemma (uso permitido con condiciones) | HF, GGUF no oficial |

No se dispone de datos de rendimiento comparativo; la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias
- Modelo especializado en inglés: la etiqueta de idioma es exclusivamente "en"; no se garantiza calidad en castellano u otros idiomas.
- Enfoque en fantasía y novelas ligeras: es probable que el ajuste degrade el rendimiento generalista (razonamiento, matemáticas, código) frente al modelo base, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinación: al tratarse de un modelo de escritura creativa ajustado sobre datos sintéticos, no es fiable para tareas factuales.
- Cuantizaciones de baja precisión (IQ1/IQ2) están marcadas por el propio autor como de calidad muy baja ("for the desperate", "very low quality"); no se recomiendan para producción.
- La model card indica que es un modelo de visión, pero los archivos mmproj viven en el repositorio estático; habrá que descargarlos aparte.
- No hay datos publicados sobre arquitectura, contexto, datos de entrenamiento ni sesgos, lo que limita la evaluación rigurosa.
- La licencia apache-2.0 consta en los metadatos, pero conviene verificar las condiciones del modelo base "gemma4" para uso comercial, ya que podrían ser más restrictivas.

## Enlaces
- modelo GGUF: https://huggingface.co/mradermacher/Kitsune-Tales-E4B-EN-i1-GGUF
- modelo base: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-EN
- dataset: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-EN-Fantasy-SFT
- versión estática GGUF (con mmproj): https://huggingface.co/mradermacher/Kitsune-Tales-E4B-EN-GGUF
- lista de descargas/resumen: https://hf.tst.eu/model#Kitsune-Tales-E4B-EN-i1-GGUF
- guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- comparativa de cuantizaciones (gráfico de ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
