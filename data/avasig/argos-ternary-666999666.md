# AvaSiG/ARGOS-Ternary-666999666

## Resumen

ARGOS Ternary es un checkpoint de investigación publicado por el usuario AvaSiG en Hugging Face. Se trata de un modelo de lenguaje experimental entrenado desde cero con pesos y activaciones ternarios (trits con signo almacenados como int8) sobre una GPU Kaggle Tesla T4. El modelo publicado contiene 949.416 parámetros reales, muy lejos del objetivo declarado de 666.999.666 parámetros que da nombre al repositorio. La model card es explícita al respecto: el checkpoint actual no debe confundirse con ese objetivo, y el agente online completo y el MoE grande son hitos futuros, no funcionalidades terminadas.

El modelo emplea una arquitectura de transformer causal con cinco bloques cúbicos ("causal cube blocks") y dimensión oculta H=192, con un tokenizador BPE a nivel de byte de 1024 tokens y una longitud de contexto de 96 tokens. El entrenamiento se realizó sobre el dataset público `AvaSiG/argos-canonical` (316 documentos de entrenamiento y 125 de validación, disjuntos por fuente). Su relevancia es puramente investigadora: explora el entrenamiento de extremo a extremo con pesos ternarios y cuantización extrema, no la competición con modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con cinco bloques "cube", H=192 |
| Parametros totales | 949.416 (checkpoint publicado); objetivo declarado 666.999.666 |
| Parametros activos | No aplica al checkpoint publicado (MoE de 4 expertos y 1.296.044 parámetros entrenado aparte, no incluido) |
| Longitud de contexto | 96 tokens |
| Tipos de cuantizacion | Pesos ternarios (trits con signo almacenados como int8, sin empaquetar) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | No disponible (la model card indica uso para investigación y que no se implica licencia para redistribuir datos de terceros) |
| Formato de pesos | `model.pt` (checkpoint PyTorch personalizado, no compatible con AutoModel de Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de cinco bloques con dimensión oculta H=192 y pesos/activaciones ternarios. Los trits con signo se almacenan como int8 sin empaquetar, lo que implica que el ahorro real de memoria frente a un modelo de precisión completa no se está aprovechando en el formato actual (el empaquetado está pendiente según la model card). El tokenizador es un BPE a nivel de byte de 1024 tokens, y el contexto es de 96 tokens. El checkpoint publicado contiene únicamente los pesos de inferencia compactos; los estados completos de entrenamiento (pesos latentes, optimizador, RNG, paso, huellas de datos y manifiestos) permanecen en un notebook privado de Kaggle.

El entrenamiento se realizó en dos fases sobre GPU Kaggle Tesla T4. La GPU V1 ejecutó 400 actualizaciones, alcanzando 6,8908 bits/token y un 12,3067% de top-1 en predicción de siguiente token sobre 49.152 predicciones retenidas; un control ordinario obtuvo 7,7187 bits/token (con tasas de aprendizaje distintas, por lo que el autor no reclama ventaja universal). La GPU V2 añadió 2.400 actualizaciones, con un mejor resultado de 6,60375 bits/token y 14,4267% de top-1; con el bloque cúbico desactivado se obtuvo 6,86014 bits/token. El autor indica explícitamente que no se reclama competencia conversacional. También se probó un MoE de cuatro expertos con OR (1.296.044 parámetros) que obtuvo 32/96 de top-1 frente a 29/96 del OR, y una prueba de acción con cabeza compartida de 38/96 frente a 92/96 del controlador compuesto anterior; ninguno fue aceptado ni forma parte de los pesos publicados.

## Capacidades

- Generación de texto autoregresiva básica en ruso e inglés, con vocabulario BPE de 1024 tokens.
- Predicción de siguiente token sobre el dataset de investigación `argos-canonical`.
- Soporte experimental de "causal cube blocks" (bloques cúbicos) que pueden desactivarse.
- El autor advierte que el modelo es exploratorio y puede producir texto incoherente; no se reclama competencia conversacional.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- La model card menciona un "action guard" y comprobaciones externas de permisos que deben mantenerse activas, pero no describe capacidades de agente funcionales en este checkpoint.

## Casos de uso

- Investigación sobre entrenamiento ternario: reproducir el pipeline de entrenamiento con pesos y activaciones ternarios sobre GPU de gama media (T4) para estudiar la viabilidad de la cuantización extrema desde el inicio del entrenamiento.
- Estudio de tokenizadores de vocabulario reducido: analizar el comportamiento de un BPE de 1024 tokens en tareas de modelado de lenguaje con contexto muy corto (96 tokens).
- Benchmark de referencia para arquitecturas "cube": comparar el efecto de activar y desactivar los bloques cúbicos sobre bits/token y top-1 en un dataset controlado.
- Pruebas de formato de pesos personalizado: validar el cargador `model.py` y el formato `model.pt` con trits almacenados como int8 antes de implementar empaquetado.
- Experimentos de MoE ternario: usar el código y las métricas del MoE de cuatro expertos (1.296.044 parámetros) como línea base para investigar mezclas de expertos con pesos ternarios.
- Docencia y divulgación: ilustrar de forma práctica las limitaciones de los modelos de lenguaje de muy pequeño tamaño y vocabulario reducido, con métricas honestas de bits/token y top-1.

## Benchmarks y rendimiento

| Metrica | GPU V1 | GPU V2 | Control / variante |
|---|---|---|---|
| Bits por token | 6,8908 | 6,60375 (mejor) | 7,7187 (control ordinario, LR distinto) |
| Top-1 siguiente token | 12,3067% (49.152 predicciones) | 14,4267% | 6,86014 bits/token con cubo desactivado |
| Prueba de acción (cabeza compartida) | 38/96 | — | 92/96 (controlador compuesto anterior) |
| MoE 4 expertos OR (1.296.044 params) | 32/96 top-1 | — | 29/96 (OR), no aceptado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint tiene 949.416 parámetros almacenados como int8 (menos de 1 MB de pesos) más el tokenizador y el runtime de PyTorch.
- GPU recomendadas: cualquiera con soporte PyTorch; el entrenamiento se realizó en una Kaggle Tesla T4. No requiere GPU de gama alta.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y también en CPU, como demuestra el comando de inferencia local con `--device cpu`.
- Opciones de despliegue: inferencia local con PyTorch y `tokenizers` mediante `model.py`; el formato es personalizado y no es compatible con AutoModel de Transformers, por lo que no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El contexto de 96 tokens y el tamaño reducido sugieren latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ARGOS Ternary (este) | 949.416 | 96 | No disponible | Hugging Face, checkpoint de investigación |
| BitNet b1.58 (referencia ternaria) | 700M–3.9B | 2048+ | MIT (repositorio de investigación de Microsoft) | Pesos y código públicos |
| Modelos TinyStories / nanoGPT de tamaño similar | 1M–10M | 128–256 | Variable | Repositorios públicos de investigación |

La comparativa es orientativa: ARGOS Ternary es un checkpoint de investigación de menos de un millón de parámetros con contexto de 96 tokens, por lo que no es directamente comparable con modelos ternarios de escala Billones como BitNet b1.58. No se dispone de datos de benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- El checkpoint publicado tiene 949.416 parámetros, no los 666.999.666 que sugiere el nombre del repositorio; el autor lo advierte explícitamente.
- El modelo es exploratorio y puede producir texto incoherente; no se reclama competencia conversacional.
- Contexto muy limitado (96 tokens) y vocabulario reducido (1024 tokens), lo que restringe severamente las tareas realistas.
- Los pesos ternarios se almacenan como int8 sin empaquetar, por lo que no se aprovecha el ahorro de memoria esperado de la cuantización ternaria.
- Licencia no disponible: no hay autorización explícita para uso comercial; la model card indica que no se implica licencia para redistribuir datos de terceros.
- El formato de checkpoint es personalizado y no es compatible con AutoModel de Transformers ni con los runners estándar (vLLM, llama.cpp, Ollama).
- Los estados completos de entrenamiento no se publican (permanecen en un notebook privado de Kaggle), lo que dificulta la reproducibilidad exacta.
- Las pruebas de acción y de MoE no fueron aceptadas; el modelo no debe usarse para control en vivo sin el action guard y comprobaciones externas de permisos.
- Riesgo de alucinación alto por el tamaño y la falta de entrenamiento conversacional; no apto para producción.

## Enlaces

- Hugging Face: https://huggingface.co/AvaSiG/ARGOS-Ternary-666999666
- Dataset: `AvaSiG/argos-canonical` (referenciado en la model card)
- Archivos citados en la model card: `TRAINING_PLAN.md`, `spec.json`, `test_logic.py`, `model.py`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
