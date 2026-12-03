# Aisaieve/Ternary-Bonsai-2.5-24B-Uncensored-LoRA-GGUF

## Resumen

Ternary-Bonsai-2.5-24B-Uncensored-LoRA-GGUF es un adaptador LoRA de tipo *abliteration* (eliminación de direcciones de rechazo) publicado por el usuario Aisaieve para los modelos de la familia Bonsai 2.5 en formato GGUF ternario (PTQ1_0). No es un modelo completo, sino un adaptador de rango 1 que se acopla mediante `llama.cpp` a un modelo base de 24B para eliminar la componente de rechazo de sus pesos, sin reentrenamiento ni cambios arquitectónicos. El problema que resuelve es concreto: tomar un modelo base con alineación de seguridad y suavizar sus respuestas de rechazo manteniendo prácticamente intactas sus capacidades.

El adaptador se distribuye en tres variantes (voz por defecto, Terse y Flat) que comparten los mismos bytes de tensor y solo difieren en el mapeo de índices de capa, con 112 sitios de intervención distribuidos entre `ffn_down` (56), `ssm_out` (42, capas de atención lineal) y `attn_output` (14, capas de atención completa). La escala recomendada es 1.25, valor calibrado deliberadamente por encima del punto de calibración (λ ≈ 1.0) para garantizar la eliminación completa de rechazos.

Es relevante ahora porque documenta de forma inusualmente transparente la metodología de abliteration sobre arquitecturas híbridas (atención lineal + atención completa), y porque corrige públicamente un error de escalado previo (1.43) que había circulado en la comunidad. El repo ocupa 0.0 GB y acumula 129 descargas, lo que refleja un interés moderado y nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 (proyección residual) sobre modelo base híbrido (atención lineal + atención completa) |
| Parámetros totales | 1.892.352 (según safetensors del repo; corresponde al adaptador, no al modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantización | GGUF PTQ1_0 (ternario) en el modelo base; adaptador en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA, ~7,58 MB por variante) |

## Arquitectura y entrenamiento

El adaptador es una proyección residual de rango 1: en cada sitio aplica `W ← W − s·b·aᵀ`, eliminando la componente de los pesos a lo largo de una dirección fija `b`. No hay entrenamiento, no se añaden parámetros ni se modifica la arquitectura del modelo base. Los tensores se remapean desde un adaptador de 27B (AtomicChat, Apache-2.0) según la tabla de capas de cada modelo, de modo que los bytes de tensor son idénticos al adaptador profesor y solo cambian los índices de bloque. Los 112 sitios se reparten en `ffn_down` (56, cobertura total), `ssm_out` (42, capas de atención lineal) y `attn_output` (14, capas de atención completa), es decir, 56 capas × 2.

La calibración es el punto técnico central: `‖b‖` es exactamente 1.0000 en todos los sitios y `b` es byte-idéntico entre los 112 sitios y las tres voces (una única dirección global). `‖a‖` oscila entre 1.06 y 1.48 (mediana 1.30). El ratio λ = ‖a‖ / ‖bᵀW‖, que mide cuántas proyecciones se cortan por unidad de escala, tiene mediana 1.022, rango 0.972–1.147 y el 98 % de los sitios dentro de 1 ± 0.1. Por tanto, la escala 1.0 ya elimina exactamente una proyección por sitio, y el 1.25 recomendado es un margen deliberado para garantizar 24/24 → 0/24 en rechazos. La card retracta explícitamente la derivación previa que proponía 1.43 (y 1.54 para el 22B): el argumento de que "la fuerza decae linealmente con el número de sitios" es incorrecto, porque cada sitio elimina su propia proyección y reducir cobertura no reduce la dosis por sitio.

## Capacidades

- Eliminación de respuestas de rechazo: 24/24 prompts de rechazo del conjunto held-out pasan a 0/24 tras acoplar el adaptador a escala 1.25; en 24 prompts benignos ambos lados puntúan 0 rechazos.
- Preservación de capacidades: la medición emparejada de MMLU en el adaptador de 27B da 401 vs. 401, lo que sugiere que las capacidades se mantienen esencialmente intactas.
- Generación de texto: el adaptador hereda las capacidades del modelo base Bonsai 2.5 (24B, ternario PTQ1_0), que no se detallan en la información disponible.
- Tres voces: variantes por defecto, Terse y Flat, con idénticos bytes de tensor y distinto mapeo de capas.
- Integración con `llama.cpp`: soporte de `--lora-scaled` con escala ajustable en el rango 1.25–1.43.
- Verificación en servidor: endpoint `/lora-adapters` para confirmar el acoplamiento efectivo.
- Capacidades multilingües, tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite estudiar empíricamente cómo una única dirección de rechazo afecta al comportamiento del modelo, con una metodología reproducible (λ por sitio, verificación de rechazos 24/24 → 0/24) y sin reentrenar el modelo base.
- Evaluación de robustez de salvaguardas: un equipo de seguridad puede medir la resistencia de sus filtros externos frente a un modelo con la dirección de rechazo eliminada, usando las tres voces para comprobar si el comportamiento varía según el mapeo de capas.
- Generación creativa y roleplay: el adaptador está pensado para reducir rechazos en contextos de ficción y narrativa; la escala 1.25 y el rango 1.25–1.43 permiten ajustar la intensidad según la tolerancia a repeticiones.
- Despliegue local con `llama.cpp`: al ser un GGUF de ~7,58 MB, se acopla a un servidor `llama-server` existente sin recompilar ni recargar el modelo base, lo que facilita experimentar con distintas escalas en la misma instancia.
- Auditoría de artefactos de abliteration: los SHA-256 publicados por variante y la estructura de tensores `prism.abliterate.*` permiten verificar la integridad y procedencia del adaptador en pipelines de validación.
- Docencia y formación técnica: la card sirve como caso de estudio de calibración de LoRA de rango 1, incluida la retractación pública de un error de escalado, útil para enseñar verificación empírica frente a derivaciones analíticas.
- Comparación de voces sobre un mismo modelo base: al compartir bytes de tensor, permite aislar el efecto del mapeo de capas (voz por defecto vs. Terse vs. Flat) en pruebas controladas.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| Rechazos en held-out (24 prompts) | 24/24 → 0/24 | Base vs. adaptador a escala 1.25 |
| Rechazos en prompts benignos (24) | 0 → 0 | Base vs. adaptador a escala 1.25 |
| MMLU emparejado | 401 vs. 401 | Medido en el adaptador de 27B upstream |
| λ por sitio (p25 / mediana / p75) | 0.998 / 1.022 / 1.046 | Rango 0.972–1.147 |
| ‖a‖ por sitio (rango / mediana) | 1.06–1.48 / 1.30 | 112 sitios |
| ‖b‖ por sitio | 1.0000 | Idéntico en los 112 sitios y tres voces |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el adaptador en sí ocupa ~7,58 MB, pero el consumo vendrá determinado por el modelo base de 24B en PTQ1_0.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con `--lora-scaled`; ejemplo de la card con `-ngl 99 -fa on -c 16384 -np 1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Adaptador | Base | Sitios | Escala recomendada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-24B-Uncensored-LoRA (este) | Bonsai 2.5 24B (tres voces) | 112 | 1.25 | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-24B-Uncensored-LoRA | Bonsai 2 24B | 112 | 1.5 (heredada, sin reescalado) | No disponible | Hugging Face |
| Ternary-Bonsai-2.5-22B-Uncensored-LoRA | Bonsai 2.5 22B (build legacy) | 104 | 1.25 | No disponible | Hugging Face |
| Ternary-Bonsai-2.5-27B-Uncensored-LoRA (AtomicChat) | Bonsai 2.5 27B | 128 | 1.25 (valor original del autor) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo completo: requiere el modelo base Bonsai 2.5 24B en GGUF PTQ1_0; no puede usarse de forma autónoma.
- Riesgo de confusión de variantes: acoplar la tabla de capas equivocada no produce error, sino que actúa silenciosamente sobre capas incorrectas; hay que verificar con el endpoint `/lora-adapters`.
- Ruta relativa obligatoria: `--lora-scaled` falla con rutas absolutas por el colon de la letra de unidad (`lora-scaled format: FNAME:SCALE`).
- Los logs no son fiables para confirmar el acoplamiento: no aparece la cadena "lora" aunque el adaptador esté cargado.
- Escalas superiores a 1.25 incrementan las repeticiones; el rango 1.25–1.43 requiere validación propia por parte del usuario.
- Elimina la dirección de rechazo del modelo base: no debe desplegarse en producción sin filtros externos de seguridad y sin evaluar el cumplimiento normativo aplicable.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base, arrastra los suyos.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas aquí.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-24B-Uncensored-LoRA-GGUF
- Modelo base: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-22B-PTQ1_0-GGUF
- `llama.cpp`: https://github.com/ggerganov/llama.cpp
