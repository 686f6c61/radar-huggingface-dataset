# benjuntilla/Ministral-3-8B-Instruct-2512-name-pronunciation-lora

## Resumen

Ministral-3-8B-Instruct-2512-name-pronunciation-lora es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el equipo formado por Ben Juntilla, Daniel Lee y Ash Srivastava para la competición White Circle Halo, en la pista `ft-mistral`. Se entrena sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 y resuelve una tarea muy concreta: dada la grafía de un nombre propio de persona o lugar, opcionalmente con su idioma, devolver un objeto JSON con el código de idioma ISO 639-1, la pronunciación en IPA en ese idioma y, cuando existe, la lectura inglesa establecida (IPA y una reescritura con la sílaba tónica en mayúsculas).

El adaptador no es un modelo generalista: es un ajuste fino supervisado (SFT) de bajo rango, de rango 64 y alpha 128, aplicado sobre las proyecciones de atención y MLP del transformer del modelo base. Su interés reside en que demuestra cómo un modelo de 8B parámetros puede especializarse en una tarea lingüística estrecha con un coste de entrenamiento mínimo (46,9 minutos en una sola H100) y un dataset preparado de 134.168 filas.

La relevancia práctica está en la evaluación publicada: el adaptador mejora sustancialmente al modelo base en coincidencia exacta de IPA (232 frente a 98 sobre 600 filas) y reduce la tasa de error de fonemas (PER) de 0,341 a 0,216. Es, por tanto, un caso de estudio útil sobre especialización mediante LoRA y sobre cómo medir calidad fonética con métricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Ministral-3-8B-Instruct-2512-BF16) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Mistral soporta contexto largo; el adaptador no lo declara) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantización del base aplicable) |
| Idiomas soportados | No disponible (la tarea cubre nombres en múltiples idiomas vía ISO 639-1) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en BF16 |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Módulos objetivo | Proyecciones de atención y MLP del modelo de lenguaje |
| Tamaño del repo | 0,4 GB |
| Dataset de entrenamiento | benjuntilla/name-pronunciation-ipa-sft (134.168 filas disponibles) |

## Arquitectura y entrenamiento

El adaptador se construye con Halo 1.3.0 sobre el modelo base Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de 8B parámetros. La LoRA emplea rango 64 y alpha 128 sobre las proyecciones de atención y MLP, con schedule coseno, learning rate de 1e-4, 32 pasos de warmup, 32 filas por paso, semilla 42 y pérdida calculada solo sobre los turnos del asistente. El entrenamiento se ejecutó en una única H100 durante 46,9 minutos y se detuvo en el paso 1.704, equivalente a 0,41 épocas y 12,6M tokens de completado, antes de agotar el fichero de datos.

El dataset preparado contiene 101.643 filas de pronunciación procedentes de say-my-name y de la Wikipedia inglesa, más 33.881 filas de UltraChat 200K (25% del total). Tras reservar 1.356 filas, quedaron 134.168 disponibles para entrenamiento. Los splits propios incluyen 16.127 tripletas distintas de grafía, idioma e IPA del split de train upstream, 1.980 de dev y 1.650 de test, cada una duplicada. La evaluación reservó 382 filas de comprobación, no el split de test completo. El autor advierte que no se ha verificado una repetición del entrenamiento (training replay).

## Capacidades

- Generación de pronunciación en IPA para nombres de personas y lugares, devolviendo un objeto JSON estructurado con idioma, IPA nativa y lectura inglesa.
- Detección del idioma de pronunciación del nombre (código ISO 639-1) cuando no se proporciona etiqueta de idioma.
- Producción de la lectura inglesa establecida, con IPA y reescritura con sílaba tónica en mayúsculas.
- Manejo de nombres sin lectura inglesa establecida, devolviendo `null` en el campo correspondiente.
- Soporte de prompt con etiqueta de idioma (`Language: <nombre> (<código>)`) o sin ella.
- Salida estrictamente JSON, lo que facilita su integración en pipelines automatizados.
- Capacidad multilingüe limitada a la cobertura del dataset say-my-name y Wikipedia; no se declaran idiomas concretos.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de guías de pronunciación para locutores y doblaje: el adaptador devuelve IPA nativa y lectura inglesa en un JSON parseable, lo que permite alimentar directamente un sistema de síntesis de voz o un teleprompter con la pronunciación correcta de nombres propios.
- Normalización de nombres en pipelines de TTS (text-to-speech): antes de sintetizar un nombre, el sistema consulta al adaptador para obtener la IPA y la usa como entrada fonética, reduciendo errores de pronunciación en asistentes de voz.
- Enriquecimiento de bases de datos de contactos y directorios: para cada nombre propio se almacena su idioma de pronunciación y su IPA, mejorando la accesibilidad y la coherencia en aplicaciones multilingües.
- Corrección y anotación fonética en herramientas de subtitulado y transcripción: el adaptador aporta la IPA de referencia que un revisor humano puede validar, agilizando el control de calidad.
- Evaluación de sistemas de pronunciación: el JSON estructurado y las métricas publicadas (PER, coincidencia exacta) sirven como referencia para comparar otros modelos o para construir tests de regresión fonética.
- Investigación en fonética computacional y lingüística: el adaptador y su dataset permiten estudiar la cobertura de IPA por idioma y la calidad de la lectura inglesa de nombres extranjeros.
- Integración en asistentes conversacionales que necesiten pronunciar correctamente nombres de usuarios en el primer turno; el adaptador responde en un único paso con salida JSON, lo que encaja en flujos de function calling externos.

