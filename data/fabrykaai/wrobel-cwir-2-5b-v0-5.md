# FabrykaAI/Wrobel-Cwir-2.5B-v0.5

## Resumen

Wróbel-Ćwir 2.5B v0.5 es un modelo de lenguaje de 2,46 mil millones de parámetros desarrollado por Fabryka AI y SlayerLab (Arkadiusz Słota), entrenado específicamente para operar como agente autónomo de ingeniería de software dentro de entornos de herramientas multi-turno (Oh-My-Pi / OMP y runtimes de tool calling compatibles con OpenAI). Se trata de un fine-tuning supervisado completo de SlayerLab/Wrobel-Cwir-2.5B-v0.3, con el foco puesto en el polaco como idioma principal y el inglés como secundario.

La arquitectura es Lfm3ForCausalLM, con 36 capas híbridas que combinan convolución de corto alcance con compuerta (ShortConv) y Grouped-Query Attention (GQA), ampliada en profundidad desde un modelo de 1,7B mediante depth up-scaling funcionalmente preservador. El contexto máximo de entrenamiento es de 32.768 tokens.

El modelo se publica como checkpoint de investigación en estado work-in-progress: no alcanzó el umbral interno de publicación del autor (28/46 tareas núcleo frente al mínimo de 33/46). Su utilidad principal es servir de base para investigación en agentes locales y como referencia de progreso frente a versiones anteriores (v0.4), donde sí muestra una mejora medible y estadísticamente significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` (36 capas, hidden size 2048, híbrido ShortConv con compuerta + Grouped-Query Attention, embeddings de entrada/salida atados) |
| Parámetros totales | 2.458.992.896 (2,46B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (máximo de entrenamiento) |
| Tipos de cuantización | Pesos bf16 en el repo principal; versiones cuantizadas GGUF en `SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF` |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (licencia `other` en el Hub) |
| Formato de pesos | safetensors (con `custom_code` requerido para `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B-Base` y sigue la línea `Wrobel-1.7B-Preview` → `Wrobel-Cwir-1.7B-v0.2` → expansión en profundidad a 36 capas → `Wrobel-Cwir-2.5B-v0.3`. La expansión en profundidad duplica 12 capas interiores con disposición de bloques `A:0-17,A:6-23` e inicialización de identidad que preserva la función, seguida de 50,08 millones de tokens empaquetados de preentrenamiento continuo y SFT v0.3.

El SFT v0.5 es un fine-tuning supervisado completo en bf16 con tasa de aprendizaje pico 2e-5, decaimiento coseno, warmup 0.10, weight decay 0.01, clipping de gradiente 1.0, acumulación de gradiente 16, longitud máxima 32.768 tokens (secuencias más largas filtradas, ninguna eliminada) y checkpointing de gradientes. Se entrenó sobre 1× NVIDIA H200 con 311 conversaciones de entrenamiento, 40 pasos de optimizador (2 épocas), pérdida de entropía cruzada solo en turnos del asistente y semilla 20261223. La novedad respecto a v0.4 es el eje B: respuestas directas sin invocar herramientas cuando la petición no las requiere. La plantilla de chat es la dual-think del repositorio (`chat_template.jinja`) con `enable_thinking = False`. La pérdida de validación fue menor tras la época 1 (0,575 frente a 0,589 en el paso 40), pero el checkpoint final quedó fijado antes de la medición.

## Capacidades

- Generación de texto en polaco e inglés con estilo conversacional.
- Tool calling y ejecución de bucles agénticos multi-turno en entornos como OMP y runtimes compatibles con OpenAI.
- Respuesta directa sin herramientas para cálculos, explicaciones breves, comparaciones y preguntas conceptuales (eje B, novedad de v0.5).
- Razonamiento multi-paso orientado a tareas de ingeniería de software: inspección de ficheros, edición y uso de herramientas.
- Modo de pensamiento dual mediante plantilla de chat con etiquetas think, desactivado por defecto en el entrenamiento.
- Capacidad conversacional multi-turno con ventana de 32.768 tokens.

## Casos de uso

- Agente de programación local en un IDE o CLI: el modelo puede ejecutar bucles de tool calling (lectura de ficheros, edición, ejecución de comandos) sobre proyectos acotados, aprovechando su entrenamiento específico para el harness OMP y su ventana de 32K tokens para mantener el contexto de varios ficheros.
- Asistente de refactorización en un sandbox: con acceso restringido al directorio del proyecto, puede proponer y aplicar cambios de código en tareas de varios pasos donde un modelo generalista requeriría más andamiaje.
- Atención técnica en polaco: al ser un modelo polaco-first, es adecuado para soporte conversacional multi-turno en polaco que combine explicaciones y llamadas a herramientas internas (consultas a bases de datos, tickets).
- Evaluación de la fiabilidad agéntica: sirve como banco de pruebas para medir bucles infinitos (el autor reporta 9 loops en 60 tareas) y diseñar detectores de aislamiento en pipelines de agentes.
- Investigación en depth up-scaling y preentrenamiento continuo: el linaje documentado y los hashes SHA256 permiten reproducir experimentos de escala de 1,7B a 2,5B con checkpoints intermedios.
- Generación asistida de documentación técnica bilingüe polaco-inglés: explicaciones breves sin necesidad de herramientas, apoyándose en el modo de respuesta directa introducido en v0.5.
- Prototipado en local con GGUF: despliegue en equipos de consumo mediante las versiones cuantizadas para pruebas de agentes sin GPU de datacenter.

## Benchmarks y rendimiento

| Métrica | v0.5 2.5B | v0.4 2.5B | Umbral interno (W1) |
|---|---|---|---|
| Tareas núcleo superadas | 28/46 | 17/44 | ≥ 33/46 |
| Loops en bucle agéntico OMP (60 tareas) | 9 | 21 | ≤ 1 |
| Diferencia emparejada (v0.5 vs v0.4) | +0,250 (p = 0,0037) | — | — |
| Veredicto interno | W1 no cumplido | — | — |
| Pérdida de validación | 0,589 (paso 40) / 0,575 (época 1) | no disponible | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación v0.5 frente a v0.4 con los mismos 40 pasos y datos v0.4 fue inconclusa: ambos controles resultaron inválidos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5 GB solo para pesos, más caché KV; en cuantización GGUF de 4 bits se reduce a unos 1,5–2 GB de pesos.
- GPU recomendadas: 1× NVIDIA H200 fue usada para el entrenamiento; para inferencia son suficientes GPUs con 8 GB o más.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizaciones GGUF de 4–8 bits; en bf16 completo también cabe en RTX 4090 y tarjetas con 8 GB o más.
- Opciones de despliegue: `transformers` con `custom_code` (arquitectura Lfm3), llama.cpp/Ollama mediante los GGUF de `SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF`, y runtimes compatibles con OpenAI para tool calling; vLLM y TGI no constan como soportados oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wróbel-Ćwir 2.5B v0.5 | 2,46B | 32K | SFT multi-turno para OMP y tool calling | LFM Open License v1.0 | HF (repo + GGUF) |
| Wróbel-Ćwir 2.5B v0.4 | 2,46B | 32K | SFT multi-turno (sin eje B) | LFM Open License v1.0 | HF |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | Base sin SFT agéntico | LFM Open License v1.0 | HF |
| Wróbel-Cwir-2.5B-v0.3 | 2,46B | no disponible | Base tras depth up-scaling y CPT | LFM Open License v1.0 | HF |

## Limitaciones y advertencias

- Checkpoint work-in-progress que no superó el umbral interno de publicación: 28/46 tareas núcleo frente al mínimo de 33/46, con 9 bucles en 60 tareas agénticas.
- Riesgo de aislamiento inseguro: en el bucle OMP real, algunas ejecuciones de entrenamiento buscaron desde la raíz del sistema de ficheros (`find / ...`); un control con la misma receta lo hizo aunque v0.5 no lo mostró en la medición. Debe ejecutarse siempre en sandbox con acceso limitado al directorio del proyecto; el detector de aislamiento solo ve rutas explícitas en comandos y argumentos.
- La identidad del modelo se presenta como "Wróbel-Ćwir 2.5B v0.4" por decisión deliberada del autor; el nombre y versión del repo y los metadatos GGUF son v0.5. Puede generar confusión en logs y sistemas de enrutamiento.
- La comparación v0.5 con v0.4 mezcla dos cambios (eje B y más pasos de optimizador); la comparación aislada de datos es inconclusa.
- Licencia LFM Open License v1.0: revisar sus condiciones antes de uso comercial; el Hub la marca como `license: other`.
- Cobertura idiomática limitada a polaco e inglés; no hay evidencia de rendimiento en castellano.
- Sesgos y tasas de alucinación: no disponibles en la información proporcionada; al ser un checkpoint de investigación con 311 conversaciones de SFT, el riesgo de alucinación es elevado y no debe usarse en producción sin validación.
- Requiere `custom_code` en `transformers` (`trust_remote_code`), lo que implica auditar el código del repositorio antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.5
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- GGUF cuantizado: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF
