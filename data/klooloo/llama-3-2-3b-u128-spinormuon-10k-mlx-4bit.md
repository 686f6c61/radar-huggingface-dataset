# klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit

## Resumen

Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit es una conversión cuantizada a 4 bits para Apple Silicon (formato MLX) del modelo klooloo/Llama-3.2-3B-U128-SpinorMuon-10k, un fine-tuning de Llama-3.2-3B-Instruct mediante una técnica propia de adaptación denominada U(128) Spinor-Muon. El autor, klooloo, aplica proyecciones ortogonales en el grupo unitario U(128) que se pliegan de forma exacta en los pesos base (W_merged = W_0 @ U), por lo que el modelo final no añade latencia ni parámetros extra en inferencia.

El ajuste se realizó durante 10.000 pasos sobre un corpus de código Python (160.000 ejemplos barajados, sin datos de replay general). El objetivo declarado es mejorar la capacidad de generación de código Python de un modelo de 3B de parámetros manteniendo, o mejorando ligeramente, el rendimiento en tareas generales de razonamiento y conocimiento. El modelo resultante ocupa 1,7 GB en disco con 4.501 bits por peso (group_size=64) y está pensado para ejecutarse en Macs con Apple Silicon de 8 GB o más de memoria unificada mediante mlx-lm.

Es relevante ahora porque demuestra que técnicas de adaptación ortogonal de bajo coste computacional pueden producir mejoras medibles en benchmarks de código (MBPP) con un impacto mínimo en benchmarks generales, y porque la conversión a MLX 4 bits permite desplegar un modelo con capacidad de código en hardware de consumo (Mac M1 de 8 GB). El modelo se distribuye bajo la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, fine-tuning con proyecciones ortogonales U(128) plegadas en los pesos) |
| Parametros totales | ~3.000 millones (base Llama-3.2-3B-Instruct; recuento exacto no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit MLX (4.501 bits/peso, group_size=64) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct (transformer denso) y se adapta con el método U(128) Spinor-Muon, una variante de PEFT ortogonal. En lugar de actualizar directamente las matrices de pesos, se aprenden matrices unitarias en U(128) que actúan como transformaciones ortogonales sobre 36 de las 36 proyecciones del modelo. Estas transformaciones se pliegan posteriormente en los pesos base mediante la expresión W_merged = W_0 @ U, de modo que el modelo mergeado tiene exactamente el mismo coste de inferencia que el original. El autor reporta una diferencia máxima de 2.72e-05 en FP32 y un error de isometría de Frobenius de 2.43e-07 tras el plegado.

El entrenamiento consistió en 10.000 pasos sobre 160.000 ejemplos de código Python barajados, sin datos de replay general, en precisión BF16. El optimizador Muon mantiene un estado en un único buffer FP16 de 54 MB (4 veces menor que OFTv2 o LoRA-Iso), con 7,08M de grados de libertad intrínsecos y una deriva de unitariedad de 1.90e-6. La eficiencia de entrenamiento reportada es de 11.482 tok/s efectivos (16.816 con padding), aproximadamente el 94% de un LoRA+AdamW fusionado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con estilo conversacional (chat template de Llama-3.2-Instruct).
- Generación de código Python: el fine-tuning específico sobre corpus Python mejora la tasa de acierto en MBPP y reduce errores de sintaxis.
- Razonamiento de propósito general y conocimiento enciclopédico (evaluado en MMLU y ARC-Challenge).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada de Llama-3.2-3B-Instruct).
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking en la información proporcionada.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar funciones Python y resolver problemas algorítmicos directamente en un Mac de 8 GB ocupando ~2 GB de RAM unificada, lo que permite tener el modelo residente junto al IDE sin necesitar GPU dedicada.
- Autocompletado y generación de funciones en editor: con 4 bits y ~28 tok/s en un M1, la latencia (~35 ms/token) es suficiente para sugerencias de código en tiempo casi interactivo en un flujo de edición.
- Prototipado rápido de scripts Python: el fine-tuning sobre 160.000 ejemplos Python reduce los errores de sintaxis (0 frente a 11 en la comparativa proporcionada), útil para generar scripts de análisis de datos o utilidades de línea de comandos.
- Educación y aprendizaje de algoritmos: su mejora en MBPP y en la generación de funciones como la longitud de la subsecuencia creciente más larga lo hace adecuado para entornos de práctica de programación con explicaciones y ejemplos.
- Investigación en técnicas de PEFT: el modelo sirve como referencia reproducible (código en GitLab, 53/53 tests) para comparar métodos ortogonales de adaptación frente a LoRA u OFTv2.
- Evaluaciones comparativas en hardware de consumo: permite medir el impacto del fine-tuning en benchmarks de código y conocimiento en un entorno Apple Silicon, algo poco frecuente en modelos de 3B.
- Chat de propósito general en inglés: hereda las capacidades conversacionales y de razonamiento de Llama-3.2-3B-Instruct, con ARC-Challenge y MMLU prácticamente sin degradación respecto al base.

## Benchmarks y rendimiento

Resultados en 4-bit MLX sobre un Mac M1 de 8 GB, comparados con Llama-3.2-3B-Instruct cuantizado con la misma receta (q-bits 4, group-size 64):

