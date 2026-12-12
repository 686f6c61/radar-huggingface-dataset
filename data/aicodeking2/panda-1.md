# aicodeking2/panda-1

## Resumen

Panda-1 es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos) desarrollado por el usuario aicodeking2. Su objetivo no es competir en razonamiento general ni en código, sino producir texto que se lea como escritura humana real —de foro o de carta personal— en lugar del registro pulido y uniforme típico de un asistente. Para ello se entrena únicamente sobre texto humano y se afina con una etapa de optimización de preferencias (SMPO) que penaliza las respuestas más "AI-like".

El adaptador tiene 84.664.320 parámetros entrenables (LoRA con r=64, alpha=128) y se distribuye como pesos PEFT en safetensors, con un tamaño de repositorio de 0,7 GB. Soporta dos modos de razonamiento: thinking desactivado por defecto y thinking activado de forma opcional. Ambos modos fueron entrenados y evaluados, y el modelo declara una tasa de detección como "humano" del 92,7% (modo OFF) y del 95,8% (modo ON) en el detector Pangram 4.1.

Es relevante ahora porque ataca un problema concreto y medible: el sesgo estilístico de los LLM actuales, que hace que su texto sea identificable por detectores y percibido como artificial en contextos creativos, divulgativos o de comunidad. Frente a la mayoría de adaptadores publicados, el autor documenta el protocolo de evaluación, los pares de preferencia y las comparaciones pareadas contra versiones anteriores de la misma familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA sobre la torre de texto |
| Parámetros totales | 35B (modelo base); adaptador LoRA: 84.664.320 parámetros entrenables |
| Parámetros activos | 3B (modelo base MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio indicada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | mit-attribution-panda (licencia personalizada, etiquetada como "other") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre la torre de texto del modelo base MoE. Los módulos objetivo del LoRA son `self_attn.{q,k,v,o}_proj`, las proyecciones de atención lineal de GatedDeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,in_proj_a,in_proj_b,out_proj}`) y el experto compartido de la MLP (`mlp.shared_expert.{gate,up,down}_proj`). La configuración es r=64, alpha=128, dropout 0.0 y pesos en fp32.

El entrenamiento tiene dos etapas. La etapa A es SFT sobre 5.812 filas con lr=3e-5, una época y batch efectivo de 16. La etapa B es SMPO (una variante de optimización de preferencias) con 3.013 pares, beta=0.7, target_margin=0.25 (inicial 0.1), chosen_sft_ratio=1.0, lr=2e-5 y semilla 42. El checkpoint publicado es el `checkpoint-100` de la ronda 1, de una ejecución que se detuvo alrededor del paso 150.

Los datos de entrenamiento son exclusivamente texto humano: 23.600 ítems de pregunta y respuesta con licencia y anteriores a 2021 (11.500 de StackExchange, 9.500 de SHP en comunidades de Reddit y 2.600 de WritingPrompts), más 42 respuestas breves de identidad natural (menos de 50 palabras) para que el modelo se identifique como Panda. Se filtraron las respuestas que reclamaban una persona personal ("mi mujer...", "como enfermera...") en los objetivos de no ficción, y se añadieron restricciones de seguimiento de instrucciones y peticiones de longitud a los prompts. En el lado rechazado de los pares SMPO se usó la muestra más "AI-like" de dos generaciones SFT, además de negativos de un Panda anterior y del modelo base. Las filas con thinking activado incluyen un plan generado por el modelo base, pero la respuesta posterior al plan sigue siendo texto humano.

## Capacidades

- Generación de texto con registro humano: respuestas que imitan la escritura de foro, carta o comunidad, no el estilo de asistente.
- Escritura creativa: entrenado en parte con WritingPrompts, adecuado para relatos breves y respuestas narrativas.
- Razonamiento opcional: modo thinking desactivado por defecto y activable mediante `reasoning_effort="high"`; ambos modos fueron entrenados y evaluados.
- Seguimiento de instrucciones básico: la model card reporta una tasa de IF de 0,75 en modo OFF y 0,64 en modo ON sobre 147 prompts locales.
- Identidad de modelo: responde como Panda (9/10 en OFF, 10/10 en ON).
- Conversación multi-turno: evaluado en la categoría multiturn con resultados de humanidad del 100% en ambos modos.
- Sin soporte declarado de tool calling, function calling, visión, audio ni capacidades multimodales.
- Multilingüe: no disponible; solo se declara inglés.
- Sin fugas de etiquetas think en la respuesta final (0 casos reportados).

## Casos de uso

- Generación de contenido para comunidades y foros: el modelo produce respuestas con registro de usuario real, adecuado para secciones de preguntas y respuestas, comentarios y debates donde el tono de asistente resulta fuera de lugar.
- Escritura creativa y relatos breves: su entrenamiento con WritingPrompts y su modo thinking opcional permiten generar narrativa con planificación previa cuando se necesita estructura y con estilo natural cuando prima la voz.
- Redacción de correspondencia personal: cartas, correos informales y mensajes cotidianos donde el objetivo es sonar humano y no corporativo.
- Generación de datos sintéticos con estilo humano: útil para aumentar corpus de entrenamiento o evaluación que requieran diversidad estilística y baja detectabilidad por clasificadores de IA.
- Pruebas y auditoría de detectores de texto IA: al ofrecer una tasa de humanidad medida del 92,7% en Pangram 4.1, sirve como caso de prueba para evaluar la robustez de detectores y la calibración de umbrales.
- Contenido divulgativo en blogs y newsletters: respuestas largas (mediana de 111 palabras en modo OFF) con tono cercano, útiles para borradores que luego revisa un editor humano.
- Investigación sobre optimización de preferencias: el adaptador y su receta SMPO documentada permiten reproducir y comparar técnicas de alineación estilística sobre un MoE de 35B.

## Benchmarks y rendimiento

Detección de texto IA con Pangram 4.1 (API real, prompts `chat_v1`; se evalúan los primeros 600 palabras y se omiten respuestas de menos de 50 palabras; "humano" = `fraction_human >= 0.5`):

| Modo | Tasa humano | fraction_human media | n |
|---|---|---|---|
| Thinking OFF | 92,7% | 0,91 | 41 |
| Thinking ON | 95,8% | 0,94 | 24 |

Por categoría (tasa humano / fraction_human media, n):

| Modo | Beginner | Emotional | Instruction | Longform | Multiturn | Opinion |
|---|---|---|---|---|---|---|
| OFF | 100,0% / 1,00 (8) | 75,0% / 0,75 (4) | 87,5% / 0,87 (8) | 100,0% / 0,94 (7) | 100,0% / 0,99 (7) | 85,7% / 0,86 (7) |
| ON | 100,0% / 1,00 (5) | 100,0% / 1,00 (2) | 100,0% / 1,00 (5) | 80,0% / 0,71 (5) | 100,0% / 1,00 (4) | 100,0% / 1,00 (3) |

Comparación pareada sobre los mismos ids (victoria/derrota = diferencia de `fraction_human` mayor de 0,05):

| Comparación | n | Humano Panda-1 | Humano otro | V-E-D |
|---|---|---|---|---|
| OFF vs Panda v2.1 (OFF) | 40 | 92,5% | 0,0% | 37-3-0 |
| OFF vs Panda 2.2 r2 (OFF) | 41 | 92,7% | 12,2% | 34-7-0 |
| OFF vs Panda-1.9 (OFF) | 15 | 100,0% | 60,0% | 7-6-2 |
| ON vs Panda 2.2 r2 (ON) | 24 | 95,8% | 20,8% | 21-3-0 |
| ON vs Panda-1.9 (OFF) | 10 | 90,0% | 70,0% | 3-5-2 |

Comprobaciones locales con `chat_v1` (147 prompts):

| Métrica | OFF | ON |
|---|---|---|
| Seguimiento de instrucciones (IF) | 0,75 | 0,64 |
| Identidad Panda | 9/10 | 10/10 |
| Fugas de etiquetas think en la respuesta | 0 | 0 |
| Tasa de evasión | 3,4% | 4,8% |
| Longitud mediana de respuesta (palabras) | 111 | 85 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El adaptador pesa 0,7 GB, pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- GPU recomendadas: no especificadas; por el tamaño del base (35B totales, 3B activos) se necesita hardware de clase servidor, aunque la activación reducida del MoE alivia el cómputo.
- ¿Cabe en GPU de consumo? No disponible; el repositorio no indica requisitos de VRAM ni configuraciones verificadas en GPUs de consumo.
- Opciones de despliegue: vLLM con `--enable-lora`, `--max-lora-rank 64`, `--lora-modules panda-1=aicodeking2/panda-1`, `--reasoning-parser qwen4` y `--max-model-len 32768`; también transformers + peft con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información disponible solo permite comparar con versiones anteriores de la propia familia Panda, no con modelos de otras organizaciones.

| Modelo | Base | Parámetros | Contexto | Tasa humano (Pangram) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Panda-1 (este) | Qwen4-35B-A3B | 35B totales / 3B activos + LoRA 84,7M | 32.768 | 92,7% OFF / 95,8% ON | mit-attribution-panda | Hugging Face |
| Panda 2.2 r2 | no disponible | no disponible | no disponible | 12,2% OFF / 20,8% ON | no disponible | no disponible |
| Panda-1.9 | no disponible | no disponible | no disponible | 60,0% OFF / 70,0% ON | no disponible | no disponible |
| Panda v2.1 | no disponible | no disponible | no disponible | 0,0% OFF | no disponible | no disponible |

Comparativa con modelos de otras familias: no disponible.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos de los datos: el corpus se limita a texto humano anterior a 2021 de StackExchange, SHP y WritingPrompts, lo que puede arrastrar sesgos de esas comunidades y estilos desactualizados.
- Riesgo de alucinación: el modelo prioriza el estilo humano sobre la precisión; no se han publicado evaluaciones de veracidad factual.
- Seguimiento de instrucciones moderado: IF de 0,75 en OFF y 0,64 en ON, con una tasa de evasión del 3,4% y 4,8%; puede no cumplir restricciones estrictas de formato o longitud.
- El modo thinking reduce el IF (0,64) y acorta las respuestas (85 palabras de mediana frente a 111), por lo que no es adecuado para todas las tareas.
- Licencia personalizada "mit-attribution-panda" etiquetada como "other": no es una licencia estándar y hay que revisar el archivo LICENSE antes de cualquier uso comercial; la atribución parece obligatoria.
- Es un adaptador LoRA: no funciona de forma autónoma y requiere el modelo base Qwen/Qwen4-35B-A3B, con los costes de hardware asociados.
- El checkpoint publicado es intermedio (`checkpoint-100` de una ejecución detenida hacia el paso 150), no el resultado de un entrenamiento completado.
- Las evaluaciones se apoyan en muestras pequeñas (n entre 2 y 41 por categoría) y en un único detector (Pangram 4.1); los resultados deben interpretarse con cautela y no garantizan evasión frente a otros clasificadores.
- Sin soporte de tool calling, visión ni multimodalidad, lo que limita su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicodeking2/panda-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Demo de escritura: https://bambooed.ai/write
- Licencia del adaptador: https://huggingface.co/aicodeking2/panda-1/blob/main/LICENSE
