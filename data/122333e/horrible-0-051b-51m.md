# 122333e/horrible-0.051B-51M

## Resumen

Horrible-0.051B-51M es un modelo de lenguaje de tipo decoder-only con 51.475.968 parámetros (aproximadamente 51 millones), desarrollado por el usuario 122333e y publicado en Hugging Face bajo el identificador `122333e/horrible-0.051B-51M`. Se trata de un modelo extremadamente pequeño, entrenado con menos de 2.000 millones de tokens, orientado a generación de texto y conversación. Su relevancia es fundamentalmente experimental y educativa: permite estudiar el comportamiento de modelos lingüísticos en el régimen de muy bajo cómputo, ejecutables en hardware modesto.

El modelo se distribuye en formato GGUF (librería `gguf`) y también cuenta con exportación ONNX según las etiquetas del repositorio, lo que facilita su despliegue en CPU y en entornos de inferencia ligera. El repositorio ocupa 0,6 GB. No se especifica la licencia ni los idiomas soportados en la información disponible.

El autor reporta métricas de evaluación en tareas de comprensión lingüística y razonamiento elemental (BLiMP, SciQ, ARC easy, PIQA, HellaSwag) y lo compara explícitamente con Supra-50M-Base, un modelo de tamaño similar que obtiene mejores resultados en todas las tareas reportadas. La model card incluye además una advertencia de contenido no apto para todas las audiencias (etiqueta `not-for-all-audiences`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferido del pipeline text-generation; no detallado en la model card) |
| Parametros totales | 51.475.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; variantes concretas no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su naturaleza de modelo de generación de texto. Por el tamaño (51 millones de parámetros) y el pipeline declarado, se trata presumiblemente de un transformer decoder-only de pequeñas dimensiones, aunque no se especifican número de capas, dimensión oculta, cabezas de atención ni mecanismo de atención (MHA, GQA, etc.).

El entrenamiento se realizó sobre menos de 2.000 millones de tokens, según indica el autor. El corpus declarado es una mezcla heterogénea de datasets públicos que combina datos web educativos (HuggingFaceFW/fineweb-edu), enciclopédicos (wikimedia/wikipedia), sintéticos (HuggingFaceTB/cosmopedia, finemath), matemáticos (openai/gsm8k, meta-math/MetaMathQA, allenai/sciq) y una amplia batería de datasets de instrucciones y conversación (smoltalk, ultrachat_200k, OpenHermes-2.5, SlimOrca, FineTome-100k, dolly-15k, Open-Platypus, tulu-3-sft-mixture, WizardLM evol instruct, ultrafeedback_binarized, Magpie-Pro-300K, Capybara, OpenOrca, entre otros). La presencia de `ultrafeedback_binarized` sugiere que pudo aplicarse algún tipo de ajuste por preferencias, aunque no se confirma en la model card. No se detallan innovaciones técnicas de arquitectura ni técnicas de decodificación.

## Capacidades

- Generación de texto autoregresiva en modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Respuesta a instrucciones, gracias a la inclusión de numerosos datasets de instrucciones en el entrenamiento.
- Razonamiento matemático elemental y resolución de problemas tipo GSM8K, limitado por el tamaño del modelo.
- Comprensión lectora y conocimiento factual básico (evaluado en SciQ, ARC easy, PIQA).
- Capacidad de ejecución en CPU y entornos ligeros gracias a los formatos GGUF y ONNX.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación educativa en aulas y cursos de NLP: el modelo, con 51 millones de parámetros, permite entrenar, ajustar y desplegar en un portátil, sirviendo para ilustrar el ciclo completo de un LLM sin necesidad de GPUs de datacenter.
- Prototipado rápido de pipelines de generación de texto: su formato GGUF y su reducido tamaño permiten integrarlo en pruebas de integración de aplicaciones de chat antes de migrar a modelos mayores.
- Inferencia en dispositivos de bajos recursos: puede ejecutarse en CPU mediante llama.cpp u Ollama (el autor enlaza una versión en Ollama), lo que lo hace útil para demos offline o entornos embebidos.
- Generación de texto de relleno y datos sintéticos a pequeña escala: útil para pruebas de carga, maquetación o generación de contenido no crítico donde la calidad no es el requisito principal.
- Investigación sobre escalado y currículos de datos: la mezcla de datasets declarada permite estudiar el efecto de combinar datos web, matemáticos e instrucciones en modelos de muy baja capacidad.
- Evaluación comparativa de modelos pequeños: sirve como referencia base en estudios sobre el rendimiento de modelos de ~50M parámetros en tareas como BLiMP, PIQA o HellaSwag.
- Filtrado y clasificación ligera de texto: con ajuste fino adicional podría emplearse en tareas de etiquetado simple, aunque no es su uso principal declarado.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (sin especificar configuración de evaluación):

