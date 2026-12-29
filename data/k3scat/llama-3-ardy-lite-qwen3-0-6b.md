# k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B

## Resumen

Llama-3-ARDY-Lite-Qwen3-0.6B es un codificador de texto (text encoder) de 0,6 mil millones de parámetros desarrollado por el usuario k3scat para sustituir al codificador original basado en Llama 3 8B del sistema text-to-motion ARDY de NVIDIA. Su función es convertir un prompt de movimiento en un único vector de 4096 dimensiones; no genera texto ni movimiento por sí mismo, sino que alimenta a ARDY con la representación semántica de la instrucción.

El modelo parte de Qwen/Qwen3-Embedding-0.6B y se ha ajustado por destilación de características para reproducir los vectores que produce el codificador original (8B, 14,1 GiB), lo que reduce el uso de memoria del codificador a 1,19 GiB y el consumo total de ARDY en `nvidia-smi` de 15,63 GiB a 2,69 GiB. El tiempo por prompt en RTX 5090 baja de 27 ms a 9 ms.

Es relevante porque permite ejecutar ARDY en GPUs de consumo y en despliegues con presupuesto de VRAM limitado con una pérdida mínima de rendimiento: R@3 de 69,2 frente a 69,2 en el benchmark de NVIDIA y 84,3 frente a 84,7 con restricciones de pose o trayectoria. La versión v0.2 añade entrenamiento sobre nombres de movimientos raros y comandos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (codificador de embeddings) con capa de salida adicional que combina la media de los estados de todos los tokens y el estado del último token |
| Parametros totales | 616.762.368 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 |
| Formato de pesos | safetensors (model.safetensors; tamano del repo 2,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (full fine-tuning) de Qwen/Qwen3-Embedding-0.6B. Como innovación de salida, la media de todos los estados de token y el estado del último token pasan por una capa de salida pequeña, incluida en `model.safetensors`, que produce un vector de 4096 dimensiones con norma aproximada de 130. No requiere instrucciones ni prefijos: la entrada es el prompt tal cual, sin espacios exteriores, y el tokenizador añade su propio token de fin.

El entrenamiento se realizó en dos fases: 40.000 pasos sobre 527.000 prompts de movimiento, seguidos de 6.000 pasos con prompts adicionales para nombres de movimientos y comandos cortos. El objetivo es igualar los vectores del codificador original tal como ARDY los percibe, sin modificar los pesos de ARDY. Las fuentes de texto son SEED Timeline Annotations de NVIDIA (filtrado, reformulado y combinado), HumanML3D y prompts generados con modelos de lenguaje. La concordancia con los vectores originales es de coseno centrado 0,969 (distancia relativa 0,159) en el benchmark de 2.623 ejemplos y 0,943 (0,218) en 1.000 prompts externos.

## Capacidades

- Codificación de texto a un vector de 4096 dimensiones para condicionar la generación text-to-motion de ARDY.
- Extracción de características (`pipeline: feature-extraction`) para prompts de hasta 256 tokens.
- Soporte de nombres de movimientos concretos (v0.2: 76% de acierto con solo el nombre en 428 movimientos raros entrenados, frente a 68% en v0.1 y 79% del original).
- Comprensión de comandos cortos y descripciones detalladas de movimiento.
- No genera texto: únicamente produce el embedding que consume ARDY.
- No dispone de tool calling, capacidades de agente, visión ni audio.
- Funciona con vectores idénticos en transformers 5.1.0 y 5.8.1.
- Texto vacío devuelve un vector de ceros; no se debe normalizar la salida.

## Casos de uso

- Generación de animaciones text-to-motion en local: sustituye al codificador de 8B en ARDY con 2,69 GiB de VRAM totales, lo que permite animaciones por prompt en GPUs consumer y cargas de trabajo simultáneas.
- Prototipado de sistemas de animación en estaciones de trabajo de gama media: 9 ms por prompt en RTX 5090 frente a 27 ms del original, lo que posibilita iteración interactiva y evaluación de miles de prompts en minutos.
- Procesamiento por lotes de anotaciones de movimiento: dado un dataset de descripciones (por ejemplo, SEED Timeline Annotations), precalcular embeddings y generar movimientos de referencia sin acceso a GPUs de datacenter.
- Investigación sobre condicionamiento textual de modelos de movimiento: permite experimentar con nuevas descripciones manteniendo el resto de ARDY congelado y comparando la fidelidad con el vector original mediante la métrica de coseno centrado.
- Aplicaciones de vídeo juego o previsualización: comandos cortos ("gangnam style", "hadouken") se traducen a vectores válidos en menos de 10 ms, adecuado para activar movimientos en respuesta a entradas de texto del usuario.
- Evaluación de robustez con prompts externos: el modelo está documentado sobre 1.000 frases escritas por personas ajenas al entrenamiento, con R@3 de 36,3 frente a 37,5 del original, útil como referencia para validar generalización antes de integrarlo en producción.
- Sustitución en pipelines existentes de ARDY: la integración se hace con `ArdyLiteEncoder.from_pretrained(...)` y `load_model("soma", text_encoder=encoder)`, sin cambios en el resto del sistema.
- Ajuste de movimientos con restricciones de pose o trayectoria: mantiene R@3 de 84,3 frente a 84,7 del original con las mismas restricciones, por lo que sirve para control por trayectoria en entornos con VRAM limitada.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo | Puntos perdidos (limite superior 95%) |
|---|---|---|---|
| Parametros del codificador | 8B (14,1 GiB) | 0,6B (1,19 GiB) | – |
| Codificador + ARDY en `nvidia-smi` | 15,63 GiB | 2,69 GiB | – |
| Tiempo por prompt, RTX 5090 | 27 ms | 9 ms | – |
| Benchmark de NVIDIA, R@3 | 69,2 | 69,2 | 0,02 (0,59) |
| Prompts externos, R@3 | 37,5 | 36,3 | 1,18 (2,34) |
| Cambio de prompt a mitad de movimiento, R@3 | 25,5 | 26,7 | -1,18 (-0,14) |
| Con restricciones de pose o trayectoria, R@3 | 84,7 | 84,3 | 0,33 (0,82) |

| Concordancia con vectores originales | Coseno centrado | Distancia relativa |
|---|---|---|
| Benchmark, 2.623 ejemplos | 0,969 | 0,159 |
| Prompts externos, 1.000 | 0,943 | 0,218 |

R@3 mide con qué frecuencia el prompt propio de un movimiento queda entre los tres primeros. Un valor de pérdida negativo se considera ruido, no mejora. Los prompts externos son 1.000 frases escritas por personas que no participaron en el texto de entrenamiento; se evaluaron los seis checkpoints de ARDY. Los resultados completos están en el repositorio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,19 GiB solo el codificador; 2,69 GiB el codificador junto a ARDY en `nvidia-smi` (el original requiere 15,63 GiB).
- GPU recomendadas: RTX 5090 para el dato de latencia publicado (9 ms por prompt); cabe con margen en GPUs consumer de gama media como RTX 4060 o superiores, dado el presupuesto de 2,69 GiB totales de ARDY más el codificador.
- Cabe en consumer GPU: sí, con holgura; el repo pesa 2,6 GB en disco, que puede ser el principal límite en equipos modestos.
- Opciones de despliegue: el autor documenta el uso con `ardy_lite` sobre ARDY (`pip install git+https://github.com/k3scat/ardy-lite`) y transformers 5.1.0 o 5.8.1; no se documentan vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput estimados: 9 ms por prompt en RTX 5090 (frente a 27 ms del original); no se publica throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria del codificador | R@3 (benchmark NVIDIA) | Licencia |
|---|---|---|---|---|---|
| Codificador original de ARDY (Llama 3 8B) | 8B | no disponible | 14,1 GiB | 69,2 | Llama 3 |
| Llama-3-ARDY-Lite-Qwen3-0.6B (este) | 0,6B | 256 tokens | 1,19 GiB | 69,2 | Llama 3 |
| Llama-3-ARDY-Lite-ModernBERT | no disponible | no disponible | no disponible (el autor indica que requiere menos memoria que este) | no disponible | no disponible |

El modelo original y este codificador obtienen el mismo R@3 en el benchmark de NVIDIA, mientras que el de 0,6B reduce el peso y la memoria en más de un orden de magnitud y el tiempo por prompt a un tercio.

## Limitaciones y advertencias

- Nombres de movimientos nunca vistos en entrenamiento pueden fallar: 54% de acierto en 35 movimientos no entrenados frente al 86% del original; describir el movimiento funciona mejor que nombrarlo.
- Solo inglés. No ha sido evaluado por personas en una prueba controlada.
- ARDY ignora con frecuencia el orden de las acciones dentro de un mismo prompt; conviene enviar las acciones una detrás de otra.
- La entrada está limitada a 256 tokens y no admite instrucciones ni prefijos; los prompts más largos se truncan.
- La salida no debe normalizarse y el texto vacío produce ceros, lo que puede generar condiciones degeneradas si no se controla.
- La licencia Llama 3 restringe usar sus salidas para mejorar otros modelos de lenguaje; el autor advierte de que la aplicabilidad de esa cláusula a un codificador pequeño no está clara, por lo que debe revisarse antes de uso comercial.
- Existe riesgo de alucinación o degradación semántica en descripciones fuera de distribución: en prompts externos el R@3 baja a 36,3 frente a 37,5 del original.
- Si se sustituye un codificador previo en una instalación existente de ARDY, hay que borrar la carpeta `.cache/text_embeddings` para no reutilizar vectores antiguos.
- El proyecto no está afiliado a NVIDIA ni a Meta.
- Los datos de v0.2 complementan a v0.1; los pesos antiguos se recuperan con `revision="v0.1"`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-Qwen3-0.6B
- Version ModernBERT: https://huggingface.co/k3scat/Llama-3-ARDY-Lite-ModernBERT
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio de ARDY (NVIDIA): https://github.com/nv-tlabs/ardy
- Repositorio ardy-lite: https://github.com/k3scat/ardy-lite
- Resultados y metodo completos: https://github.com/k3scat/ardy-lite/blob/main/docs/RESULTS.md
- Dataset SEED Timeline Annotations: https://huggingface.co/datasets/nvidia/SEED-Timeline-Annotations
- Dataset HumanML3D: https://github.com/EricGuo5513/HumanML3D
