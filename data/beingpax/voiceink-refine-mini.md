# beingpax/VoiceInk-Refine-Mini

## Resumen

VoiceInk Refine Mini es un modelo de lenguaje compacto especializado en la limpieza de transcripciones de voz a texto (speech-to-text) para macOS. Lo desarrolla beingpax como parte del proyecto VoiceInk y es un fine-tune de Qwen3.5-0.8B, un modelo de 0,8 mil millones de parámetros con arquitectura Qwen3.5. Su función es recibir una transcripción en bruto y devolver el texto limpio: elimina muletillas, aplica correcciones habladas, interpreta puntuación dictada por voz y da formato a números, fechas, listas y correos.

El modelo es relevante porque resuelve un problema muy concreto de los flujos de dictado por voz: las transcripciones automáticas contienen ruido (repeticiones, frases abandonadas, puntuación dictada literalmente) que un modelo generalista no siempre corrige de forma fiable sin alterar el contenido. VoiceInk Refine Mini se distribuye en formato MLX 4-bit (0,42 GB) para ejecutarse localmente en Apple Silicon, con soporte para inglés, francés, alemán, español y polaco. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), fine-tune de Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (afín, group size 64, 0,42 GB); 16-bit disponible en revisión `22e0136` |
| Idiomas soportados | Inglés, francés, alemán, español y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4-bit en la raíz del repo; 16-bit en revisión anterior) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que los pesos fueron modificados específicamente para la tarea de limpieza de transcripciones ("modified weights for transcript cleanup").

La innovación principal no es arquitectónica sino de especialización: el modelo se entrena para una tarea acotada (limpieza de transcripciones) con un system prompt fijo y temperatura recomendada de 0,3, desactivando el modo de razonamiento (etiquetas think). El historial de versiones muestra una evolución por idiomas: la primera versión (2026-10-28) era solo en inglés; la de 2026-12-01 añadió francés, alemán, español y polaco; la de 2026-12-18 mejoró el manejo de puntuación hablada ya puntuada por el modelo de voz.

## Capacidades

- Limpieza de transcripciones de voz a texto: elimina muletillas propias de cada idioma ("euh", "ähm", "este", "yyy"), repeticiones accidentales y frases abandonadas.
- Aplicación de correcciones habladas: interpreta autocorrecciones como "on Tuesday, no, Thursday" o "jeudi, non pardon, vendredi".
- Puntuación y maquetación dictadas por voz: convierte "comma", "virgule", "Komma", "punto y aparte" o "nowa linia" en puntuación y saltos reales.
- Formateo de importes, fechas, horas e identificadores según las convenciones de cada idioma (por ejemplo `1 250 €`, `2.400 €`, `23 de junio`, `14:45`).
- Formateo de listas, correos electrónicos y citas, usando las comillas y convenciones de cada idioma.
- Resolución de nombres deletreados: usa la forma deletreada cuando el hablante la dicta.
- Preservación del idioma y de las palabras del hablante: devuelve únicamente el texto limpio, sin responder preguntas ni reescribir el mensaje.
- Soporte multilingüe en cinco idiomas (inglés, francés, alemán, español y polaco).
- No soporta tool calling, ni agentes, ni visión, ni audio: es un modelo de texto puro.

## Casos de uso

- Dictado por voz en macOS: integrado en VoiceInk, el modelo recibe la transcripción bruta del motor de voz y devuelve el texto limpio listo para pegar en un editor, con puntuación y formato correctos.
- Notas de reuniones multilingües: al soportar inglés, francés, alemán, español y polaco, puede limpiar transcripciones de reuniones en cualquiera de esos idiomas manteniendo el idioma original del hablante.
- Corrección de autocorrecciones habladas: en flujos de dictado donde el usuario se corrige a mitad de frase ("el martes, no, el jueves"), el modelo aplica la corrección y elimina la versión descartada.
- Formateo de importes y fechas en contextos administrativos: dictados de facturas, citas o pedidos donde el hablante dice cantidades y fechas en voz alta y el modelo las normaliza al formato local.
- Redacción de correos por voz: el modelo aplica convenciones de correo y comillas del idioma, produciendo texto listo para enviar tras el dictado.
- Listas y tareas dictadas: convierte enumeraciones habladas ("primero... segundo...") en listas con la maquetación adecuada.
- Procesamiento local en Apple Silicon: al ser un modelo MLX 4-bit de 0,42 GB, puede ejecutarse en un Mac sin GPU dedicada, lo que permite limpiar transcripciones sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo 4-bit ocupa 0,42 GB en disco; el consumo en memoria unificada de Apple Silicon es del orden de 0,5-1 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: requiere un Mac con Apple Silicon (M1 o posterior) y un runtime MLX con soporte para Qwen3.5. No se indica compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: sí, en cualquier Mac con Apple Silicon; es un modelo de 0,8B en 4-bit.
- Opciones de despliegue: `mlx_lm` (librería `mlx`), con `snapshot_download` de `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceInk Refine Mini | 0,8B (Qwen3.5-0.8B fine-tune) | No disponible | 5 (en, fr, de, es, pl) | Apache 2.0 | MLX 4-bit y 16-bit |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Apache 2.0 (según repo base) | Hugging Face |
| Modelos generalistas de limpieza de texto | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen3.5-0.8B es el comparable más directo: mismo tamaño y arquitectura, pero sin el fine-tune específico para limpieza de transcripciones ni el system prompt especializado. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo texto: no acepta audio y no puede recuperar palabras que falten en la transcripción.
- Cinco idiomas únicamente: inglés, francés, alemán, español y polaco; otros idiomas no están soportados. El polaco es el más débil de los cinco.
- Números: puede equivocarse con números hablados grandes, como "quince mil" o "hundertachtzig"; conviene revisar importes, fechas y nombres contra la transcripción original.
- Números pequeños en inglés: a veces convierte números pequeños en dígitos, por ejemplo "twenty minutes" pasa a "20 minutes".
- Casos límite de formato: puede fallar con nombres deletreados, negaciones, autocorrecciones, límites de comillas y maquetación de listas.
- No sirve para otras tareas: no responde preguntas, no resume ni reescribe el mensaje del hablante.
- Requiere un system prompt exacto y temperatura 0,3 con el modo de razonamiento desactivado; usar otra configuración puede degradar la calidad.
- Dependencia de plataforma: requiere Apple Silicon y un runtime MLX con soporte para Qwen3.5.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo de 0,8B puede introducir cambios no deseados en el texto; la model card recomienda verificar los datos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/beingpax/VoiceInk-Refine-Mini
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia: https://huggingface.co/beingpax/VoiceInk-Refine-Mini/blob/main/LICENSE
