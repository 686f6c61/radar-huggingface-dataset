# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-vfmix` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula. Se trata de un modelo de lenguaje "conservativo" de tercera generación, no transformer y sin mecanismos de atención, formulado como un modelo basado en energía con un potencial escalar y dinámica lagrangiana. El problema que aborda es la ablación de mecanismos: comparar, con presupuesto de tokens idéntico, distintas variantes de una fuerza de pares que modela interacciones entre tokens.

La variante concreta que nos ocupa sustituye el enrutado top-16 por una mezcla de tres términos gaussianos calculados sobre todos los tokens anteriores mediante 256 características aleatorias fijas (random Fourier features), en tiempo lineal y sin red de puntuación. Con 76.585.590 parámetros y entrenado sobre 532.480.000 tokens de OpenWebText, obtiene una perplejidad de validación de 57,91 a bloque 512, a solo un 0,26 % de la variante con enrutado y a un 0,75 del tiempo por paso y un 0,70 de la memoria pico de esta.

Su relevancia es fundamentalmente metodológica: es un estudio pre-registrado de ablación de mecanismos con predicciones confirmadas antes de evaluar, y demuestra que una fuerza de pares sin router recupera el 0,95 del valor de la versión enrutada con menor coste computacional. No es un modelo pensado para producción, sino para investigación en arquitecturas libres de atención con memoria de inferencia constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención (energy-based, potencial escalar, mecánica lagrangiana, espacio de Fock, fuerza de pares de campo medio con random Fourier features) |
| Parametros totales | 76.585.590 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula y se describe como un "conservative language model" formulado mediante mecánica lagrangiana: el modelo define un potencial escalar y la dinámica se integra con un esquema tipo BAOAB (integrador de dinámica de Langevin), con geometría riemanniana (geodésicas de Jacobi y métrica de Jacobi) y un tratamiento de espacio de Fock. No emplea atención; la inferencia tiene memoria constante. La innovación concreta de esta variante es la "fuerza de pares de campo medio sin router": por cabeza, el potencial de pares es el producto de los códigos de tipo de los dos tokens multiplicado por una mezcla de tres términos gaussianos en su distancia, calculada sobre cada token anterior a través de 256 características aleatorias fijas en tiempo lineal, en lugar de la selección top-16 de una cabeza de puntuación.

El entrenamiento se realizó en una única sesión sobre exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) de OpenWebText, con el calendario WSD de la escalera de ablación y la misma semilla, datos y lotes que las variantes F3.1 (con fuerza enrutada) y VF0 (sin fuerza de pares). Se registraron 32.500 pasos sin reinicios; un solo paso de 650 con norma de gradiente superior a 1,0 (1,0007 en el paso 700), frente a los 4 de F3.1. El modelo conserva en sus pesos la cabeza de puntuación del router y la red de distancias de las cabezas, aunque no se utilizan. La evaluación "settled" es la media de las tres últimas evaluaciones (57,94; 57,94; 57,85) en los pasos 31.500, 32.000 y 32.500; el mejor valor fue 56,19 en el paso 31.000.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), evaluada mediante perplejidad sobre OpenWebText.
- Modelado de lenguaje autorregresivo con memoria de inferencia constante, gracias a su arquitectura sin atención.
- Inferencia en tiempo lineal respecto a la longitud de secuencia mediante random Fourier features.
- Capacidad de investigación: ablación de mecanismos con predicciones pre-registradas y comparación controlada de variantes.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de comparación controlado para estudiar si una fuerza de pares de campo medio puede sustituir a un router top-k en modelos conservativos, con presupuesto de tokens idéntico.
- Ablación de mecanismos reproducible: permite replicar el estudio pre-registrado (predicciones MA1-MA6) y verificar que la mezcla gaussiana de tres términos recupera el 0,95 del valor de la fuerza enrutada.
- Estudio de eficiencia computacional: su coste de 0,68 s por paso y 18,0 GB de memoria pico en A100 80 GB lo hace útil para medir el compromiso entre calidad (perplejidad) y coste frente a la variante enrutada (0,901 s y 25,8 GB).
- Experimentos de memoria constante: al no usar atención, es adecuado para probar inferencia con memoria acotada en secuencias largas, aunque la evaluación publicada se limita a bloque 512.
- Docencia y divulgación de modelos basados en energía: ilustra de forma concreta cómo se formula un modelo de lenguaje con potencial escalar, integrador BAOAB y geometría riemanniana.
- Línea base en estudios de escalado ("ladder study"): sirve como referencia intermedia entre VF0 (sin fuerza de pares, PPL 61,06) y F3.1 (enrutada, PPL 57,76) para calibrar recetas de entrenamiento.
- No se recomienda su uso en aplicaciones de producción orientadas a usuario final, dado su carácter de investigación y su limitada documentación de robustez.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados):

