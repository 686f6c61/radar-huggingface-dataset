# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro` es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Generation 3). Se trata de un modelo de lenguaje "conservativo" basado en mecánica lagrangiana y potenciales escalares, no en la arquitectura transformer con atención. El modelo se entrena desde cero sobre OpenWebText con un presupuesto de 532,48 millones de tokens y una ventana de bloques de 512 tokens.

Su interés radica en que es un estudio de ablación controlado: compara la variante con proyección LayerNorm en todas las capas (SR2-NP-L8) frente a esta variante que aplica la proyección únicamente en la capa 0. El resultado es un aumento de perplejidad del 1,7 % (50,09 frente a 49,27), lo que sugiere que el núcleo conservativo puede prescindir de la normalización en las capas intermedias sin degradación severa. Es relevante para investigadores interesados en alternativas a la atención y en modelos físico-informados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; núcleo conservativo lagrangiano con potencial gaussiano anisotrópico, integrador BAOAB y dinámica de gradientes vivos (cfc) |
| Parametros totales | 76.594.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloque de 512 tokens (longitud de entrenamiento/evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un núcleo conservativo de 8 capas sin bloque de atención ni fuerza de pares ("no-pair-force"), con estado en un espacio de Fock y potencial gaussiano anisotrópico. La evolución del estado se realiza mediante un integrador BAOAB con fricción γ = 0,1 y gradientes vivos (live gradients); la geometría subyacente es riemanniana, con geodésicas y métrica de Jacobi. La innovación concreta de esta variante es que la proyección LayerNorm (sin ganancia ni sesgo, sobre la esfera centrada de radio √d) se aplica únicamente al paso de la capa 0 y al estado final antes de la cabeza de lectura; la velocidad nunca se proyecta. El modelo tiene profundidad variable (ladder) y pertenece a un estudio pre-registrado de ablación de mecanismos.

El entrenamiento se realizó desde cero sobre OpenWebText con 32.500 pasos × 32 × 512 = 532.480.000 tokens, el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de la escalera de modelos comparados. La salud del entrenamiento fue limpia: sin pasos saltados ni disparos de watchdog, con norma de gradiente global por debajo de 0,65 en los 650 pasos registrados. No se especifica el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 50,09 en OpenWebText (bloque 512).
- Investigación de mecanismos: ablación de LayerNorm por capa y estudio de profundidad variable.
- Núcleo conservativo con estado fuera de la esfera controlado (norma acotada sin proyección en capas 1 a 7).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: solo inglés.

## Casos de uso

- Investigación académica en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado frente a GPT-2 de parámetros equivalentes (perplejidad 44,07 frente a 50,09) para estudiar el coste de prescindir de la atención.
- Estudios de ablación de normalización: permite medir el efecto de eliminar LayerNorm en capas intermedias (1,7 % de perplejidad) con el mismo presupuesto de tokens y semilla.
- Experimentos de modelos físico-informados: su formulación lagrangiana con integrador BAOAB y métrica de Jacobi lo hace adecuado para validar dinámicas conservativas en modelado de lenguaje.
- Análisis de estabilidad numérica: sirve para estudiar cómo evoluciona la norma del estado por capa (de 1,00 en capa 0 a 1,34 en capa 7 a paso 2.500) sin proyección.
- Generación de texto de bajo coste en entornos de investigación: con 76,6 M de parámetros cabe en GPU de consumo para experimentos de perplejidad y muestreo.
- Base para estudios de profundidad variable: el modelo es la base del "depth-knob screen", con ramas que operan entre 4 y 28 pasos sobre las capas 1 a 7.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OpenWebText, split de validación, bloque 512:

| Metrica | Valor |
|---|---|
| Perplejidad de validación (settled, media de las últimas tres evaluaciones de 500 pasos) | 50,09 |
| Mejor perplejidad (paso 31.000) | 48,23 |
| Evaluaciones individuales (settled) | 50,06 / 50,23 / 49,98 |

Comparativa interna declarada por el autor:

| Modelo | Capas | Parametros | PPL settled |
|---|---:|---:|---:|
| Este modelo (SR2-NP-L8-LN0) | 8 | 76.594.057 | 50,09 |
| SR2-NP-L8 (proyección en todas las capas) | 8 | 76.594.057 | 49,27 |
| SR2-NP | 2 | 76.434.307 | 58,51 |
| GPT-2 FF14 emparejado (misma anchura, profundidad y parámetros) | 8 | 76.614.144 | 44,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6 M de parámetros en fp32 (~306 MB de pesos) y bloque de 512 tokens, la inferencia cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: no se especifican; por tamaño, cualquier RTX 3060 o superior es suficiente.
- Cabe en GPU de consumo: sí, con margen amplio (repo de 0,9 GB).
- Opciones de despliegue: el modelo usa la librería `pytorch`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un núcleo no transformer es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (SR2-NP-L8-LN0) | 76,6 M | 512 | 50,09 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 | 76,6 M | 512 | 49,27 | CC-BY-4.0 | Hugging Face |
| SR2-NP | 76,4 M | 512 | 58,51 | CC-BY-4.0 | Hugging Face |
| GPT-2 FF14 emparejado | 76,6 M | 512 | 44,07 | CC-BY-4.0 (según el autor) | Hugging Face |

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe.
- Ventana de contexto limitada a bloques de 512 tokens.
- Perplejidad notablemente peor que el GPT-2 emparejado del mismo tamaño (50,09 frente a 44,07, un 13,7 % superior), por lo que no es competitivo como modelo de producción.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- No es un transformer: no es compatible con el ecosistema estándar de inferencia (vLLM, TGI, llama.cpp) sin trabajo adicional.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no se han evaluado riesgos de sesgo ni de alucinación.
- El estado de las capas intermedias abandona la esfera (norma hasta 1,34 en capa 7), lo que puede afectar a la interpretabilidad y a la estabilidad en contextos más largos.
- No se documentan cuantizaciones ni formatos alternativos a PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- SR2-NP-L8 (variante con proyección en todas las capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 (variable depth): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Rama depth-knob (arm KB): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
