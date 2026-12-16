# khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw es una cuantización de muy baja precisión (1,75 bits por peso) del modelo MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, publicada por el usuario khaytbaev. Se trata de un derivado de la familia DeepSeek V4.1 en su variante "Flash" (orientada a eficiencia), sobre la que se ha aplicado un proceso de "abliteration" (eliminación de mecanismos de rechazo) y una posterior cuantización mediante la técnica STQ (Sushi) a 1,75 bpw, pensada para ejecución en Apple Silicon.

El interés de esta ficha radica en que combina tres transformaciones encadenadas sobre un modelo base: fine-tuning "uncensored", abliteration y cuantización extrema. El repositorio ocupa 332,1 GB en safetensors, lo que indica que el checkpoint conserva un número elevado de tensores a pesar de la baja precisión efectiva. La licencia declarada es MIT, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

No se dispone de información pública sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento en la información proporcionada; todos esos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de arquitectura: deepseek_v41) |
| Parametros totales | no disponible (recuento sin verificar; no inferible del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1,75 bpw (STQ / Sushi); tag fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw; MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored |
| Tamano del repositorio | 332,1 GB |
| Acceso | Restringido (gated) |
| Descargas / likes | 4 / 0 |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. El tag `deepseek_v41` sugiere que deriva de la arquitectura de la familia DeepSeek V4.1, y la variante "Flash" apunta a un diseño optimizado para eficiencia, pero no se confirman detalles como tipo de atención, número de capas, dimensión oculta ni si emplea mezcla de expertos.

El linaje del checkpoint es el siguiente: parte de MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, sobre el que se aplicó una cuantización STQ (Sushi) a 1,75 bpw (beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw), y posteriormente una transformación adicional etiquetada como "Abyss1" que da lugar a este repositorio. Los tags `uncensored` y `abliterated` indican que se han eliminado o atenuado los mecanismos de rechazo del modelo original, pero no se documenta la metodología empleada (direcciones de ablación, datasets, número de pasos). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva, presumiblemente heredada del modelo base DeepSeek V4.1 Flash.
- Comportamiento "uncensored" / "abliterated": el modelo ha sido modificado para reducir rechazos ante solicitudes sensibles, según los tags del repositorio.
- Capacidades de razonamiento, código y matemáticas: no confirmadas explícitamente en la información disponible, aunque plausibles por herencia del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (campo de idiomas vacío).
- Modo de pensamiento (thinking): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Ejecución local en Apple Silicon: el tag `apple-silicon` y la cuantización a 1,75 bpw apuntan a un uso en equipos Mac con memoria unificada, donde el modelo podría cargarse con frameworks compatibles con Metal (por ejemplo, llama.cpp o MLX) para inferencia offline.
- Investigación sobre cuantización extrema: el checkpoint sirve como caso de estudio para medir la degradación de calidad al comprimir un modelo grande a 1,75 bits por peso, comparando sus salidas con las del modelo base sin cuantizar.
- Estudio de abliteration: útil para analizar cómo afecta la eliminación de mecanismos de rechazo a la coherencia, la seguridad y la distribución de respuestas en un modelo de la familia DeepSeek.
- Generación de texto creativo sin filtros: el carácter "uncensored" lo hace adecuado para experimentos de escritura creativa o roleplay donde el modelo base aplicaría restricciones, siempre que el usuario asuma la responsabilidad del contenido.
- Evaluación de pipelines de cuantización STQ: permite reproducir y auditar el proceso Sushi/STQ sobre un modelo concreto y documentar sus efectos en perplejidad y benchmarks.
- Prototipado de asistentes conversacionales en entornos aislados: al ser un modelo gated con licencia MIT, puede integrarse en pruebas internas de chatbots o asistentes sin conexión a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (332,1 GB) no permite inferir directamente el requisito de memoria, ya que incluye múltiples tensores y posiblemente artefactos de cuantización; además, el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. El tag `apple-silicon` sugiere que el objetivo principal son equipos Mac con memoria unificada (series M), pero no se especifican modelos concretos ni cantidades de memoria.
- Compatibilidad con GPU de consumo: no confirmada. Dado el tamaño del repositorio, es improbable que quepa en GPUs de consumo con 16-24 GB de VRAM sin técnicas adicionales de descarga o sharding.
- Opciones de despliegue: no se documentan en la información disponible. Por el formato safetensors y el tag `apple-silicon`, cabría esperar compatibilidad con frameworks para Apple Silicon, pero no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw | no disponible | no disponible | 1,75 bpw (STQ) | MIT | Gated |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | no disponible | no disponible | 1,75 bpw (STQ) | no disponible | no disponible |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | no disponible | no disponible | no disponible |

Los dos modelos comparables son los eslabones previos del linaje de este checkpoint. No se dispone de datos de rendimiento, contexto ni licencia de los mismos en la información proporcionada, por lo que la comparativa se limita a la relación de derivación.

## Limitaciones y advertencias

- La cuantización a 1,75 bpw implica una pérdida de precisión muy agresiva; es esperable degradación en razonamiento, coherencia y seguimiento de instrucciones, aunque no se han publicado métricas que lo cuantifiquen.
- El modelo ha sido sometido a abliteration y etiquetado como "uncensored": puede producir contenido sensible, ofensivo o inseguro sin aplicar rechazos. No es adecuado para despliegues públicos sin capas de moderación adicionales.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- La licencia MIT se declara en el repositorio, pero el modelo base y los eslabones intermedios pueden tener condiciones propias no reflejadas aquí; conviene verificar la compatibilidad antes de uso comercial.
- No hay información sobre idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos de esta variante.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- El repositorio tiene 4 descargas y 0 likes, lo que indica una validación comunitaria prácticamente nula.
- No se documenta el pipeline de inferencia ni el formato de plantilla de chat, lo que dificulta su integración directa en producción.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw
- Modelo base intermedio: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Modelo base original: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