| Benchmark | Horrible-0.051B-51M | Supra-50M-Base |
|---|---|---|
| BLiMP | 73,2 % | 76,3 % |
| SciQ | 66,7 % | 77,2 % |
| ARC easy | 42,4 % | 52,0 % |
| PIQA | 60,8 % | 62,0 % |
| HellaSwag | 27,5 % | 32,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizaciones de 4 bits; aproximadamente 0,1 GB en FP16 para los pesos (51M parámetros × 2 bytes ≈ 103 MB), más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona también en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, incluidas integradas (Intel Iris Xe, AMD Vega) y en Raspberry Pi con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica una versión en ollama.com/122333e/50mmodel), ONNX Runtime, y potencialmente vLLM o TGI aunque no están confirmados para este formato.
- Latencia y throughput: no disponibles; por el tamaño, se espera throughput muy alto (cientos de tokens por segundo en CPU moderna) y latencia de milisegundos, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | BLiMP | SciQ | ARC easy | PIQA | HellaSwag |
|---|---|---|---|---|---|---|---|---|
| Horrible-0.051B-51M | 51,5M | no disponible | no disponible | 73,2 % | 66,7 % | 42,4 % | 60,8 % | 27,5 % |
| Supra-50M-Base | ~50M | no disponible | no disponible | 76,3 % | 77,2 % | 52,0 % | 62,0 % | 32,0 % |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Supra-50M-Base es el comparable directo citado por el propio autor y supera al modelo en todas las métricas reportadas. SmolLM-135M se incluye como referencia de la familia de modelos pequeños de Hugging Face, aunque no hay datos de benchmarks comparables en la información disponible.

## Limitaciones y advertencias

- Rendimiento inferior a Supra-50M-Base en todas las tareas reportadas, según el propio autor.
- Riesgo elevado de alucinación y de generar texto incoherente por el reducido tamaño (51M parámetros) y el escaso volumen de entrenamiento (<2B tokens).
- Contexto limitado: no se especifica la longitud de contexto, pero en modelos de este tamaño suele ser corta, lo que restringe conversaciones multi-turno largas.
- Idiomas no declarados; no se garantiza un rendimiento multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial; se recomienda contactar con el autor antes de cualquier despliegue en producción.
- Etiqueta `not-for-all-audiences`: el modelo puede generar contenido inapropiado; requiere filtrado y moderación si se expone a usuarios finales.
- Sin información sobre sesgos, datos de RLHF/DPO ni evaluación de seguridad.
- No apto para tareas críticas (médicas, legales, financieras) ni para producción sin validación exhaustiva.
- El nombre "horrible" y la ausencia de documentación detallada sugieren que se trata de un experimento personal, no de un modelo mantenido profesionalmente.

## Enlaces

- Hugging Face: https://huggingface.co/122333e/horrible-0.051B-51M
- Modelo comparable citado: https://huggingface.co/SupraLabs/Supra-50M-Base
- Versión en Ollama: https://ollama.com/122333e/50mmodel
