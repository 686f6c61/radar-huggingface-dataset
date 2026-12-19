# Manprot/MP-RP-models

## Resumen

MP RP models es un repositorio de artefactos cuantizados publicado por Manprot para MP RP, su aplicación de aventuras de texto. El repositorio no contiene el modelo base, sino los ficheros que la aplicación descarga y ejecuta directamente en el teléfono, sin servidor propio. El único artefacto disponible es `mp02-28321.q8.mnr`, de 492 MB, derivado del checkpoint `Manprot/MP-02-500M-28321`.

El modelo subyacente es una red Looped Menro: 16 bloques únicos que se iteran hasta alcanzar 28 capas efectivas, ancho de 1.536, vocabulario de 65.536 tokens y contexto de 4.096 tokens. La cuantización es a 8 bits con una escala `float32` por fila de matriz, y los parámetros de bucle y normalización se mantienen en `float32`.

Su relevancia es acotada pero específica: es un ejemplo de distribución on-device con un formato propio (`.mnr`) y un motor C dedicado, orientado a inferencia local en móvil con un presupuesto de memoria inferior a 500 MB. No es un modelo para uso general con `transformers`, y su licencia está sin decidir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Menro (red con bloques iterados) |
| Parametros totales | no disponible (el identificador del checkpoint base sugiere ~500M, no confirmado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 con una escala float32 por fila; normas y parametros de bucle en float32 |
| Idiomas soportados | en, pl, fr |
| Licencia | other (`license_name: to-be-decided`) |
| Formato de pesos | `.mnr` (fichero plano para el motor C de MP RP); no cargable con `transformers` |
| Ancho del modelo | 1.536 |
| Vocabulario | 65.536 tokens |
| Capas | 16 bloques unicos, 28 capas efectivas |
| Tamano del artefacto | 492 MB (`mp02-28321.q8.mnr`); repo de 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es una red Looped Menro, en la que un conjunto reducido de bloques (16 únicos) se ejecuta repetidamente hasta completar 28 capas efectivas. Este esquema reduce el número de parámetros únicos almacenados a costa de más cómputo por token, lo que encaja con un despliegue en móvil donde el cuello de botella suele ser la memoria y el ancho de banda, no los FLOPs. El ancho es de 1.536 y el vocabulario de 65.536 tokens.

El formato `.mnr` es un fichero plano con cabecera de 128 bytes (`MNR1`) y todos los tensores alineados a 64 bytes. Las matrices están en `int8` con una escala `float32` por fila; las normas y los parámetros del bucle permanecen en `float32`. El autor indica que, en tres prompts de prueba, el fichero de 8 bits produjo la misma salida greedy que el checkpoint a precisión completa durante 24 tokens en cada caso.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicó RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generación de texto autoregresiva en inglés, polaco y francés.
- Ejecución on-device en teléfono mediante el motor C de MP RP, sin servidor.
- Contexto de 4.096 tokens, adecuado para escenas de aventura conversacional de varios turnos.
- Distribución con manifiesto (`manifest.json`) que incluye tamaño y SHA-256 para verificación y actualización desde la app.
- No hay información disponible sobre tool calling, function calling, uso de agentes, razonamiento multi-paso, modo thinking, visión o audio.

## Casos de uso

- Aventuras de texto en móvil: la app MP RP descarga el fichero `.mnr` y ejecuta la inferencia localmente con el motor C, manteniendo el estado de la partida y generando las respuestas del narrador en el propio dispositivo.
- Juegos narrativos sin conectividad: al no requerir servidor, el modelo permite continuar partidas en modo avión o en entornos con red intermitente, dentro de los 4.096 tokens de contexto.
- Prototipado de narrativa interactiva multilingüe: el soporte de inglés, polaco y francés permite probar el mismo guion en tres idiomas sin cambiar de modelo.
- Distribución con actualizaciones verificadas: el `manifest.json` con SHA-256 permite a la app comprobar integridad y decidir si descarga una versión nueva del artefacto.
- Investigación sobre cuantización int8 por fila: el repositorio documenta una comparación de salida greedy frente al checkpoint completo, útil como referencia para evaluar el impacto de la cuantización en modelos pequeños.
- Evaluación de arquitecturas con bucle: el modelo sirve para estudiar el compromiso entre parámetros únicos (16 bloques) y profundidad efectiva (28 capas) en un presupuesto de memoria de menos de 500 MB.
- Integración en pipelines propios en C: al ser un formato plano con alineación a 64 bytes, se puede mapear en memoria y leer sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado por el autor es cualitativo: coincidencia de salida greedy con el checkpoint a precisión completa durante 24 tokens en tres prompts de prueba. No se especifican los prompts, ni métricas como perplejidad, MMLU o HumanEval.

## Requisitos de hardware

- VRAM/RAM para inferencia: el artefacto pesa 492 MB, por lo que el modelo cabe holgadamente en memoria de un teléfono actual; el pico real depende de los buffers de activación del motor C, que no se documentan.
- GPU de escritorio: no hay requisitos publicados; el formato `.mnr` está pensado para el motor C de la app, no para GPUs de servidor.
- GPU de consumo: no aplica de forma directa, ya que el formato no es cargable con `transformers` ni con runtimes estándar; para PyTorch se debe usar el checkpoint base `Manprot/MP-02-500M-28321`.
- Opciones de despliegue: motor C propio de MP RP. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La tabla siguiente recoge únicamente los datos confirmados de este modelo y marca como no disponible la comparación con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MP RP models (q8) | no disponible (~500M segun nombre del checkpoint base) | 4.096 | other (to-be-decided) | `.mnr` | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia sin decidir (`to-be-decided`): no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de integrarlo en producción.
- El formato `.mnr` no es cargable con `transformers`; cualquier uso fuera de la app MP RP exige el checkpoint base o escribir un lector propio del formato.
- La verificación de calidad de la cuantización se limita a tres prompts y 24 tokens greedy por prompt; no hay evaluación sistemática de perplejidad ni de degradación en contextos largos.
- Contexto de 4.096 tokens: insuficiente para tareas que requieran documentos extensos o memoria de conversación muy larga.
- Cobertura lingüística limitada a inglés, polaco y francés; no hay datos sobre el resto de idiomas, incluido el español.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad ni de tasas de error.
- Sesgos no documentados: no hay información sobre la composición del dataset de entrenamiento ni sobre mitigaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y creado y actualizado el mismo día: el proyecto es muy reciente y sin validación externa.
- El tamaño de parámetros no está confirmado en la model card; el sufijo "500M" del checkpoint base es la única indicación y no debe tratarse como dato verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Manprot/MP-RP-models
- Checkpoint base: https://huggingface.co/Manprot/MP-02-500M-28321
