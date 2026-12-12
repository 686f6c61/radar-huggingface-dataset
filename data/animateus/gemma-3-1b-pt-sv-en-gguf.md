# Animateus/gemma-3-1b-pt-sv-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-sv-en-GGUF` es una adaptación comunitaria del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión a GGUF con una modificación sustancial: el vocabulario original de 262.144 tokens se ha recortado a 90.568, conservando únicamente los tokens que el sueco y el inglés estadounidense utilizan de forma efectiva en corpus web (FineWeb y FineWeb-2). El objetivo declarado es reducir el tamaño del fichero y mejorar la eficiencia en inferencia local para el sistema de sugerencias de texto TypeSeer.

El modelo conserva la arquitectura y los pesos del Gemma 3 de 1B parámetros (802 millones reales según safetensors), pero al eliminar aproximadamente dos tercios de la tabla de embeddings el fichero cuantizado Q6_K baja de 1,01 GB a 0,80 GB. La cuantización es Q6_K con importance matrix, generada con llama.cpp (build b11115). Es un modelo base, no ajustado a instrucciones, por lo que debe usarse para continuación de texto, no para diálogo formateado.

La relevancia de esta ficha es acotada: es un artefacto muy específico, orientado a autocompletado en dispositivo con dos idiomas concretos, publicado en un repositorio sin descargas ni interacción. Sirve como ejemplo de técnica de poda de vocabulario aplicada a un modelo open weights, y como caso práctico de los compromisos entre tamaño, cobertura lingüística y calidad de predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 802.230.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted); unico fichero publicado |
| Idiomas soportados | Sueco e ingles estadounidense (vocabulario optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp), fichero `gemma-3-1b-pt-sv-en.Q6_K.gguf` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google, en su variante de 1B parámetros y en estado base (pre-entrenado, sin ajuste por instrucciones ni RLHF/DPO). El autor no aporta detalles adicionales sobre la composición del dataset original ni sobre el número de tokens de entrenamiento de Google; esos datos no están disponibles en la información proporcionada.

La innovación de esta publicación no está en el entrenamiento sino en la modificación del vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construir esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y las entradas coincidentes del tokenizador (y merges donde aplica), renumberedo los ids de token y remapeando los ids de tokens especiales. El resto de capas y pesos permanece idéntico. El proceso fue: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115), poda del vocabulario y cuantización a Q6_K con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generación de texto por continuación: al ser un checkpoint base, su uso natural es completar texto a partir de un prefijo, no seguir instrucciones.
- Predicción de siguiente token optimizada para sueco e inglés estadounidense, con vocabulario reducido que acelera la decodificación en esos idiomas.
- Funcionamiento multilingüe degradado: el texto en otros idiomas se procesa mediante tokens más cortos o bytes, pero la calidad de predicción cae de forma marcada (ver tabla de mediciones).
- Inferencia en CPU y en dispositivo: el fichero de 0,80 GB y el bajo consumo de memoria lo hacen apto para entornos con recursos limitados.
- No incluye soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al no estar ajustado a instrucciones.
- No dispone de modo thinking, visión ni audio en esta variante.

## Casos de uso

- Autocompletado de texto en dispositivo para sueco e inglés: es el caso para el que fue creado (TypeSeer). El vocabulario reducido permite sugerencias de continuación con latencia baja en CPU, con 1,1 s y 0,4 s de CPU para 120 pulsaciones según las mediciones del autor.
- Predictor de siguiente palabra en teclados móviles o de escritorio: el modelo predice la continuación de una línea de texto sin necesidad de GPU, con un pico de memoria de 255 MB.
- Prototipado de sistemas de sugerencia con presupuesto de memoria ajustado: útil cuando no cabe un modelo mayor ni un vocabulario completo, y el ámbito lingüístico está acotado a sueco e inglés.
- Investigación sobre poda de vocabulario: sirve como referencia reproducible de cómo afecta el recorte de tokens a la calidad por idioma (los datos de la model card comparan sueco, inglés y polaco).
- Generación de texto base para tareas de completado en pipelines de datos: por ejemplo, rellenar plantillas o continuar fragmentos en corpus suecos o ingleses.
- Evaluación comparativa de cuantizaciones GGUF: al existir la versión completa (`Animateus/gemma-3-1b-pt-GGUF`), permite medir el impacto de la poda frente a la cuantización sola en el mismo hardware.
- Despliegue en entornos sin GPU para demos o pruebas de concepto de generación de texto en los dos idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí aporta mediciones propias de su test de continuación de texto, comparando la versión recortada con la completa:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| sv | sí | 100,0% | 91,3% | 1,38 → 1,38 | 39,9% → 40,2% |
| en | sí | 97,6% | 76,4% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 12,8% | 1,27 → 0,30 | 35,9% → 9,8% |

Mediciones de rendimiento con 120 pulsaciones: versión completa 1,6 s (0,7 s de CPU, 338 MB de pico); versión recortada 1,1 s (0,4 s de CPU, 255 MB de pico).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero Q6_K ocupa 0,80 GB y el pico de memoria medido en CPU es de 255 MB durante la inferencia.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU con al menos 1-2 GB de memoria libre puede cargarlo, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque está pensado para CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, servidor), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; no se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: 1,1 s para 120 pulsaciones en el test del autor, con 0,4 s de CPU y 255 MB de pico en la versión recortada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-sv-en-GGUF` (este) | 802 M | no disponible | 90.568 tokens (sv/en) | Gemma Terms of Use | GGUF Q6_K, 0,80 GB |
| `Animateus/gemma-3-1b-pt-GGUF` | 802 M | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF, 1,01 GB en Q6_K |
| `google/gemma-3-1b-pt` | 802 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors, pesos originales |

La comparación relevante es con la versión completa del mismo autor y con el checkpoint original de Google: este modelo sacrifica cobertura de vocabulario (y calidad en idiomas distintos del sueco y el inglés) a cambio de un 21% menos de tamaño de fichero y una reducción de latencia y memoria en CPU.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no debe esperarse que siga instrucciones ni mantenga formato de chat; hay que usarlo con prompts de texto plano para continuación.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas no contemplados: en polaco, la primera palabra correcta cae del 35,9% al 9,8% y los caracteres ahorrados de 1,27 a 0,30.
- Riesgo de alucinación inherente a un modelo de 802 M parámetros pre-entrenado, sin datos de evaluación estándar que lo acoten.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un corpus web (FineWeb, FineWeb-2) y del pre-entrenamiento de Gemma, hereda los sesgos de esas fuentes.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial está permitido bajo esas condiciones, pero requiere cumplir las restricciones de la sección 3.2.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- Longitud de contexto no documentada en la información proporcionada; conviene verificarla antes de usarlo con entradas largas.
- Repositorio sin descargas ni interacción: no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-sv-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión completa del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
