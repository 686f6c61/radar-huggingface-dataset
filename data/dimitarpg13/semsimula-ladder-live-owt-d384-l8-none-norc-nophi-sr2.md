# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo (conservative-language-model) construido sobre un potencial escalar y mecánica lagrangiana, sin atención y sin fuerza de pares enrutada. Este ejemplar concreto es la variante de ocho capas del núcleo conservador SR2-NP, entrenada desde cero sobre OpenWebText con el mismo presupuesto de tokens que sus hermanos de escalera.

El modelo pertenece a la tercera generación de la serie y forma parte de un estudio de ablación de mecanismos por profundidad (ladder study). Su interés es fundamentalmente investigador: sirve para medir cómo escala una arquitectura no-transformer de dinámica física al aumentar la profundidad manteniendo el tiempo total de integración constante (T = L·Δt = 8). Con 76,6 millones de parámetros y una perplejidad de validación asentada de 49,27 en OpenWebText (bloque 512), se compara explícitamente contra GPT-2 de igual profundidad y anchura.

Es relevante ahora porque documenta una alternativa arquitectónica completa (sin atención, con integración BAOAB y gradientes vivos) y porque sus resultados se publican contra líneas base GPT-2 emparejadas en parámetros y en presupuesto de cómputo, lo que permite evaluar la viabilidad de modelos basados en energía frente a transformers convencionales a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative-language-model, no-transformer y sin atencion; dinamica lagrangiana con potencial escalar, integrador BAOAB y flujo de modo rigido amortiguado exacto (sin fuerza de pares enrutada) |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado a bloque 512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (libreria pytorch; repositorio de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por una dinámica conservativa sobre un potencial escalar compartido en profundidad. Cada capa aporta únicamente sus códigos de profundidad (los únicos pesos por capa del potencial) y una compuerta de destrucción de registro; el potencial, los canales de contexto y los embeddings se comparten entre capas. La integración temporal usa el esquema BAOAB sobre geometría riemanniana con métrica de Jacobi y geodésicas riemannianas, y el flujo de modo rígido amortiguado se resuelve de forma exacta. La variante "none" indica ausencia de fuerza de pares enrutada y "nophi" la omisión del canal phi; "sr2" identifica el núcleo conservador de referencia.

El entrenamiento se realizó desde cero sobre Skylion007/openwebtext con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 de batch × 512 de longitud), el mismo corpus, tokenizer y lotes de validación que el resto de la escalera. Se mantuvieron idénticos datos, calendario, batches, tasa de aprendizaje y semilla respecto a SR2-NP, cambiando solo la profundidad de dos a ocho capas con Δt = 1 frente a 4. No se reportan fases de RLHF ni DPO. El run registró un reinicio desde el paso 23.365 con el muestreador de lotes restaurado, sin pasos omitidos ni disparos de watchdog, y la norma global del gradiente se mantuvo por debajo de 1,0 en los 661 pasos registrados.

## Capacidades

- Generación de texto autorregresiva en inglés, con decodificación basada en dinámica conservativa en lugar de atención.
- Modelado de lenguaje a nivel de token sobre corpus web (OpenWebText), orientado a investigación más que a producción.
- Capacidad de razonamiento multi-paso implícita en la integración por capas, sin mecanismos explícitos de cadena de pensamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: estudio de ablación de mecanismos (profundidad, canales xi, fuerza de pares), gradientes vivos durante la integración y potencial gaussiano anisotrópico.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de comparación controlado frente a GPT-2 emparejado en profundidad, anchura y parámetros para estudiar si la dinámica conservativa escala.
- Estudios de ablación de profundidad: al compartir presupuesto de tokens y lotes de validación con el resto de la escalera, permite aislar el efecto de pasar de dos a ocho capas con tiempo de integración constante.
- Reproducción de experimentos de física informada en NLP: el código y los pesos permiten replicar la integración BAOAB y la métrica de Jacobi en un entorno PyTorch.
- Docencia e investigación sobre modelos basados en energía: ilustra cómo formular la generación de texto como un sistema lagrangiano con potencial escalar.
- Análisis de eficiencia de parámetros: con 76,6 M de parámetros y embeddings atados, es útil para estudiar el reparto de capacidad entre profundidad y canales compartidos.
- Benchmarking de perplejidad en OpenWebText a bloque 512: referencia reproducible para comparar núcleos conservadores frente a líneas base GPT-2 en regímenes de cómputo pequeño.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Capas | Parametros | PPL asentada (OpenWebText, bloque 512) |
|---|---:|---:|---:|
| Este modelo (SR2-NP-L8) | 8 | 76.594.057 | 49,27 |
| SR2-NP (2 capas) | 2 | 76.434.307 | 58,51 |
| SR2 (con fuerza de pares, 2 capas) | 2 | 76.572.110 | 58,32 |
| GPT-2 FF14 emparejado en parametros | 8 | 76.614.144 | 44,07 |
| GPT-2 W2 emparejado en profundidad y anchura | 8 | 33.691.776 | 48,37 |
| Brazo gpt2-matched (calendario coseno propio a 6e-4) | 8 | 33.691.776 | 49,81 |

La perplejidad asentada es la media de las tres últimas evaluaciones de 500 pasos (49,25; 49,36; 49,19). El mejor valor registrado fue 47,43 en el paso 31.000, atribuido por el autor a un lote de evaluación fácil compartido por toda la escalera. Frente a SR2-NP de dos capas mejora un 15,8 %; frente al GPT-2 emparejado en parámetros queda un 11,8 % por encima; frente al GPT-2 W2 emparejado en profundidad y anchura queda un 1,9 % por encima, y un 1,1 % por debajo del brazo con calendario coseno propio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 76,6 M de parámetros (unos 306 MB de pesos) más estados de activación; el repositorio completo ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o RTX 3060 cubren el modelo con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura no es transformer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8) | 76,6 M | bloque 512 evaluado | 49,27 | CC-BY-4.0 | Hugging Face |
| SR2-NP (2 capas) | 76,4 M | bloque 512 evaluado | 58,51 | CC-BY-4.0 | Hugging Face |
| GPT-2 W2 emparejado | 33,7 M | bloque 512 evaluado | 48,37 | no disponible | Hugging Face |
| GPT-2 FF14 emparejado | 76,6 M | bloque 512 evaluado | 44,07 | no disponible | Hugging Face |

La comparación relevante es interna a la escalera del autor: todos los modelos comparten corpus, tokenizer, presupuesto de tokens y lotes de validación, lo que hace las cifras directamente comparables entre sí. Frente a GPT-2 estándar de OpenAI no se ofrecen métricas en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés; no se declaran capacidades multilingües.
- Perplejidad de 49,27 en OpenWebText, superior a la de los GPT-2 emparejados en parámetros (44,07), lo que indica menor calidad de modelado en igualdad de cómputo.
- Riesgo de alucinación y de texto incoherente no cuantificado; sin evaluación en tareas downstream (MMLU, HumanEval, GSM8K) en la información disponible.
- Sin soporte documentado de tool calling, agentes ni instrucciones; no se reportan fases de alineación (RLHF/DPO).
- Sesgos: no documentados, pero el corpus OpenWebText hereda los sesgos del contenido web filtrado de Reddit.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ha sido validado para tal fin.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).
- La comparación entre modelos se hace solo sobre valores asentados porque los lotes de evaluación difieren entre algunos runs.
- No se confirma compatibilidad con herramientas estándar de inferencia (vLLM, llama.cpp, TGI) al no ser un transformer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP de dos capas: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 con fuerza de pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 W2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 (semantic templates): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Nota técnica FF14 vs parámetros emparejados: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
