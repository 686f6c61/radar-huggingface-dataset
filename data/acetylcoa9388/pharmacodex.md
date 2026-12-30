# acetylcoa9388/pharmacodex

## Resumen

PharmaCodex es un repositorio de experimentación publicado en Hugging Face por el usuario acetylcoa9388 el 29 de diciembre de 2026. No es un modelo entrenado desde cero ni un ajuste fino distribuido como pesos propios: es un cuaderno de laboratorio medido sobre Qwen2.5-1.5B-Instruct en cuantización Q4_0 (GGUF, ~0,96 GB) para evaluar si un modelo de 1.500 millones de parámetros puede actuar como asistente con citas de fuente en control de calidad farmacéutico (GMP).

El objetivo declarado es medir, con números reproducibles, un pipeline RAG (BM25 + puente de términos + generación con ChatML a temperatura 0 y 90 tokens) ejecutado íntegramente en un portátil Toshiba L500 de 2010 (Intel i7-740QM, 4 GB de RAM, sin AVX y sin GPU). El autor explícitamente indica que "no es un producto" y conserva los resultados negativos.

Su relevancia actual reside en la metodología: cuantifica la recuperación, el anclaje de la respuesta, la precisión de la cita de página y la tasa de rechazo correcto sobre un banco de 40 preguntas abiertas en inglés (más 10 negativas), y documenta qué técnicas fallaron (LoRA de estilo, gate binario, BitNet ternario, recorte de pasajes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.500 millones (1.5B) para el modelo base; el repositorio no publica pesos propios |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (usada en las mediciones), Q4_K_M (comparada), 4-bit en T4 con 7B |
| Idiomas soportados | ingles |
| Licencia | all-rights-reserved (etiqueta de Hugging Face); la model card declara `license: other` |
| Formato de pesos | GGUF (modelo base Qwen2.5-1.5B-Instruct Q4_0, ~0,96 GB) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio a escala: la inferencia se realiza sobre Qwen2.5-1.5B-Instruct GGUF Q4_0 servido con llama.cpp (build b13171 o posterior, con ruta SSE). El sistema combina un recuperador BM25 con un "puente de términos" que selecciona los 1 o 2 pasajes superiores, etiquetados como `[1] source p.N`, y un generador con plantilla ChatML, temperatura 0 y límite de 90 tokens. Después, un verificador de citas a nivel de frase (`verify_citation.py`) y un recortador de respuesta a las tres primeras frases (`answer_trim.py`) aseguran la atribución de página por código si el modelo la omite.

Respecto al entrenamiento, la model card documenta experimentos de ajuste fino LoRA con 638 pares y 2 épocas, que mejoraron el estilo pero degradaron la fidelidad: las citas de una página no proporcionada pasaron de 11/40 en el modelo base a 23/40. También se exploró el entrenamiento desde cero con NumPy a nivel de carácter (2 capas/96 dimensiones → 1,679 bits/carácter; 3 capas/128 → 1,485 bits/carácter, con 2× parámetros y 3,2× cómputo), que el autor descarta como vía viable. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés breve (2-3 frases) orientada a preguntas y respuestas de tipo técnico.
- Recuperación aumentada (RAG) con BM25 y puente de términos sobre una guía de 2.240 páginas, con etiquetas de página `(p.N)`.
- Rechazo explícito cuando el pasaje recuperado no contiene la respuesta ("not covered").
- Cumplimiento de consigna estricta: la instrucción al inicio del prompt colapsó las citas (26/33 → 0/33), señal de alta sensibilidad al formato.
- Verificación de citas a nivel de frase sin invocar al modelo.
- Moderado soporte multi-turno inherente a la plantilla ChatML, aunque no se evalúa explícitamente.
- No se documentan capacidades de visión, audio, tool calling ni función de agentes.

## Casos de uso

- Evaluación reproducible de RAG en GMP: el banco de 40 preguntas en inglés y los scripts (`openbook_eval.py`, `score40.py`) permiten comparar configuraciones en minutos sobre una T4 y en ~20 minutos en un L500.
- Asistente de consulta normativa con cita de página: sobre una guía de 2.240 páginas el pipeline devuelve la página citada y una respuesta de 2-3 frases, útil para localizar criterios de aceptación en validación de limpieza.
- Auditoría de precisión de citas: `verify_citation.py` comprueba si la frase citada aparece literalmente en el pasaje, lo que sirve como control previo en entornos regulados.
- Selección de página por solapamiento en código: la página atribuida por coincidencia de palabras con la respuesta alcanzó 39/40, por lo que es adecuada para pipelines que delegan la atribución al código en lugar del modelo.
- Prototipado sin AVX ni GPU: como referencia de mínimos operativos (i7-740QM, 4 GB, sin AVX) para equipos heredados de planta.
- Investigación de métodos de grounding: como cuaderno comparativo de prompts (ChatML frente a baseline), penalizaciones de repetición y LoRA, con resultados negativos documentados.

## Benchmarks y rendimiento

El único banco evaluado es un conjunto abierto de 40 preguntas en inglés (más 10 negativas) sobre guía pública GMP.

| Configuración | Hardware | Respondidas | Página correcta | Evidencia ≥0,5 | s/pregunta |
|---|---|---|---|---|---|
| Qwen2.5-1.5B Q4_0, ChatML | L500 (i7-740QM, 8 hilos) | 39/40 | 25/40 | 33/40 | 30 |
| Qwen2.5-1.5B Q4_0, ChatML + código (chatkod) | mismo | 39/40 | 38/40 | 32/40 | 32 |
| Qwen2.5-1.5B Q4_0, prompt baseline | mismo | 32/40 | 29/40 | 29/40 | 72 |
| Qwen2.5-7B 4-bit | Kaggle T4 | 40/40 | 38/40 | 33/40 | 3 |

Recuperación (40 preguntas): hit@1 = 15, hit@5 = 30, hit@10 = 35; con consultas directas en inglés, 21/33/36. Velocidad en 1.5B Q4_0, 8 hilos: prompt 17,07 tok/s (con kernel SSE x4; build estándar 10,55 tok/s) y generación 6,7-7,1 tok/s. Rechazo correcto con respuesta ausente en el conjunto antiguo de 33 preguntas: 5/19 con 7B frente a 11/19 con 1.5B.

## Requisitos de hardware

- Inferencia principal medida en CPU Intel i7-740QM (4 núcleos/8 hilos, sin AVX) con 4 GB de RAM y disco pequeño; aprox. 0,96 GB para Q4_0.
- VRAM recomendada: no aplica, el diseño es CPU-only; en GPU, Kaggle T4 (16 GB) suficiente para 1.5B y 7B en 4-bit.
- Compatibilidad con GPU de consumo: no está documentada explícitamente, pero 0,96 GB de pesos Q4_0 y un 7B 4-bit caben en tarjetas de 8-16 GB (RTX 3070/4090) según el tamaño de ventana de contexto, no disponible.
- Despliegue: llama.cpp (build b13171 o posterior, SSE) y su servidor; el pipeline en Python usa solo la biblioteca estándar.
- Latencia: ~30 s por pregunta en L500 (1.5B Q4_0, ChatML), ~3 s en T4 para 7B; ~20 minutos los 40 ítems en local y ~2,5 minutos en T4.
- Cuantizaciones recomendadas para CPU sin AVX: Q4_0; Q4_K_M resultó ~3,5× más lenta. BitNet ternario 2B fue 1,8× más lento a igualdad de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| PharmaCodex (repositorio) | 1.5B (base Qwen2.5) | no disponible | all-rights-reserved | Publicado; 0 descargas, 0 likes |
| Qwen2.5-1.5B-Instruct GGUF | 1.5B | no disponible | Apache 2.0 (según la familia Qwen2.5) | Referencia en el repo, usado como modelo base |
| Qwen2.5-7B 4-bit | 7B | no disponible | Apache 2.0 (según la familia Qwen2.5) | Comparado en T4: 40/40, 38/40, 3 s |

No se documentan otras alternativas evaluadas (0.5B gate binario, BitNet 2B ternario) más allá de su descarte por métricas.

## Limitaciones y advertencias

- Licencia "all-rights-reserved": uso comercial prohibido salvo autorización explícita del autor.
- Solo inglés: el autor remarca que corpus, banco de 600 preguntas y evaluación están en inglés.
- No es un producto; su valor es metodológico y los resultados negativos son parte del artefacto.
- Alucinación de página: el 1.5B citó correctamente 25/40 páginas y el 7B defiende páginas erróneas con más convicción (rechazo correcto 5/19 frente a 11/19 en el conjunto antiguo).
- El ajuste fino LoRA aumentó las citas de páginas no proporcionadas (23/40 frente a 11/40), por lo que no debe desplegarse ese checkpoint en el pipeline RAG sin reevaluación.
- Alta sensibilidad al prompt: mover la instrucción al frente y el `repeat_penalty 1.1` degradaron las citas.
- Contexto y ventana de contexto no disponibles: no se puede dimensionar el truncado de pasajes sin re-medición.
- Sin datos de sesgos ni conformance regulatoria; no apto como referencia auditada en entornos GMP reales.

## Enlaces

- https://huggingface.co/acetylcoa9388/pharmacodex
