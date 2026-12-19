# alekringtonnn-ai/zubr-notes-0.5b

## Resumen

zubr-notes-0.5b es un modelo compacto de 494 millones de parámetros especializado en la conversión de dictados de voz y transcripciones en bruto en notas estructuradas y planes de acción. Lo desarrolla Zubr-AI y parte del modelo base Qwen/Qwen2.5-0.5B-Instruct, sobre el que aplica un ajuste fino completo combinado con una técnica propia denominada Vocabulary-Constrained Token Generation (VCTG).

Su propuesta diferencial no es tanto la capacidad generativa como la restricción del espacio de búsqueda durante la decodificación: VCTG limita los tokens candidatos para forzar un formato determinista en encabezados, fechas y divisas, bloquear caracteres de otros alfabetos y evitar la deriva de idioma. A ello se suma una estructura de grupos semánticos jerárquicos en tres niveles (grupo general, subgrupos y minigrupos) pensada para mantener contexto local en grabaciones largas.

Se distribuye exclusivamente en formato GGUF con cuantizaciones desde Q4_0 hasta F16, con un peso en disco que va de unos 350 MB a 988 MB. El modelo está orientado a ejecución en CPU y dispositivos móviles, con un requisito de memoria inferior a 1 GB, lo que lo sitúa en la categoría de modelos de borde para aplicaciones de productividad personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q4_0, Q6_K, Q8_0, F16 |
| Idiomas soportados | Ruso (ru), bielorruso (be), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parámetros con ventana de contexto de 4.096 tokens. Sobre esa base, Zubr-AI realiza un ajuste fino completo orientado a la tarea de estructuración de notas a partir de dictados, complementado con la capa de decodificación restringida VCTG.

La innovación técnica principal es VCTG (Vocabulary-Constrained Token Generation), que actúa en el momento de la decodificación restringiendo el conjunto de tokens válidos según el campo que se esté generando. Esto permite imponer formatos uniformes para encabezados, fechas y divisas (BYN, USD, EUR, RUB), bloquear caracteres CJK no deseados y fijar el idioma de salida. El sistema admite dos modos: filtrado estricto VCTG y sesgo suave sobre logits mediante el parámetro `vctg_boost`. La capa de grupos semánticos jerárquicos organiza transcripciones extensas en un árbol de tres niveles que preserva el contexto local, rastrea autocorrecciones del hablante y transmite memoria rodante entre fragmentos de audio.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de notas estructuradas a partir de transcripciones de voz o texto en bruto.
- Extracción de metadatos: tareas, plazos, presupuestos, responsables y preguntas abiertas.
- Detección y resolución de autocorrecciones a mitad de frase del hablante.
- Soporte trilingüe (ruso, bielorruso, inglés) sin mezcla de gramática entre idiomas.
- Decodificación restringida por vocabulario (VCTG) en modo estricto o con sesgo suave de logits.
- Organización de transcripciones largas mediante árbol semántico jerárquico de tres niveles.
- Salida con formato determinista para encabezados, fechas y divisas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio de entrada directa ni modo de razonamiento extendido.

## Casos de uso

- Aplicaciones de notas por voz en móvil: el modelo convierte dictados en notas estructuradas con un consumo de memoria inferior a 1 GB, lo que permite ejecutarlo íntegramente en el dispositivo sin conexión.
- Gestión de tareas personales: a partir de una transcripción de reunión o dictado, extrae tareas con responsable y fecha límite en un formato fijo que puede volcarse directamente a un gestor de tareas.
- Control de gastos por dictado: el formato forzado de divisas (BYN, USD, EUR, RUB) permite registrar importes y presupuestos de forma consistente para su posterior procesamiento automático.
- Actas de reuniones en entornos rusohablantes o bielorrusos: el árbol semántico jerárquico mantiene el contexto en grabaciones extensas y separa preguntas abiertas de decisiones cerradas.
- Transcripción de audio en pipelines de productividad: el script de referencia `zubr_notes_vctg.py` permite integrar el modelo con `llama-cpp-python` en flujos de procesamiento por lotes de grabaciones.
- Asistentes de voz para atención al cliente en ruso o bielorruso: la restricción VCTG evita la deriva de idioma y los caracteres espurios, un problema frecuente en modelos pequeños multilingües.
- Despliegue en hardware de bajo consumo: con la cuantización Q4_0 (unos 350 MB) puede ejecutarse en Raspberry Pi o dispositivos embebidos para aplicaciones de toma de notas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 1 GB (aproximadamente 500-800 MB incluyendo la ventana de contexto de 4K).
- Tamaño en disco por cuantización: Q4_0 unos 350 MB, Q6_K unos 415 MB, Q8_0 unos 531 MB, F16 unos 988 MB.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en CPU y hardware móvil.
- Cabe en cualquier GPU consumer, incluidas integradas, y en dispositivos sin GPU dedicada.
- Opciones de despliegue: Ollama (incluye archivo `Modelfile` listo para usar), `llama-cpp-python` con el motor de inferencia VCTG de referencia (`zubr_notes_vctg.py`).
- Latencia y throughput: no disponibles; la model card destaca generación rápida en CPU y móvil como consecuencia de la restricción del espacio de búsqueda, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zubr-notes-0.5b | 494M | 4.096 | ru, be, en | Apache-2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 | multilingüe | Apache-2.0 | safetensors, GGUF |
| Gemma 2 2B | 2.600M | 8.192 | multilingüe | Gemma Terms | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360M | 8.192 | inglés principalmente | Apache-2.0 | safetensors, GGUF |

Frente a su modelo base, zubr-notes-0.5b reduce la ventana de contexto de 32.768 a 4.096 tokens, pero gana en determinismo de formato y soporte explícito de bielorruso mediante la capa VCTG. Frente a alternativas de tamaño similar como SmolLM2-360M, la diferencia principal es la especialización en estructuración de notas y el soporte trilingüe ru/be/en.

## Limitaciones y advertencias

- Especialización estrecha: está afinado para estructuración de notas y planes; su rendimiento en tareas generales de conversación o razonamiento será inferior al de su modelo base.
- Ventana de contexto reducida (4.096 tokens) en comparación con Qwen2.5-0.5B-Instruct; las transcripciones largas dependen del árbol semántico jerárquico para no perder contexto.
- Riesgo de alucinación en la extracción de metadatos (fechas, importes, responsables) cuando el dictado es ambiguo o contiene ruido de transcripción.
- El soporte de bielorruso y ruso está validado por el autor, pero no se han publicado evaluaciones cuantitativas por idioma.
- El formato de salida determinista depende del motor VCTG; ejecutar el GGUF con un runtime genérico sin esa capa (por ejemplo, llama.cpp estándar) elimina las garantías de formato y de bloqueo de deriva de idioma.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar que el modelo base Qwen2.5-0.5B-Instruct mantiene la misma licencia en la versión distribuida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alekringtonnn-ai/zubr-notes-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio citado en la model card: Zubr-AI/zubr-notes-0.5b (no se proporciona URL completa en la información disponible)
