# 3DnC3/ARK_Survival

## Resumen

ARK Survival AI es un proyecto de ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B-Base, publicado por el usuario 3DnC3 en Hugging Face. Su objetivo declarado es actuar como asistente de supervivencia y preparación ante emergencias con funcionamiento completamente offline, pensado para desplegarse localmente en dispositivos Android sin conexión a internet. El modelo se enmarca en la pipeline `image-text-to-text`, por lo que acepta entradas de imagen y texto.

El proyecto abarca diez dominios de conocimiento declarados: supervivencia en la naturaleza, primeros auxilios, seguridad hídrica, seguridad alimentaria, preparación ante desastres, navegación y comunicaciones, energía y tecnología, emergencias en vehículo, bushcraft y conocimientos generales de supervivencia. La model card indica explícitamente que el estado de desarrollo es "inicial" y que el entrenamiento está en fase de preparación, lo que explica que no se publiquen métricas, datos de entrenamiento ni detalles de arquitectura específicos del ajuste.

Su relevancia actual reside en la propuesta de un asistente de emergencia ejecutable en local sobre hardware móvil, con licencia Apache 2.0 y base en un modelo de aproximadamente 4.000 millones de parámetros, un tamaño manejable para cuantización y despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (heredada de Qwen/Qwen3.5-4B-Base; detalles específicos del ajuste no disponibles) |
| Parametros totales | Aproximadamente 4B (según el identificador del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (el modelo base admite cuantizaciones estándar de la librería transformers, pero no se detallan) |
| Idiomas soportados | Inglés (`en`) según los metadatos; el campo `language` de la model card lista únicamente `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; librería `transformers` (previsiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, descrito en la model card como un modelo multimodal preentrenado. El ajuste se realiza con el framework Unsloth y se distribuye en formato Hugging Face Transformers. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, codificador visual) ni el número de tokens de entrenamiento utilizados.

El plan de entrenamiento descrito consta de cuatro fases: preparación del dataset (recopilación y depuración de material sobre supervivencia y emergencias), ajuste supervisado (SFT) para respuestas paso a paso, entrenamiento de conocimiento especializado por dominio y, por último, evaluación y refinamiento de precisión factual y razonamiento. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa, y la model card se interrumpe durante la descripción de la fase de evaluación, por lo que no consta que el proceso se haya completado.

## Capacidades

- Generación de texto y respuesta a preguntas sobre supervivencia y preparación ante emergencias.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), lo que permite adjuntar imágenes junto con la consulta.
- Cobertura declarada de diez dominios: construcción de refugios, hacer fuego, navegación, primeros auxilios, control de hemorragias, quemaduras y fracturas, hipotermia, potabilización de agua, identificación de plantas y setas, preparación ante huracanes, inundaciones e incendios, comunicaciones por radio, energía solar y emergencias en vehículo.
- Orientación a respuestas prácticas y paso a paso para usuarios principiantes y expertos.
- Diseño para operación offline en dispositivos Android.
- Soporte de tool calling, agentes, modo de razonamiento extendido o procesamiento de audio: no disponible en la información proporcionada.

## Casos de uso

- Botón de emergencia sin cobertura: el modelo se ejecutaría localmente en un móvil o tableta Android para responder consultas de primeros auxilios (control de hemorragias, reanimación básica, tratamiento de hipotermia) cuando no hay red móvil.
- Identificación visual de plantas y setas: aprovechando la entrada imagen-texto, el usuario fotografiaría una planta y el modelo aportaría orientación preliminar sobre identificación y riesgos, siempre con advertencia de verificación humana.
- Potabilización de agua en campo: consultas sobre métodos de filtración, ebullición y desinfección química con pasos concretos y tiempos de actuación.
- Preparación ante desastres naturales: generación de listas de suministros, planes de evacuación y protocolos de refugio para huracanes, inundaciones o incendios, adaptados a la situación descrita por el usuario.
- Mantenimiento y emergencias en carretera: diagnóstico básico de averías, uso de equipo de emergencia del vehículo y construcción de refugio improvisado en caso de quedarse atrapado.
- Comunicaciones y energía de emergencia: orientación sobre radios, señalización y gestión de baterías y paneles solares portátiles en escenarios sin red eléctrica.
- Formación y simulacros: uso como tutor offline en cursos de bushcraft o preparación civil, con respuestas reproducibles en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa del tamaño (aproximadamente 4B parámetros), la inferencia en FP16 requeriría del orden de 8-10 GB de VRAM, y en cuantizaciones de 4 bits del orden de 2,5-3,5 GB; estas cifras son estimaciones generales para modelos de ese tamaño, no datos publicados por el autor.
- GPU recomendadas: no disponible. El objetivo declarado es ejecución local en Android, no en GPU de servidor.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, el modelo base de 4B sería desplegable en GPU de consumo con cuantización, pero no hay validación publicada.
- Opciones de despliegue: la model card indica `transformers` como librería y el uso de Unsloth para el entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| ARK_Survival (3DnC3) | ~4B (base Qwen3.5-4B-Base) | No disponible | Si (image-text-to-text) | Apache 2.0 | Ajuste de supervivencia, estado inicial, sin benchmarks publicados |
| Qwen/Qwen3.5-4B-Base | ~4B | No disponible | Si | No disponible en la información | Modelo base del que deriva; sin especialización en supervivencia |
| Otros asistentes de emergencias offline | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Estado de desarrollo inicial: la model card indica explícitamente que el entrenamiento está en preparación, por lo que no hay garantía de que el modelo ajustado haya recibido el entrenamiento descrito.
- Riesgo de alucinación crítico en dominios médicos y de seguridad: respuestas incorrectas sobre primeros auxilios, potabilización de agua o identificación de setas pueden causar daño físico; el uso debe considerarse informativo y no sustitutivo de profesionales.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un modelo base generalista puede heredar sesgos de su preentrenamiento y del corpus en inglés.
- Idioma: los metadatos y la model card indican únicamente inglés; el rendimiento en castellano no está evaluado.
- Longitud de contexto no documentada, lo que impide valorar conversaciones multi-turno largas.
- Sin métricas ni evaluación publicada: no hay benchmarks que validen la precisión factual en los dominios declarados.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base Qwen/Qwen3.5-4B-Base tiene su propia licencia que debe verificarse antes de uso en producción.
- La model card está truncada en la sección de evaluación, lo que sugiere documentación incompleta.

## Enlaces

- [Hugging Face: 3DnC3/ARK_Survival](https://huggingface.co/3DnC3/ARK_Survival)
- [Modelo base: Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
