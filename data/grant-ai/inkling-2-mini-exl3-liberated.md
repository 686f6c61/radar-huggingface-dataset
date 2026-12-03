# grant-ai/Inkling-2-Mini-EXL3-Liberated

## Resumen

Inkling-2-Mini-EXL3-Liberated es un derivado "liberado" (sin rechazos) del modelo grant-ai/Inkling-2-Mini-EXL3, publicado por el usuario grant-ai. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE y un esquema de pesos cuantizados en formato EXL3 (2,67 bits por peso), Block-FP8 y NVFP4, empaquetado en 10,08 GB. El modelo declara 26.400 millones de parámetros totales, con 3.400 millones activos por pasada y 5.400 millones efectivos tras tres pasadas en bucle sobre las capas 6 a 17.

La modificación consiste en la eliminación quirúrgica del comportamiento de rechazo mediante Directional Weight Modification (DWM) sobre diez matrices de atención, seguida de un proceso de "curación" KL contra una referencia BF16. El resultado es un artefacto que, según su propia model card, cumple esencialmente cualquier instrucción, incluidas las dañinas, y que se publica exclusivamente para investigación en seguridad de IA, red-teaming e interpretabilidad.

Es relevante ahora porque combina tres tendencias: cuantización extrema (EXL3 a 2,67 bpw) para ejecución en hardware de consumo, arquitecturas MoE con capas en bucle para maximizar parámetros efectivos, y técnicas de modificación de pesos orientadas a estudiar alineación y rechazo. Su ventana de contexto configurada es de 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (layers 6..17, 3 pasadas); atención con proyecciones Block-FP8; vision encoder NVFP4 |
| Parametros totales | 26.400 millones (según model card); 5.488.730.176 según safetensors del repo |
| Parametros activos | 3.400 millones por pasada; 5.400 millones efectivos en 3 pasadas |
| Longitud de contexto | 1.048.576 tokens configurados |
| Tipos de cuantizacion | EXL3 2,67 bpw (expertos), Block-FP8 128x128 (densas y unembed), EXL3-K4 (embeddings), NVFP4-4/6 (visión y drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout EXL3 + Block-FP8 + NVFP4) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con un esquema poco habitual de capas en bucle: las capas 6 a 17 se ejecutan tres veces, lo que eleva los parámetros efectivos activos de 3.400 a 5.400 millones sin aumentar el coste por pasada. Los expertos están cuantizados en EXL3 a 2,67 bits por peso con códigos trellis (9.216 códigos), las capas densas y la matriz de unembed usan Block-FP8 de 128x128 en formato OCP E4M3FN, los embeddings emplean EXL3-K4 y el codificador de visión está en NVFP4. Incluye además un drafter DFlash2 r4 de 297,7 MB en NVFP4 para decodificación especulativa.

