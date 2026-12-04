# HeartMuLa/HeartMuLa-oss-3B

## Resumen

HeartMuLa-oss-3B es un modelo de lenguaje musical de código abierto desarrollado por MuLa Labs que genera canciones completas con voz a partir de letras y etiquetas de estilo. Con 3.938.113.536 parámetros (aproximadamente 3,9 mil millones), se distribuye bajo licencia Apache 2.0 y forma parte de una familia de modelos abiertos que incluye componentes auxiliares como HeartCodec-oss y HeartTranscriptor-oss. El modelo se publica en Hugging Face con el pipeline `text-to-audio` y está orientado a la creación musical asistida por IA.

El modelo resuelve el problema de la síntesis musical completa a partir de texto: el usuario proporciona la letra de una canción y descriptores de estilo, y el modelo produce audio con voces. Está diseñado para ser multilingüe, con soporte declarado para chino, inglés, japonés, coreano y español, lo que lo hace relevante para creadores y desarrolladores que necesitan generar contenido musical en varios idiomas sin depender de servicios propietarios.

Su relevancia actual radica en que combina una licencia permisiva (Apache 2.0), un tamaño manejable (3,9 mil millones de parámetros) y un ecosistema de herramientas abiertas (repositorio `heartlib`, demo y sitio web), lo que facilita el despliegue local y la experimentación por parte de desarrolladores e investigadores. La model card no detalla la arquitectura interna ni la longitud de contexto, por lo que esos datos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 3.938.113.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingual, zh, en, ja, ko, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, componentes de difusión o codec de audio). La model card lo describe como un «modelo de lenguaje musical» de 3B parámetros que genera canciones completas con voz a partir de letras y etiquetas de estilo, y lo encuadra dentro de una familia de modelos de fundación musical junto con HeartCodec-oss y HeartTranscriptor-oss. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. El paper asociado (arXiv:2601.10547, «HeartMuLa: A Family of Open Sourced Music Foundation Models») es la referencia indicada para obtener detalles sobre el entrenamiento y la arquitectura, pero su contenido no está incluido en la información disponible.

## Capacidades

- Generación de audio musical completo con voces a partir de letras y etiquetas de estilo (pipeline `text-to-audio`).
- Creación de canciones con letra proporcionada por el usuario y control de estilo mediante tags.
- Soporte multilingüe declarado para chino, inglés, japonés, coreano y español (y etiqueta genérica «multilingual»).
- Integración en flujos de creación musical: la model card menciona creación de covers, remixes y edición de pasajes de una canción en MuLa Studio.
- Ecosistema de componentes auxiliares: HeartCodec-oss (probablemente codificador/decodificador de audio) y HeartTranscriptor-oss (probablemente transcripción).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo thinking, visión o audio de entrada: no disponible en la información (el modelo es de salida de audio, no se documenta entrada de audio).

## Casos de uso

- Generación de canciones completas para maquetas: un compositor introduce la letra y etiquetas de estilo y obtiene una pista con voz para evaluar arreglos antes de una producción profesional, gracias a que el modelo genera audio vocal completo desde texto.
- Creación de contenido musical multilingüe: artistas o agencias que necesitan versiones en chino, inglés, japonés, coreano o español pueden usar el mismo modelo para producir canciones en varios idiomas sin cambiar de herramienta.
- Prototipado rápido en estudios de producción musical: el modelo permite generar borradores de canciones en minutos para iterar sobre estilo y estructura antes de grabar con músicos reales.
- Educación musical y demostraciones: docentes pueden generar ejemplos auditivos de estilos o estructuras de canción a partir de descripciones textuales para ilustrar conceptos en clase.
- Integración en aplicaciones de creación de contenido: desarrolladores pueden incorporar el modelo vía `heartlib` en herramientas web o de escritorio que generen música personalizada para vídeos, pódcasts o juegos, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigación en modelos de fundación musical: académicos pueden usar el modelo y sus componentes (HeartCodec-oss, HeartTranscriptor-oss) como base para experimentos de generación y análisis musical, citando el paper asociado.
- Creación de covers y remixes: la model card menciona explícitamente la edición de pasajes y la creación de covers en MuLa Studio, lo que permite a creadores reutilizar letras existentes con nuevos estilos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Como referencia orientativa, un modelo de 3,9 mil millones de parámetros en safetensors ocupa aproximadamente 15,8 GB en el repositorio (tamaño del repo), lo que sugiere pesos en precisión de 32 bits o similar; la VRAM necesaria dependerá de la cuantización y del pipeline de audio asociado, datos no especificados.
- GPU recomendadas: no disponible en la información.
- ¿Cabe en GPU de consumo? No disponible en la información; el tamaño del repo (15,8 GB) sugiere que podría requerir GPUs con más de 16 GB de VRAM en el formato publicado, pero no se confirma.
- Opciones de despliegue: el repositorio GitHub `heartlib` se indica como vía para quickstart y despliegue local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación de música texto-a-audio) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información.
- Riesgo de alucinación: no disponible en la información; en modelos generativos de audio, la fidelidad a la letra y al estilo solicitado puede variar, pero no se documenta.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte multilingüe se declara para zh, en, ja, ko y es, sin datos sobre calidad por idioma.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial y modificación con atribución; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: no se documentan requisitos de hardware, latencia ni calidad de audio; la model card remite a `heartlib` para el despliegue, pero no se detallan limitaciones técnicas. La fecha de actualización (2026-12-01) y el paper asociado son las referencias para validar el estado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Paper: https://arxiv.org/abs/2601.10547
- Sitio web: https://heartmula.com/
- Demo: https://heartmula.github.io/
- HeartCodec-oss: https://huggingface.co/HeartMuLa/HeartCodec-oss
- HeartTranscriptor-oss: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
- Contacto: contact@mulalabs.ai
