# Akahsizrr/voltron-1.3-mini

## Resumen

Voltron-1.3 Mini es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario Akahsizrr, orientado a razonamiento, matematicas de competicion, programacion competitiva, ciencia de nivel graduado y seguimiento de instrucciones verificables. Se presenta como una actualizacion directa de Voltron-1.2 Mini, del mismo autor, con mejoras declaradas en todos los benchmarks evaluados.

El modelo conserva la arquitectura original `Lfm3ForCausalLM` de Liquid AI, una arquitectura hibrida de 24 capas que combina capas convolucionales, de atencion deslizante y de atencion completa. Con 1.990.945.536 parametros totales segun los pesos en safetensors (el autor declara 1,73B activos y aproximadamente 3,98 GB en BF16), esta pensado para ejecutarse en GPUs de consumo.

Su relevancia actual radica en que ofrece un checkpoint autonomo (sin modulos externos ni hooks personalizados) compatible de forma nativa con vLLM y Transformers, con una ventana de contexto declarada de 262.144 tokens y soporte de etiquetas think para razonamiento explicito. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia es la LFM Open License heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (hibrida: 24 capas, 13 conv, 5 sliding_attention, 6 full_attention) |
| Parametros totales | 1.990.945.536 (pesos safetensors); el autor declara 1,73B activos |
| Parametros activos | 1,73B (no es MoE; el termino "activos" lo usa el autor para los pesos efectivos) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (el autor solo documenta BF16) |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License, heredada de LiquidAI/LFM3-1.7B) |
| Formato de pesos | safetensors (BF16, aproximadamente 3,98 GB) |

Otros datos tecnicos declarados: `d_model = 2.048`, FFN SwiGLU con `d_ff = 7.680`, 16 cabezas de consulta y 4 de clave/valor con `head_dim = 128`, vocabulario de 128.000 tokens compartido con el tokenizer de LFM3, y `tie_word_embeddings=false`.

## Arquitectura y entrenamiento

La arquitectura es la `Lfm3ForCausalLM` de Liquid AI, un diseno hibrido de 24 capas que reparte el computo entre 13 capas convolucionales, 5 capas de atencion deslizante y 6 capas de atencion completa. Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo capacidad de modelado global. El modelo usa SwiGLU en la FFN y un vocabulario de 128.000 tokens con etiquetas nativas de razonamiento (etiquetas think).

El linaje declarado es LiquidAI/LFM3-1.7B, seguido de las iteraciones voltron-1-mini, voltron-1.1-mini y voltron-1.2-mini, hasta llegar a esta version 1.3. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documenta ninguna innovacion de decodificacion especulativa ni de atencion lineal mas alla de la propia arquitectura hibrida del modelo base. El autor si indica que, a diferencia de Voltron-1.2 Mini, esta version es un checkpoint completamente autonomo que no requiere tablas de memoria externas ni scripts de carga personalizados.

## Capacidades

- Generacion de texto y razonamiento explicito con etiquetas think y un presupuesto de salida configurable (las evaluaciones usan 16K tokens de presupuesto).
- Razonamiento matematico de competicion: resolucion de problemas de tipo AIME y MATH.
- Programacion y codigo competitivo: generacion de funciones y resolucion de problemas de LiveCodeBench.
- Ciencia de nivel graduado: preguntas de nivel doctorado en GPQA Diamond.
- Seguimiento de instrucciones verificables: cumplimiento de restricciones formateadas evaluadas con los 25 checkers oficiales de IFEval.
- Conversacion multi-turno: la model card incluye ejemplos con formato de mensajes `role`/`content`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no documenta idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo obtiene un 94,40% en MATH-500 y un 57,50% en AIME 2026 con 16K de presupuesto de razonamiento, por lo que es adecuado para tutoria matematica avanzada o generacion de soluciones paso a paso con verificacion.
- Generacion de codigo en entornos de evaluacion: con un 95,12% de pass@1 en HumanEval, puede usarse para autocompletar funciones, generar tests unitarios o resolver katas en pipelines de integracion continua.
- Programacion competitiva y entrenamiento de modelos de codigo: su 38,97% de pass@1 en LiveCodeBench test6 lo hace util para generar soluciones candidatas en problemas de dificultad real y para destilacion de datos de codigo.
- Asistencia en investigacion cientifica: con un 62,12% en GPQA Diamond, puede emplearse como asistente para preguntas de fisica, quimica y biologia de nivel graduado, siempre con supervision humana.
- Validacion de instrucciones y formateo estricto: su 92,75% en IFEval strict permite usarlo en tareas donde la salida debe respetar restricciones exactas (JSON, longitud, palabras prohibidas, formato de citas).
- Despliegue local en GPU de consumo: al ocupar aproximadamente 4 GB en BF16, cabe en GPUs como la RTX 4090 o la RTX 3090 y puede servirse con vLLM o Transformers para prototipos y entornos de desarrollo sin infraestructura dedicada.
- Razonamiento con contexto largo: la ventana declarada de 262.144 tokens permite procesar documentos extensos, aunque el autor recomienda servir con `--max-model-len 16384` en vLLM, lo que sugiere que el rendimiento practico se evalua a 16K.

