# maqia/NCM-R0.1-release

## Resumen

NCM R0.1 es una política de manipulación robótica publicada por maqia (Rodrigues y Rodrigues, 2026) basada en Next-Concept Modeling (NCM), un método descrito por Kumbong et al. (Hazy Research, Stanford University). El modelo resuelve el problema de control robótico en tareas de manipulación del benchmark LIBERO: dado un estado visual y propioceptivo y una instrucción en lenguaje natural, genera secuencias de acciones de 10 pasos codificadas de forma jerárquica en cuatro niveles (1, 2, 5 y 10 códigos), de grueso a fino.

La relevancia del modelo está en su enfoque "decidir dónde antes que cómo": en lugar de predecir acciones continuas directamente, primero elige conceptos discretos a distintas granularidades y después los decodifica en acciones. Con 63,98 millones de parámetros en la política, 32,1 millones en el lector de texto y 863.559 en el tokenizador de acciones, el conjunto completo ocupa unos 0,4 GB, lo que lo hace desplegable en hardware modesto.

El modelo se distribuye con licencia Apache 2.0 y pesos en formato PyTorch (`.pt`), acompañados de un paquete Python (`ncm_r01`) y un repositorio de código en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en Next-Concept Modeling (NCM): encoder de imagen DINOv2-small afinado, red auxiliar, núcleo NCM, tokenizador de acciones y lector de texto compacto |
| Parametros totales | 63.977.394 (política) + 32.100.096 (lector de texto) + 863.559 (tokenizador de acciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch float, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (instrucciones de LIBERO en inglés) |
| Licencia | Apache 2.0 (pesos y código); paper bajo CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`), más `SHA256SUMS` y `libero_instructions.npz` |

## Arquitectura y entrenamiento

NCM R0.1 es una política de control robótico que combina un encoder visual (DINOv2-small afinado), una red auxiliar y un núcleo NCM que produce planes jerárquicos. Cada tramo de 10 acciones futuras se escribe como códigos discretos en cuatro niveles (1, 2, 5 y 10 códigos), de grueso a fino; el tokenizador de acciones aprendido (`action_tokenizer/tokenizer.pt`) decodifica esos códigos en acciones continuas. El lector de texto compacto (32,1 M de parámetros, con el tokenizador de SigLIP) procesa las instrucciones en lenguaje natural.

El entrenamiento se realizó con las demostraciones humanas de LIBERO y escenas adicionales generadas a partir de las tareas de LIBERO; según la model card, no se usó ningún caso de test de los benchmarks en el entrenamiento. No se han publicado el código ni los datos de entrenamiento. La entrada de estado es la posición del efector final (3), la orientación como eje-ángulo (3) y las posiciones de las articulaciones del gripper (2); las imágenes son `uint8` (H, W, 3) rotadas 180 grados como en las demostraciones de LIBERO.

## Capacidades

- Generación de planes de acción robóticos a partir de imágenes (cámara principal y de muñeca), estado propioceptivo e instrucciones en lenguaje natural.
- Planificación jerárquica de acciones: representación en cuatro niveles de granularidad (1, 2, 5 y 10 códigos) para tramos de 10 acciones.
- Ejecución mediante el modo `PlainActing` (con parámetro de horizonte, p. ej. `PlainActing(2)`).
- Condicionamiento por instrucciones textuales mediante el lector de texto compacto.
- Orientado a tareas de manipulación del benchmark LIBERO (40 instrucciones precomputadas en `libero_instructions.npz`).
- No dispone de capacidades de generación de texto general, tool calling, agentes conversacionales, visión general ni audio.

## Casos de uso

- Manipulación robótica en entornos LIBERO: el modelo genera planes de acción para tareas como colocar un bol sobre un plato, usando imagen, estado y la instrucción textual como entrada.
- Investigación en políticas jerárquicas: reproduce y evalúa el enfoque NCM (decidir dónde antes que cómo) sobre los benchmarks LIBERO, LIBERO-Plus, LIBERO-MAX y LIBERO-Pro 2.0.
- Prototipado en robótica de escritorio: al ocupar 0,4 GB, puede cargarse en GPUs de consumo para experimentos de control en simulación.
- Evaluación comparativa de políticas: sirve como referencia con resultados publicados (96,2 % en LIBERO, 89,9 % en LIBERO-Plus) frente a otras políticas entrenadas.
- Integración en pipelines de simulación: el paquete `ncm_r01` expone `NCMR01.plan()` y `PlainActing.take()` para insertar el modelo en bucles de control simulados.
- Estudio de tokenización de acciones: el tokenizador de acciones (863.559 parámetros) puede analizarse de forma aislada para investigar la discretización de acciones continuas.

## Benchmarks y rendimiento

Resultados publicados por el autor con estos pesos exactos (no son entradas oficiales de leaderboard):

| Benchmark | Resultado | Modo de actuación |
|---|---|---|
| LIBERO-MAX, 8.000 pares | 68,9 % tras el cambio; 83,0 % sin cambio; el más alto de las 17 políticas entrenadas en el leaderboard del 23 de diciembre de 2026 (dos agentes de código LLM quedan por encima) | plain |
| LIBERO, 2.000 episodios | 96,2 % | plain |
| LIBERO-Plus, 10.030 episodios | 89,9 % (redacción prevista) | plain |
| LIBERO-Pro 2.0 test (dic. 2026) | 69,5 % global | plain + reglas en tiempo de ejecución no incluidas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el conjunto de pesos ocupa 0,4 GB, por lo que la inferencia en float32 debería requerir del orden de 1-2 GB de VRAM (estimación a partir del tamaño del repo, no publicada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM sería suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (p. ej. RTX 3060 o superior), aunque el autor no publica requisitos.
- Opciones de despliegue: paquete Python `ncm_r01` (PyTorch) desde el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos detallados de modelos comparables en la información proporcionada. La model card menciona que NCM R0.1 es la política entrenada con mejor resultado en LIBERO-MAX entre 17 políticas del leaderboard del 23 de diciembre de 2026, por debajo de dos agentes de código LLM, pero no se listan nombres ni métricas de esas alternativas.

| Modelo | Parámetros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCM R0.1 | 63,98 M (política) + 32,1 M (lector de texto) + 863.559 (tokenizador) | No disponible | 96,2 % | Apache 2.0 | Pesos en Hugging Face, código en GitHub |
| Otras políticas del leaderboard LIBERO-MAX (17 entrenadas) | No disponible | No disponible | Inferior a 68,9 % en LIBERO-MAX según la model card | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado específicamente para tareas de manipulación de LIBERO; no es un modelo de propósito general ni un LLM.
- El código y los datos de entrenamiento no se han publicado, lo que limita la reproducibilidad del entrenamiento.
- Los resultados de benchmarks son ejecuciones propias del autor y no entradas oficiales de leaderboard.
- El resultado en LIBERO-Pro 2.0 (69,5 %) se obtuvo con reglas en tiempo de ejecución no incluidas en los pesos, por lo que no es directamente comparable con el modo `plain`.
- Las imágenes deben preprocesarse exactamente como en las demostraciones de LIBERO (uint8, rotadas 180 grados); no se documentan otros formatos.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de las tareas de LIBERO.
- No se especifican requisitos de hardware ni latencias; las estimaciones de VRAM son aproximadas.
- Licencia Apache 2.0 para pesos y código, con archivos LICENSE y NOTICE; el paper está bajo CC BY 4.0.

## Enlaces

- Hugging Face: https://huggingface.co/maqia/NCM-R0.1-release
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25577921
- Repositorio de código: https://github.com/maqiaai-lab/NCM-R0.1
- Página del modelo: https://maqia.ai/research/ncm-r0-1/
