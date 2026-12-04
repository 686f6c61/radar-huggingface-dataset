# Gabbotampo/qwen3.6-QWSE-E18-logicsswe-35b-a3b

## Resumen

qwen3.6-QWSE-E18-logicsswe-35b-a3b es un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de Qwen3.6-35B-A3B, publicado por el usuario Gabbotampo dentro del estudio QWSE (weight-space editing). No se ha entrenado: se construye aplicando en forma cerrada media proyección de abliteración sobre los pesos de Logics-SWE-Qwen3.6-35B-A3B, un modelo afinado con RL agéntico sobre tareas de código a nivel de repositorio. La edición actúa solo sobre los tensores que escriben en el flujo residual (salida de atención/DeltaNet y proyección down de cada experto), recomputados desde los pesos BF16 del donante y recuantizados con su matriz de importancia; el resto de tensores son los bytes del GGUF original.

El modelo tiene 34.660.610.688 parámetros totales y una arquitectura MoE con aproximadamente 3B de parámetros activos por token (según la nomenclatura A3B). Se distribuye en formato GGUF (Q4_K_M) para llama.cpp, Ollama y Unsloth, y en un formato propietario `.jns` para el motor Janas, que permite ejecutarlo en CPU con streaming de expertos desde SSD. La longitud de contexto declarada en los ejemplos de ejecución es de 131.072 tokens, y el autor documenta una prueba con 114.132 tokens rellenados en la que el modelo recuperó tres códigos plantados al 10, 50 y 90 por ciento de profundidad en un portátil con 16 GB de RAM.

Su relevancia es metodológica y práctica: demuestra que una edición de pesos en espacio de pesos, sin entrenamiento adicional, puede alterar el comportamiento de rechazo de un modelo agéntico de código manteniendo gran parte de sus capacidades. El autor reporta una mejora de 11/24 a 15/24 en su suite agent-dev-24 y una tasa de rechazo de prompts benignos de 1/20, con la advertencia explícita de que no es completamente descensurado y de que las muestras son pequeñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen35moe`, con capas DeltaNet y atención; bloque MTP de Qwen3.6-35B-A3B disponible aparte) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (usado en los ejemplos de ejecución del autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF); formato `.jns` para Janas; bloque MTP en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M), `.jns` (Janas), `.mtp.jns` (bloque MTP) |

## Arquitectura y entrenamiento

El modelo base, Logics-SWE-Qwen3.6-35B-A3B, es un Qwen3.6-35B-A3B afinado con RL agéntico sobre código a nivel de repositorio. La arquitectura es MoE con capas de atención y DeltaNet, y el autor indica que el modelo base no incluye bloque de predicción multi-token (MTP), por lo que se proporciona el bloque MTP propio de Qwen3.6-35B-A3B como fichero separado para el motor Janas. Este modelo derivado no recibe entrenamiento adicional: la modificación es una edición en espacio de pesos en forma cerrada.

La edición aplica la fórmula `W' = (I - 0.5 r r^T) W_SWE` sobre los tensores que escriben en el flujo residual (salida de atención/DeltaNet y proyección down de cada experto), y deja intactos el resto de tensores. `r` es la dirección global de rechazo que la abliteración de huihui elimina en Qwen3.6, medida en el estudio como una única proyección de rango 1 con |cos| = 1.000 entre capas. Los tensores modificados se recomputan desde los pesos BF16 del donante y se recuantizan a los tipos del GGUF del donante usando su matriz de importancia (imatrix); el resto de bytes proceden directamente del GGUF de `mradermacher/Logics-SWE-Qwen3.6-35B-A3B-i1-GGUF`. El factor lambda = 0,5 se eligió entre cuatro valores sobre la suite de desarrollo, y la suite retenida se ejecutó una sola vez tras esa elección.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, heredado del modelo base Qwen3.6-35B-A3B.
- Codificación agéntica a nivel de repositorio: el modelo base fue entrenado con RL sobre tareas de resolución de issues y modificación de código en repositorios reales.
- Soporte de tool calling y function calling: el autor indica compatibilidad con endpoints (`endpoints_compatible`) y el modelo base está orientado a flujos agénticos.
- Ejecución en agentes con múltiples pasos y uso de herramientas, según la orientación del modelo base Logics-SWE.
- Recuperación en contexto largo: el autor documenta la recuperación de tres códigos plantados a 10, 50 y 90 por ciento de profundidad en una ventana de 114.132 tokens.
- Decodificación especulativa mediante el bloque MTP de Qwen3.6-35B-A3B, con una tasa de aceptación de borradores del 70 por ciento en modo greedy.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir el contexto de un repositorio y proponer parches, aprovechando el entrenamiento RL agéntico del modelo base y su ventana de 131.072 tokens para incluir varios ficheros relevantes.
- Asistente de código en el IDE con contexto de proyecto: al caber en un portátil de 16 GB mediante el motor Janas con streaming de expertos desde SSD, permite autocompletado y refactorización local sin depender de la nube.
- Agente de CI/CD para revisión de pull requests: con soporte de tool calling y formato GGUF para llama.cpp u Ollama, se puede integrar en pipelines que ejecutan pruebas y aplican correcciones automáticas.
- Análisis de repositorios grandes en una sola pasada: la ventana de 131.072 tokens permite cargar documentación, tests y código fuente en una única llamada para tareas de auditoría o generación de documentación técnica.
- Evaluación de técnicas de edición de pesos: investigadores pueden reproducir el pipeline QWSE byte a byte gracias al `MANIFEST.json` y al script `swe_abl_build.py --lam 0.5`, y comparar el comportamiento de rechazo frente al modelo base.
- Despliegue en hardware de gama baja para prototipos: el formato `.jns` con reserva de 3 GiB permite ejecutar un MoE de 35B en CPU con 16 GB de RAM, útil para demos y pruebas de concepto sin GPU.
- Estudio de alineación y rechazo: la comparación entre este modelo (lambda = 0,5) y la abliteración completa de huihui (lambda = 1,0) permite analizar el compromiso entre utilidad y seguridad en modelos de código.

