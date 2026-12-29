# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-topk64-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-xinc-topk64-sr2` (abreviado SR2-NC-PFK64) es un modelo de lenguaje de investigación de 76.387.790 parámetros desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo (energy-based) formulado como un sistema de mecánica lagrangiana con un potencial escalar, métrica de Jacobi y geodésicas riemannianas. El modelo se entrena sobre OpenWebText en inglés con el objetivo de estudiar si la arquitectura puede igualar a los transformers sin bloque de atención.

El modelo es un brazo de un estudio de ablación preinscrito ("ladder study") de tercera generación. Concretamente, es la variante SR2 (contexto por media móvil, sin término de contenido) en la que el router de la fuerza de pares conserva los 64 tokens anteriores con mayor puntuación en lugar de 16 (`TOP_K = 64`). La pregunta de investigación era si ampliar el número de fuentes que el router conserva limita la lectura de tokens previos por contenido.

Su relevancia es puramente científica y negativa: el experimento se detuvo en el paso 15.000 por su regla preinscrita, con una perplejidad de validación de 92,74 frente a 90,56 de la variante de referencia SR2-NC (un 2,38 % peor). El hallazgo es que cuadruplicar las fuentes no aporta ganancia. El checkpoint publicado es un estado intermedio de entrenamiento, no un modelo terminado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer (sin bloque de atención); formulación lagrangiana con potencial escalar, métrica de Jacobi y geodésicas riemannianas; integrador BAOAB; contexto por canales de media móvil; fuerza de pares con router top-k |
| Parámetros totales | 76.387.790 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia semsimula de "conservative language models": en lugar de un transformer con atención, el modelo se describe como un sistema físico con un potencial escalar anisotrópico gaussiano, canales de contexto basados en media móvil y una fuerza de pares en la que un router selecciona los tokens anteriores que se leen por contenido. En esta variante concreta (`TOP_K = 64`) el router conserva las 64 fuentes anteriores con mayor puntuación, frente a 16 en SR2-NC; según la model card, el número de fuentes no cambia la forma de ningún parámetro, por lo que ambos brazos tienen exactamente el mismo recuento (76.387.790) y parten de pesos idénticos. Entre las etiquetas técnicas figuran `fock-space`, `parflm`, `cfc`, `baoab`, `fully-conservative`, `riemannian-geodesics` y `jacobi-metric`.

El entrenamiento usa el dataset `Skylion007/openwebtext` en inglés, con bloques de 512 tokens, tamaño de lote 32 y una tasa de aprendizaje que calienta hasta el paso 1.625 y se mantiene en su pico (1,2e-03) hasta el paso 21.125. El checkpoint publicado ha visto 245.760.000 tokens (15.000 pasos × 32 × 512) de los 532.480.000 previstos; la ejecución se interrumpió en el paso 15.740 tras 257.884.160 tokens, en plena meseta de tasa de aprendizaje y antes de la fase de decaimiento. No se menciona RLHF ni DPO. La comparación con SR2-NC se hace emparejada por paso y semilla, con las mismas ventanas de evaluación.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Modelado de lenguaje autorregresivo evaluado mediante perplejidad sobre ventanas de validación de OpenWebText.
- Raçonamiento y matemáticas: no disponible (no se documentan evaluaciones específicas).
- Generación de código: no disponible.
- Visión o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: es un modelo de investigación con objetivo de estudio de mecanismos; no se documentan modos especiales como thinking mode.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de datos reproducible en el estudio de ablación sobre cómo el router top-k y el tamaño de las fuentes afectan a la lectura por contenido; se usaría para replicar o extender el análisis de la regla de parada.
- Estudio de límites de memoria en modelos conservativos: permite analizar si la codificación mediante potencial escalar con métrica de Jacobi puede modelar dependencias a distancia sin atención, mediante evaluación de perplejidad.
- Reproducción de experimentos preinscritos: el repositorio del paper incluye scripts como `debug/paired_gap.py` para calcular la brecha emparejada entre brazos; el modelo es el artefacto de un brazo que sirvió para validar el protocolo.
- Enseñanza de física aplicada a aprendizaje automático: el modelo ilustra cómo se integra un potencial gaussiano anisotrópico y un integrador BAOAB en un modelo de lenguaje, útil en seminarios y cursos.
- Punto de referencia negativo (baseline) para futuras variantes: al ser un caso donde el aumento de `TOP_K` no mejora el resultado, sirve como cota inferior documentada frente a la que comparar nuevos experimentos.
- Análisis de coste computacional en CPU: con 76,4M de parámetros y 0,3 GB de pesos, es viable para pruebas de integración y depuración de la formulación lagrangiana sin recurrir a grandes recursos.

