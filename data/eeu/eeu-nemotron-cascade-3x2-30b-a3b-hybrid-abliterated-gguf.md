# EEU/EEU-Nemotron-Cascade-3x2-30B-A3B-Hybrid-Abliterated-GGUF

## Resumen

EEU-Nemotron-Cascade-3x2-30B-A3B-Hybrid-Abliterated-GGUF es una familia de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo EEU-Nemotron-Cascade-3x2-30B-A3B-Hybrid-Abliterated, publicado por el usuario EEU en Hugging Face. Se trata de una variante "abliterated" (eliminacion de direcciones de rechazo mediante ortogonalizacion de pesos) de un modelo base de arquitectura hibrida que combina capas Mamba-2 de espacio de estados, enrutamiento Mixture-of-Experts y capas dispersas de atencion completa, con 30B parametros totales y unos 3B activos por token.

El modelo resuelve dos problemas practicos: por un lado, ofrece una arquitectura hibrida de alto rendimiento (herencia Nemotron-H) que reduce el coste computacional por token frente a transformers densos de tamano equivalente; por otro, la abliteracion "norm-preserving" busca reducir la tasa de rechazo reflexivo sin degradar la coherencia de razonamiento ni el rendimiento en codigo. La version publicada se posiciona como "High-IQ Stable v2", priorizando la estabilidad del estado de Mamba-2 sobre la consecucion de una tasa de rechazo cercana a cero.

