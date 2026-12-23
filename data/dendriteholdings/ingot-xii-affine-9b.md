# dendriteholdings/Ingot-XII-Affine-9B

## Resumen

Ingot-XII-Affine-9B es un modelo de lenguaje de 9B parámetros publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que permanece más cercana a él. El modelo base es dendriteholdings/Affine-9B-head y los pesos publicados son la subida del minero (hotkey `5EpxcWCgBz1jbgtyGe6die4tXzSH9kg27JkeizwynHzMk7ib`, uid 169), byte a byte, sin modificaciones por parte del publicador.

El interés técnico reside en que no es un modelo entrenado desde cero, sino una cuantización optimizada mediante búsqueda competitiva: la métrica de selección es la divergencia KL por token de respuesta frente al profesor en BF16, ponderada por dominio. En su evaluación ganadora obtuvo KL 0,05781 frente al 0,05999 del modelo anterior que superó.

El repositorio ocupa 10,1 GB y se distribuye en formato GGUF con un layout y tokenizador propios (heredados de Ingot-genesis-Affine-9B-4GB) que no ejecuta llama.cpp estándar, sino un fork específico de DendriteLabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Affine-9B-head; detalles de transformer no publicados) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (layout propietario Ingot; no compatible con llama.cpp estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-XII-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo más allá de que deriva de dendriteholdings/Affine-9B-head y de que el artefacto distribuido es una cuantización GGUF con layout y tokenizador heredados de Ingot-genesis-Affine-9B-4GB. El pipeline declarado en el Hub es text-generation y la librería asociada es llama.cpp.

El proceso de obtención no es un entrenamiento convencional: el modelo resulta de un concurso de cuantización en el subnet Ingot de Bittensor. Los mineros producen cuantizaciones de un profesor fijo y el validador selecciona la que minimiza la divergencia KL por token de respuesta respecto al profesor en BF16, agregada por dominio según la proporción de muestras de cada uno. La submission ganadora (`ee108fee-4d85-4250-b10a-9ac76a4c038e`) alcanzó KL 0,05781 frente a 0,05999 del modelo reinante en la misma evaluación. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub, pipeline text-generation).
- Cuantización de alta fidelidad respecto a un profesor BF16, medida mediante KL por token de respuesta.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling ni agentes; no disponible.
- No se documenta soporte multilingüe; no disponible.
- No se documenta modo de razonamiento con etiquetas think; no disponible.

## Casos de uso

- Despliegue de bajo coste de un modelo de 9B en formato GGUF: el artefacto de 10,1 GB permite servir generación de texto en una sola GPU consumer o en CPU con el fork de llama.cpp indicado, reduciendo el coste frente al profesor BF16.
- Evaluación de métodos de cuantización: sirve como referencia pública de una cuantización ganadora en un concurso con métrica objetiva (KL frente al profesor), útil para comparar técnicas de cuantización post-entrenamiento.
- Investigación sobre subnets de Bittensor: el modelo documenta el flujo completo de un subnet de cuantización (minero, submission, validación por KL), por lo que es material de estudio para quien diseñe o audite mecanismos de incentivo.
- Reproducción de benchmarks de fidelidad: al publicarse el valor KL exacto de la evaluación ganadora, permite reproducir la métrica con el mismo commit del fork de llama.cpp (`40e2018`).
- Generación de texto conversacional en entornos con requisitos de huella reducida: 9B en GGUF es adecuado para asistentes locales o prototipos donde no se requiere el profesor completo.
- Base para ajuste fino posterior: al ser un modelo de 9B en formato abierto (licencia no disponible, ver advertencias), puede servir de punto de partida para fine-tuning si la licencia lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la métrica de fidelidad al profesor:

| Metrica | Ingot-XII-Affine-9B | Modelo reinante superado |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,05781 | 0,05999 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 10,1 GB, por lo que se requiere al menos ese espacio en memoria (GPU o RAM) para cargar los pesos; el margen adicional para contexto y KV cache no está documentado.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, cabría en GPUs consumer de 12-16 GB o superiores, pero no se confirma.
- Cabe en GPU consumer: previsiblemente sí en modelos con 12 GB o más de VRAM, aunque no está verificado en la documentación.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs, commit `40e2018879d328e41cb0695ecaa862755172612c`. El comando documentado es `build/bin/llama-server -m Ingot-XII-Affine-9B.gguf -ngl 99 -fa on --jinja`, compilado con `-DGGML_CUDA=ON`. llama.cpp estándar no ejecuta este GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XII-Affine-9B | 8,95B | no disponible | KL 0,05781 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Affine-9B-head (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos de 9B de uso general) en parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento del profesor.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo.
- Requiere un fork específico de llama.cpp (DendriteLabs, commit `40e2018`): llama.cpp estándar no carga el GGUF, lo que limita la portabilidad y el soporte de herramientas (vLLM, Ollama, TGI no están documentados como compatibles).
- El modelo es una cuantización de un profesor: hereda los sesgos y el riesgo de alucinación del profesor, y añade el error de cuantización medido por KL (0,05781), que puede acumularse en generaciones largas.
- Los pesos son la subida literal de un minero de Bittensor: no hay auditoría de seguridad ni de contenido documentada por parte del publicador.
- No se documentan capacidades de tool calling, agentes ni multilingüismo; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XII-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Layout y tokenizador de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