## Benchmarks y rendimiento

Únicas métricas publicadas: perplejidad de validación con bloque de 512 sobre las ventanas de OpenWebText, en una única evaluación por paso y emparejada con SR2-NC.

| Paso | Fase de tasa de aprendizaje | SR2-NC | Este modelo (PFK64) | Brecha emparejada (nats) |
|---:|---|---:|---:|---:|
| 500 | calentamiento | 462,73 | 465,65 | +0,006 |
| 1.000 | calentamiento | 243,23 | 242,50 | −0,003 |
| 2.500 | pico | 136,92 | 136,77 | −0,001 |
| 5.000 | pico | 112,22 | 113,28 | +0,009 |
| 7.500 | pico | 100,32 | 101,78 | +0,014 |
| 10.000 | pico | 95,45 | 97,42 | +0,020 |
| 12.500 | pico | 95,61 | 97,86 | +0,023 |
| 13.500 | pico | 88,39 | 90,34 | +0,022 |
| 15.000 | pico | 90,56 | 92,74 | +0,024 |
| 15.500 | pico | 92,91 | 95,07 | +0,023 |

Regla de parada: brecha emparejada = 100·ln(P₆₄/P₁₆), y se detiene en el paso 15.000 salvo que la media entre los pasos 10.000 y 15.000 sea inferior a −0,5 %. La media resultante fue +2,27 % (empeoramiento de entre +1,96 % y +2,67 % en las 11 evaluaciones). Resumen por fases (centésimas de nat por token): 500–2.500: −0,07 validación / −0,26 entrenamiento; 3.000–5.000: +0,41 / +0,38; 5.500–9.500: +1,43 / +1,45; 10.000–15.000: +2,27 / +2,27. SR2-NC completó el plan y terminó en 75,54, frente a 58,32 de SR2 con término de contenido. No hay resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible en la model card; con 76,4M de parámetros en pesos de precisión estándar serían del orden de unos cientos de MB (no confirmado por el autor).
- GPU recomendadas: no especificadas. Por tamaño, el modelo no requiere una GPU de gama alta, pero la model card no documenta requisitos.
- ¿Cabe en GPU de consumo? Por número de parámetros, es previsible que sí en cualquier GPU de consumo actual, pero no hay verificación publicada.
- Opciones de despliegue: librería `pytorch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; además, al ser una arquitectura no transformer con integrador BAOAB, no es compatible con el pipeline estándar de llama.cpp ni de vLLM sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Perplejidad (OpenWebText, paso comparable) |
|---|---:|---|---|---|---|
| SR2-NC-PFK64 (este) | 76.387.790 | 512 | Conservativa, sin atención, top-k = 64 | CC-BY-4.0 | 92,74 (paso 15.000), 90,34 mejor |
| SR2-NC | 76.387.790 | 512 | Conservativa, sin atención, top-k = 16 | CC-BY-4.0 | 90,56 (paso 15.000); 75,54 al final |
| SR2 (con término de contenido) | 76.387.790 | 512 | Conservativa, sin atención, con término de contenido | CC-BY-4.0 | 58,32 al final |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio: la model card indica explícitamente que "no es un modelo terminado" y que las perplejidades son valores de mitad de entrenamiento.
- Rendimiento inferior a la referencia del mismo estudio: empeora a SR2-NC en el 100 % de las evaluaciones entre los pasos 10.000 y 15.000 (+1,96 % a +2,67 %), y acumula una brecha media de +2,27 %.
- Riesgo de alucinación y calidad de generación: no evaluados; no hay datos de generación libre, solo perplejidad.
- Sin atención: las arquitecturas sin bloque de atención pueden tener peor recuperación de dependencias a larga distancia; esto no está cuantificado aquí.
- Conexto limitado a bloques de 512 tokens, sin evidencia de extensiones.
- Solo inglés.
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribución; el autor no impone restricciones adicionales que consten en la model card.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de cuantización, por lo que no es apto para una evaluación de producto sin trabajo adicional.
- Repositorio con 0 descargas y 0 likes; no hay verificación de terceros sobre los resultados.
- Las etiquetas técnicas incluyen "screened", "pre-registered" y "matched-token-budget", lo que indica un protocolo de experimentación controlado, pero no es una garantía de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-topk64-sr2
- Modelo de referencia SR2-NC: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- Colección "semantic-simulation-gen-3-channels-without-content-term": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Repositorio del paper (script de brecha emparejada): https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/debug/paired_gap.py
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
