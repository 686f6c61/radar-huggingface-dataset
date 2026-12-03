# eotles/SEEK-T

## Resumen

SEEK-T es un checkpoint de la familia SEEK, un conjunto de modelos de eventos médicos diseñados para modelar secuencias de eventos en registros de pacientes longitudinales simulados. Lo desarrolla el usuario eotles y se publica bajo licencia Apache 2.0. El modelo no genera texto libre ni mantiene conversaciones: su función es estimar probabilidades de continuación de secuencias de eventos clínicos codificados, lo que lo sitúa en la categoría de modelos de eventos médicos (medical event models) y no en la de modelos de lenguaje de propósito general.

La arquitectura declarada se basa en Qwen2, con variantes de tamaño T, S, M y L según el manifiesto de release incluido en el bundle. El vocabulario de eventos de paciente y el tokenizer ajustado provienen del dataset emparejado, que define los identificadores de entrada y salida. Los pesos se almacenan en formato safetensors bajo el directorio `checkpoint/`, y la raíz del repositorio contiene el vocabulario, la configuración de entrenamiento y los manifiestos necesarios para el cargador de inferencia de SEEK.

La relevancia de este checkpoint es acotada y experimental: está pensado para investigadores que trabajan con datos sintéticos de salud longitudinal y quieren muestrear continuaciones plausibles de historiales o evaluar probabilidades de eventos bajo un simulador. El propio autor advierte de que la precisión clínica en el mundo real y los efectos causales de tratamientos requieren estudios separados, y que las salidas del modelo no establecen validez clínica. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen2 (transformer decoder), adaptada a modelado de secuencias de eventos |
| Parametros totales | no disponible (el checkpoint concreto no se especifica; la familia declara tamanos T, S, M y L) |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre un vocabulario de eventos clínicos, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bajo `checkpoint/`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura derivada de Qwen2, es decir, un transformer decoder, pero reorientada al modelado de secuencias de eventos en lugar de tokens de texto. La entrada y la salida no son palabras sino identificadores de un vocabulario de eventos de paciente definido por el dataset emparejado y su tokenizer ajustado. El bundle incluye el vocabulario, la configuración de entrenamiento y los manifiestos de release, que son los que determinan la identidad exacta del checkpoint y su procedencia de entrenamiento; la model card remite a esos ficheros en lugar de detallar cifras en el texto.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El entrenamiento se realiza sobre registros de pacientes longitudinales simulados (datos sintéticos), lo que condiciona tanto el dominio como la evaluación: el autor indica que la evaluación específica de la release se realiza sobre pacientes sintéticos reservados y se documenta en la página del proyecto SEEK. No se declaran innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Modelado de secuencias de eventos clínicos codificados en registros longitudinales simulados.
- Muestreo de continuaciones plausibles de un historial de eventos de paciente.
- Evaluación de probabilidades de eventos bajo el simulador (scoring de secuencias).
- Manejo de secuencias longitudinales con múltiples eventos por paciente, según el vocabulario del dataset emparejado.
- Integración con el cargador de inferencia propio de SEEK y con el tokenizer del dataset correspondiente.
- No se declaran capacidades de generación de texto libre, razonamiento conversacional, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.
- No se declaran capacidades multilingües en sentido lingüístico; el espacio de símbolos es el vocabulario de eventos.

## Casos de uso

- Simulación de cohortes sintéticas: generar historiales de eventos plausibles para aumentar o diversificar datasets de investigación sin exponer datos reales de pacientes, usando el muestreo de continuaciones del modelo.
- Evaluación de probabilidad de eventos: puntuar secuencias de eventos observadas en un simulador para estudiar qué continuaciones resultan más verosímiles bajo el modelo ajustado.
- Desarrollo y prueba de pipelines de análisis longitudinal: disponer de un generador controlado de historiales para validar herramientas de procesamiento de registros antes de aplicarlas a datos reales.
- Investigación metodológica en modelos de eventos médicos: comparar arquitecturas o estrategias de tokenización sobre el mismo vocabulario de eventos y el mismo simulador.
- Aumento de datos para entrenamiento de modelos downstream: producir secuencias sintéticas etiquetadas que sirvan como material de preentrenamiento o ajuste en tareas de modelado de historiales.
- Docencia y divulgación: ilustrar cómo se modelan secuencias clínicas codificadas con un checkpoint pequeño y reproducible, sin riesgo de exponer información de pacientes reales.
- Validación de infraestructura de inferencia: probar el cargador de SEEK, el tokenizer y los manifiestos de release en un entorno controlado antes de escalar a checkpoints mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página del proyecto SEEK para la evaluación específica de la release sobre pacientes sintéticos reservados, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño concreto del checkpoint (T, S, M o L), que no se especifica en la información proporcionada.
- GPU recomendadas: no disponible por la misma razón; los checkpoints de menor tamaño de la familia podrían caber en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el modelo requiere el cargador de inferencia propio de SEEK y el tokenizer del dataset emparejado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de eventos médicos sobre registros longitudinales sintéticos) con parámetros, contexto, rendimiento o licencia verificables.

## Limitaciones y advertencias

- El modelo se entrena sobre datos sintéticos; no se ha validado su comportamiento sobre registros clínicos reales.
- El autor advierte explícitamente de que la precisión clínica en el mundo real y los efectos causales de tratamientos requieren estudios separados.
- Las salidas del modelo no establecen validez clínica y no deben usarse para decisiones médicas.
- No se declaran idiomas soportados ni capacidades de lenguaje natural; el modelo opera sobre un vocabulario de eventos cerrado.
- No se especifican el tamaño exacto del checkpoint, la longitud de contexto ni los detalles del dataset de entrenamiento, lo que dificulta reproducir o auditar el modelo.
- Riesgo de sesgos derivado de los procesos de simulación que generaron los datos de entrenamiento; no se documentan análisis de sesgo.
- Riesgo de alucinación en el sentido de generar continuaciones de eventos plausibles pero inexistentes en la distribución real; el muestreo no garantiza coherencia clínica.
- La licencia Apache 2.0 permite uso comercial, pero obliga a conservar la licencia y los avisos aplicables en las redistribuciones, y a citar la release y el checkpoint exactos de SEEK.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia pública de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/eotles/SEEK-T
- Página del proyecto SEEK: no disponible como URL en la información proporcionada (la model card la menciona sin enlace)
- Paper: no disponible
- Repositorio de código: no disponible
- Demos: no disponible
