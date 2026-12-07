# BH-Language-AI/gama-cascade-bundle

## Resumen

GAMA-Cascade es un paquete de reproducibilidad publicado por BH-Language-AI que agrupa cinco repositorios de modelos pinados por revisión y verificados con sha256, con el objetivo de reproducir una puntuación del 85,71 % (1.355/1.581) en ScreenSpot-Pro, un benchmark de GUI grounding (localización de elementos de interfaz en capturas de pantalla). No es un modelo nuevo: es una receta de inferencia en cascada sobre modelos existentes, más una LoRA propia de 1,3 GB entrenada sobre Qwen3.5-27B.

El componente propio del autor es `lumi27b`, una LoRA sobre la base Qwen3.5-27B (55,6 GB en pesos completos) que actúa como grounder principal. La cascada completa combina tres modelos (lumi27b, Indeed-UI-32B y KV-Ground-8B) sumando unos 85,6 GB de pesos, y deja GUI-Owl-32B como alternativa opcional. El paquete completo de los cinco repositorios ocupa 208,1 GB.

Su relevancia es metodológica: fija revisiones, publica hashes por fichero y separa explícitamente qué partes del resultado son reproducibles de las que no (vectores de 4-crop, puntos SoM y confianzas PACE no se conservan, por lo que solo 431 de las 1.581 decisiones pueden verificarse de forma bit-idéntica). La licencia es mixta y uno de los componentes es no comercial, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de modelos de visión-lenguaje para GUI grounding (no es una arquitectura única); componente propio: LoRA sobre transformer Qwen3.5-27B |
| Parametros totales | No disponible como cifra única; componentes: 27B (lumi27b/qwen27b_base), 32B (indeed32b), 32B (guiowl32b), 8B (kvground8b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 (lumi27b, qwen27b_base), MIT (guiowl32b), CC-BY-NC-SA-4.0 (kvground8b), sin licencia declarada (indeed32b) |
| Formato de pesos | safetensors (adaptador LoRA `adapter_model.safetensors` y pesos completos de los modelos base) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia más allá de la LoRA `lumi27b`, un adaptador de bajo rango sobre Qwen3.5-27B. La lógica del sistema es una cascada de inferencia: se ejecutan varios modelos de grounding de UI (27B, 32B y 8B) y se combinan sus predicciones mediante un script (`run_cascade.py`) con reglas de agregación que incluyen recortes de imagen (4-crop), marcado de elementos tipo Set-of-Mark y estimación de confianza PACE. Los detalles de entrenamiento de la LoRA (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

El aspecto técnico destacable es la ingeniería de reproducibilidad: cada paquete se descarga desde su repositorio de origen con revisión pinada (por ejemplo, `rev e30e39e0dea7` para lumi27b) y se valida contra un manifiesto sha256; si el hash no coincide, el fichero se borra y el proceso devuelve código 2. La evaluación se realiza con criterio estricto: acierto solo si el punto predicho cae dentro del bbox, sin tolerancia, con coordenadas en píxeles.

## Capacidades

- GUI grounding: localización de elementos de interfaz en capturas de pantalla a partir de una instrucción en lenguaje natural, devolviendo coordenadas en píxeles.
- Computer use / agentes de interfaz: pensado como componente de percepción para agentes que operan escritorios y aplicaciones.
- Cascada multimodelo: agregación de predicciones de varios grounders para mejorar la precisión frente a cada modelo por separado.
- Verificación criptográfica de pesos: descarga con revisión pinada y comprobación sha256 por fichero.
- Reproducción parcial de resultados: scripts `run_cascade.py` y `verify_all.py` para reevaluar sobre ScreenSpot-Pro.
- Capacidades de texto, código, matemáticas o tool calling: no documentadas en la información disponible; el foco del paquete es exclusivamente el grounding visual de UI.

## Casos de uso

- Automatización de pruebas de interfaz: usar el grounder para localizar botones, campos y menús en capturas y generar acciones de clic verificables, sustituyendo selectores frágiles por localización visual.
- Agentes de computer use en escritorio: integrar la cascada como módulo de percepción que traduce instrucciones ("pulsa Exportar en la barra superior") en coordenadas sobre la pantalla.
- Asistencia a usuarios en aplicaciones legacy: localizar controles en software sin API ni accesibilidad estructurada, donde solo hay píxeles disponibles.
- Auditoría de reproducibilidad en investigación: usar el bundle como referencia para replicar un resultado publicado en ScreenSpot-Pro con hashes y revisiones fijas, útil en revisión por pares.
- Evaluación comparativa de grounders: los ficheros de predicciones (7 ficheros × 1.581 filas) permiten analizar por qué la cascada supera a cada modelo individual (71,73 %, 78,05 % y 80,33 %).
- Selección de variante según licencia: desplegar la ruta comercialmente limpia (27B + Indeed + GUI-Owl) en productos de pago, o la ruta completa con KV-Ground-8B solo en investigación interna.

## Benchmarks y rendimiento

Resultados sobre ScreenSpot-Pro (1.581 ítems de test, acierto estricto dentro del bbox):

| Sistema | Acierto | Notas |
|---|---|---|
| Cascada GAMA (lumi27b + indeed32b + kvground8b) | 85,71 % (1.355/1.581) | Resultado objetivo del bundle |
| KV-Ground-8B en solitario | 80,33 % | Componente de la cascada |
| Indeed-UI-32B en solitario | 78,05 % | Componente de la cascada |
| Qwen3.5-27B + LoRA lumi27b en solitario | 71,73 % | Grounder principal |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- Peso total del bundle completo: 208,1 GB en disco; la cascada mínima para el 85,71 % suma 85,6 GB.
- Componente propio: solo 1,3 GB (adaptador LoRA), pero requiere la base Qwen3.5-27B de 55,6 GB.
- VRAM estimada: no disponible de forma oficial; por tamaño, un modelo de 27B en precisión de 16 bits requiere del orden de 54 GB y uno de 32B unos 64 GB, lo que exige GPUs de 80 GB (A100, H100) o sharding multi-GPU. Cifras orientativas, no publicadas por el autor.
- GPU consumer: los modelos de 8B podrían caber en GPUs de 24 GB con cuantización, pero el paquete no documenta recetas de cuantización ni formatos GGUF.
- Opciones de despliegue: el bundle proporciona `fetch.py` para descarga y `run_cascade.py` para inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la cascada ejecuta al menos tres modelos, por lo que el coste por consulta es la suma de sus inferencias.

## Comparativa con modelos similares

| Sistema | Parámetros | Contexto | ScreenSpot-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAMA-Cascade (completa) | 27B + 32B + 8B | No disponible | 85,71 % | Mixta (incluye NC) | Bundle con hashes |
| Qwen3.5-27B + LoRA lumi27b | 27B | No disponible | 71,73 % | Apache-2.0 | Público |
| Indeed-UI-32B | 32B | No disponible | 78,05 % | Sin declarar | Público |
| KV-Ground-8B | 8B | No disponible | 80,33 % | CC-BY-NC-SA-4.0 | Público |
| GUI-Owl-32B | 32B | No disponible | No disponible en esta información | MIT | Público |

## Limitaciones y advertencias

- Licencia mixta: KV-Ground-8B es CC-BY-NC-SA-4.0 (no comercial y share-alike), e Indeed-UI-32B no declara licencia en Hugging Face; la ruta comercialmente limpia excluye ambos y cambia la puntuación, que debe acompañarse siempre de esa advertencia.
- Reproducibilidad parcial: los vectores de 4-crop, los puntos SoM y las confianzas PACE no se conservan, por lo que solo 431 de 1.581 decisiones pueden verificarse de forma bit-idéntica.
- El resultado de 85,71 % corresponde a un único benchmark (ScreenSpot-Pro) con criterio estricto; no hay evidencia de generalización a otras resoluciones, idiomas o tipos de interfaz.
- Los pesos no se alojan en el repositorio del autor: se descargan de terceros, de modo que la disponibilidad futura depende de que esos repositorios sigan accesibles en las revisiones pinadas.
- No se documentan sesgos, tasas de alucinación, idiomas soportados ni límites de contexto; el modelo es de percepción visual de UI y no debe asumirse capacidad conversacional o de razonamiento general.
- Riesgo operativo en producción: la cascada multiplica el coste de inferencia y la superficie de fallo (tres modelos, reglas de agregación y dependencia de la calidad de las capturas).

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/BH-Language-AI/gama-cascade-bundle
- LoRA lumi27b: https://huggingface.co/BH-Language-AI/lumi-vl-27b-cua
- Base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Indeed-UI-32B: https://huggingface.co/intelligence-indeed/Indeed-UI-32B
- GUI-Owl-32B: https://huggingface.co/mPLUG/GUI-Owl-32B
- KV-Ground-8B: https://huggingface.co/vocaela/KV-Ground-8B-BaseGuiOwl1.5-0315
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Reglas de la cascada y predicciones: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Registro en Zenodo: https://doi.org/10.5281/zenodo.24899989
