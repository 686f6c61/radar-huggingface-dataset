# dendriteholdings/Ingot-XV-Affine-9B

## Resumen

Ingot-XV-Affine-9B es un modelo de generación de texto publicado por dendriteholdings en formato GGUF, con 8.953.803.264 parámetros y un tamaño de repositorio de 4,1 GB. No es un modelo entrenado desde cero: es el espejo público de la cuantización ganadora de la subred Ingot de Bittensor, un certamen en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él.

El modelo deriva del checkpoint dendriteholdings/Affine-9B-head y fue subido por el minero con hotkey `5HYYnDkm49S6J5dyaZs22XGEDEEttQnDs9VCMEDay6oKmJBR` (uid 190), a partir de la submission `e403d39f-e989-41b2-a6db-5a5bc37e1184`. Los pesos son el upload del minero, byte a byte.

Su relevancia práctica es doble: por un lado, documenta una metodología de evaluación de cuantizaciones basada en la divergencia KL por token frente al profesor en BF16 (0,05460 en su evaluación ganadora, frente a 0,05662 del modelo que destronó); por otro, exige un fork específico de llama.cpp, por lo que no es un GGUF estándar ejecutable con llama.cpp de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (esquema especifico no disponible; requiere fork de llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-XV-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de transformer, número de capas, cabezas de atención, dimensiones ocultas) ni el proceso de preentrenamiento del modelo base dendriteholdings/Affine-9B-head. Lo que sí se documenta es la relación con el modelo base: `base_model_relation: quantized`, es decir, este checkpoint es una cuantización del profesor Affine-9B-head.

El entrenamiento relevante aquí es el proceso de cuantización competitiva de la subred Ingot de Bittensor. Los mineros producen cuantizaciones de un profesor fijo y el validador mide la fidelidad de la distribución de next-token generada por la cuantización frente a la del profesor en BF16, leyendo las mismas respuestas token a token. La métrica es KL(profesor ‖ modelo) sobre los tokens de respuesta, ponderada por la proporción de cada dominio en el conjunto de muestras; valores más bajos indican mayor fidelidad. El layout y el tokenizador del GGUF replican los de dendriteholdings/Ingot-genesis-Affine-9B-4GB, pero los pesos proceden íntegramente del envío del minero.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub y pipeline `text-generation`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Fidelidad de distribución al profesor Affine-9B-head medida con KL por token de respuesta: 0,05460.
- Soporte de plantillas de chat vía `--jinja` en `llama-server`, según el procedimiento del autor.
- No hay información disponible sobre tool calling, function calling, razonamiento multi-paso, capacidad agéntica, multilingüismo, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades específicas de código, matemáticas o uso de etiquetas think.

## Casos de uso

- Evaluación de metodologías de cuantización: el modelo sirve como referencia reproducible para validar métricas de fidelidad KL frente a un profesor BF16, útil a investigadores que estudien compresión de LLM.
- Investigación sobre incentive mecanisms de Bittensor: permite reproducir el pipeline minero-validador de la subred Ingot con una submission real ganadora.
- Servidor de inferencia autocontenido con `llama-server`: el procedimiento documentado (`-ngl 99 -fa on --jinja`) permite desplegar el modelo en un servidor local compatible con una API de chat.
- Aplicaciones conversacionales ligeras en 4 GB: por su huella de repo de 4,1 GB y formato GGUF, encaja en escenarios de chat de baja latencia en GPUs de consumo, siempre que se use el fork requerido.
- Benchmarking de rendimiento de kernels CUDA en llama.cpp: al requerir un commit concreto (`40e2018`) del fork de DendriteLabs, es un buen caso de prueba para validar compilaciones y throughput de kernels CUDA.
- Reproducibilidad de artefactos: el modelo conserva los pesos del minero byte a byte y la submission exacta, lo que permite auditar el proceso de generación de un GGUF subido en un entorno competitivo.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo destronado (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,05460 | 0,05662 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,1 GB en disco y los pesos completos declaran 8.953.803.264 parámetros, por lo que una cuantización de ~4 GB encaja holgadamente en GPUs con 6-8 GB de VRAM.
- GPU recomendadas: no disponibles. El procedimiento del autor indica `-ngl 99` y `-fa on`, es decir, descarga completa de capas en GPU con Flash Attention activado.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas de 8 GB o superiores, siempre que se compile con `-DGGML_CUDA=ON`; no hay cifras oficiales publicadas.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs (commit `40e2018879d328e41cb0695ecaa862755172612c`). El autor advierte explícitamente de que el llama.cpp estándar no ejecuta este GGUF. No se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XV-Affine-9B | 8.953.803.264 | no disponible | KL 0,05460 (frente a profesor, eval propia) | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| dendriteholdings/Ingot-genesis-Affine-9B-4GB | no disponible (tamano de archivo 4 GB) | no disponible | no disponible | no disponible | GGUF en Hugging Face; comparte layout y tokenizador |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | Profesor BF16 de referencia | no disponible | Checkpoint base en el Hub |

No hay información disponible que permita comparar este modelo con alternativas de la misma categoría fuera de la familia Ingot/Affine.

## Limitaciones y advertencias

- Licencia no disponible: no se declaran términos de uso ni permisos de uso comercial, lo que impide asumir su empleo en producción sin contacto con el autor.
- Idiomas no declarados: no hay garantía de cobertura multilingüe.
- Ejecución restringida: no se ejecuta con llama.cpp estándar; requiere el fork de DendriteLabs en el commit `40e2018879d328e41cb0695ecaa862755172612c`, lo que introduce riesgo de mantenimiento y de divergencias de kernels.
- Sesgos y alucinación: no se documentan evaluaciones al respecto; al derivar de un profesor fijo cuantizado, hereda los sesgos y tasas de alucinación del modelo base, sin que se publiquen datos.
- El GGUF depende del layout y tokenizador de Ingot-genesis-Affine-9B-4GB; cambiar de tokenizador o de esquema de cuantización rompe la compatibilidad.
- Los pesos son el upload de un minero en un entorno competitivo; aunque existe auditoría de submission, la responsabilidad última del artefacto recae en el envío original.
- No se documenta longitud de contexto, lo que supone un riesgo directo en despliegues con ventanas largas.
- Ausencia total de benchmarks estándar publicados, lo que limita cualquier comparación de calidad fuera del certamen Ingot.

## Enlaces

- https://huggingface.co/dendriteholdings/Ingot-XV-Affine-9B
- https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- https://github.com/DendriteLabs/llama.cpp
- https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
