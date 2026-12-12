# HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-RC1

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-RC1 es un ajuste fino (fine-tune) sin censura del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario HauhauCS en Hugging Face. Se distribuye en formato GGUF con cuantizaciones optimizadas mediante imatrix, lo que lo orienta a inferencia local y despliegue en entornos con recursos limitados. La variante "Balanced" sugiere un compromiso entre capacidad de respuesta y calidad, y "RC1" indica que se trata de una primera release candidate.

El modelo hereda la arquitectura Mixture-of-Experts (MoE) del Qwen4-35B-A3B, con 56.376.690.560 parámetros totales según los pesos safetensors del modelo base, de los cuales solo una fracción se activa por token (el sufijo A3B indica aproximadamente 3 mil millones de parámetros activos). Incorpora capacidades multimodales de tipo image-text-to-text, es decir, procesa imágenes y texto conjuntamente, y soporta inglés, chino y otros idiomas.

Su relevancia radica en dos factores: por un lado, ofrece una alternativa sin censura sobre una base Qwen4 reciente, útil para investigación en alineación y para aplicaciones donde los filtros del modelo original resultan restrictivos; por otro, su empaquetado GGUF con imatrix facilita la ejecución en hardware de consumo. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, multimodal image-text-to-text (heredada de Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3 mil millones (indicado por el sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix; niveles concretos no disponibles |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 37,4 GB); pesos originales safetensors en el modelo base |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo se activan aproximadamente 3 mil millones de parámetros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. La base incorpora procesamiento multimodal image-text-to-text, de modo que el modelo acepta entradas de imagen y texto combinadas. El fine-tune de HauhauCS se orienta a eliminar la censura del modelo original (tag "uncensored") manteniendo un equilibrio de comportamiento (variante "Balanced").

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas específicas introducidas por el autor del fine-tune. Las cuantizaciones GGUF se generaron con imatrix, una técnica que calibra la cuantización con estadísticas de activación para preservar mejor la calidad en bits reducidos.

## Capacidades

- Generación de texto conversacional multi-turno, con tag "conversational".
- Procesamiento multimodal image-text-to-text: interpretación de imágenes junto con instrucciones textuales.
- Razonamiento y respuesta sin los filtros de censura del modelo base, orientado a contenido que el original rechazaría.
- Soporte multilingüe: inglés, chino y otros idiomas (tag "multilingual").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue mediante APIs compatibles.
- Capacidad de ejecución local gracias al formato GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación en alineación y censura: permite estudiar cómo responde un modelo sin los filtros del original ante prompts sensibles, comparando comportamientos con la base Qwen4-35B-A3B para analizar el efecto de las capas de seguridad.
- Escritura creativa sin restricciones: útil para narrativa, guiones o contenido de ficción que aborde temas maduros y que los modelos alineados suelen rechazar, manteniendo coherencia multi-turno.
- Análisis de imágenes en entornos de investigación: al ser image-text-to-text, puede describir o extraer información de imágenes en flujos de trabajo donde se requiere un modelo local sin dependencia de APIs externas.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF con imatrix permiten ejecutarlo con llama.cpp u Ollama en equipos con GPU de gama alta para consumo, útil en prototipado y pruebas offline.
- Procesamiento multilingüe inglés-chino: adecuado para tareas de traducción, resumen o generación en ambos idiomas en contextos donde se necesita un modelo que domine el chino además del inglés.
- Experimentación con arquitecturas MoE: sirve como banco de pruebas para medir throughput y calidad de un MoE de 56 mil millones de parámetros totales con ~3 mil millones activos en escenarios reales.
- Generación de contenido para datasets sintéticos: puede emplearse para producir datos de entrenamiento en dominios donde el modelo base censura las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 37,4 GB; una cuantización Q4 rondaría los 30-35 GB, Q8 se acercaría a los 60 GB. Las cifras exactas por nivel de cuantización no están disponibles.
- GPU recomendadas: para cuantizaciones altas, A100 80 GB o H100; para Q4, una RTX 4090 (24 GB) resulta insuficiente para cargar el modelo completo en VRAM, pero puede funcionar con offloading parcial a RAM del sistema.
- GPU de consumo: posible en RTX 3090/4090 con cuantizaciones bajas y offloading, con penalización de latencia; en equipos con 64 GB o más de RAM puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere soporte para servidores de inferencia con API compatible.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3 mil millones de parámetros activos, el throughput por token debería ser favorable respecto a un denso de 56 mil millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-RC1 | 56,4 B | ~3 B | No disponible | Apache 2.0 | GGUF | Gated en HF |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B | ~3 B | No disponible | Apache 2.0 | Safetensors | Publico en HF |
| Alternativas sin censura de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con otras variantes sin censura del mismo tamaño no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la eliminación de filtros y el empaquetado GGUF con imatrix, a costa de un posible deterioro en la calidad general y en la seguridad.

## Limitaciones y advertencias

- Ausencia de censura: el modelo puede generar contenido ofensivo, peligroso o ilegal según el contexto de uso; requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; los fine-tunes sin censura suelen degradar la precisión factual respecto al modelo base.
- Degradación por cuantización: las versiones GGUF de baja precisión pueden perder calidad frente a los pesos originales en safetensors.
- Contexto e idiomas: la longitud de contexto no está documentada; el soporte se limita a inglés, chino y multilingüe sin garantías de calidad en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face.
- Release candidate: la etiqueta RC1 indica que es una versión preliminar, susceptible de cambios y sin validación extensa.
- Sin benchmarks ni documentación de entrenamiento: no hay evidencia publicada de rendimiento, lo que dificulta evaluar su idoneidad frente al modelo base.
- Responsabilidad legal: el uso de un modelo sin censura puede contravenir políticas de plataformas o normativas locales; el despliegue debe evaluarse caso por caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-RC1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio del fine-tune: no disponible
- Demo: no disponible
