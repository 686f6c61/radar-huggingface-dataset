# Kai9987kai/supermix-v96

## Resumen

Supermix v96 es un checkpoint de generación de texto publicado por el usuario Kai9987kai dentro de la línea "Supermix Cognitive Fabric" (versiones v91 a v103), y se presenta como la "baseline por defecto promocionada" de esa familia. Se distribuye como un fichero de pesos PyTorch (`v96_physio_neurogenesis.selected.pt`) de aproximadamente 0,2 GB, con 36,6 millones de parámetros totales y unos 9,1 millones activos por token, lo que lo sitúa en la categoría de modelos pequeños con arquitectura de mezcla de expertos (MoE) enrarecida.

La propuesta técnica del modelo es poco convencional: incorpora mecanismos inspirados en un "conectoma fisiológico" de tipo drosófila y CNS bilateral, con compartimentos de membrana lenta/rápida, compuertas comisurales dependientes de contexto, homeostasis glial sobre la tasa de disparo y neurogénesis transaccional (crecimiento de módulos y expertos en tiempo de ejecución). El vocabulario es reducido (9.415 tokens) y el contexto declarado no aparece en la información disponible.

Su relevancia es, por tanto, más experimental que de producción: sirve como banco de pruebas de ideas neuro-simbólicas y de verificación formal aplicadas a un transformer MoE de escala muy pequeña. No hay evidencia publicada de rendimiento en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) y las métricas que reporta el autor son internas, sobre tareas de su propio arnés de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismos de "conectoma fisiológico" (dual-soma, compuerta comisural, homeostasis glial, neurogénesis) |
| Parametros totales | 36.597.383 |
| Parametros activos | 9.130.487 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `.pt` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo declara 6 capas con un bloque MoE enrarecido de 64 expertos enrutados más 8 adicionales, con top-2 por token, y dos profundidades de borrador especulativo multi-token prediction (MTP). Sobre esa base se añaden los mecanismos "fisiológicos": 832 ranuras de conectoma (768 activas y 64 de reserva), doble soma con fugas de membrana lenta y rápida (`cns_slow_leak_init=0.05`), compuerta comisural dependiente de contexto, homeostasis glial modelada como media móvil exponencial de la tasa de disparo, dropout de tronco de 0,25 y homeostasis de criticalidad por radio espectral fijado en 0,90. La neurogénesis se describe como transaccional y verificada por testigo, con operaciones de división de módulo, crecimiento de aristas, apertura de taps y nacimiento de expertos.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se documenta la tokenizadora más allá del tamaño de vocabulario (9.415). La innovación declarada es doble: por un lado, la decodificación especulativa mediante borradores MTP; por otro, el uso de verificación formal y de un "atlas de conectoma" determinista en el arnés SCF Hybrid, que el autor presenta como complemento neuro-simbólico al modelo neuronal.

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Razonamiento de varios pasos y resolución de tareas en formato de preguntas y respuestas, según el arnés de evaluación propio del autor.
- Decodificación especulativa con dos profundidades de borrador MTP.
- Verificación formal y comprobación determinista en el modo híbrido SCF, orientada a tareas con respuesta comprobable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales declaradas: neurogénesis en tiempo de ejecución (crecimiento de expertos y módulos), homeostasis de criticalidad y modo "thinking": no disponible.

## Casos de uso

- Investigación en arquitecturas MoE enrarecidas: el modelo permite experimentar con enrutado top-2 sobre 72 expertos en un tamaño que cabe en CPU, útil para estudiar equilibrio de carga y colapso de expertos.
- Estudio de neurogénesis dinámica: las operaciones de división de módulo y nacimiento de expertos permiten reproducir experimentos de crecimiento de capacidad sin reentrenar desde cero.
- Prototipado de decodificación especulativa: los dos niveles de borrador MTP sirven para medir tasas de aceptación y ganancia de latencia en un entorno controlado.
- Verificación neuro-simbólica: el modo SCF Hybrid, que reporta 41/41 en el arnés del autor, es adecuado para probar pipelines donde la respuesta se valida formalmente en lugar de confiar solo en el modelo neuronal.
- Docencia y divulgación: con 36,6 M de parámetros y pesos de 0,2 GB, se puede ejecutar en un portátil para ilustrar conceptos de MoE, atención y homeostasis de criticalidad.
- Servidor de chat ligero: el script `supermix_chat_server.py` levanta un servidor Flask en el puerto 8780, útil para demos internas de bajo coste.
- Reproducción de linajes de checkpoints: al ser la baseline promocionada de la serie v91-v103, sirve como referencia para comparar variantes posteriores del mismo autor.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor, medidos en CPU sobre Windows con `max_new_tokens=96` y sobre tareas de su propio arnés. No son comparables con benchmarks estándar de la industria.

