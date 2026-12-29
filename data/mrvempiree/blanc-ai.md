# MrVempiree/Blanc-Ai

## Resumen

Blanc-Ai es un modelo de lenguaje de 10,04 millones de parámetros, de arquitectura Transformer decoder-only, entrenado íntegramente desde cero por Lavish Gangwar (usuario MrVempiree), investigador de ciberseguridad. Incluye tokenizador, código de modelo, bucle de entrenamiento y pipeline de datos propios, sin partir de ningún modelo preentrenado ni de pesos ajenos. Su foco declarado es el trabajo autorizado en ciberseguridad y bug bounty, junto con programación, investigación y conocimiento general en inglés e hinglish.

El modelo se entrenó en CPU con NumPy y un kernel C propio para multiplicación de matrices, con vocabulario de 12.000 tokens, dimensión 320, 5 capas, 8 cabezas de atención y una ventana de contexto de solo 96 tokens. El autor lo presenta explícitamente como un modelo de aprendizaje ("learning model"), no como un sistema experto: en el checkpoint publicado las muestras generadas son débiles y a menudo incoherentes, con una pérdida de test retenida de 4,08 tras 2.400 pasos.

Su relevancia no reside en el rendimiento, sino en la transparencia: publica métricas sin redondear, muestra una muestra del dataset, documenta las limitaciones y libera los pesos en formato NumPy `.npz` bajo licencia MIT. Es útil como referencia didáctica de entrenamiento desde cero y como ejemplo de un proyecto pequeño de extremo a extremo reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con self-attention multi-cabeza y bloques MLP |
| Parametros totales | 10,04 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens |
| Tipos de cuantizacion | No disponible (pesos en NumPy `.npz`; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés e hindi (hinglish) |
| Licencia | MIT |
| Formato de pesos | `.npz` (archivo NumPy, `blanc_nano.npz`) |

Otras especificaciones de configuracion:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 12.000 |
| `d_model` | 320 |
| Capas Transformer | 5 |
| Cabezas de atencion | 8 |
| Optimizador | Adam, learning rate 0,0008 |
| Tamano de batch | 12 |
| Pasos de entrenamiento | 2.400 |
| Ejemplos de entrenamiento | 965.647 |
| Ejemplos de test retenidos | 50.824 |
| Perdida de entrenamiento (ultimos 50 pasos) | 4,02 |
| Perdida de test retenida (enmascarada) | 4,08 |

## Arquitectura y entrenamiento

Blanc-Ai es un Transformer decoder-only estándar con atención multi-cabeza y bloques MLP, configuración completa en `config.json`. El entrenamiento se realizó desde cero en CPU con NumPy y un kernel C propio de multiplicación de matrices (`training/sgemm.c`), optimizado con Adam a una tasa de aprendizaje de 0,0008 y batch de 12 durante 2.400 pasos.

El dataset limpio consta de 1.016.471 ejemplos (965.647 de entrenamiento y 50.824 de test), mayoritariamente en hinglish e inglés, sobre metodología de ciberseguridad autorizada y bug bounty, programación en varios lenguajes, investigación y redacción, matemáticas y razonamiento, conocimiento general y resistencia a jailbreaks. Se eliminaron 117.400 filas por duplicados exactos y aproximados, relleno de plantillas y afirmaciones falsas. La pérdida empleada es SFT enmascarada, calculada solo sobre los tokens de respuesta del asistente y el token de fin de secuencia. No se documenta RLHF ni DPO. La proximidad entre pérdida de entrenamiento (4,02) y de test (4,08) sugiere aprendizaje de patrones generales más que memorización, pero el número de pasos es muy reducido para el tamaño del dataset.

## Capacidades

- Generación de texto en inglés e hinglish, con foco en metodología de ciberseguridad autorizada y bug bounty.
- Programación en varios lenguajes y discusión de código, según el contenido del dataset.
- Razonamiento básico y matemáticas elementales (con la salvedad de que el estado actual del checkpoint produce salidas incoherentes).
- Redacción, investigación y comunicación general.
- Contenido de identidad del modelo, reglas y resistencia a jailbreaks incorporado en los datos.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Evaluación didáctica de entrenamiento desde cero: el repositorio permite estudiar un pipeline completo (tokenizador, datos, bucle de entrenamiento en NumPy/C, métricas) en un modelo de 10 millones de parámetros que cabe en cualquier máquina.
- Replicación y experimentación académica: con pesos en `.npz` sin dependencia de frameworks, se puede cargar con NumPy puro y modificar la arquitectura para clases prácticas.
- Prototipado sobre seguridad autorizada (solo como demostración): responde en el dominio de bug bounty y divulgación responsable, aunque la calidad actual no admite uso real.
- Base para fine-tuning futuro: la licencia MIT y el formato abierto permiten reentrenar o continuar el preentrenamiento con datos adicionales.
- Estudio de tokenización multilingüe inglés-hindi: vocabulario de 12.000 tokens diseñado para mezcla hinglish.
- Referencia de documentación honesta: publica pérdidas sin redondear y limitaciones explícitas, útil como modelo de transparencia en proyectos pequeños.
- Investigación sobre resistencia a jailbreaks: el dataset incluye ejemplos diseñados para identidad y reglas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas reportadas son las de entrenamiento: pérdida de entrenamiento (últimos 50 pasos) de 4,02 y pérdida de test retenida enmascarada de 4,08. El autor advierte que las muestras generadas en este checkpoint son débiles y a menudo incoherentes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (10,04 millones de parámetros × 4 bytes); aproximadamente 50 MB en fp16. No hay pesos cuantizados publicados.
- GPU recomendadas: no se requiere GPU; el modelo se entrenó y ejecuta en CPU. Cualquier CPU convencional basta.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en CPU integrada; el cuello de botella no es la memoria sino el rendimiento del modelo.
- Opciones de despliegue: carga directa con NumPy (`np.load` sobre `blanc_nano.npz`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos no es safetensors ni GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blanc-Ai | 10,04 M | 96 tokens | Desde cero, CPU, dataset propio de ~1M ejemplos | MIT | Hugging Face y GitHub |
| GPT-2 small (referencia de tamano) | 124 M | 1.024 tokens | Preentrenado en WebText | MIT (pesos abiertos) | Hugging Face |
| TinyLlama-1.1B (referencia de tamano) | 1,1 B | 2.048 tokens | Preentrenado y afinado en ~3T tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small y TinyLlama es solo orientativa por tamaño o categoría: ambos son órdenes de magnitud mayores y con mucha más exposición de datos, por lo que su calidad generativa no es comparable. No se dispone de modelos comparables de 10 millones de parámetros entrenados desde cero con licencia abierta en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que no es un asistente de producción, no es un experto en ciberseguridad y no sustituye la revisión humana de hallazgos.
- Las salidas generadas son débiles y frecuentemente incoherentes con el checkpoint actual (pérdida de test de 4,08).
- Contexto muy limitado: 96 tokens, insuficiente para conversaciones multi-turno o documentos.
- Población de entrenamiento reducida frente a la escala típica de modelos de lenguaje, con riesgo de alucinaciones y de repetir plantillas.
- Idiomas limitados a inglés e hinglish; no hay evaluación de otros idiomas.
- Contenido de seguridad restringido a pruebas autorizadas; no se garantiza que el modelo rechace peticiones maliciosas en todos los casos.
- Licencia MIT permite uso comercial, pero la calidad actual lo hace inadecuado para ello.
- No hay benchmarks públicos que verifiquen capacidades anunciadas.

## Enlaces

- Hugging Face: https://huggingface.co/MrVempiree/Blanc-Ai
- GitHub: https://github.com/MrVempiree/Blanc-Ai
- Perfil del autor: https://github.com/MrVempiree
- Release de pesos `blanc_nano.npz`: https://github.com/MrVempiree/Blanc-Ai/releases/tag/blanc-ai-model
- Muestra del dataset: `data/dataset_sample.jsonl` (1.000 ejemplos) en el repositorio
- Blueprint de diseño: `docs/BLUEPRINT.md` en el repositorio
- Métricas de entrenamiento: `metrics_xl.json` en el repositorio
- Demo: no disponible
