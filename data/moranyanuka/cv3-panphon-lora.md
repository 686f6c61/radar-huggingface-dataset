# moranyanuka/cv3-panphon-lora

## Resumen

`cv3-panphon-lora` es un adaptador LoRA de investigación sobre el modelo de síntesis de voz CosyVoice3 (0.5B, de FunAudioLLM) que sustituye la entrada textual del modelo de lenguaje por representaciones fonéticas basadas en características PanPhon. En lugar de alimentar el LM con tokens de texto, se le pasa una fila de 24 características PanPhon por fonema, lo que permite al modelo operar directamente sobre transcripciones IPA. El adaptador tiene rango 32 en todas las proyecciones de atención y MLP del LM, más una proyección lineal de las 24 características por teléfono.

Lo publica el autor moranyanuka junto con el artículo "Phonological Interference in Multilingual Speech Models", donde se usa como uno de los modelos estudiados. Se entrenó durante una época sobre IPAPack++ en 16 idiomas con el objetivo de estudiar la interferencia fonológica en habla con cambio de código (*code-switching*). El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador (`adapter.safetensors`) y su configuración (`adapter.json`), no el modelo base.

No es un modelo listo para producción: el propio autor advierte de que no se ha evaluado en naturalidad, robustez ni seguridad, y de que no está pensado para despliegue real ni para clonar voces ajenas. Su interés es metodológico, para investigación en fonética computacional y representaciones fonológicas en modelos de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32 en todas las proyecciones de atención y MLP del LM) + proyección lineal de 24 características PanPhon por fonema, sobre el LM de Fun-CosyVoice3-0.5B-2512 |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en disco; el modelo base tiene 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 16 idiomas de entrenamiento (IPAPack++), no listados individualmente; se indica "no disponible" para la lista concreta |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`) + configuración `adapter.json` |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA de rango 32 aplicado a todas las proyecciones de atención y de MLP del modelo de lenguaje de CosyVoice3 (base `FunAudioLLM/Fun-CosyVoice3-0.5B-2512`), complementado por una proyección lineal que convierte cada fonema IPA en una fila de 24 características PanPhon. El LM consume esas filas de características en sustitución de los tokens de texto, de modo que la entrada al modelo es puramente fonética en lugar de ortográfica.

Se entrenó durante una única época sobre IPAPack++ en 16 idiomas, en el marco de un estudio sobre interferencia fonológica en habla multilingüe con cambio de código. El repositorio no documenta el número total de tokens, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional como decodificación especulativa o atención lineal. El adaptador se acompaña de un subespacio de idioma y sondas publicados por separado en el repositorio `moranyanuka/phonological-interference-subspaces` (carpetas `bases/cv3` y `probes/cv3`).

## Capacidades

- Síntesis de voz (text-to-speech) condicionada por características fonológicas PanPhon en lugar de texto plano.
- Entrada basada en transcripciones IPA: el LM recibe filas de 24 características por teléfono.
- Manejo de 16 idiomas durante el entrenamiento, orientado a habla multilingüe y con cambio de código.
- Investigación en representaciones fonológicas y subespacios de idioma (sondas y bases publicadas aparte).
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito.
- Pensado exclusivamente para uso en investigación; no orientado a despliegue.

## Casos de uso

- Investigación en interferencia fonológica: usar el adaptador para reproducir los experimentos del artículo sobre interferencia entre lenguas en habla con cambio de código, comparando el LM condicionado por PanPhon frente al modelo base.
- Análisis de subespacios de idioma: emplear conjuntamente los pesos `bases/cv3` y `probes/cv3` del repositorio de subespacios para sondear cómo el LM codifica la información lingüística.
- Estudios de representación fonológica: como banco de pruebas para evaluar si las características PanPhon mejoran la separación de fonemas frente a tokens de texto.
- Evaluación de métodos de adaptación paramétricamente eficiente (LoRA) en modelos TTS de 0,5B, sirviendo como referencia reproducible con una sola época de entrenamiento.
- Generación de muestras sintéticas para análisis acústico en fonética experimental, siempre con voces cuyo uso esté autorizado.
- Comparación de modelos en tareas de síntesis multilingüe controlada por IPA, para caracterizar el efecto de la entrada fonética en la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo no se ha evaluado en naturalidad, robustez ni seguridad.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; depende del modelo base CosyVoice3 de 0,5B, no del adaptador (que pesa 0,1 GB).
- GPU recomendadas: no disponibles; al tratarse de un modelo de 0,5B, debería ser viable en GPU de consumo, aunque no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No disponible (no documentado).
- Opciones de despliegue: no disponibles; el paquete es un adaptador LoRA sobre Fun-CosyVoice3, por lo que requiere cargarlo con el código de investigación (`tts/` del repositorio de código) y el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cv3-panphon-lora | Adaptador LoRA r32 sobre base 0,5B | No disponible | No evaluado (naturalidad, robustez, seguridad sin medir) | Apache-2.0 | Hugging Face |
| Fun-CosyVoice3-0.5B-2512 (base) | 0,5B | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Otros adaptadores TTS sobre CosyVoice3 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados comparativos publicados frente a alternativas TTS de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no se ha evaluado en naturalidad, robustez ni seguridad.
- No está destinado a despliegue en producción ni a clonación de voces; solo deben usarse voces de referencia sobre las que se tenga derecho.
- Sesgos conocidos: no documentados explícitamente; el entrenamiento se limita a 16 idiomas de IPAPack++, por lo que el comportamiento fuera de ese conjunto no está caracterizado.
- Riesgo de alucinación y artefactos en la síntesis: no cuantificado.
- Limitaciones de idioma: solo se indica el número de idiomas de entrenamiento (16), sin lista concreta ni cobertura declarada.
- No se documentan datos de entrenamiento (tokens, composición del dataset), lo que dificulta la reproducibilidad completa.
- El repositorio solo contiene el adaptador; requiere el modelo base y el código de investigación para funcionar.
- Restricciones de licencia: Apache-2.0, coherente con el modelo base; no se añaden restricciones adicionales en la ficha, pero la advertencia de uso responsable del autor sigue vigente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moranyanuka/cv3-panphon-lora
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Código del artículo: https://github.com/moranyanuka/phonological-interference-code (directorio `tts/`)
- Subespacios y sondas: https://huggingface.co/moranyanuka/phonological-interference-subspaces (`bases/cv3`, `probes/cv3`)
- Artículo: "Phonological Interference in Multilingual Speech Models" (no se proporciona URL directa)