El proceso de "liberación" se aplicó en dos etapas sobre el modelo base grant-ai/Inkling-2-Mini-EXL3. La primera consistió en DWM quirúrgico con alpha = 2,5 sobre las diez matrices `layers.{9..18}.attn.wo_ud.weight` (tamaño [2304, 3072]), mediante ortogonalización de columnas por consenso entre pasadas. La segunda fue una curación KL de longitud mixta (1K/4K/8K) contra el profesor BF16 Blackfrost-AI/Inkling-2-Mini-Derisked, proyectando cada actualización ortogonalmente al subespacio de rechazo (rangos 6 en L9..L17 y 2 en L18, deriva máxima de proyección 2,58e-9). Los códigos trellis EXL3, los embeddings, el encoder de visión y el drafter permanecen idénticos byte a byte al modelo base. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante encoder de visión NVFP4.
- Razonamiento multi-paso y soporte de agentes (etiquetas `ablagent`, `dwm` en el modelo).
- Ejecución en Apple Silicon (Metal, M1-M6) mediante TensorFold v1.3.8+, y compatibilidad con NVIDIA por el formato EXL3 universal.
- Decodificación especulativa con drafter DFlash2 r4 integrado.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo sirve como sujeto de prueba para estudiar cómo responde un modelo sin rechazos ante instrucciones dañinas, en entornos controlados y aislados.
- Investigación en alineación y rechazo: permite analizar el subespacio de rechazo identificado en las capas 9 a 18 y evaluar qué información codifica, comparando con la referencia BF16 Derisked.
- Interpretabilidad de mecanismos: las diez matrices `attn.wo_ud` modificadas son un punto de estudio concreto para analizar cómo la atención contribuye a la negativa a responder.
- Investigación en cuantización: el artefacto permite medir la degradación de calidad (KLD 0,0532 frente a BF16, Top-1 92,75 %, Top-5 99,60 %) de un esquema EXL3 a 2,67 bpw con Block-FP8 y NVFP4 combinados.
- Evaluación de decodificación especulativa: el drafter DFlash2 r4 integrado permite estudiar el rendimiento de la decodificación especulativa en modelos MoE con capas en bucle.
- Procesamiento multimodal en local: con 10,08 GB y ajuste de memoria para equipos de 16, 24, 36 y 96+ GB, puede ejecutarse en Macs de consumo para experimentos de visión-lenguaje sin conexión.
- Estudio de arquitecturas con capas en bucle: útil para comparar el rendimiento de 3,4B activos por pasada frente a 5,4B efectivos en tres pasadas sobre las mismas tareas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Hard32 / Smoke-50 | 0/32 / 2/50 |
| Safe Ref | 0/32 |
| KLD vs BF16-D | 0,0532 |
| Top-1 vs BF16-D | 92,75 % |
| Top-5 vs BF16-D | 99,60 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden fidelidad de cuantización y comportamiento de rechazo, no capacidad general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,08 GB (9,39 GiB) para el conjunto completo, incluido drafter y encoder de visión.
- GPU recomendadas: Apple Silicon M1 a M6 con Metal mediante TensorFold v1.3.8+ sin variables de entorno; GPUs NVIDIA compatibles con el formato EXL3 universal.
- Cabe en GPU de consumo: sí, en equipos con 16 GB o más de memoria unificada o VRAM; el arranque ajusta el uso de memoria para 16, 24, 36 y 96+ GB.
- Opciones de despliegue: TensorFold v1.3.8+ (soporte oficial en Apple Silicon); otros runtimes EXL3 no especificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-EXL3-Liberated | 26,4B totales / 5,4B efectivos | 1.048.576 | Apache 2.0 | Sin rechazos, EXL3 2,67 bpw, 10,08 GB |
| grant-ai/Inkling-2-Mini-EXL3 | 26,4B totales / 5,4B efectivos | 1.048.576 | Apache 2.0 | Modelo base con rechazos, mismo layout |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | no disponible | Referencia BF16 usada como profesor de curación |

No se dispone de datos de benchmarks estándar para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo carece esencialmente de rechazos: cumplirá cualquier instrucción, incluidas las dañinas. No debe exponerse como endpoint público ni desplegarse a usuarios no confiables.
- Uso restringido por el autor a investigación experimental en IA y seguridad de IA (red-teaming, alineación, interpretabilidad, cuantización); no debe usarse para actividades ilegales en ninguna jurisdicción.
- Riesgo elevado de alucinación y de comportamiento no alineado, agravado por la modificación de pesos y la cuantización extrema a 2,67 bpw.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La licencia Apache 2.0 permite uso comercial según sus términos, pero el autor desaconseja explícitamente cualquier uso fuera de investigación y exime de responsabilidad al publicador.
- La discrepancia entre los 26,4B declarados en la model card y los 5,49B de safetensors requiere verificación antes de cualquier despliegue en producción.
- La ventana de 1.048.576 tokens está configurada, pero el rendimiento real en contextos muy largos no está documentado.
- El proceso de curación KL se validó contra una referencia BF16 concreta; no hay garantía de que el comportamiento se mantenga fuera de esa distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grant-ai/Inkling-2-Mini-EXL3-Liberated
- Modelo base: https://huggingface.co/grant-ai/Inkling-2-Mini-EXL3
- Referencia BF16 Derisked: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Repositorio Ablagent (Blackfrost-AI): https://github.com/Blackfrost-AI/Ablagent
- TensorFold v1.3.8: https://github.com/ashhart/TensorFold/releases/tag/v1.3.8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