## Benchmarks y rendimiento

Resultados declarados por el autor, en BF16, con razonamiento activado y presupuesto de salida de 16K tokens:

| Benchmark | LFM3-1.7B (base) | Voltron-1.2 Mini | Voltron-1.3 Mini | Delta vs 1.2 |
|---|---|---|---|---|
| LiveCodeBench test6 pass@1 | 20,11% | 36,46% | 38,97% | +2,51 pp |
| LiveCodeBench test6 pass@5 | 25,71% | 44,00% | 48,00% (84/175) | +4,00 pp |
| HumanEval pass@1 | 64,02% | 93,29% | 95,12% (156/164) | +1,83 pp |
| MATH-500 accuracy | no disponible | 89,80% | 94,40% (472/500) | +4,60 pp |
| AIME 2026 accuracy (16K) | 40,80% | 56,67% | 57,50% | +0,83 pp |
| AIME 2026 pass@any (4 muestras) | 50,00% | 76,67% | 80,00% (24/30) | +3,33 pp |
| GPQA Diamond | 42,93% | 56,06% | 62,12% (123/198) | +6,06 pp |
| IFEval strict pass@1 | 72,46% | 88,39% | 92,75% | +4,36 pp |
| IFEval strict pass@5 | no disponible | 95,75% | 97,78% | +2,03 pp |
| IFEval loose pass@1 | 77,82% | 89,87% | 94,68% | +4,81 pp |
| IFEval loose pass@5 | no disponible | 96,86% | 99,08% | +2,22 pp |

Nota del autor: las cifras de AIME 2026 corresponden a un barrido de muestreo recomendado; con `temperature=0.6` por defecto el modelo obtiene 56,67% de accuracy y 73,33% de pass@any (22/30). No se han publicado resultados independientes que verifiquen estas cifras.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,0 GB para los pesos, mas memoria para el contexto y el estado de inferencia; con 16K de contexto conviene reservar 8-12 GB en funcion del backend.
- Cuantizaciones: el autor solo documenta BF16; no se publican versiones GGUF, AWQ ni GPTQ, por lo que el uso en VRAM reducida requeriria conversion manual.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 o superiores para BF16; A100 o H100 para servicio concurrente con vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 para contextos moderados.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--trust-remote-code` y `--max-model-len 16384`) y Transformers (requiere `transformers >= 5.0` y `torch >= 2.5.0`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voltron-1.3 Mini | 1,99B (1,73B declarados activos) | 262.144 | 95,12% | 94,40% | LFM Open License | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | 64,02% | no disponible | LFM Open License | Hugging Face |
| Voltron-1.2 Mini | no disponible | no disponible | 93,29% | 89,80% | other | Hugging Face |

La comparativa con modelos de otros desarrolladores del mismo tamano no esta disponible en la informacion proporcionada. Los datos de la tabla proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de LFM3-1.7B, puede heredar los sesgos del modelo base y de sus datos de ajuste.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; los benchmarks de razonamiento no garantizan correccion factual en dominios abiertos.
- Limitaciones de contexto: aunque se declara una ventana de 262.144 tokens, el autor recomienda servir con `--max-model-len 16384`, lo que sugiere que el rendimiento fiable se ha validado a 16K.
- Idiomas: no se documenta que idiomas soporta; no hay evidencia de capacidades multilingues mas alla del modelo base.
- Licencia: LFM Open License (etiquetada como `other`); es necesario revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones de escala o de atribucion.
- Dependencia de `trust_remote_code`: tanto en vLLM como en Transformers se requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene auditar los archivos antes de desplegar en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y los benchmarks son autodeclarados sin verificacion independiente; tratar las cifras con cautela.
- Requisito de version: Transformers >= 5.0, lo que puede limitar la compatibilidad con entornos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akahsizrr/voltron-1.3-mini
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version anterior: https://huggingface.co/Akahsizrr/voltron-1.2-mini
- Grafico de benchmarks: benchmark_chart.png (incluido en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