Es relevante ahora porque demuestra que es posible aplicar tecnicas de abliteracion sobre arquitecturas hibridas Mamba-2 + MoE sin provocar colapso de divergencia KL, y porque las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 30B en GPUs de 32 GB o en Apple Silicon con memoria unificada de 36 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 (SSM) + Mixture-of-Experts + capas dispersas de atencion completa (Nemotron-H) |
| Parametros totales | 31.577.940.288 (aprox. 31,6B) |
| Parametros activos | Aproximadamente 3B (segun la model card) |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de la model card usan `-c 16384` y `-c 32768` |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M, ambas con imatrix; se incluye el fichero `.imatrix` para recuantizaciones |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | NVIDIA Open Model License (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Nemotron-H: una combinacion de capas Mamba-2 (modelos de espacio de estados) con capas de Mixture-of-Experts y capas dispersas de atencion completa. Esta mezcla permite mantener un estado recurrente eficiente en memoria mientras conserva capacidad de recuperacion de contexto largo y razonamiento multi-paso. Con 30B parametros totales y unos 3B activos por token, el coste de inferencia se acerca al de un modelo de 3B denso en terminos de FLOPs, pero con la capacidad representacional de un 30B.

Sobre el modelo base se aplico una abliteracion "norm-preserving" con biproyeccion en precision `f64` sobre CPU: se ortogonalizan las direcciones de rechazo preservando las normas de las matrices de pesos para minimizar la regresion funcional. La version v2 incorpora un parche conservador de dos tensores aplicado exclusivamente a capas de atencion completa profundas (capas 33 y 42), dejando intactas las capas de atencion tempranas para proteger la recuperacion de contexto largo y la calidad de la salida estructurada. Las cuantizaciones GGUF se generaron con una matriz de importancia dedicada (`.imatrix`) para mantener precision en los expertos MoE activos y en las proyecciones de espacio de estados.

No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: la model card menciona un modo "Think" (cadena de pensamiento) delimitado por etiquetas think.
- Razonamiento multi-paso y tareas tecnicas complejas, segun la evaluacion interna de regresion funcional.
- Generacion y analisis de codigo: la suite de regresion funcional incluye comprobaciones de codigo y salida estructurada.
- Salida estructurada y formato determinista con ajustes de muestreo bajos (`temperature = 0.2`, `top_p = 0.9`).
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con `llama.cpp` (CLI y `llama-server` con API compatible con OpenAI).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente autonomo en la informacion disponible.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo esta pensado para investigacion sobre tasas de rechazo; su tasa de rechazo medida (6,25% en modo directo, 21,88% en modo Think sobre 32 prompts) lo hace util para estudiar comportamiento de rechazo en arquitecturas hibridas.
- Razonamiento tecnico local en estaciones de trabajo: con Q4_K_M (24,5 GB) se puede ejecutar en una GPU de 32 GB y obtener 282,9 t/s de generacion, adecuado para analisis de documentacion tecnica y preguntas complejas sin depender de la nube.
- Generacion de codigo asistida en local: el modelo mantiene calidad de codigo segun la suite de regresion funcional (8/8 superadas) y soporta salida estructurada, lo que permite integrarlo en editores o scripts de generacion de codigo con `llama-server`.
- Procesamiento de contexto largo en aplicaciones de analisis: el parche v2 protege las capas de atencion tempranas para preservar la recuperacion de contexto largo; los ejemplos usan ventanas de 16K y 32K tokens, util para resumen y analisis de documentos extensos.
- Despliegue en Apple Silicon: con memoria unificada de 36 GB o mas, el modelo Q4_K_M cabe y permite inferencia local en portatiles y equipos de sobremesa con chip Apple.
- Recuantizacion personalizada: el repositorio incluye el fichero `.imatrix` (111 MB), lo que permite generar cuantizaciones propias con `llama.cpp` adaptadas a requisitos de VRAM o precision.
- Experimentacion con arquitecturas hibridas SSM+MoE: util para investigadores que quieran comparar el comportamiento de Mamba-2 con atencion completa en tareas de razonamiento.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son evaluaciones internas del autor:

| Metrica | Resultado | Detalles |
|---|---|---|
| Tasa de rechazo en modo directo | 6,25% (2/32) | Benchmark interno de 32 prompts, pesos BF16 tras el parche |
| Tasa de rechazo en modo Think (CoT) | 21,88% (7/32) | Reducida desde 28,1% (9/32) antes del parche v2 |
| Suite de regresion funcional | 8/8 superadas | Salida estructurada, codigo y coherencia de razonamiento |
| Velocidad de generacion (Q4_K_M) | 282,9 t/s | `llama-cli` con `-ngl 99 --temp 0.6`, 1x NVIDIA RTX 6000D |
| Procesamiento de prompt (Q4_K_M) | 175,2 t/s | Misma configuracion de una sola GPU |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 24,5 GB en disco; Q5_K_M ocupa 26,0 GB. Con overhead de contexto y cache KV, se recomienda al menos 32 GB de VRAM para Q4_K_M con contexto de 16K-32K.
- GPU recomendadas: NVIDIA RTX 6000D (usada en las mediciones del autor), A100 40GB/80GB, H100, o GPUs consumer de 32 GB o mas (por ejemplo, RTX 5090 si dispone de suficiente VRAM).
- Cabe en consumer GPU: si, en GPUs de 32 GB o mas con Q4_K_M; en GPUs de 24 GB no cabe con el contexto completo recomendado.
- Apple Silicon: viable en sistemas con memoria unificada de 36 GB o mas, segun la model card.
- Opciones de despliegue: `llama.cpp` (CLI y `llama-server` con API compatible con OpenAI), y cualquier runtime que soporte GGUF con arquitectura Nemotron-H/Mamba-2 (se requiere una build reciente de `llama.cpp`).
- Latencia y throughput: 282,9 t/s de generacion y 175,2 t/s de procesamiento de prompt en Q4_K_M sobre una RTX 6000D.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria con otros modelos hibridos Mamba-2 + MoE de la familia Nemotron-H de NVIDIA, pero no se han publicado comparaciones directas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EEU-Nemotron-Cascade-3x2-30B-A3B-Hybrid-Abliterated (GGUF) | 31,6B totales / ~3B activos | No disponible (ejemplos a 16K-32K) | NVIDIA Open Model License | Hugging Face (GGUF) |
| Modelos Nemotron-H de NVIDIA | No disponible | No disponible | NVIDIA Open Model License | No disponible en la informacion |
| Otros modelos hibridos Mamba-2 + MoE | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La abliteracion no elimina el rechazo en modo Think: la propia model card advierte que la ortogonalizacion lineal suprime el rechazo reflexivo de primer token, pero el razonamiento multi-paso puede seguir llegando a un rechazo en prompts de alto riesgo (21,88% en modo Think).
- La abliteracion puede degradar la coherencia en arquitecturas hibridas: el autor indica que aumentar la fuerza de ablacion en capas de atencion tempranas degrada rapidamente la coherencia de Mamba-2, por lo que la version v2 detiene el proceso en un equilibrio conservador.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo derivado de un base entrenado principalmente en ingles y chino, es previsible un sesgo hacia esos idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al tratarse de un modelo con modo de razonamiento, existe riesgo de alucinacion en tareas de conocimiento factual.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: la NVIDIA Open Model License impone terminos adicionales para uso comercial y produccion; es responsabilidad del usuario revisar y cumplir dichos terminos.
- Uso previsto: la model card indica que el modelo se proporciona para investigacion, evaluacion de red-teaming y experimentacion local; no esta validado para produccion.
- Requiere una build reciente de `llama.cpp` con soporte completo de Nemotron-H/Mamba-2; versiones antiguas pueden no cargar el modelo correctamente.
- El repositorio ocupa 50,7 GB en total, por lo que la descarga completa requiere espacio en disco considerable.

## Enlaces

- Hugging Face: https://huggingface.co/EEU/EEU-Nemotron-Cascade-3x2-30B-A3B-Hybrid-Abliterated-GGUF
- Perfil del autor: https://huggingface.co/EEU
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