| Metrica (4-bit MLX, M1 8 GB) | Base Llama-3.2-3B | U(128) 10K | Delta |
|---|---:|---:|---:|
| MBPP pass@1 (n=60 tests unitarios) | 18,33% (11/60) | 38,33% (23/60) | +20,0 pts (McNemar p=0,00049) |
| MBPP SyntaxError / PPL canónica | 11 / 4,13 | 0 / 2,33 | -11 errores, -43,6% PPL |
| ARC-Challenge (n=200) Acc / NLL | 69,5% / 0,7577 | 70,5% / 0,7415 | +1,0 pt (p=0,804), -0,0162 NLL |
| MMLU (n=200) NLL / Acc | 1,0657 / 58,5% | 1,0273 / 55,5% | -0,0384 NLL, dif. discreta NS (p=0,307) |
| Throughput decode / RAM pico Metal | 28,35 tok/s / 1,866 GB | 28,03 tok/s / 1,866 GB | 0 GB RAM, throughput similar |

Resultados en BF16 (estudio de 10 modelos con el modelo árabe):

| Metrica (BF16) | Base | U(128) 10K | Notas |
|---|---:|---:|---|
| MBPP pass@1 completo (500 tareas) | 30,6% | 43,2% (217/500) | McNemar p=1,72e-10, #1 de 8 modelos |
| MMLU oficial Hendrycks (14.042 preguntas) | 61,35% | 61,05% | Diferencia no significativa (p=0,142); NLL 0,9605, mejor del estudio |
| MMLU STEM (3.018 preguntas) NLL | 1,1063 | 1,0988 | Mejora; unico método que mejora STEM y ARC-C a la vez |
| ARC-C (1.000 preguntas) NLL | 0,6420 | 0,6355 | Mejora |

Desglose MMLU 200 preguntas (4 buckets, diferencias discretas NS en n=43-66): STEM 44,19% → 53,49% (p=0,219); Humanities 57,58% → 48,48% (p=0,109); Social Sciences 70,45% → 68,18% (p=1,000); Other 61,70% → 55,32% (p=0,250).

## Requisitos de hardware

- VRAM/RAM estimada: 1,7 GB de pesos en 4-bit; el autor indica ~2,0 GB de memoria unificada en uso real y 1,866 GB de pico reportado en Metal.
- Hardware objetivo: Apple Silicon de 8 GB o más (M1, M2, M3, M4).
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon de 8 GB o más; no está preparado para GPU NVIDIA/AMD en este formato (es MLX).
- Opciones de despliegue: mlx-lm (generación por línea de comandos y API Python); el modelo base en BF16 está disponible en formato estándar para otros frameworks, pero esta versión concreta es MLX 4-bit.
- Throughput estimado: ~28 tok/s en un M1 de 8 GB (35,68 ms por token y 35,28 ms por token respectivamente, base vs. adaptado); el coste de inferencia es equivalente al del base.
- Latencia del prefill y memoria en otras configuraciones: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP pass@1 | Licencia | Formato |
|---|---|---|---:|---|---|
| Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit | ~3B | No disponible | 38,33% (n=60, 4-bit) / 43,2% (BF16, 500 tareas) | Llama 3.2 Community | MLX 4-bit |
| Llama-3.2-3B-Instruct (base) | ~3B | No disponible | 18,33% (n=60) / 30,6% (BF16, 500 tareas) | Llama 3.2 Community | safetensors, MLX |
| LoRA-Iso + Muon (mismo estudio) | ~3B | No disponible | Inferior a U(128) en MBPP; MMLU 60,68% vs 61,05% | No disponible | No aplica |
| OFTv2 (mismo estudio) | ~3B | No disponible | Peor NLL en MMLU (z=-19,75 vs U(128)) | No disponible | No aplica |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de código Python (160.000 ejemplos, 0% replay general): los beneficios se concentran en tareas de código y el MMLU discreto incluso empeora ligeramente (58,5% → 55,5% en n=200; plano en 14K), por lo que puede degradar tareas fuera del dominio Python.
- Solo inglés declarado; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente a los modelos Llama-3.2-3B, especialmente en conocimiento factual y conversación abierta.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible; no asumir estas capacidades.
- La licencia Llama 3.2 Community License impone restricciones de uso (incluida la política de uso aceptable de Meta y obligaciones de atribución); revisar antes de uso comercial.
- El modelo es una conversión MLX 4-bit: la cuantización introduce pérdida de precisión frente al BF16, aunque el autor reporta un rendimiento muy cercano en benchmarks y throughput idéntico.
- Métricas con tamaños de muestra pequeños (n=60, n=200) en la comparativa 4-bit: interpretar con cautela; los propios resultados discrepan según el conjunto de evaluación.
- El repo ocupa 1,8 GB y el autor indica que el recuento de parámetros no está verificado; los 3B provienen del modelo base declarado.
- Requiere hardware Apple Silicon para ejecutar esta versión concreta (formato MLX); otros entornos necesitarían el modelo base en safetensors o una reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k-MLX-4bit
- Modelo base BF16 mergeado: https://huggingface.co/klooloo/Llama-3.2-3B-U128-SpinorMuon-10k
- Whitepaper completo (15 páginas PDF): U128_Spinor_Muon_Whitepaper.pdf (enlazado desde la model card del repo)
- Executive summary (5 páginas PDF): U128_Spinor_Muon_Twitter_Edition.pdf (enlazado desde la model card)
- Código, tests (53/53) y JSONs en GitLab (Apache-2.0): https://gitlab.com/klooloo-group/spinor-muon
- Contacto: kloolooML@pm.me
