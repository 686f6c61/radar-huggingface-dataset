# iblislin/whisper-turbo-zhtw-ct2

## Resumen

whisper-turbo-zhtw es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW), desarrollado por el mantenedor independiente iblislin. Se construye mediante un ajuste fino con LoRA (rank 32, alpha 64) sobre `openai/whisper-large-v3-turbo`, que después se fusiona con el modelo base y se convierte a formato CTranslate2 float16 para su uso con faster-whisper. El repositorio alberga la cuarta iteración (r4) de este ajuste, manteniendo la r3.2 accesible mediante etiquetas de revisión.

El modelo resuelve el problema de la dictación en mandarín taiwanés, un dominio donde los modelos Whisper genéricos presentan tasas de error elevadas. La r4 incorpora 312 grabaciones privadas del propio mantenedor (39,5 minutos) repetidas cuatro veces en la mezcla de entrenamiento, lo que reduce el CER en su conjunto de evaluación personal del 5,98 % al 4,07 %, aunque no mejora los resultados en los conjuntos públicos respecto a la r3.2.

Es relevante porque demuestra un flujo de trabajo de ajuste fino reproducible sobre Whisper turbo con recursos modestos (una V100, 4,5 horas) y porque distribuye los pesos en múltiples formatos (CTranslate2, ggml f16 y q8_0) bajo licencia Apache-2.0, facilitando su integración en aplicaciones de dictado reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con ajuste LoRA fusionado |
| Parámetros totales | no disponible (hereda los de whisper-large-v3-turbo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | float16 (CTranslate2), f16 y q8_0 (ggml/whisper.cpp) |
| Idiomas soportados | zh (mandarín de Taiwán, zh-TW) |
| Licencia | Apache-2.0 (conserva aviso MIT de OpenAI) |
| Formato de pesos | CTranslate2 (`model.bin`), ggml (`f16`, `q8_0`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con decodificador reducido respecto a large-v3. Sobre él se aplica un ajuste fino con LoRA de rank 32 y alpha 64, que después se fusiona en los pesos base. El entrenamiento se ejecuta en una única NVIDIA V100 con batch 16 y acumulación de gradiente 2 (batch efectivo 32), durante 1.793 pasos y aproximadamente 4,5 horas, con pérdida final de entrenamiento de 0,0946 y de validación de 0,2679. Cada ronda parte de nuevo del modelo base, sin continuar desde la ronda anterior.

La mezcla de entrenamiento combina datos públicos (voz sintética, Common Voice 17.0 zh-TW y muestras de NTUML2021) con 312 grabaciones privadas del mantenedor (39,5 minutos) repetidas cuatro veces, lo que supone 1.248 de las 17.179 filas totales (7,3 %). Las etiquetas de esas grabaciones fueron revisadas y corregidas manualmente, no generadas por el modelo. Aproximadamente el 50 % de las filas incluyen un prompt de condicionamiento con etiquetas startofprev, que incorpora un glosario de términos técnicos del mantenedor. Las grabaciones y transcripciones privadas no se distribuyen.

## Capacidades

- Transcripción de voz a texto en mandarín de Taiwán (zh-TW) con reconocimiento de puntuación.
- Dictado libre y dictado asistido (corrección sobre un borrador previo).
- Condicionamiento mediante prompt (startofprev) con listas de términos técnicos o vocabulario específico.
- Soporte de hotwords para sesgar la decodificación hacia términos concretos.
- Funcionamiento con faster-whisper (CTranslate2) y whisper.cpp (ggml f16 y q8_0).
- Ejecución en CPU (float32) y en GPU (float16).
- No soporta tool calling, agentes ni visión; es exclusivamente ASR.

## Casos de uso

- Dictado personal en mandarín taiwanés: el modelo está ajustado sobre grabaciones de dictado real, por lo que es adecuado para transcribir notas de voz y borradores en ese registro concreto.
- Corrección asistida de borradores: la variante assisted permite partir de un texto previo y corregirlo, útil en flujos de edición donde el usuario revisa una transcripción inicial.
- Transcripción de reuniones técnicas: el condicionamiento con glosario de términos técnicos (startofprev) ayuda a reconocer vocabulario especializado que Whisper genérico suele fallar.
- Integración en aplicaciones de escritorio o móviles: los formatos CTranslate2 y ggml permiten desplegar el modelo con faster-whisper o whisper.cpp en entornos con recursos limitados, incluida CPU.
- Subtitulado de contenido en zh-TW: el modelo puede generar transcripciones con puntuación para vídeos o pódcasts en mandarín taiwanés, aunque con las limitaciones de CER descritas.
- Evaluación de pipelines ASR: sirve como referencia para comparar el rendimiento de Whisper turbo frente a ajustes específicos en zh-TW dentro de un mismo proyecto.
- Prototipado de asistentes de voz: al ejecutarse en CPU con float32, permite montar demos de transcripción sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor en su conjunto de evaluación privado de 50 clips (CER tras eliminar muletillas, sin contar puntuación):

| Subconjunto (clips) | CER r3.2 | CER r4 | Diferencia (pp) |
|---|---|---|---|
| blind (12) | 11,42 % | 5,13 % | −6,29 |
| assisted (23) | 2,37 % | 2,69 % | +0,32 |
| read (15) | 7,29 % | 5,78 % | −1,51 |

Resultados en conjuntos públicos (r4 frente a r3.2):

| Conjunto | r3.2 | r4 |
|---|---|---|
| formosaspeech, sin hotwords | 26,71 % | 27,37 % |
| formosaspeech, con hotwords | 42,96 % | 47,40 % |
| Common Voice zh-TW test | 6,75 % | 6,75 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,2 GB y los pesos CTranslate2 son float16, por lo que la inferencia en GPU requiere del orden de la huella del modelo en memoria.
- GPU recomendadas: el autor entrenó en una NVIDIA V100; para inferencia se puede usar cualquier GPU con soporte CUDA y memoria suficiente para float16.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras; el modelo debería caber en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Despliegue: faster-whisper (CTranslate2, CPU float32 o GPU float16), whisper.cpp (ggml f16 y q8_0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r4 | whisper-large-v3-turbo + LoRA | zh-TW | CTranslate2, ggml f16/q8_0 | Apache-2.0 | Ajuste específico para dictado taiwanés |
| whisper-turbo-zhtw r3.2 | whisper-large-v3-turbo + LoRA | zh-TW | CTranslate2, ggml | Apache-2.0 | Ronda anterior; mejor en formosaspeech con hotwords |
| openai/whisper-large-v3-turbo | — | multilingüe | safetensors, CTranslate2, ggml | MIT | Modelo base sin ajuste zh-TW |

No se dispone de datos comparativos con Breeze-ASR-25 de MediaTek; el autor indica explícitamente que este modelo no deriva de él ni tiene relación con MediaTek Research.

## Limitaciones y advertencias

- El conjunto de evaluación privado es pequeño (50 clips) y de un único hablante, por lo que la mejora de r4 puede no generalizarse a otras voces.
- En conjuntos públicos r4 no supera a r3.2: empeora en formosaspeech (27,37 % frente a 26,71 % sin hotwords, y 47,40 % frente a 42,96 % con hotwords) y empata en Common Voice zh-TW.
- Los clips largos combinados con listas extensas de hotwords son un punto débil conocido de los modelos turbo, y r4 es 4,4 puntos peor que r3.2 en ese escenario.
- Los pesos se entrenaron con grabaciones privadas del mantenedor, por lo que pueden reflejar su voz, vocabulario y forma de hablar.
- El modelo está orientado exclusivamente a zh-TW; no se garantiza un rendimiento adecuado en otros idiomas o variantes del chino.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido o silencios largos.
- No se distribuyen las grabaciones ni las transcripciones privadas, lo que limita la reproducibilidad exacta de r4.
- La licencia Apache-2.0 permite uso comercial, pero se conserva el aviso MIT de OpenAI sobre el modelo base; conviene revisar ambas condiciones.
- `main` se actualiza con cada ronda; es necesario fijar la revisión (`r4` o `r3.2`) al descargar para garantizar reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Versión ggml/whisper.cpp: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Repositorio WhisperNib: https://github.com/iblislin/whisper-nib
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
