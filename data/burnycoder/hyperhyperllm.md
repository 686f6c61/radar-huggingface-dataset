# BurnyCoder/HyperHyperLLM

## Resumen

HyperHyperLLM es un experimento de investigación publicado por el usuario BurnyCoder en Hugging Face, que explora el uso de hiperredes (hypernetworks) para generar los pesos de un decodificador de lenguaje en lugar de entrenar directamente ese decodificador. El repositorio contiene pesos en formato safetensors, ocupa 1,3 GB y se publicó el 17 de diciembre de 2026. No dispone de descargas ni likes, y la licencia no está especificada.

El modelo se entrenó sobre el conjunto de datos TinyStories (roneneldan/TinyStories), un corpus de cuentos cortos en inglés pensado para estudiar el aprendizaje de lenguaje a pequeña escala. La model card del autor es explícita sobre el resultado principal: con la tasa de aprendizaje registrada de 0,001, las tres líneas base neuronales superan a HyperHyperLLM en todas las semillas. El modelo tiene un interés fundamentalmente académico como estudio de hiperredes aplicadas a la generación de texto, no como modelo listo para producción.

La relevancia actual es metodológica: el trabajo incluye preregistro, enmiendas de ajuste de tasa de aprendizaje y una auditoría científica independiente, lo que lo convierte en un ejemplo de transparencia experimental en modelos pequeños. No obstante, sus resultados no justifican su adopción en aplicaciones reales frente a un transformer directo de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred que genera los pesos de un decodificador tipo transformer (variante de dos generadores) |
| Parametros totales | 279.040 (configuración HyperHyperLLM de dos generadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

HyperHyperLLM implementa una hiperred que produce los parámetros de un decodificador de lenguaje a partir de una entrada de prompt, en lugar de entrenar el decodificador directamente. La variante principal, denominada "HyperHyperLLM · two generators", emplea dos generadores y suma 279.040 parámetros optimizados. Existe una variante intermedia, "HyperLLM · one generator", con 274.944 parámetros. Las líneas base comparativas son un transformer directo de 229.696 parámetros, tanto con inicialización estándar como con inicio emparejado ("Direct · matched start").

El entrenamiento se realizó sobre TinyStories, con cuentos de igual longitud entre todas las condiciones experimentales. El trabajo combina una tasa de aprendizaje registrada de 0,001 con una búsqueda posterior sobre valores 0,001, 0,002, 0,004, 0,008 y 0,016, seleccionando cada tasa por NLL medio en 512 historias de desarrollo. En la configuración registrada a 0,001, intercambiar las aperturas de los cuentos entre modelos condicionados por prompt cambió la pérdida solo entre +0,0015 y +0,0025 nats por token, frente a +1,43 y +1,73 al intercambiar entradas por token; esto indica que los decodificadores condicionados por prompt eran casi estáticos entre historias a esa tasa. La dependencia del prompt creció con la tasa de aprendizaje (hasta +0,0589 en la variante chunked y +0,0999 en la densa de dos generadores). El trabajo cita el artículo arXiv:1910.07467 (atención de producto escalado escalada) como referencia arquitectónica.

## Capacidades

- Generación de texto autoregresiva en inglés mediante predicción del siguiente token.
- Condicionamiento por prompt: la hiperred produce pesos del decodificador según la apertura de la historia.
- Evaluación cuantitativa mediante NLL y precisión de siguiente token (accuracy).
- Capacidad limitada de seguir la estructura de cuentos cortos al estilo TinyStories.
- No se documentan capacidades de código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación sobre hiperredes y generación dinámica de pesos: el modelo sirve como banco de pruebas reproducible para estudiar si una hiperred puede sustituir al entrenamiento directo de un decodificador.
- Reproducción de experimentos con preregistro: los resultados por semilla, las enmiendas de tasa de aprendizaje y la auditoría independiente permiten replicar y auditar el estudio en un entorno académico.
- Estudio de sensibilidad a la tasa de aprendizaje: la matriz completa de 80 celdas con NLL de desarrollo y test es útil para investigar cómo varía la dependencia del prompt con la tasa de aprendizaje.
- Docencia sobre arquitecturas de hiperredes: el repositorio incluye resultados por semilla y comparaciones entre variantes que facilitan explicar la diferencia entre decodificador directo y decodificador generado.
- Análisis de condicionamiento por prompt: la métrica de intercambio de aperturas de cuento permite medir cuánto depende la salida del prompt frente a la entrada por token.
- Línea base para experimentos a pequeña escala con TinyStories: investigadores que trabajen con TinyStories pueden usar estas cifras (pérdida 3,0588 a tasa 0,001; 2,4712 tras ajuste) como referencia.

## Benchmarks y rendimiento

| Experimento de prompt | Pérdida (↓) | Precisión (↑) | Parámetros | Min/fit |
|---|---:|---:|---:|---:|
| HyperHyperLLM · two generators | 3,0588 | 34,15 % | 279.040 | 1,02 |
| HyperLLM · one generator | 3,0133 | 34,94 % | 274.944 | 0,87 |
| Direct Transformer | 2,9169 | 36,47 % | 229.696 | 0,77 |
| Direct · matched start | 2,8836 | 37,23 % | 229.696 | 0,82 |

Resultados tras ajuste igual de tasa de aprendizaje (selección por NLL de desarrollo en 512 historias):

| Brazo | Tasa seleccionada | NLL dev (media) | NLL test ajustado | NLL test a 0,001 |
|---|---:|---:|---:|---:|
| HyperHyperLLM · two generators | 0,008 | 2,4812 | 2,4712 | 3,0588 |
| HyperLLM · one generator | 0,016 | 2,3936 | 2,3860 | 3,0133 |
| Direct Transformer | 0,016 | 2,3725 | 2,3637 | 2,9169 |
| Direct · matched start | 0,016 | 2,3762 | 2,3691 | 2,8836 |

Cada fila promedia tres semillas de entrenamiento. La precisión cuenta predicciones correctas del siguiente token. El tamaño del decodificador y los cuentos son iguales entre filas; el número de parámetros optimizados y el tiempo de entrenamiento difieren. En la primera semilla, subir la tasa máxima solo de HyperHyperLLM de 0,001 a 0,002 redujo su pérdida de 3,0743 a 2,7722, superando a las líneas base en sus ajustes originales de 0,001 (exploratorio, puntuado sobre test); con ajuste igualado en desarrollo, las tres líneas base vuelven a superarlo.

## Requisitos de hardware

- Modelo de tamaño muy reducido: los parámetros optimizados son 279.040 (decodificador de 229.696 en las líneas base), por lo que la inferencia cabe en cualquier CPU moderna.
- VRAM estimada: inferior a 1 GB en precisión completa; el repositorio pesa 1,3 GB en safetensors.
- GPU recomendadas: no requiere GPU dedicada; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas, pero no se aprovecha el potencial de estas tarjetas.
- Cabe en GPU de consumo y en equipos sin GPU.
- Opciones de despliegue: al estar en PyTorch safetensors, lo habitual es cargarlo con la librería transformers o con código propio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Pérdida (test, 0,001) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| HyperHyperLLM · two generators | 279.040 | Hiperred + decodificador | 3,0588 | No disponible | Hugging Face |
| HyperLLM · one generator | 274.944 | Hiperred + decodificador | 3,0133 | No disponible | Incluido en el estudio |
| Direct Transformer | 229.696 | Transformer directo | 2,9169 | No disponible | Línea base del estudio |
| Direct · matched start | 229.696 | Transformer directo con inicio emparejado | 2,8836 | No disponible | Línea base del estudio |

No se ofrecen comparativas con modelos externos de la misma categoría en la información disponible. La comparación relevante es interna al propio estudio: la hiperred no supera a un transformer directo de menor tamaño de parámetros bajo las condiciones registradas.

## Limitaciones y advertencias

- Rendimiento inferior: con la tasa de aprendizaje registrada de 0,001, las tres líneas base superan a HyperHyperLLM en todas las semillas; tras ajuste igualado, las líneas base siguen ganando (mejor NLL test 2,3637 frente a 2,4712).
- Prompt casi estático: a 0,001, intercambiar las aperturas de los cuentos apenas cambia la pérdida (+0,0015 a +0,0025 nats por token), lo que sugiere que el decodificador condicionado por prompt apenas varía entre historias.
- Entrenamiento solo en inglés y solo con TinyStories (cuentos cortos infantiles), por lo que no se espera generalización fuera de ese dominio.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Riesgo de alucinación no evaluado: no hay mediciones de fidelidad o seguridad.
- Modelo experimental de investigación con 0 descargas y 0 likes; no apto para producción.
- Tasa de aprendizaje de las líneas base en su borde superior de la rejilla (0,016), lo que el propio autor señala como caveat.
- No se documentan longitudes de contexto, cuantizaciones ni formatos de despliegue estándar (GGUF, ONNX).

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/HyperHyperLLM
- Repositorio GitHub: https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation
- Preregistro: https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/preregistration.md
- Caveat de tasa de aprendizaje: https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/reviews/10-sensitivity.md
- Auditoría científica independiente: https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/reviews/16-independent-audit.md
- Enmienda de ajuste de tasa: https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Artículo citado (arXiv:1910.07467): https://arxiv.org/abs/1910.07467
