# HeartMuLa/HeartMuLa-oss-3B

## Resumen

HeartMuLa-oss-3B es un modelo de lenguaje musical de código abierto (licencia Apache 2.0) desarrollado por MuLa Labs. Genera canciones completas con voces a partir de letras y etiquetas de estilo, y forma parte de una familia de modelos fundamentales de música que incluye componentes auxiliares como HeartCodec-oss y HeartTranscriptor-oss. El modelo está diseñado para ejecutarse localmente mediante la librería heartlib, aunque también está disponible en la plataforma web del equipo.

Con 3.938.113.536 parámetros totales (aproximadamente 3,9B) y un repositorio de 15,8 GB en formato safetensors, el modelo se posiciona en la categoría de modelos de audio de tamaño medio, lo que lo hace viable en hardware de consumo con las cuantizaciones adecuadas. Soporta generación multilingüe en chino, inglés, japonés, coreano y español, además de la etiqueta genérica multilingüe.

Su relevancia actual radica en que ofrece una alternativa abierta y permisiva (Apache 2.0) en el espacio de generación musical texto-a-audio, un área tradicionalmente dominada por soluciones propietarias. La familia incluye herramientas complementarias para edición de letras, creación de covers y remezclas, lo que amplía su aplicabilidad más allá de la generación pura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 3.938.113.536 (aprox. 3,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe, chino (zh), inglés (en), japonés (ja), coreano (ko), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (transformer, MoE, SSM u otra), ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF o DPO. El modelo se presenta como un "music language model" dentro de una familia de modelos fundamentales de música, y se acompaña de componentes como HeartCodec-oss (presumiblemente un códec de audio) y HeartTranscriptor-oss (presumiblemente un transcriptor), aunque sus detalles técnicos no se especifican en la información disponible.

No se han publicado en la información proporcionada innovaciones técnicas concretas como decodificación especulativa o atención lineal. El paper asociado (arXiv:2601.10547, "HeartMuLa: A Family of Open Sourced Music Foundation Models") es la referencia para obtener detalles sobre la arquitectura y el proceso de entrenamiento.

## Capacidades

- Generación de canciones completas con voces a partir de letras y etiquetas de estilo.
- Generación de audio musical (pipeline text-to-audio).
- Soporte multilingüe para letras y estilos en chino, inglés, japonés, coreano y español.
- Edición de letras de canciones existentes manteniendo la voz original (según las herramientas online del equipo).
- Creación de covers y remezclas.
- Edición de pasajes concretos de una canción en MuLa Studio (herramienta web).
- Adición de voces a instrumentales y de música a voces (según herramientas online).
- No se especifica soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Producción musical asistida: el modelo permite generar canciones completas con voces a partir de una letra y etiquetas de estilo, lo que agiliza la creación de maquetas y prototipos para compositores y productores.
- Creación de covers y remezclas: las herramientas asociadas permiten reescribir letras manteniendo la voz original, útil para artistas que quieran explorar variaciones de una canción sin regrabar.
- Localización de contenido musical: gracias a su soporte multilingüe (zh, en, ja, ko, es), se pueden generar versiones de canciones en distintos idiomas para mercados internacionales.
- Educación musical: estudiantes pueden experimentar con estructuras de canciones, estilos y letras generadas para comprender mejor la composición.
- Generación de música de fondo con voces para vídeo y podcasts: el modelo puede producir pistas originales adaptadas a un estilo y letra concretos, evitando problemas de derechos de autor de música comercial.
- Investigación en modelos generativos de audio: al ser Apache 2.0 y estar disponible en safetensors, sirve como base para experimentación académica en generación musical y evaluación de modelos fundamentales de música.
- Edición de pasajes concretos: en flujos de postproducción, permite modificar una sección de una canción sin regenerar la totalidad, lo que ahorra tiempo en ajustes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3,9B parámetros en safetensors (15,8 GB en el repo), la inferencia en precisión completa requeriría del orden de 8-16 GB de VRAM, aunque no se confirma en la información.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño (3,9B) es plausible en GPUs de consumo con cuantización, pero no se especifica.
- Opciones de despliegue: heartlib (repositorio oficial de GitHub) para ejecución local; también disponible vía web en heartmula.com sin GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación musical texto-a-audio de código abierto) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información disponible; como modelo generativo de música y letras, puede reflejar sesgos de los datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la información; en generación de letras y audio, puede producir contenido incoherente o no solicitado.
- Limitaciones de contexto e idioma: se soportan cinco idiomas (zh, en, ja, ko, es) más la etiqueta multilingüe; no se especifica la longitud de contexto ni el rendimiento por idioma.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del paper y de los componentes auxiliares (HeartCodec-oss, HeartTranscriptor-oss) por si tuvieran condiciones distintas.
- Para producción, verificar la calidad y coherencia del audio generado, así como los derechos sobre letras y estilos introducidos por el usuario.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Paper: https://arxiv.org/abs/2601.10547
- Web oficial: https://heartmula.com
- Demo: https://heartmula.github.io/
- HeartCodec-oss: https://huggingface.co/HeartMuLa/HeartCodec-oss
- HeartTranscriptor-oss: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
