# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-vfmix` es un modelo de lenguaje de investigación de 76,6 millones de parámetros desarrollado por el usuario `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: elimina por completo el bloque de atención y lo sustituye por un modelo de energía basado en mecánica lagrangiana, con un potencial escalar conservativo y fuerzas de par derivadas de una mezcla de tres gaussianas sobre los tokens anteriores. Forma parte de un estudio escalonado ("ladder") pre-registrado que compara variantes de la misma receta con presupuesto de tokens idéntico.

Esta variante concreta (F3.1-mix, generación 3) sustituye el enrutado top-16 de la fuerza de par por una mezcla sin router calculada mediante 256 características aleatorias fijas (random Fourier features) en tiempo lineal. El objetivo es medir si se puede recuperar casi todo el beneficio de la fuerza de par eliminando el score head y el enrutado, con menor coste de paso y de memoria. El modelo se entrenó sobre OpenWebText en inglés y alcanza una perplejidad de validación de 57,91, a un 0,26 % de la variante con enrutado.

Es relevante ahora porque documenta de forma cuantitativa un diseño alternativo al transformer (sin atención, con geometría riemanniana y dinámica conservativa) y porque publica predicciones pre-registradas con sus resultados, algo poco habitual en este tipo de modelos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de energia con potencial escalar conservativo y fuerza de par en espacio de Fock (parFLM, mean-field pair force) |
| Parametros totales | 76.585.590 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria pytorch); repo de 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula y se describe como un "conservative language model": en lugar de atención, modela la secuencia mediante un potencial escalar y fuerzas de par entre tokens, integradas con un esquema de dinámica (se citan BAOAB, cFC y geometría riemanniana con métrica de Jacobi). La fuerza de par de esta variante es una mezcla de tres términos gaussianos en la distancia entre cada token y todos los tokens anteriores, evaluada mediante 256 características aleatorias fijas (random Fourier features) en tiempo lineal, sin score network ni enrutado top-16. Cada término tiene su ancho de banda y su peso; la proyección de distancia es de 32 × 384, con una matriz de 17 × 17 por cabeza. La arquitectura incluye un paso rígido dividido ("split stiff-mode step") y etiquetas think asociadas al modelo conservativo.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512) con el schedule WSD del estudio, en una sola sesión sin reinicios. Se ejecutó en una A100 de 80 GB de Colab: mediana de 0,68 s por paso (0,75× respecto a la variante con enrutado, 0,901 s) y pico de memoria de 18,0 GB (0,70× respecto a 25,8 GB). El modelo tiene 13.480 parámetros más que F3.1 por la proyección de distancia y los parámetros de la mezcla; el score head y la red de distancia del router permanecen en el modelo pero no se usan.

## Capacidades

- Generacion de texto autoregresiva en ingles con bloques de 512 tokens.
- Modelado de lenguaje basado en energia conservativa, con dinamica lagrangiana en lugar de atencion.
- Razonamiento de secuencia mediante fuerzas de par sobre todos los tokens anteriores (mean-field), sin enrutado.
- Capacidad multilingue: limitada al ingles segun la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: etiquetas think en el diseno del modelo; no se documentan vision, audio ni modo de pensamiento explicito adicional.

## Casos de uso

- Investigacion sobre arquitecturas alternativas al transformer: el modelo sirve como punto de comparacion controlado (mismo dataset, schedule, batches y semilla que F3.1 y VF0) para medir el efecto de la fuerza de par sin router.
- Estudios de ablacion de mecanismos: permite aislar el coste y el beneficio del enrutado frente a una mezcla mean-field en tiempo lineal, con metricas de perplejidad y de coste por paso.
- Experimentos de modelos de energia y fisica computacional: util como base para probar integradores (BAOAB, cFC) y metricas riemannianas en modelado de lenguaje.
- Reproduccion de estudios pre-registrados: las predicciones MA1-MA6 y sus resultados permiten validar protocolos de evaluacion y criterios de exito.
- Prototipado de generacion de texto en ingles a pequena escala: 76,6 M de parametros y 0,6 GB de repo permiten experimentar en una sola GPU.
- Docencia y formacion en modelado generativo no transformer: ejemplo con codigo PyTorch y pesos publicados para ilustrar modelos basados en energia.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Modelo | Fuerza de par | Parametros | PPL validacion (OpenWebText, bloque 512) | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| **Este modelo (F3.1-mix)** | Mezcla sobre todos los tokens anteriores (256 random features) | 76.585.590 | **57,91** | — |
| F3.1 | Enrutada: 16 tokens anteriores elegidos por score head | 76.572.110 | 57,76 | +0,26 % |
| VF0 | Ninguna | 76.434.307 | 61,06 | −5,16 % |
| gpt2-matched (transformer, L = 8) | — | No disponible | 49,81 | +16,26 % |

Notas del autor: la PPL "settled" es la media de las tres ultimas evaluaciones (57,94; 57,94; 57,85) en los pasos 31.500, 32.000 y 32.500; mejor valor 56,19 en el paso 31.000. La mezcla recupera 0,95 del valor de la fuerza de par enrutada. Predicciones pre-registradas MA1-MA6: todas HIT (PPL ≤ 58,59; dentro del 1 % de F3.1; tiempo de paso ≤ 0,80×; memoria pico ≤ 0,85×; sin pasos saltados y 1 de 650 con norma de gradiente > 1,0; término mas estrecho con estrechez > 10 en capa 0, valor medido ~1.700).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,6 GB, por lo que los pesos en precision de entrenamiento rondan ese tamano.
- Entrenamiento documentado en una A100 de 80 GB (Colab), con pico de memoria de 18,0 GB.
- GPU recomendadas: A100 80 GB para entrenamiento; para inferencia, cualquier GPU consumer con al menos ~1-2 GB de VRAM deberia bastar por el tamano del modelo, aunque no hay datos publicados.
- Cabe en GPU consumer: si, por tamano (76,6 M de parametros), aunque no se documentan pruebas.
- Opciones de despliegue: libreria PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se publica el coste de entrenamiento: mediana de 0,68 s por paso en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (F3.1-mix) | 76,6 M | No disponible | 57,91 | CC-BY-4.0 | Hugging Face, PyTorch |
| F3.1 (routed) | 76,6 M | No disponible | 57,76 | CC-BY-4.0 | Hugging Face |
| VF0 (sin fuerza de par) | 76,4 M | No disponible | 61,06 | CC-BY-4.0 | Hugging Face |
| gpt2-matched (transformer, L = 8) | No disponible | No disponible | 49,81 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de otros idiomas.
- La perplejidad de validacion (57,91) es un 16,26 % peor que la del transformer emparejado gpt2-matched (49,81), segun los propios datos del autor.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false`).
- Es un modelo de investigacion de 76,6 M de parametros; no hay informacion sobre calidad de generacion, alucinaciones ni sesgos.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- No hay datos de cuantizacion, contexto maximo ni opciones de despliegue en servidores de inferencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos del dataset OpenWebText.
- El modelo conserva en sus pesos el score head y la red de distancia del router aunque no los usa, lo que anade parametros muertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-vfmix
- F3.1 (variante con fuerza de par enrutada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- VF0 (sin fuerza de par): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi
- gpt2-matched (transformer emparejado): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion mean-field pair force (generacion 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Notas del estudio (repositorio): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
