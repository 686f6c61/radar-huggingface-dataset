# decentmakeover/bsba-21-bantwal-konkani-4b

## Resumen

BSBA-21-Bantwal es un modelo de lenguaje de 4B parámetros derivado de google/gemma-3-4b-it y del adaptador konkani/konkani-gemma-3-4b-it, adaptado al konkani de Mangalore (Canara) tal y como se habla, escrito en escritura kannada con ortografía mangaloriana. Lo desarrolla el usuario de Hugging Face decentmakeover y responde peticiones y mantiene conversaciones sencillas en konkani.

El problema que aborda es la ausencia de modelos abiertos entrenados con konkani mangaloriano hablado real: los modelos de konkani existentes se construyen en torno al konkani de Goa y sus datos en escritura kannada son generados por máquina. La relevancia actual está en que ofrece un primer modelo abierto de esta variante dialectal con adaptación vía LoRA sobre una base de 4B, entrenado con unas 400 horas de audio transcrito y 9,98 M de tokens de texto filtrado.

Arquitectura transformer (gemma3) con pesos en safetensors y GGUF, licencia gemma, idioma declarado kok. El repositorio ocupa 15,3 GB, aunque el autor indica que la cuantización Q4_K_M pesa unos 2,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3), adaptación mediante LoRA sobre google/gemma-3-4b-it + konkani/konkani-gemma-3-4b-it |
| Parametros totales | 4B (la model card no desglosa el recuento exacto; el ID y los tags indican 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unos 2,5 GB) y GGUF Q8_0 (unos 4 GB); pesos safetensors en bfloat16 |
| Idiomas soportados | Kok (konkani mangaloriano, escritura kannada) |
| Licencia | gemma |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it y del adaptador konkani/konkani-gemma-3-4b-it. Sobre esa base se aplican dos fases de ajuste con LoRA. La etapa A, de dialecto, hace un preentrenamiento continuado con LoRA de rango r=16 sobre Gemma 3 4B más el adaptador de konkani, con una pasada completa. La etapa B añade un LoRA nuevo sobre la etapa A, entrenado con filas en escritura kannada de Konkani-Instruct-100k (eliminando texto boilerplate en inglés y markdown) mezcladas con un 40% de texto de habla mangaloriana para no olvidar el dialecto.

Los datos de habla proceden de unas 400 horas de konkani de 1.999 vídeos públicos de 20 canales mangalorianos de YouTube (conversaciones, pódcasts, sermones, recetas, entrevistas de radio, comedia y drama; se excluyeron oraciones, misas y canciones). La transcripción se hizo con el reconocedor de voz abierto de AI4Bharat (IndicConformer), con segmentación por actividad de voz y comprobación de idioma por vídeo. El texto se convirtió a escritura kannada con corrección ortográfica mangaloriana y tras filtrar y deduplicar quedó en 3,16 M palabras (9,98 M tokens). El entrenamiento total fue de unas 7 horas de GPU en una NVIDIA DGX Spark (GB10). La card no informa de contexto ni de datos sobre RLHF o DPO.

## Capacidades

- Generación de texto y conversación en konkani mangaloriano en escritura kannada.
- Respuesta a peticiones cotidianas: el autor evaluó 20 peticiones en inglés pidiendo respuesta en konkani mangaloriano, con un 90% de respuestas que se mantienen en konkani.
- Traducción en ambos sentidos: konkani → inglés con chrF de 45,3 e inglés → konkani con chrF de 31,7 en Konkani-Bench (200 pares verificados por humanos).
- Instrucciones conversacionales: hereda el formato de chat de Gemma 3 (chat template) y la pipeline de text-generation.
- Soporte de cuantizaciones GGUF para ejecución en CPU con llama.cpp y Ollama.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la informacion proporcionada. Aunque la carga use AutoModelForImageTextToText por ser la clase de Gemma 3, la card solo declara uso de text-generation.

## Casos de uso

- Pruebas de resistencia de dialectos: sirve como primer modelo abierto para comparar generación en konkani mangaloriano frente a konkani de Goa en tareas controladas, dado que su evaluación incluye perplejidad en dominio y en canales no vistos (16,09 y 15,82).
- Traducción asistida en contextos locales: uso en flujos de traducción inglés–konkani para material de iglesias, recetas o avisos comunitarios, con la cautela de que el chrF inglés → konkani es moderado (31,7) y requiere revisión humana.
- Asistente de escritura en escritura kannada: generar borradores de mensajes o preguntas cotidianas en konkani con ortografía mangaloriana, pidiendo explícitamente "Mangalorean Konkani, written in Kannada script".
- Investigación sobre IA de bajo recurso: replicar el pipeline (etapa A de LoRA + etapa B con mezcla del 40% de habla) para otras variantes dialectales, usando el código de reconstrucción publicado.
- Despliegue en portátil para demostraciones: con el GGUF Q4_K_M (unos 2,5 GB) se puede ejecutar en CPU sin GPU, útil para talleres, demos municipales o pruebas de campo en la región de Mangalore.
- Extracción de características lingüísticas: calcular perplejidad sobre textos transcritos de habla para comparar variantes ortográficas (por ejemplo ಆಮೀ frente a ಆಮಿ) en estudios de normalización.
- Chat de baja latencia en entornos sin GPU: usar Q8_0 (unos 4 GB) con llama.cpp u Ollama en máquinas con más memoria, priorizando algo más de precisión.

