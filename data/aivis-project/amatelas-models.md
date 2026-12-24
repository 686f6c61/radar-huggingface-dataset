# Aivis-Project/amatelas-models

## Resumen

Amatelas (Acoustic Mora Accent Tone Estimator for Labeling Aligned Speech) es un paquete de ficheros de modelo publicado por Aivis-Project en Hugging Face, diseñado para estimar mora, acento y tono acústico sobre voz alineada. No se trata de un modelo de lenguaje generativo, sino de un componente de anotación acústica utilizado internamente por AivisBuilder, la herramienta del proyecto para construir modelos de síntesis de voz.

El repositorio incluye una copia sin modificar de `imprt/kushinada-hubert-large` (revisión `a402c6f57f8a03936d9d385acbb5927ae15c1d9a`), que actúa como modelo base. El autor indica explícitamente que los ficheros están pensados para consumirse a través de AivisBuilder y no para cargarse de forma directa, por lo que la documentación pública sobre pesos propios de Amatelas, hiperparámetros y cabeceras de salida es escasa.

El interés actual del repositorio es acotado: sirve a desarrolladores del ecosistema japonés de TTS que necesitan anotación prosódica (mora, acento tonal) sobre corpus alineados. Su relevancia es operativa dentro de ese ecosistema, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo HuBERT; cabeceras de Amatelas no documentadas) |
| Parametros totales | no disponible (tamano del repo: 1,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin cuantizar en el repo) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (biblioteca `pytorch`); formato exacto de los ficheros no documentado |

## Arquitectura y entrenamiento

El repositorio contiene en el subdirectorio `kushinada-hubert-large` copias sin modificar de los ficheros requeridos de `imprt/kushinada-hubert-large`, un modelo de la familia HuBERT en variante `large`. Amatelas añade, según la descripción del propio acrónimo, estimación de mora, acento y tono sobre habla alineada, pero la model card no detalla las cabeceras, las capas de salida ni la configuración de entrenamiento empleada.

No se han publicado números de tokens de entrenamiento, composición del dataset, procesos de RLHF/DPO ni innovaciones técnicas concretas. La utilidad del paquete se define por su integración en AivisBuilder, que gestiona la carga y el flujo de anotación de extremo a extremo.

## Capacidades

- Estimación de mora (unidades rítmicas) sobre voz japonesa previamente alineada.
- Estimación de acento tonal (*accent*) y tono acústico.
- Anotación prosódica orientada al etiquetado de corpus alineados.
- Integración directa con AivisBuilder para pipelines de construcción de modelos de voz.
- Soporte exclusivo del idioma japonés.
- No se documentan capacidades de generación de texto, codigo, matematicas, vision, tool calling ni razonamiento agente.

## Casos de uso

- Etiquetado prosódico de corpus japoneses alineados: usar Amatelas vía AivisBuilder para añadir anotaciones de mora, acento y tono a transcripciones ya alineadas, como paso previo al entrenamiento de modelos de síntesis.
- Construcción de modelos AivisSpeech: el paquete alimenta el flujo de AivisBuilder, de modo que cualquier desarrollador que genere un modelo de voz con ese pipeline consume Amatelas de forma indirecta.
- Preparación de datasets para TTS con prosodia controlada: la anotación de acento tonal permite filtrar o reetiquetar audios con realizaciones inconsistentes antes de entrenar un modelo acústico.
- Validación de alineamientos: si la estimación de mora no concuerda con el alineamiento previo, puede usarse como señal para descartar o revisar segmentos del corpus.
- Investigación en prosodia japonesa: uso de las anotaciones como capa etiquetada para estudiar patrones de acento y mora en voces concretas.
- Integración en herramientas de curaduría de voz: pipelines internos que necesiten categorizar clips japoneses por estructura prosódica antes de su selección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; el repo ocupa 1,5 GB, lo que da una cota inferior del orden de varios GB al cargar los pesos en memoria junto con el modelo base HuBERT-large.
- GPU recomendadas: no disponible. Por el tipo de modelo (encoder acústico HuBERT-large), cabría esperar ejecución en GPU de consumo moderna, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado por el autor; el tamano del repo sugiere que si en GPUs con al menos 8-12 GB, sin datos oficiales.
- Opciones de despliegue: integracion recomendada a traves de AivisBuilder; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son backends adecuados para un encoder acústico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aivis-Project/amatelas-models | Encoder acustico + cabeceras prosodicas (via HuBERT) | no disponible (repo 1,5 GB) | no disponible | ja | Apache 2.0 | Hugging Face |
| imprt/kushinada-hubert-large | Modelo base HuBERT | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Herramientas de anotacion prosodica japonesa (p. ej. extractores de acento tipo Open JTalk/Julius) | Reglas/acustico tradicional | no aplica | no aplica | ja | variable | open source |

Comparativa detallada no disponible: no hay benchmarks publicados de Amatelas ni cifras de parametros del paquete. El unico comparable claro es su modelo base, del que hereda los ficheros.

## Limitaciones y advertencias

- El autor pide explicitamente usar AivisBuilder en lugar de cargar los ficheros directamente; hacerlo al margen puede provocar comportamientos no soportados.
- Solo japones: no debe aplicarse a otros idiomas ni a habla no alineada.
- Sin benchmarks publicados: no se puede evaluar la precision de la estimacion de mora, acento y tono frente a alternativas.
- Descargas y validacion muy bajas (0 descargas, 1 like en el momento de la consulta): sin evidencia publica de uso en produccion.
- Riesgo de alucinacion: no aplica como generador de texto, pero no se documentan tasas de error en la etiquetacion acustica.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estandar de atribucion y preservacion del aviso de licencia; revisar `LICENSE.txt` incluido para los terminos del modelo base.
- Falta de informacion sobre versionado del paquete: el autor fija la revision del modelo base, pero no documenta el esquema de versiones de Amatelas.
- No apto para tareas de NLP general: no es un LLM y no ofrece generacion de texto ni capacidades conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aivis-Project/amatelas-models
- Modelo base: https://huggingface.co/imprt/kushinada-hubert-large
- Herramienta recomendada (AivisBuilder): https://github.com/Aivis-Project/AivisBuilder
- Licencia del modelo base: fichero `LICENSE.txt` en el repositorio
