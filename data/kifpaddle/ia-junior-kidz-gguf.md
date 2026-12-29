# kifpaddle/ia-junior-kidz-gguf

## Resumen

IA Junior «For Kidz» (CP → 3e) — GGUF es un ajuste fino (fine-tuning) del modelo `google/gemma-4-E2B-it`, publicado por el usuario `kifpaddle` con formato GGUF listo para Ollama. Está diseñado específicamente para acompañar a estudiantes francófonos desde educación primaria (CP) hasta 3e (equivalente a 3º de ESO en Francia), ofreciendo ayuda socrática para deberes, divulgación adaptada a la edad y rechazos amables ante peticiones inadecuadas.

El modelo se entrenó mediante QLoRA 4 bits sobre 3.036 ejemplos franceses (7.282 turnos, ~430.739 tokens) destilados a partir de `gemma4:e4b` (también Apache 2.0). Se distribuye como cuantización Q4_K_M (~3,2 GB) con licencia Apache 2.0, lo que permite uso comercial. Su relevancia radica en ofrecer una alternativa local, ligera y bien alineada a un caso de uso educativo sensible, con un sesgo explícito hacia la pedagogía socrática en lugar de la respuesta directa.

Los metadatos del Hub reportan 4.628.569.635 parámetros en pesos completos, tamaño de repo de 3,4 GB e idioma soportado exclusivamente francés (fr).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basado en google/gemma-4-E2B-it) |
| Parametros totales | 4.628.569.635 (metadatos Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~3,2 GB) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo base de Google con licencia Apache 2.0. El ajuste fino se realizó mediante QLoRA de 4 bits sobre un conjunto de 3.036 ejemplos en francés, totalizando 7.282 turnos conversacionales y aproximadamente 430.739 tokens. Los datos se destilaron a partir de `gemma4:e4b` (Apache 2.0).

El entrenamiento está orientado a comportamiento pedagógico: estilo socrático, explicaciones adaptadas al nivel de CP a 3e y rechazos moderados. No se dispone de información sobre si hubo fases adicionales de RLHF o DPO, ni sobre innovaciones técnicas adicionales como decodificación especulativa. La model card indica que el modelo exponen etiquetas think, y recomienda pasar `"think": false` en las llamadas a `/api/chat` de Ollama para obtener respuestas instantáneas y fluidas en CPU.

## Capacidades

- Generación de texto en francés para tareas escolares y divulgación adaptada a la edad.
- Ayuda socrática: guía al estudiante mediante preguntas en lugar de dar la respuesta directa.
- Rechazos amables y humanizados ante peticiones inapropiadas para menores.
- Conversación multi-turno (el dataset de entrenamiento contiene 7.282 turnos sobre 3.036 ejemplos).
- Soporte de "thinking mode" mediante etiquetas think, desactivable con `"think": false`.
- Compatibilidad con Ollama y con la API `/api/chat` de Ollama.
- No se menciona soporte de tool calling, function calling, visión, audio ni razonamiento agente multi-paso.

## Casos de uso

- Ayuda a los deberes de primaria: el modelo acompaña al estudiante con preguntas guiadas y explicaciones adaptadas al nivel CP–CM2, evitando entregar la solución directamente para fomentar el aprendizaje.
- Acompañamiento en matemáticas y lengua de secundaria (6e–3e): resolución dialogada de ejercicios con explicaciones paso a paso adaptadas al nivel.
- Aplicación educativa local para menores: se integra con la app IA Junior (PyQt6 + Ollama) para uso sin conexión y sin envío de datos a la nube, relevante por privacidad de menores.
- Tutoría desatendida en el hogar en francés: el modelo opera en CPU con respuestas fluídas cuando se desactiva el modo think, permitiendo ejecutarlo en portátiles sin GPU.
- Filtrado pedagógico de consultas: su comportamiento de rechazo moderado lo hace adecuado como primera capa en un sistema con filtros adicionales de seguridad.
- Prototipado rápido con Ollama: `ollama run hf.co/kifpaddle/ia-junior-kidz-gguf` permite desplegar un tutor conversacional en minutos para validación docente.
- Evaluación de alineación educativa: útil como base para investigación en ajuste fino con QLoRA sobre dominios específicos y sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB con Q4_K_M (tamaño del archivo GGUF); algo más para contexto y overhead de Ollama.
- GPU recomendadas: cualquiera con al menos 4–6 GB de VRAM es suficiente por el tamaño reducido; tarjetas consumer como RTX 3060, RTX 4060 o superiores son más que adecuadas. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí. También corre en CPU con `"think": false` según indica la model card.
- Opciones de despliegue: Ollama (vía `hf.co/kifpaddle/ia-junior-kidz-gguf`), llama.cpp y cualquier runtime compatible con GGUF. No se menciona compatibilidad probada con vLLM o TGI.
- Latencia y throughput: no se publican números. La model card indica que con `"think": false` las respuestas son instantáneas y fluidas en CPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia explícita es el modelo base `google/gemma-4-E2B-it`, del que este es un ajuste fino cuantizado en GGUF para uso educativo en francés.

## Limitaciones y advertencias

- Puede cometer errores de cálculo o de redacción: la model card advierte explícitamente de verificar los resultados escolares importantes.
- Está pensado para usarse en complemento con filtros de seguridad a nivel de aplicación (defensa en profundidad), no como único mecanismo de moderación.
- Soporte exclusivo de francés (fr), según los metadatos y la model card.
- Al estar orientado a menores, su comportamiento socrático puede resultar más lento o menos directo para usuarios que esperan respuestas concisas.
- Licencia Apache 2.0: permite uso comercial, pero con las obligaciones estándar de conservar avisos.
- No hay información sobre longitud de contexto, sesgos específicos ni benchmarks.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/kifpaddle/ia-junior-kidz-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Código: https://github.com/MatthiasMaj/IA-Local
- Sitio: https://matthiasmaj.github.io/IA-Local/