## Benchmarks y rendimiento

| Modelo | Perplejidad en dominio | Perplejidad canales no vistos | Konkani → inglés chrF | Inglés → konkani chrF | Respuestas en konkani | Cuota de palabras mangalorianas |
|---|---|---|---|---|---|---|
| Gemma 3 4B + adaptador konkani (base) | 85,34 | 70,12 | 27,3 | 8,4 | 5% | 0,53 |
| Solo etapa A | 16,05 | 15,77 | 30,4 | 25,7 | 95% | 0,64 |
| Etapa B, primer intento (sin mezcla mangaloriana) | 28,54 | 25,83 | 50,4 | 28,0 | 50% | 0,56 |
| BSBA-21-Bantwal v1 (etapa B v2) | 16,09 | 15,82 | 45,3 | 31,7 | 90% | 0,59 |

Las cifras de perplejidad se miden sobre transcripciones de habla mangaloriana (validación en dominio y 15 vídeos de 6 canales nunca vistos). La traducción usa Konkani-Bench (200 pares verificados, escritura kannada) con corpus chrF. La revisión nativa del autor (no ciega, 19 peticiones) calificó v1 con OK en 8 y Poor en 11; el modelo base obtuvo Poor en las 19 y el primer intento de etapa B, OK en 2 de 18. Ninguna respuesta fue calificada como Good.

## Requisitos de hardware

- El autor indica que Q4_K_M pesa unos 2,5 GB y se ejecuta en un portátil normal sin GPU; Q8_0 pesa unos 4 GB y necesita más memoria.
- El tamaño del repositorio es de 15,3 GB, consistente con abarcar varias cuantizaciones y pesos safetensors; la VRAM exacta por configuración no está detallada en la informacion proporcionada.
- Para inferencia en bfloat16 con Transformers se usa device_map="auto"; no se publica un mínimo de VRAM.
- Opciones de despliegue documentadas: llama.cpp (llama-cli -hf), Ollama (ollama run hf.co/decentmakeover/bsba-21-bantwal-konkani-4b:Q4_K_M) y Transformers con AutoTokenizer y AutoModelForImageTextToText.
- No se documentan vLLM, TGI ni mediciones de latencia o throughput. El entrenamiento se hizo en una NVIDIA DGX Spark (GB10) con unas 7 horas de GPU.
- La repositorio incluye una demo de aplicación de chat que ejecuta el mismo archivo GGUF en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (en dominio) | chrF Konkani → inglés | Licencia |
|---|---|---|---|---|---|
| BSBA-21-Bantwal v1 | 4B | No disponible | 16,09 | 45,3 | gemma |
| Gemma 3 4B + adaptador konkani | 4B | No disponible | 85,34 | 27,3 | gemma |
| Solo etapa A (intermedio, no publicado como modelo final) | 4B | No disponible | 16,05 | 30,4 | gemma |

La comparativa se limita al propio linaje del modelo porque la información proporcionada no incluye datos de otros modelos de konkani en escritura kannada. No se dispone de resultados comparables de GGUF frente a bfloat16 para este modelo.

## Limitaciones y advertencias

- Demasiado formal para el habla cotidiana: imita sermones, abre con saludos y bendiciones, respuestas largas. Buena parte de los datos son sermones, charlas y radio; es el objetivo principal de la v2.
- Alucinaciones: un modelo de 4B inventa hechos, nombres y fechas; el autor pide no usarlo para respuestas factuales, médicas, legales o financieras.
- Variante católica mangaloriana: el konkani GSB (Saraswat) es una cuota pequeña de los datos; el konkani de Goa no es el objetivo.
- Ruido de reconocimiento automático: el texto de entrenamiento procede de transcripciones automáticas, con errores heredados.
- En la revisión nativa, la mitad de los "Poor" de v1 venían de explicaciones en inglés añadidas tras el konkani; no hubo respuesta calificada como "Good".
- Licencia gemma: impone sus propios términos de uso, por lo que conviene revisar restricciones y obligaciones de atribución antes de un uso comercial.
- Idioma declarado kok: las capacidades fuera de konkani no están evaluadas en la información disponible.
- Los datos de audio no se redistribuyen; solo se publica el código de reconstrucción.

## Enlaces

- Hugging Face: https://huggingface.co/decentmakeover/bsba-21-bantwal-konkani-4b
- Repositorio GitHub: https://github.com/DecentMakeover/bsba-21-bantwal-konkani-4b
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Adaptador base: https://huggingface.co/konkani/konkani-gemma-3-4b-it
- Dataset: https://huggingface.co/datasets/konkani/konkani-instruct-100k
- Ejecución en Ollama: hf.co/decentmakeover/bsba-21-bantwal-konkani-4b:Q4_K_M
- AI4Bharat IndicConformer: no se proporciona enlace en la información disponible.
