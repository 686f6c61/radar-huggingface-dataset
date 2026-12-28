# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l8-none-norc-sr2`, también denominado L8-CODE, es un modelo de lenguaje experimental de 76,7 millones de parámetros desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar aprendido, que avanza los estados de token mediante un flujo amortiguado de segundo orden (mecánica lagrangiana con integrador BAOAB) en lugar de bloques de atención. El objetivo del estudio es una ablación de profundidad sobre código Python: fija el tiempo total de integración T = L·Δt = 8 y lo reparte en más pasos más cortos (8 capas con Δt = 1), manteniendo el presupuesto de tokens constante.

Resuelve una pregunta de investigación concreta: si la profundidad ayuda a cerrar la brecha frente a un GPT-2 emparejado de 8 capas y d = 384 en tokens de código. El resultado declarado es que la profundidad sigue aportando, con rendimiento decreciente: perplexity asentada de 5,35 frente a 5,48 en cuatro capas y 6,00 en dos, lo que cierra aproximadamente el 60 % de la diferencia respecto al GPT-2 emparejado (4,96) y deja un 8,0 % de brecha a igual profundidad. Es relevante para investigadores interesados en alternativas no transformer, modelos basados en energía y estudios de mecanismo pre-registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin bloques de atencion; flujo de segundo orden amortiguado en un potencial escalar aprendido (Lagrangiano, integrador BAOAB, geometria riemanniana con metricas de Jacobi) |
| Parametros totales | 76.731.865 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria: pytorch); el tamano del repositorio es de 0,3 GB |

## Arquitectura y entrenamiento

Arquitectura no transformer sin bloque de atencion. Cada capa avanza los estados de token un paso Δt de un flujo amortiguado de segundo orden en un potencial escalar aprendido, con dinámica de tipo Lagrangiano. El modelo emplea un banco de pozos para V_θ, potenciales gaussianos anisotrópicos, la variante denominada CFC y formulación completamente conservativa con geometría riemanniana y geodésicas. Las 8 capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; los 159.756 parámetros adicionales respecto a SO-CODE corresponden al código de profundidad de las seis nuevas capas para el banco (11.520), sus escalas V_φ (6) y sus puertas de destrucción de registro (148.230), que en este modelo conservativo puro no tienen camino hacia los tokens. En la práctica, la profundidad añade pasos de integración, no capacidad. T = L·Δt = 8 se mantiene fijo entre las configuraciones de 2, 4 y 8 capas.

El entrenamiento se realizó sobre CodeParrot (`codeparrot/codeparrot-clean-train`) con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. SO-CODE, L4-CODE y este modelo parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones quedan emparejadas paso a paso. El entrenamiento duró 29,5 h en dos sesiones de Colab (5,5 s por paso con checkpointing de capas), con reanudación en el paso 15.500. La norma de gradiente tuvo una mediana de 0,38 tras el paso 2.000 y un máximo de 1,06; 34 de los 45 pasos registrados entre 1.400 y 3.600 tuvieron norma de gradiente no finita y el bucle de entrenamiento omite esas actualizaciones (causa no diagnosticada; ninguna después del paso 3.600). El monitor de fuga SCAF se mantuvo limpio en las 4 auditorías. El entrenamiento estuvo pre-registrado: L8-CODE se ejecutó según la regla fijada antes de entrenar L4-CODE (se ejecuta si L4-CODE se asienta más de un 2 % por debajo de SO-CODE; L4-CODE se asentó un 8,5 % por debajo).

## Capacidades

- Generación de texto en inglés orientada al dominio de código Python.
- Modelado de lenguaje autorregresivo con evaluación en bloques de 512 tokens.
- Investigación de mecanismos: ablaciones de profundidad, de registro Fock y de formulación en primer orden frente a segundo orden.
- No se declara soporte de tool calling, function calling ni uso como agente.
- No se declara razonamiento multi-paso explícito, modo de pensamiento ni capacidades de vision o audio.
- Soporte multilingüe limitado al inglés declarado en las etiquetas del modelo.
- Capacidad experimental de simulación semántica: el estado de cada token evoluciona en un espacio de potencial con geodésicas riemannianas.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como referencia reproducible (semilla 0, lotes emparejados con SO-CODE y L4-CODE) para estudiar si la profundidad entendida como número de pasos de integración mejora la modelización del lenguaje.
- Ablaciones controladas de mecanismo: permite aislar el efecto de la profundidad frente al de otras variantes de la familia (registro Fock, flujo de primer orden) manteniendo constante el tiempo total de integración T = 8 y el presupuesto de 315,4 millones de tokens.
- Estudio de modelos basados en energía y potenciales aprendidos: ofrece un punto de partida para medir la estabilidad del integrador BAOAB y la contribución de la formulación conservativa frente a la de primer orden (FO-b-CODE, con 6,55 de perplexity, un 9,2 % peor que SO-CODE).
- Evaluación reproducida sobre código Python: la perplexity se mide sobre los primeros 2 millones de tokens de los ficheros de validación de CodeParrot con división por fichero, lo que permite comparar de forma consistente con cualquier otro modelo evaluado sobre el mismo conjunto.
- Docencia y divulgación de física aplicada a modelos de lenguaje: la mecánica lagrangiana, las geodésicas riemannianas y las métricas de Jacobi se materializan en un entrenamiento real de 19.250 pasos con resultados publicados.
- Exploración de la longitud de contexto y el tamaño de bloque: el modelo genera y evalúa con bloques de 512 tokens, útil para experimentar con integración de flujos de segundo orden en secuencias cortas de código.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `codeparrot/codeparrot-clean-valid`, división de validación (primeros 2 millones de tokens, división por fichero):

