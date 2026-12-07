# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2` es un modelo de lenguaje de investigación de 76,4 millones de parámetros desarrollado por el autor independiente dimitarpg13 dentro del programa SemSimula. No es un transformer ni usa atención: es un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y 16 pozos de modo de Poisson integrados exactamente mediante un flujo de segundo orden amortiguado (integrador BAOAB). El modelo se entrena desde cero sobre OpenWebText y se distribuye como artefacto de investigación para estudiar ablaciones de mecanismos, no como modelo de producción.

Este checkpoint concreto, denominado PMX-K16-NP, es la variante de "generación 3" entrenada sin la fuerza de pares enrutada (sin red de score, sin enrutamiento top-k y sin potencial de pares). Su interés es experimental: completa un diseño factorial 2×2 de orden de integración (primero frente a segundo) y presencia de fuerza de pares, con presupuesto de tokens, corpus, tokenizador y semillas idénticos al resto de la escalera. El resultado declarado es que, en segundo orden, prescindir de la fuerza de pares no degrada de forma medible la perplejidad (54,21 frente a 54,24).

La relevancia es por tanto metodológica: el modelo sirve para cuantificar qué mecanismos aportan realmente capacidad en arquitecturas no transformer, con predicciones pre-registradas y comparaciones emparejadas. No está pensado para uso comercial ni para cargas de trabajo reales de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo conservativo lagrangiano con potencial escalar, 16 pozos de modo de Poisson, integrador exacto de segundo orden (BAOAB), geometría riemanniana con métrica de Jacobi |
| Parámetros totales | 76.440.514 (entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se hacen con bloques de 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (repo de 0,9 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sustituye el bloque transformer por un sistema dinámico conservativo: un potencial escalar define la dinámica y los tokens se integran mediante un flujo de segundo orden amortiguado con integrador BAOAB, que según el autor es exacto para el potencial empleado. La interacción entre tokens no se realiza mediante atención ni mediante una fuerza de pares, sino a través de cinco canales de contexto ξ enrutados por contenido. Incorpora 16 pozos de modo de Poisson (PMX-K16) y utiliza una formulación de espacio de Fock con potencial gaussiano anisótropo y métrica de Jacobi sobre variedad riemanniana, con seguimiento de geodésicas.

El entrenamiento se realizó desde cero sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la escalera, lo que permite comparaciones emparejadas. No se mencionan RLHF, DPO ni ajuste por preferencias. La variante elimina la fuerza de pares, su cabeza de score y su escala por capa, lo que reduce el modelo en 137.803 parámetros respecto a PMX-K16. El autor informa de que no hubo pasos omitidos ni disparos de watchdog o de picos; la norma global del gradiente superó 1,0 en 33 de los 650 pasos registrados, 6 de ellos en el calentamiento (máximo 2,44 en el paso 6.300) y ninguno después del paso 22.200.

## Capacidades

- Generación de texto autoregresiva en inglés, con perplejidad de validación de 54,21 en bloques de 512 tokens sobre OpenWebText.
- Modelado de lenguaje a nivel de token dentro de un paradigma físico conservativo, útil para estudiar dinámicas de energía y potencial en lugar de atención.
- Capacidad de ablación controlada: permite activar o desactivar mecanismos (fuerza de pares, orden del integrador, pozos de modo) manteniendo constante todo lo demás.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio. La etiqueta "live-gradients" se refiere a la metodología de entrenamiento, no a una capacidad de inferencia.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo permite medir el efecto de eliminar la atención y sustituirla por dinámica conservativa, comparando perplejidad con un brazo GPT-2 emparejado (49,81 frente a 54,21).
- Estudios de ablación de mecanismos: al compartir corpus, tokenizador, semillas y presupuesto de tokens con PMX-K16 y con las variantes de primer orden, sirve para aislar el valor de la fuerza de pares en un diseño factorial 2×2.
- Reproducibilidad de resultados pre-registrados: el autor publicó predicciones antes del entrenamiento y las contrastó después, lo que hace del checkpoint un caso de estudio sobre práctica científica en ML.
- Docencia y divulgación: ilustra cómo se puede construir y entrenar un modelo de lenguaje sin atención, con un integrador simpléctico y un potencial físico, en un presupuesto de cómputo reducido (76 M de parámetros, 532 M de tokens).
- Análisis de salud de entrenamiento: los registros de norma de gradiente y de estabilidad del integrador permiten estudiar la relación entre dinámica de optimización y calidad final en modelos físicos.
- Generación de texto de baja exigencia en inglés para pruebas internas de pipelines de evaluación de perplejidad, nunca en producción orientada a usuarios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Perplejidad de validación sobre OpenWebText, bloques de 512 tokens, media de las tres últimas evaluaciones de 500 pasos.

| Modelo | Orden | Fuerza de pares | Parámetros | PPL asentada | Relación con GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (PMX-K16-NP) | Segundo | Ninguna | 76.440.514 | 54,21 | 1,088× |
| PMX-K16 | Segundo | Entrenada | 76.578.318 | 54,24 | 1,089× |
| FO-b-PMX-K16-NP | Primero | Ninguna | 76.440.514 | 53,39 | 1,072× |
| FO-b-PMX-K16 | Primero | Entrenada | 76.578.318 | 53,73 | 1,079× |
| SR2-NP (sin pozos) | Segundo | Ninguna | 76.434.307 | 58,51 | 1,175× |
| Brazo gpt2-matched | — | — | — | 49,81 | 1,000× |

Mejor PPL registrada: 52,26 en el paso 31.000. El autor señala que el lote de evaluación de ese paso es fácil para todas las ejecuciones de la escalera.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 76,4 M de parámetros (unos 306 MB solo de pesos), más el estado del integrador y los búferes de activación; el tamaño del repo es de 0,9 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para entrenamiento o barridos de ablación, A100 o H100 aportan margen, aunque el modelo es pequeño.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o RTX 3050 con 4 GB de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura propia y sin atención, no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; requiere el código del autor para instanciar el integrador y ejecutar la dinámica.
- Latencia y throughput: no disponibles. La inferencia implica integrar un flujo de segundo orden, por lo que el coste por token no es comparable al de un transformer del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (PMX-K16-NP) | 76,4 M | No disponible (eval. a 512) | 54,21 | CC-BY-4.0 | Hugging Face, requiere código propio |
| PMX-K16 | 76,6 M | No disponible (eval. a 512) | 54,24 | CC-BY-4.0 | Hugging Face, misma familia |
| FO-b-PMX-K16-NP | 76,4 M | No disponible (eval. a 512) | 53,39 | CC-BY-4.0 | Hugging Face, misma familia |
| GPT-2 (brazo gpt2-matched) | ~124 M | 1.024 | 49,81 | MIT (GPT-2 original) | Hugging Face, transformers |

La comparación relevante es interna a la escalera SemSimula: el modelo es el mejor de su rama de segundo orden sin fuerza de pares, pero queda un 1,5 % por detrás de su equivalente de primer orden y un 8,8 % por detrás del brazo GPT-2 emparejado. No se dispone de comparaciones con otros modelos no transformer de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no está entrenado ni ajustado para uso en producción, y su licencia CC-BY-4.0 permite uso comercial pero sin garantías de calidad.
- Solo inglés; no hay soporte multilingüe declarado.
- Perplejidad de 54,21, claramente peor que el brazo GPT-2 emparejado (49,81); la calidad de generación será limitada.
- Riesgo elevado de alucinación y de texto incoherente en generaciones largas; no se han publicado evaluaciones de fidelidad, seguridad ni sesgo.
- Sesgos conocidos: no documentados. Al entrenarse sobre OpenWebText, hereda los sesgos de ese corpus web.
- Longitud de contexto efectiva no documentada; las evaluaciones se limitan a bloques de 512 tokens.
- Requiere código específico del autor para cargar y ejecutar el modelo; no es compatible con ecosistemas estándar de inferencia.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados; las comparaciones de perplejidad dependen de lotes de validación concretos y de la metodología de evaluación de la escalera.
- El autor documenta que un modelo entrenado puede depender de un mecanismo que no necesita (la fuerza de pares), lo que advierte contra interpretar la dependencia observada como necesidad causal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2
- Modelo padre PMX-K16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- Variante de primer orden sin fuerza de pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-pm16-pmx16-sr2-fob
- Variante de primer orden con fuerza de pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Variante sin pozos SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de la etapa 3f (configuración y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3f_PMX_K16_Without_Pair_Force.md