## Benchmarks y rendimiento

Evaluación emparejada sobre 600 filas sin etiqueta de idioma, decodificación greedy y límite de 300 tokens. La métrica PER es la media de la distancia de edición de fonemas dividida por el número de fonemas de referencia; la IPA ausente puntúa 1.

| Fuente | PER base | PER adaptador | Coincidencias base | Coincidencias adaptador |
|---|---|---|---|---|
| Histórico `paired_heldout_v23_seed0.json` | 0,3414 | 0,2157 | 98 | 232 |
| Generaciones separadas `heldout_base.json` y `heldout_v23-ck1704.json` | 0,3415 | 0,2164 | 98 | 230 |
| `public_judge_seed0/paired.json` sin fijar | 0,3424 | 0,2169 | 95 | 230 |
| `sol_cold_judge_seed0/paired.json` anterior | 0,3418 | 0,2154 | 97 | 232 |
| `sol_3954419_seed0/paired.json` en frío | 0,3421 | 0,2166 | 97 | 232 |

Desglose por subconjunto (generaciones separadas, 230 coincidencias del adaptador):

| Métrica | Filas | Base | Adaptador |
|---|---|---|---|
| Idioma correcto | 600 | 386 | 491 |
| PER IPA | 600 | 0,3415 | 0,2164 |
| Coincidencias exactas IPA | 600 | 98 | 230 |
| PER nativa | 489 | 0,3157 | 0,1883 |
| Coincidencias exactas nativas | 489 | 91 | 208 |
| PER inglesa | 114 | 0,6346 | 0,4855 |
| Coincidencias exactas inglesas | 114 | 10 | 22 |
| Coincidencias exactas de reescritura | 42 | 0 | 8 |
| Tasa de error de caracteres en reescritura | 42 | 0,6913 | 0,5744 |

Comprobación auxiliar sobre 382 filas del split de test de say-my-name, decodificación greedy, prompt etiquetado con idioma:

| Modelo | Prompt | PER | Exactas ignorando notación | Exactas estrictas | Idioma correcto |
|---|---|---|---|---|---|
| Base | Etiquetado | 0,3110 | 85 | 55 | Dado |
| Base | Sin etiquetar | 0,3556 | 69 | 37 | 278 |
| v2.3 | Etiquetado | 0,1578 | 189 | No disponible | No disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB en safetensors; requiere cargar el modelo base Ministral-3-8B-Instruct-2512-BF16 en BF16, lo que implica aproximadamente 16 GB de VRAM solo para los pesos del base.
- Para inferencia en BF16 se recomienda una GPU con al menos 24 GB de VRAM (RTX 4090, A10G, L40S) o una A100/H100 de 40-80 GB si se quiere margen para contexto largo y lotes mayores.
- Con cuantización del modelo base (por ejemplo, 4 bits), el conjunto puede caber en GPUs de consumo con 12-16 GB de VRAM, aunque el adaptador no declara cuantizaciones específicas.
- El entrenamiento documentado se realizó en una sola H100; no se proporcionan datos de latencia ni throughput de inferencia.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en algunos casos, pero no se ha verificado con este adaptador concreto; llama.cpp y Ollama requerirían convertir el adaptador a GGUF, lo que no está documentado.
- No se dispone de estimaciones de latencia ni de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral-3-8B + LoRA) | 8B (base) + LoRA r64 | No disponible | Pronunciación IPA de nombres | apache-2.0 | Hugging Face (24 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | No disponible | Instrucción general | No disponible | Hugging Face |
| Modelos de pronunciación dedicados (p. ej., G2P) | Variable | No aplica | Conversión grafema-fonema | Variable | Variable |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación se limita al modelo base, sobre el que el adaptador mejora la coincidencia exacta de IPA de 98 a 230 sobre 600 filas.

## Limitaciones y advertencias

- El adaptador se entrenó solo 0,41 épocas (12,6M tokens de completado); no usó el dataset completo y el autor no ha verificado una repetición del entrenamiento.
- La cobertura de idiomas no está declarada; se limita a los nombres presentes en say-my-name y Wikipedia, por lo que nombres de idiomas poco representados pueden fallar.
- La calidad en lectura inglesa es notablemente inferior a la nativa: PER inglesa de 0,4855 frente a 0,1883 nativa, y solo 22 coincidencias exactas de 114 filas.
- La reescritura inglesa tiene una tasa de error de caracteres de 0,5744 y solo 8 coincidencias exactas sobre 42 filas; es el componente menos fiable.
- Riesgo de alucinación en la IPA de nombres poco frecuentes o inventados; el modelo puede devolver una pronunciación plausible pero incorrecta.
- La salida es JSON estricto; si el prompt no sigue el formato esperado (`Name: <nombre>` y opcionalmente `Language: <nombre> (<código>)`), la respuesta puede degradarse.
- La licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base Ministral puede tener sus propias condiciones que deben revisarse por separado.
- El adaptador no declara capacidades de tool calling, agentes ni razonamiento multi-paso; no debe usarse como sustituto de un modelo generalista.
- Las métricas de evaluación usan un scorer propio que ignora estrés, puntos silábicos y barras de unión y normaliza algunas grafías; los resultados estrictos son más bajos que los reportados como "ignorando notación".

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/benjuntilla/Ministral-3-8B-Instruct-2512-name-pronunciation-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/benjuntilla/name-pronunciation-ipa-sft
- Repositorio de Halo: https://github.com/whitecircle/halo
- Perfil del autor: https://github.com/benjuntilla
