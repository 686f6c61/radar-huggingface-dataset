# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del programa SemSimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la atención Transformer. El modelo pertenece a la generación 3 del estudio "ladder", un conjunto de ablaciones pre-registradas que comparan variantes arquitectónicas bajo un presupuesto de entrenamiento idéntico. Esta variante concreta implementa un potencial conservativo puro (sin mecanismo de Fock), con gradientes "vivos" en todas las rutas activas.

La relevancia del modelo es fundamentalmente metodológica: demuestra que un cambio en la convención del paso hacia atrás (hacer que el gradiente llegue a tokens anteriores a través de los canales de contexto y del potencial de pares) reduce la perplejidad un 34,3% respecto a su gemelo de generación 2, con la misma pasada hacia delante bit a bit idéntica. Es decir, aísla el efecto del flujo de gradiente del efecto de la arquitectura.

Se trata de un modelo pequeño (dimensión oculta 384, 2 capas, 0,6 GB de pesos) entrenado sobre OpenWebText, solo en inglés, con licencia CC-BY-4.0. No es un modelo de producción, sino una pieza de un estudio de ablación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (campo de potencial escalar, mecánica lagrangiana), sin atención, integrador BAOAB, potencial gaussiano anisotrópico, espacio de Fock desactivado |
| Parametros totales | no disponible (dimensión oculta 384, 2 capas; tamaño de repo 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,6 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo no es un Transformer ni usa atención. Se enmarca en la familia SemSimula de "modelos de lenguaje conservativos": la dinámica del estado se define mediante un potencial escalar Vθ(ξ, h) + Vφ, y la fuerza sobre cada token es el gradiente de ese potencial en las coordenadas del propio token, con el contexto fijo. La integración se realiza con el esquema BAOAB (integrador simplético de dinámica molecular) sobre un potencial gaussiano anisotrópico, con geometría riemanniana (métrica de Jacobi) y geodesias riemannianas. La inferencia es de memoria constante y libre de atención. La variante "norc" indica ausencia de la fuerza de reacción (no reaction force), y "none" indica que el mecanismo de Fock está desactivado.

El entrenamiento usó OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todas las variantes del estudio y al GPT-2 de referencia ajustado al mismo presupuesto. La innovación clave de esta generación 3 es la convención de gradientes "vivos": en el gemelo de generación 2, las fuentes de Vφ y los canales de contexto ξ se desconectaban del grafo (detach), de modo que los tokens anteriores nunca se entrenaban como contexto. Aquí ambos caminos son tensores vivos, verificado sobre el checkpoint del gemelo con pasada hacia delante bit a bit idéntica (máx |Δlogit| = 0) y gradiente no nulo hacia tokens anteriores. El autor reporta un monitor de fuga causal (SCAF) limpio en las siete auditorías, con perturbación futura exactamente 0 y "leak tax" ≤ 2,8e-4.

## Capacidades

- Generación de texto en inglés sobre dominio general (OpenWebText).
- Modelado de lenguaje autorregresivo con perplejidad de validación de 57,76 en bloques de 512.
- Inferencia de memoria constante gracias a la ausencia de atención y al integrador BAOAB.
- Capacidad de servir como banco de pruebas controlado para estudiar el efecto del flujo de gradiente en arquitecturas no Transformer.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al Transformer: sirve como punto de comparación reproducible frente a variantes con mecanismo de Fock o con campo de intercambio, todas con el mismo presupuesto de tokens.
- Estudio del flujo de gradiente en modelos de energía: permite aislar el efecto de las convenciones de paso hacia atrás (detach frente a live) manteniendo la pasada hacia delante idéntica, algo imposible en arquitecturas con atención estándar.
- Reproducción de estudios pre-registrados: el modelo forma parte de una escalera de ablaciones con umbrales fijados antes de la extensión del entrenamiento, útil para metodología experimental.
- Validación de monitores de causalidad: el autor publica auditorías SCAF que pueden reutilizarse como referencia para verificar fugas de información futura en modelos generativos.
- Experimentos de inferencia con memoria acotada: la propiedad de memoria constante permite probar generación en entornos con restricciones de VRAM, aunque con calidad limitada.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje basado en física (potencial escalar, integrador simplético) frente a la atención.
- Comparación de eficiencia energética o de cómputo en inferencia: la ausencia de atención facilita medir costes por token sin el término cuadrático habitual.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Perplejidad de validación en OpenWebText, bloque 512, media de las tres últimas evaluaciones de 500 pasos:

| Modelo | Perplejidad (settled) | Frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| gpt2-matched (referencia) | 49,81 | +16,0% | 1,000× |
| no-exchange, Fock on, L=4, live | 50,10 | +15,3% | 1,006× |
| no-exchange, Fock on, L=2, live | 53,12 | +8,7% | 1,066× |
| attention_potential, Fock on, L=2, live | 54,21 | +6,5% | 1,088× |
| **este modelo** | **57,76** | — | **1,160×** |
| attention_potential, live exchange field (Gen 2) | 61,11 | −5,5% | 1,227× |
| attention (Gen 2) | 63,51 | −9,1% | 1,275× |
| no-exchange (Gen 2, Fock on) | 66,98 | −13,8% | 1,345× |
| conservative-only (Gen 2, gemelo) | 87,93 | −34,3% | 1,765× |

Notas del autor: la media "settled" corresponde a las evaluaciones 58,39, 57,54 y 57,35; el mejor valor y el final fue 57,35 en el paso 32.500, con la ejecución aún mejorando. En el paso 3.000 el modelo marcaba 127,73 frente a 158,09 del gemelo de generación 2 (−19,2%). La pre-registración fijaba el punto 67 con banda 60–79; el resultado real (57,76) quedó por debajo de la banda, es decir, mejor de lo previsto. Salud de la ejecución: 0 watchdog, 0 picos, 0,6% de recortes de gradiente (4 de 650 pasos registrados, norma máxima 2,19) frente al 2,6% del gemelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6 GB de pesos en precisión completa, cabría en cualquier GPU consumer con 4 GB o más, aunque el coste real depende del integrador BAOAB y de la longitud de la secuencia.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU moderna (RTX 3060 en adelante) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en todas las gamas actuales, dado el tamaño del repo.
- Opciones de despliegue: el modelo es PyTorch puro con código propio (`model_parf_multixi.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un Transformer estos motores no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SemSimula Gen 3, L=2, sin Fock) | no disponible (d384, 2 capas) | no disponible | 57,76 | CC-BY-4.0 | Hugging Face |
| SemSimula Gen 3 L=2 con Fock | no disponible (d384, 2 capas) | no disponible | 53,12 | CC-BY-4.0 | Hugging Face |
| SemSimula Gen 3 L=4 con Fock | no disponible (d384, 4 capas) | no disponible | 50,10 | CC-BY-4.0 | Hugging Face |
| GPT-2 ajustado al mismo presupuesto | ~124 M (GPT-2 small) | 1.024 | 49,81 | MIT (GPT-2) | Hugging Face |

La comparación relevante es interna al estudio: el modelo queda un 16% por encima del GPT-2 ajustado al mismo presupuesto de tokens y un 8% por encima de la variante con mecanismo de Fock a igual profundidad. No se dispone de comparación con otros modelos conservativos de terceros.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas de usuario final.
- Solo inglés; sin capacidades multilingües documentadas.
- Perplejidad de 57,76, un 16% peor que un GPT-2 ajustado al mismo presupuesto; la calidad de generación es limitada.
- Sesgos: al entrenarse sobre OpenWebText, hereda los sesgos del corpus de Reddit enlazado; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado; no hay datos de fidelidad factual.
- Longitud de contexto no especificada; las evaluaciones se hacen en bloques de 512, por lo que no hay garantías más allá de esa longitud.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el código de inferencia y las dependencias deben revisarse por separado.
- La ejecución seguía mejorando al final del entrenamiento (57,35 en el último paso), por lo que el resultado no representa un modelo convergido.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El modelo requiere código propio para la inferencia; no es compatible con los motores estándar de despliegue de Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 (conservative-only): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Variante L=2 con Fock, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante L=4 con Fock, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante attention_potential con Fock, live: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante attention_potential con campo de intercambio live (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Variante attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Variante no-exchange (Gen 2, Fock on): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Referencia gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
