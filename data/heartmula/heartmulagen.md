# HeartMuLa/HeartMuLaGen

## Resumen

HeartMuLaGen es un modelo de generación de audio musical (text-to-audio) desarrollado por MuLa Labs, publicado en Hugging Face bajo el identificador `HeartMuLa/HeartMuLaGen`. Forma parte de la familia HeartMuLa de modelos fundacionales de música de código abierto, que incluye variantes complementarias como HeartMuLa-oss-3B (modelo generativo de 3B parámetros), HeartCodec-oss (códec de audio) y HeartTranscriptor-oss (transcriptor). El modelo está orientado a la síntesis de música a partir de texto y letras, con soporte para creación de canciones, portadas y remezclas.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y declara soporte multilingüe para chino, inglés, japonés, coreano y español. La información pública disponible en la model card es limitada en cuanto a arquitectura interna, número de parámetros y detalles de entrenamiento; los datos técnicos concretos deben consultarse en el paper asociado (arXiv:2601.10547) y en el repositorio GitHub de la familia.

La relevancia del modelo radica en su carácter abierto dentro de una categoría (modelos fundacionales de música) tradicionalmente dominada por soluciones propietarias, y en su integración con un ecosistema completo de herramientas (códec, transcriptor, estudio de edición) que facilita flujos de trabajo de producción musical asistida por IA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Multilingüe: chino (zh), inglés (en), japonés (ja), coreano (ko), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo (tipo de transformer, mecanismos de atención, arquitectura de difusión o autoregresiva, etc.). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La información disponible remite al paper "HeartMuLa: A Family of Open Sourced Music Foundation Models" (arXiv:2601.10547) para los detalles técnicos de arquitectura y entrenamiento, y al repositorio GitHub `HeartMuLa/heartlib` para el despliegue local. La familia incluye componentes especializados que sugieren un pipeline modular: un modelo generativo principal (HeartMuLa-oss-3B), un códec de audio (HeartCodec-oss) y un transcriptor (HeartTranscriptor-oss), aunque la función exacta de HeartMuLaGen dentro de ese pipeline no se detalla en la información proporcionada.

## Capacidades

- Generación de audio musical a partir de texto (text-to-audio), incluyendo la creación de canciones completas a partir de letras.
- Creación de portadas (covers) y remezclas de canciones existentes, según la descripción del servicio online asociado.
- Edición de pasajes concretos de una canción mediante MuLa Studio (herramienta asociada, no parte estricta del modelo).
- Soporte multilingüe declarado para letras y prompts en chino, inglés, japonés, coreano y español.
- Integración con el ecosistema HeartMuLa (códec y transcriptor) para flujos de conversión audio-texto y viceversa.
- No se especifica en la información disponible soporte de tool calling, function calling ni capacidades de agente multi-paso, dado que se trata de un modelo de audio y no de un LLM conversacional.

## Casos de uso

- **Composición musical asistida a partir de letras**: un usuario proporciona la letra de una canción y el modelo genera una pieza musical completa, adecuado para prototipado rápido de ideas musicales o demos.
- **Generación de bandas sonoras para vídeo y podcasts**: creación de música de fondo original a partir de descripciones textuales, evitando problemas de licencias de música comercial.
- **Localización multilingüe de canciones**: al soportar chino, inglés, japonés, coreano y español, permite generar versiones en distintos idiomas de una misma idea musical para mercados internacionales.
- **Creación de covers y remezclas**: el modelo permite transformar canciones existentes en nuevas versiones, útil para productores que exploran variaciones estilísticas.
- **Edición musical por pasajes**: combinado con MuLa Studio, permite modificar secciones concretas de una canción sin regenerarla por completo, lo que agiliza la iteración creativa.
- **Investigación en modelos fundacionales de música**: al ser de código abierto y con licencia Apache 2.0, sirve como base para experimentación académica en generación musical, fine-tuning y evaluación de modelos de audio.
- **Prototipado en entornos sin GPU**: el servicio online heartmula.com permite probar el modelo sin infraestructura propia, útil para evaluación previa a una integración local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo hermano HeartMuLa-oss-3B sugiere que el ecosistema está pensado para ser desplegable localmente, pero no se confirman requisitos concretos.
- Opciones de despliegue: el repositorio GitHub `HeartMuLa/heartlib` ofrece instrucciones de despliegue local; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLMs de texto, no necesariamente aplicables a modelos de audio).
- Latencia y throughput estimados: no disponible.
- Alternativa sin hardware propio: el servicio online heartmula.com permite usar el modelo sin GPU ni configuración.

## Comparativa con modelos similares

| Modelo | Desarrollador | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeartMuLaGen | MuLa Labs | no disponible | no disponible | Apache 2.0 | Hugging Face, online, GitHub |
| HeartMuLa-oss-3B | MuLa Labs | 3B (según nombre) | no disponible | no disponible en la información | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada. Dentro de la propia familia HeartMuLa, HeartMuLa-oss-3B es el modelo generativo de referencia con 3B parámetros declarados en el nombre, mientras que HeartMuLaGen aparece como un modelo adicional del ecosistema cuya relación exacta con el anterior no se detalla.

## Limitaciones y advertencias

- La model card es muy escasa: no se documentan sesgos conocidos, tasas de alucinación (aplicable aquí como generación de audio no fiel al prompt) ni limitaciones específicas de contexto o idioma más allá de la lista de idiomas soportados.
- No se especifican los requisitos de hardware ni el tamaño del modelo, lo que dificulta la planificación de despliegues en producción.
- El soporte multilingüe se declara a nivel de metadatos, pero no se documenta la calidad relativa por idioma; el rendimiento en español podría diferir del de chino o inglés.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar en el paper y el repositorio si existen restricciones adicionales sobre los datos de entrenamiento o los pesos derivados.
- La edición por pasajes y las funciones de cover/remix se describen en el contexto del servicio online MuLa Studio; no se confirma que todas estas capacidades estén disponibles en el modelo open source descargable.
- No se han publicado benchmarks en la información disponible, por lo que no es posible evaluar objetivamente la calidad de generación frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLaGen
- Paper: https://arxiv.org/abs/2601.10547
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Sitio web: https://heartmula.com
- Demo: https://heartmula.github.io/
- Modelo hermano HeartMuLa-oss-3B: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Códec HeartCodec-oss: https://huggingface.co/HeartMuLa/HeartCodec-oss
- Transcriptor HeartTranscriptor-oss: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
- Contacto: contact@mulalabs.ai
