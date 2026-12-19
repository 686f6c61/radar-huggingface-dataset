# marinarosa/pasqualina-b2-230m

## Resumen

Pasqualina B2 230M es un modelo de corrección gramatical y de estilo del inglés americano desarrollado por marinarosa, afinado a partir de `LiquidAI/LFM2.5-230M`. Su tarea es reescribir texto de hablantes no nativos hacia un inglés americano natural aplicando el mínimo número de cambios posible; si la entrada ya es natural, devuelve la frase literal. Está orientado específicamente a calcos portugués-inglés y errores de aprendices lusófonos, un nicho poco cubierto por los correctores generalistas.

El modelo tiene 229.693.184 parámetros (unos 439 MB en BF16) y se distribuye como fine-tune completo con DPO sobre política propia más SFT. Frente a la versión de referencia de 4B del mismo proyecto, es 17 veces más pequeño, 10,4 veces más rápido en latencia P50 y 6,8 veces más barato de servir en una NVIDIA L4, con una pérdida de calidad acotada (52,36 frente a 57,83 en CoNLL-14 F0.5). Es relevante ahora porque demuestra que un modelo de 230M con un pipeline de minería on-policy de falsos positivos puede igualar en la práctica a modelos mucho mayores en una tarea de edición restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, familia LiquidAI LFM2.5); detalles internos no disponibles |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF F16, Q8_0, Q4_K_M; ONNX fp16, q8, q4, q4f32 |
| Idiomas soportados | en, pt |
| Licencia | research-only (pesos); modelo base bajo LFM Open License v1.0 |
| Formato de pesos | safetensors (transformers >= 5.0); exportaciones GGUF y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-230M`, un transformer de la familia LFM2 de LiquidAI, y se afina con ajuste completo en dos fases. La Fase A (Track A) es un SFT sobre 32.000 pares de edición, con un 25% de pares de identidad (texto limpio que debe devolverse sin cambios), learning rate 5e-5, 2 épocas, precisión BF16 y pérdida calculada solo sobre la completion. La Fase B (Track B2) añade DPO on-policy con `loss_type=[sigmoid, sft]`, pesos de pérdida `[1.0, 0.5]`, `beta=0.2`, learning rate 2e-6, 1 época y `precompute_ref_log_probs=True`.

La innovación principal está en la minería on-policy: se ejecutó el modelo de la Fase A en modo greedy sobre pools de entrenamiento (sin fuga respecto a los conjuntos de evaluación) para extraer sus propios falsos positivos, sobre-ediciones y ediciones erróneas, y esos casos se usaron como pares negativos en el DPO. El resultado es una reducción de la tasa de falsos positivos en texto limpio del 6,50% al 4,83% y de la tasa de falsos positivos con cero ediciones en LOCNESS del 16,84% al 13,26%. Los datos de entrenamiento incluyen W&I+LOCNESS y FCE, ambos con licencias de investigación no comercial.

## Capacidades

- Corrección gramatical y de estilo del inglés americano con edición mínima: reescribe solo lo necesario y preserva el resto del texto.
- Detección y corrección de calcos portugués-inglés (PT-EN calques), con F0.5 de 89,34 en el conjunto de evaluación.
- Identidad en texto limpio: devuelve la frase verbatim cuando no detecta errores (tasa de falsos positivos del 4,83% sobre 1.200 frases).
- Generación de texto conversacional en inglés y portugués mediante chat template con mensaje de sistema.
- Modo de edición guiado por instrucciones en el mensaje de sistema (se puede adaptar el criterio de edición).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión de textos de estudiantes lusófonos de inglés: el modelo corrige calcos y errores gramaticales típicos de aprendices de portugués con edición mínima, lo que permite mostrar al alumno exactamente qué cambió y por qué, con una distancia media de edición de 1,42 frente a 1,36 del gold.
- Preprocesado de contenidos generados por usuarios no nativos: en foros, comentarios o tickets de soporte en inglés escrito por hablantes de portugués, normaliza la frase antes de indexarla o mostrarla, con un coste de servicio 6,8 veces menor que el modelo de 4B en una L4.
- Filtro de calidad en pipelines de datos: al tener una tasa de falsos positivos baja (4,83% en texto limpio), puede usarse para marcar frases sospechosas de error gramatical en corpus antes de un revisor humano.
- Asistente de escritura integrado en IDE o editor de documentos: con 230M parámetros y latencia P50 de 83,3 ms en L4, es viable corregir frases de forma interactiva mientras el usuario escribe.
- Servicio de bajo coste en producción: el throughput agregado de 30.568 tokens/s en L4 con vLLM permite atender volúmenes altos de peticiones cortas de corrección sin escalar a GPUs mayores.
- Evaluación de modelos de corrección gramatical: sirve como baseline reproducible en investigación sobre GEC (CoNLL-14, W&I, FCE) y sobre calcos PT-EN, con métricas publicadas e intervalos de confianza.
- Localización de documentación técnica escrita por equipos lusófonos: corrige el inglés antes de publicar guías o README, siempre con revisión humana previa por tratarse de un modelo de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre slices compatibles con inglés americano, medidos en NVIDIA L4 con vLLM 0.35.0:

| Modelo | Params | CoNLL-14 F0.5 (P / R) | W&I F0.5 | FCE PT-L1 F0.5 | PT-EN calque F0.5 | Clean FPR | LOCNESS 0-edit FPR | P50 / P95 (L4) | Batched tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Zero-shot LFM2.5-230M | 230M | 29,54 (43,9 / 12,8) | 20,15 | 20,31 | 36,59 | 6,67% | 19,58% | 79,1 / 132,4 ms | 40.801 |
| Track A: 230M SFT (lr=5e-5) | 230M | 51,17 (59,2 / 33,2) | 42,30 | 48,46 | 86,03 | 6,50% | 16,84% | 83,5 / 136,6 ms | 31.601 |
| Track B2: 230M on-policy DPO+SFT | 230M | 52,36 (64,1 / 30,2) | 42,48 | 48,71 | 89,34 | 4,83% | 13,26% | 83,3 / 136,7 ms | 30.568 |
| Track B2: 4B reference | 4B | 57,83 (63,6 / 42,5) | 51,71 | 57,24 | 91,78 | 3,58% | 14,11% | 869,5 / 1.502,9 ms | 4.520 |

Datos adicionales: IC 95% de PT-EN calque `[85,53, 93,21]`; distancia media de edición 1,42 frente a 1,36 del gold. IC 95% de CoNLL-14 `[49,19, 55,42]`; contradicción NLI >0,5 del 0,53%. Clean FPR sobre 1.200 frases: 58/1.200 (4,83%, Wilson CI `[3,76%, 6,20%]`); contradicción NLI >0,5 del 0,08%. Puntuaciones sin filtrar: CoNLL-14 52,14, W&I 42,38, FCE PT-L1 48,27.

## Requisitos de hardware

- VRAM estimada: ~0,5 GB en BF16 (pesos de 439 MB más overhead de activaciones y caché KV); en Q4_K_M por debajo de 200 MB de pesos.
- GPU recomendadas: NVIDIA L4 (referencia de las mediciones), A100, H100 para despliegues de alto throughput; también cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más; también en CPU con cuantización GGUF.
- Opciones de despliegue: transformers >= 5.0, vLLM (usado en los benchmarks), llama.cpp y Ollama mediante los GGUF, onnxruntime-genai mediante los ONNX.
- Latencia y throughput: P50 de 83,3 ms y P95 de 136,7 ms en L4 con vLLM; 30.568 tokens/s en batch. En el modelo de 4B de referencia la latencia P50 sube a 869,5 ms y el throughput baja a 4.520 tokens/s.
- Decodificación obligatoria: `do_sample=False` y `repetition_penalty=1.0`; penalizaciones superiores (como el 1.05 por defecto de LFM2.5) incrementan las ediciones no deseadas sobre texto limpio.

## Comparativa con modelos similares

| Modelo | Params | Contexto | CoNLL-14 F0.5 | PT-EN calque F0.5 | Clean FPR | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Pasqualina B2 230M | 230M | no disponible | 52,36 | 89,34 | 4,83% | research-only | Hugging Face (safetensors, GGUF, ONNX) |
| Pasqualina B2 4B | 4B | no disponible | 57,83 | 91,78 | 3,58% | research-only | Hugging Face |
| Zero-shot LFM2.5-230M | 230M | no disponible | 29,54 | 36,59 | 6,67% | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de otros correctores gramaticales comparables en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son research-only: los datos de entrenamiento incluyen W&I+LOCNESS y FCE, con licencias de investigación no comercial. No se permite uso comercial del modelo afinado.
- El modelo base `LiquidAI/LFM2.5-230M` usa la LFM Open License v1.0, gratuita para investigación y para entidades comerciales con ingresos anuales inferiores a 10 millones de dólares; esa restricción aplica al modelo base.
- Riesgo de ediciones no deseadas: tasa de falsos positivos del 4,83% en texto limpio y del 13,26% en LOCNESS con cero ediciones; obliga a revisión humana en producción.
- No aplicar ediciones automáticamente a textos legales, médicos, financieros, de cumplimiento, código, URLs ni escritura creativa deliberada sin revisión humana.
- La decodificación debe ser determinista con `repetition_penalty=1.0`; valores superiores degradan la fidelidad al texto original.
- Cobertura lingüística limitada a inglés y portugués; no se documenta comportamiento en otros idiomas.
- Longitud de contexto no especificada en la información disponible; conviene validar el comportamiento en entradas largas antes de usarlo en producción.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre corpus de aprendices (W&I+LOCNESS, FCE) puede reproducir preferencias de estilo de esos conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportaciones GGUF: https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Exportaciones ONNX: https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Referencia de 4B: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Código, informes y métricas: https://github.com/amphetamarina/pasqualina-b2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