| Modelo | Capas | Δt | Perplexity asentada | Frente al modelo anterior | Frente a SO-CODE |
|---|---:|---:|---:|---:|---:|
| SO-CODE (línea base) | 2 | 4 | 6,00 | — | — |
| L4-CODE | 4 | 2 | 5,48 | −8,5 % | −8,5 % |
| L8-CODE (este modelo) | 8 | 1 | 5,35 | −2,4 % | −10,7 % |
| GPT-2 emparejado (8 capas, d = 384, no en el Hub) | 8 | — | 4,96 | — | −17,3 % |
| FOCK-CODE (no en el Hub) | — | — | 5,66 | — | −5,6 % |
| FO-b-CODE | 2 | — | 6,55 | — | +9,2 % |

Detalle de la métrica principal de L8-CODE: perplexity de validación a bloque 512, asentada (media de las tres evaluaciones de 500 pasos a bloque 512, en los pasos 18.000, 18.500 y 19.000: 5,26, 5,36 y 5,45); mejor valor 5,26 en el paso 18.000. La métrica del model-index declara el valor 5,3545 y `verified: false`.

Diferencias emparejadas por paso en log-perplexity (nats) con desviación estándar de las diferencias por evaluación:

| Pasos | L8-CODE − L4-CODE | L8-CODE − SO-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evaluaciones) | +0,362 (SD 0,073), +43,6 % | +0,069 (SD 0,054), +7,1 % |
| 8.000–13.000 (11 evaluaciones) | +0,001 (SD 0,011), +0,1 % | −0,098 (SD 0,006), −9,3 % |
| 16.000–19.000 (7 evaluaciones) | −0,024 (SD 0,002), −2,4 % | −0,112 (SD 0,003), −10,6 % |

El modelo va por detrás al principio, iguala en el paso 8.000 y se adelanta a partir del paso 10.500. La correlación del cambio entre evaluaciones consecutivas tras la reanudación es de 0,994 antes y 0,991 después.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,3 GB en disco con los pesos en precisión de entrenamiento.
- GPU recomendadas: no disponible de forma explícita. El entrenamiento se ejecutó en dos sesiones de Colab con checkpointing de capas a 5,5 s por paso, lo que indica viabilidad en GPU de gama media de consumo o de centro de datos modesta.
- Encaje en GPU de consumo: no disponible; el tamaño de 76,7 millones de parámetros sugiere que cabe en GPU de consumo, pero el autor no aporta medidas de VRAM.
- Opciones de despliegue: pesas PyTorch (`library_name: pytorch`); no se declaran pesos GGUF, ni soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se documenta el coste de entrenamiento (5,5 s por paso con checkpointing de capas en Colab).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / bloque | Perplexity en CodeParrot clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L8-CODE (este modelo) | 76.731.865 | Bloque 512 | 5,35 | CC-BY-4.0 | Hugging Face |
| SO-CODE | 76.572.109 | Bloque 512 | 6,00 | CC-BY-4.0 | Hugging Face |
| L4-CODE | No disponible | Bloque 512 | 5,48 | CC-BY-4.0 | Hugging Face |
| FOCK-CODE | No disponible | Bloque 512 | 5,66 | No disponible | No en el Hub |
| FO-b-CODE | No disponible | Bloque 512 | 6,55 | No disponible | Hugging Face (variante fob) |
| GPT-2 emparejado (8 capas, d = 384) | No disponible | Bloque 512 | 4,96 | No disponible | No en el Hub |

## Limitaciones y advertencias

- Es un modelo de investigación: no está diseñado ni validado para uso en producción, y las capacidades declaradas se limitan a generación de texto en inglés sobre código Python.
- Las métricas del model-index están marcadas como `verified: false`; los resultados proceden de un único autor y no han sido replicados de forma independiente.
- Anomalías en el entrenamiento: 34 de los 45 pasos registrados entre 1.400 y 3.600 presentaron norma de gradiente no finita y esas actualizaciones se omitieron; la causa no se diagnosticó.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste se realizó exclusivamente sobre CodeParrot y el idioma declarado es inglés.
- La perplexity sobre un dominio único (código Python) no permite extrapolar calidad en lenguaje natural general, matemáticas, razonamiento ni diálogo.
- Restricciones de licencia: CC-BY-4.0 exige atribución; revisar el cumplimiento en caso de redistribución o uso comercial de los derivados.
- Profundidad con rendimiento decreciente: la segunda duplicación de capas solo aporta aproximadamente una cuarta parte de lo que aportó la primera (−2,4 % frente a −8,5 %), y persiste una brecha del 8,0 % frente al GPT-2 emparejado.
- Los parámetros de las puertas de destrucción de registro (148.230) no tienen camino hacia los tokens en esta variante conservativa, por lo que no equivalen a capacidad efectiva.
- No se documentan tipos de cuantización, longitud de contexto máxima ni rendimiento en tareas generativas más allá de la perplexity.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SO-CODE (línea base de dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L4-CODE (cuatro capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección de profundidad sobre código (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