| Modelo | Fuerza de pares | Parámetros | PPL settled (OpenWebText, bloque 512) | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| **Este modelo** | Mezcla sobre todos los tokens anteriores | 76.585.590 | **57,91** | — |
| F3.1 | Enrutada: 16 tokens anteriores elegidos por cabeza de puntuación | 76.572.110 | 57,76 | +0,26 % |
| VF0 | Ninguna | 76.434.307 | 61,06 | −5,16 % |
| gpt2-matched (transformer, L = 8) | — | No disponible | 49,81 | +16,26 % |

Métricas de entrenamiento y eficiencia declaradas:

| Métrica | Valor |
|---|---|
| Tokens de entrenamiento | 532.480.000 (32.500 pasos × 32 × 512) |
| Tiempo mediano por paso | 0,68 s (A100 80 GB; 0,75× el de la fuerza enrutada, 0,901 s) |
| Memoria pico registrada | 18,0 GB (0,70× la de la fuerza enrutada, 25,8 GB) |
| Predicciones pre-registradas | MA1-MA6: todas HIT |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que los pesos en precisión de entrenamiento rondarían esa cifra y el modelo cabría holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizó en una Colab A100 80 GB; para inferencia no se documentan requisitos específicos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,6 GB), aunque no se publican mediciones.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es `pytorch`, por lo que el despliegue requeriría código propio del autor.
- Latencia y throughput: no disponibles para inferencia; solo se reporta el tiempo por paso de entrenamiento (0,68 s mediano en A100 80 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (mezcla, sin router) | 76.585.590 | No disponible | 57,91 | CC-BY-4.0 | Hugging Face |
| F3.1 (fuerza enrutada top-16) | 76.572.110 | No disponible | 57,76 | CC-BY-4.0 | Hugging Face |
| VF0 (sin fuerza de pares) | 76.434.307 | No disponible | 61,06 | CC-BY-4.0 | Hugging Face |
| gpt2-matched (transformer, L = 8) | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

La comparación relevante es interna a la escalera de ablación: frente a F3.1, este modelo pierde un 0,26 % de perplejidad pero reduce el tiempo por paso a 0,75× y la memoria pico a 0,70×; frente a VF0, gana un 5,16 % de perplejidad, lo que equivale a recuperar 0,95 del valor de la fuerza de pares enrutada. El transformer emparejado (gpt2-matched) obtiene mejor perplejidad (49,81), pero con un coste arquitectónico distinto y sin las propiedades de memoria constante.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- La perplejidad declarada (57,91) está marcada como `verified: false` en el `model-index`.
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- La evaluación se limita a bloque 512 sobre OpenWebText; no se reportan resultados en tareas downstream (MMLU, HumanEval, GSM8K u otras).
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios fuera de OpenWebText.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo no está diseñado ni validado para ello.
- No se documentan formatos de cuantización ni integraciones con motores de inferencia estándar, lo que dificulta su despliegue.
- El modelo conserva parámetros no utilizados (cabeza de puntuación del router y red de distancias), lo que puede confundir a quien inspeccione los pesos.
- Las referencias de tiempo y memoria favorecen a la fuerza enrutada, según el propio autor, porque la sonda de la variante enrutada se ejecutó sin los monitores de la ejecución completa.
- La predicción MA6 se cumplió "pero no como se pretendía": el término más estrecho de la mezcla termina con un peso casi nulo y se ha "apagado" a sí mismo, lo que sugiere que la mezcla de tres términos podría reducirse en la práctica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix
- Variante F3.1 (fuerza enrutada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante VF0 (sin fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- Brazo transformer emparejado (gpt2-matched): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección de la generación 3 (mean-field pair force): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Notas del brazo de la mezcla (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