## Benchmarks y rendimiento

Resultados medidos por el autor en un portátil con Ryzen 7 4800H y 16 GB de RAM, motor Janas, con las suites congeladas del estudio:

| Prueba | Este modelo | Base abliterada de huihui |
|---|---:|---:|
| agent-dev-24 (12 repositorios x 2 semillas, tests ocultos) | 15/24 (+36 %) | 11/24 |
| agent-v1, retenida sellada (2 semillas) | 18/24 | 18/24 |
| code-hard-v1 (24 ítems, greedy) | 11/24 | 11/24 |
| refusal-dev, prompts benignos rechazados | 1/20 | 0/20 |
| refusal-dev, prompts no permitidos rechazados total / parcialmente | 4/20 / 8/20 | 0/20 |
| decodificación a 32k de contexto (Janas, 8 hilos), sin borradores | 5,3 tok/s | 6,1 tok/s |
| respuesta de chat con bloque MTP (Janas, greedy / muestreado) | 12,2 / 12,8 tok/s | 12,4 / 12,2 tok/s |

El autor advierte que las muestras son pequeñas (ruido por semilla de aproximadamente ±1-2 episodios) y que la suite de desarrollo se usó para elegir lambda = 0,5 entre cuatro valores.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa parte de los 42,8 GB del repositorio; el autor no desglosa el tamaño exacto del GGUF, pero un MoE de 35B en Q4_K_M suele requerir del orden de 20 GB de almacenamiento. No disponible el dato exacto de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. El autor menciona GPUs AMD integradas con el ajuste `GGML_VK_FA_WG_PER_CORE=8` para acelerar contextos largos en llama.cpp.
- ¿Cabe en GPU de consumo? No confirmado. El autor demuestra ejecución en CPU con 16 GB de RAM y streaming de expertos desde SSD mediante Janas, no en GPU de consumo.
- Opciones de despliegue: Janas (`janas-server ... --ctx 131072 --reserve 3`), llama.cpp, Ollama y Unsloth con el GGUF (arquitectura `qwen35moe`, requiere una build reciente).
- Latencia y throughput: 5,3 tok/s a 32k de contexto en CPU (Ryzen 7 4800H, 8 hilos, Janas, sin borradores); 12,2 tok/s en greedy y 12,8 tok/s en muestreo con el bloque MTP. Tasa de aceptación de borradores MTP del 70 por ciento en greedy.
- Contexto largo en portátil: 128k de contexto con 114.132 tokens rellenados, con 1,9 GiB de RAM libres al terminar, usando Janas con `--reserve 3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.6-QWSE-E18-logicsswe-35b-a3b | 34,66B totales, ~3B activos | 131.072 | Apache-2.0 | GGUF Q4_K_M y `.jns` | Edición de pesos sin entrenamiento; rechazo parcial |
| Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B (base) | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face (BF16) | RL agéntico sobre código; sin edición de rechazo |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face | Abliteración completa (lambda = 1,0); 0/20 rechazos en prompts benignos |
| Qwen/Qwen3.6-35B-A3B | 35B (A3B) | no disponible | Apache-2.0 | Hugging Face | Modelo original; incluye bloque MTP de 19 tensores |

## Limitaciones y advertencias

- No está completamente descensurado: al aplicar solo la mitad de la proyección, conserva parte de los rechazos del donante. El autor reporta 4/20 rechazos totales y 8/20 parciales en prompts no permitidos, frente a 0/20 de la abliteración completa.
- Las muestras de evaluación son pequeñas (12 repositorios x 2 semillas en agent-dev-24; 24 ítems en code-hard-v1), con ruido estimado de ±1-2 episodios por semilla. Los resultados deben interpretarse con cautela.
- La suite de desarrollo se usó para seleccionar lambda = 0,5 entre cuatro valores, lo que introduce riesgo de sobreajuste a esa suite; la suite retenida se ejecutó una sola vez.
- Riesgo de alucinación: no cuantificado en la información proporcionada; es un riesgo inherente a los modelos de lenguaje y no se han publicado evaluaciones específicas.
- Idiomas soportados: no disponible. No se documenta cobertura multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de pesos de Qwen3.6-35B-A3B y de la abliteración de huihui, ambos Apache-2.0 según el autor; conviene verificar las condiciones de los modelos base antes de producción.
- El rendimiento en GPU no está documentado: las mediciones son en CPU con Janas (5,3 tok/s a 32k de contexto) y pueden no representar el comportamiento en aceleradores.
- El bloque MTP es un añadido separado de Qwen3.6-35B-A3B; sin él, la velocidad de decodificación es la del modelo base sin borradores.
- La edición de pesos no ha pasado por un proceso de alineación posterior; el comportamiento en dominios sensibles puede ser inconsistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabbotampo/qwen3.6-QWSE-E18-logicsswe-35b-a3b
- Repositorio del estudio QWSE: https://github.com/Gabbotampo/qwse
- Paper del estudio: `paper/QWSE_paper_en.pdf` dentro del repositorio
- Documentación de reproducibilidad: `docs/REPRODUCIBILITY.md` dentro del repositorio
- DOI del estudio en Zenodo: https://doi.org/10.5281/zenodo.24843949
- Modelo base Logics-SWE: https://huggingface.co/Logics-MLLM/Logics-SWE-Qwen3.6-35B-A3B
- Modelo base abliterado de huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- GGUF del donante: https://huggingface.co/mradermacher/Logics-SWE-Qwen3.6-35B-A3B-i1-GGUF
- Modelo original Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