| Suite de evaluacion | Resultado | Fuente declarada |
|---|---:|---|
| Generalisation Ladder (v58) | `dev_loss = 0,086137` (tier1 0,0683; tier3 0,0947; 5/5 PASS) | `results/generalisation_results.json` |
| Standalone Neural, seed 82 (41 tareas) | 35/41 (0,8537) | `results/eval_v96_selected_seed82.json` |
| Standalone Neural, seed 83 (82 tareas) | 72/82 (0,8780) | `results/eval_v96_selected_n82_seed83.json` |
| Standalone Neural, seed 84 (82 tareas) | 73/82 (0,8902) | `results/eval_v96_selected_n82_seed84.json` |
| Combinado 3 seeds (205 tareas) | 180/205 (87,8%) | Baseline promocionada |
| SCF Hybrid (`python -m scf bench --seed 82 --neural`) | 41/41 (1,0000) | Verificación determinista |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ARC, HellaSwag) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (36,6 M de parámetros equivalen a unos 146 MB de pesos); con overhead de activaciones y del conectoma, el consumo real es muy bajo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el autor reporta mediciones en CPU de Windows, por lo que una GPU dedicada no es requisito.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna, e incluso en iGPU y en CPU.
- Opciones de despliegue: el repositorio incluye `example_usage.py` y `source/supermix_chat_server.py` (Flask). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente compatible con ellos sin conversión.
- Latencia y throughput: no disponibles de forma agregada; las evaluaciones se hicieron en CPU con `max_new_tokens=96` sin reportar tiempos.

## Comparativa con modelos similares

No hay modelos directamente comparables en la información disponible: el tamaño (36,6 M totales / 9,1 M activos), el vocabulario de 9.415 tokens y los mecanismos de conectoma no encajan en ninguna familia estándar publicada. A modo de referencia dimensional, se incluyen alternativas de escala próxima, aunque la comparación de rendimiento no es posible sin benchmarks comunes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supermix v96 | 36,6 M totales / 9,1 M activos | no disponible | MIT | Hugging Face (148 descargas) | MoE con conectoma fisiológico |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face | Transformer denso, benchmarks públicos |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face | Denso, multilingüe, tool calling |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face | Denso, amplia adopción |

La comparación honesta es que Supermix v96 es entre uno y dos órdenes de magnitud menor que estas alternativas y carece de evaluación en benchmarks estándar, por lo que no puede recomendarse como sustituto de las mismas en producción.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar: las métricas reportadas son internas y no permiten estimar calidad en tareas generales.
- Idiomas no declarados: no hay información sobre cobertura multilingüe ni sobre el corpus de entrenamiento, lo que impide garantizar un comportamiento correcto en castellano.
- Vocabulario muy reducido (9.415 tokens): probablemente limita la cobertura léxica y la eficiencia en textos fuera del dominio de entrenamiento.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones multi-turno largas o en tareas de recuperación.
- Riesgo de alucinación: no se documentan fases de alineación (RLHF/DPO) ni evaluaciones de veracidad, por lo que el riesgo es desconocido y potencialmente alto.
- Sesgos: no hay información sobre composición del dataset ni auditorías de sesgo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Madurez: 148 descargas y 1 like, con una única revisión publicada en noviembre de 2026; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- Formato `.pt` no estándar para servidores de inferencia: requiere código propio del autor y no se integra directamente en vLLM, TGI o llama.cpp.
- Los mecanismos de neurogénesis modifican los pesos en tiempo de ejecución; en un despliegue multiusuario esto puede introducir no determinismo y dificultar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/supermix-v96
- Modelo base: https://huggingface.co/Kai9987kai/supermix-v93
- Repositorio GitHub del linaje Supermix: https://github.com/kai9987kai/Supermix
- Commit de integración del checkpoint: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
- Paper, blog o demo adicionales: no disponible
