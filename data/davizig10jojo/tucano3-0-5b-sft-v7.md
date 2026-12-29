# Davizig10jojo/tucano3-0.5b-sft-v7

## Resumen

tucano3-0.5b-sft-v7 es una cuantización GGUF Q5_K_M de un ajuste fino (SFT) de Polygl0t/Tucano3-0.5B-Instruct, un modelo de arquitectura qwen3 de 493 millones de parámetros centrado en portugués. El ajuste lo ha realizado el usuario Davizig10jojo sobre una mezcla propia de datos en portugués de Brasil (147.809 ejemplos de entrenamiento y 200 de validación), con una época de entrenamiento en una GPU Kaggle T4 los días 28 y 29 de diciembre de 2026.

El objetivo declarado es generar respuestas cortas en PT-BR que puedan ejecutarse en un teléfono modesto (Moto G34 5G con 4 GB de RAM). La model card lo describe explícitamente como un candidato experimental en fase de prueba en dispositivo; el modelo principal del teléfono sigue siendo un merge v5×v6 70/30 hasta que las pruebas en el Moto G34 decidan.

Su relevancia es acotada: se trata de un experimento personal de ajuste fino con descargas y likes nulos en el momento de la consulta, cuyo interés técnico reside en la comparación de cuantizaciones (Q4 frente a Q5) y en la sensibilidad de las respuestas al parámetro repeat-penalty, documentada con 24 sondas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer); EOS id 2 |
| Parametros totales | 493.142.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (único archivo publicado) |
| Idiomas soportados | portugués (pt), orientado a PT-BR |
| Licencia | other (uso personal/gratuito, no comercial) |
| Formato de pesos | GGUF (`tucano3-sft-v7-q5_k_m.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es qwen3 según los metadatos del modelo y del archivo GGUF, con 493.142.016 parámetros y marca de fin de secuencia en el id 2 (`<|im_end|>`). El modelo parte de Polygl0t/Tucano3-0.5B-Instruct (licencia Apache-2.0) y se somete a un SFT de una época sobre la mezcla Davizig10jojo/SFT-Mix-PT-BR-v7, con 147.809 ejemplos de entrenamiento y 200 de validación. El entrenamiento se ejecutó en una GPU Kaggle T4: 3.736 pasos, aproximadamente 7 horas y 26 minutos, 48,74 millones de tokens. El formato de conversación es ChatML y la pérdida se calcula solo sobre los turnos del asistente. La pérdida de validación pasó de 0,909 a 0,8363.

La decisión de cuantización está documentada de forma empírica: en Q4 las respuestas de código se convertían en markdown largo (176 tokens), mientras que Q5 recupera código corto (11 tokens) a cambio de 48 MB adicionales; Q6 y Q8 no aportaron mejora en las sondas decisivas. El archivo GGUF ocupa 356.765.536 bytes (unos 357 MB), con sha256 `9cba6343d27112df0602a844a7d5783bb468148016e52cafdbeec79a8c7da3d9`. No se documenta RLHF, DPO ni otra fase de alineación posterior al SFT.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con turnos múltiples: las sondas registran que recuerda nombre y edad entre turnos.
- Respuestas cortas y terminación correcta: en fp32, 24 de 24 sondas pararon sin cortes con una mediana de 23 tokens (frente a 5 de 22 cortes y mediana de 94 del Tucano sin ajustar).
- Código sencillo: genera funciones breves como `def soma(a, b): return a + b` con la instrucción de retorno.
- Aritmética básica: la sonda de división 90 ÷ 8 responde correctamente 11,25 en reales.
- Adaptación al tono de la pregunta: replica saludos según la formulación (buenos días, buenas tardes, buenas noches).
- Multi-turno: mantiene contexto de conversación en el marco de las sondas realizadas.
- Formato ChatML con system prompt en portugués y cadena de parada `<|im_end|>`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistente de chat local en móvil: el archivo GGUF Q5_K_M de 357 MB se importa en PocketPal y puede ejecutarse en un Moto G34 5G con 4 GB de RAM; la model card detalla la configuración (ChatML, temperatura 0,6, top_p 0,95, top_k 30, repeat-penalty 1,0, N Predict ~200).
- Pruebas de ajuste fino en portugués de bajo presupuesto: sirve como caso reproducible de SFT con una sola época en una T4, con registro de pasos, tokens y evolución de la pérdida de validación (0,909 a 0,8363).
- Generación de saludos y respuestas cortas en atención informal: las sondas muestran replicación de buenos días, buenas tardes y buenas noches sin bucles.
- Comparación de cuantizaciones para dispositivos de gama baja: la documentación del paso de Q4 a Q5_K_M permite evaluar el compromiso entre tamaño (48 MB extra) y longitud de respuesta en tareas de código.
- Aritmética y consultas cotidianas: la sonda de división monetaria (90 ÷ 8 = 11,25) sirve como prueba de cálculo elemental en PT-BR.
- Evaluación de sensibilidad a parámetros de muestreo: el caso está concebido para comprobar que repeat-penalty 1,15 degrada resultados (no replica saludos y falla la división) frente a repeat-penalty 1,0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente que las 24 sondas locales no constituyen un benchmark. Los datos de sondas disponibles son:

| Prueba | Resultado |
|---|---|
| fp32, 24 sondas, techo 200 tokens | 24/24 paradas, 0 cortes, mediana 23 tokens |
| Tucano de fábrica (referencia) | 5/22 cortes, mediana 94 tokens |
| GGUF Q5_K_M con repeat-penalty 1,0 | Todas las decisivas correctas; mediana ~34 tokens |
| GGUF con repeat-penalty 1,15 | No replica saludos y falla la división en cualquier cuantización |
| Pérdida de validación del SFT | 0,909 → 0,8363 |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra; el archivo GGUF Q5_K_M pesa 356.765.536 bytes (~357 MB), lo que da un orden de magnitud para memoria dedicada más la ventana de contexto.
- Objetivo de hardware declarado: ejecución en un Moto G34 5G con 4 GB de RAM mediante PocketPal.
- GPU de entrenamiento utilizada: Kaggle T4, una época en 7 h 26 min para 48,74 millones de tokens.
- GPU recomendadas en inferencia: no disponible (la model card no recomienda GPUs).
- Opciones de despliegue documentadas: PocketPal en teléfono; también se menciona llama-cli para verificación local. vLLM, TGI, Ollama y llama.cpp no se citan como soportados, aunque el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponible.
- Nota de fidelidad de CLI: con llama-cli apareció literalmente un byte-fallback (`<0x0A>`), y la propia model card indica que conviene verificar la renderización en PocketPal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tucano3-0.5b-sft-v7 (GGUF Q5_K_M) | 493.142.016 | no disponible | other (no comercial) | HF, 0 descargas, 0 likes |
| Polygl0t/Tucano3-0.5B-Instruct (modelo base) | ~0,5B | no disponible | Apache-2.0 | HF |
| Merge v5×v6 70/30 (modelo principal del teléfono) | no disponible | no disponible | no disponible | uso privado del autor |
| Alternativas de ~0,5B de la misma tarea | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: no se han publicado benchmarks. Según las sondas del autor, el ajuste mejora sobre el modelo base en terminación de respuestas (24/24 frente a 5/22 paradas sin corte) y reduce la longitud mediana de 94 a 23 tokens en fp32.

## Limitaciones y advertencias

- Licencia `other` con restricción explícita: el mix de entrenamiento v7 incluye Canarim (CC-BY-NC-4.0), por lo que el uso documentado es personal y gratuito, no comercial. El modelo base es Apache-2.0, pero la mezcla no lo es.
- Estado experimental: la model card lo marca como candidato en prueba en el Moto G34; una regresión en dispositivo mantiene el merge v5×v6 70/30 como modelo principal.
- Repeat-penalty crítica: con 1,0 funciona; con 1,15 la generación degrade en todas las cuantizaciones. Cualquier cliente que aplique valores por defecto distintos puede producir respuestas erróneas.
- Contenido de recetas débil: la model card cita proporciones flojas en bolo de cenoura, brigadeiro medido en batidora y una ventana de refrigeración de 2 a 4 horas.
- Consejos sobre carga de móvil incorrectos, según las pruebas del autor.
- Byte-fallback (`<0x0A>`) emitido literalmente en llama-cli; es necesario comprobar la renderización en el cliente final.
- Muestra de evaluación muy pequeña (24 sondas), sin benchmark ni mediciones comparativas estandarizadas; no debe usarse como evidencia de rendimiento general.
- Sin datos de longitud de contexto, sesgos, agentes, tool calling ni multilingüismo fuera del portugués.
- Adaptación limitada a dosificación de datos: 200 ejemplos de validación y una sola época; no se documenta regularización ni evaluación de catástrofe de olvido.

## Enlaces

- Modelo: https://huggingface.co/Davizig10jojo/tucano3-0.5b-sft-v7
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v7
