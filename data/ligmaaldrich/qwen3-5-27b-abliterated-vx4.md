# ligmaaldrich/Qwen3.5-27B-abliterated-VX4

## Resumen

Qwen3.5-27B-abliterated-VX4 es una conversión cuantizada en formato VX4.1 del checkpoint coder3101/Qwen3.5-27B-heretic, un Qwen3.5 de 27B de parámetros ajustado para eliminar (abliterated) los mecanismos de rechazo del modelo original. Lo publica el usuario ligmaaldrich en Hugging Face y el peso principal reside en un único archivo `.vx4` de 13,85 GB, equivalente a 4,118 bits por parámetro, un 74,3 % menos de almacenamiento que el formato BF16 de origen (53,79 GB). El modelo está pensado para inferencia local de generación de texto mediante un runner propio basado en OpenCL.

El paquete incluye el runner de línea de comandos (`vx4.py`), un envoltorio de OpenCL (`opencl_vx4.py`) y el código de los kernels (`vx4_kernels.cl`), además de guías de inicio, de formato y un script de evaluación. El modelo empaquetado cabe en una GPU de 16 GiB con margen para la ventana de contexto por defecto, y puede ejecutarse en tarjetas más pequeñas mediante streaming desde la RAM del sistema. La calidad medida en un conjunto corto de 520 tokens puntuados es de 9,5979 de perplejidad, un 0,35 % por encima del BF16 de origen.

La relevancia de este release radica en la combinación de modelo base de 27B con una cuantización propietaria de ~4 bits orientada a hardware de consumo: permite ejecutar un modelo de 27B en GPU de 16 GiB y en tarjetas con menos memoria a cambio de latencia. No obstante, es un formato no estándar (requiere su lector propio) y la evaluación publicada es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador denso) de Qwen3.5; cuantización VX4.1 con rotación Walsh–Hadamard por grupos de 32 pesos |
| Parametros totales | 26.895.998.464 (pesos de texto; 27B nominales) |
| Parametros activos | No disponible (modelo denso) |
| Longitud de contexto | 1.024 tokens por defecto, hasta 2.048 en el runner incluido (no se indica el contexto nativo arquitectónico) |
| Tipos de cuantizacion | VX4.1: 3 bits en proyecciones Q y K de capas de atención completa; 4 bits en 466 matrices empaquetadas (incluidas ambas tablas de vocabulario); 353 tensores en FP32; escalas FP16 compartidas (base + paso) y 4 bits de índice de escala por grupo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vx4` (formato binario propietario VX4.1), requiere lector compatible; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-27B en una variante "heretic" (abliterated) de coder3101, en la que se han eliminado los comportamientos de rechazo del modelo original mediante intervención sobre los pesos o activaciones. No se aportan en la información disponible detalles del proceso de abliteración, del dataset de entrenamiento del Qwen3.5 original ni de fases de RLHF o DPO.

La innovación técnica principal es la cuantización VX4.1: en lugar de cuantizar directamente, el codificador aplica una rotación normalizada de Walsh–Hadamard por grupos de 32 pesos con un patrón fijo de cambios de signo, lo que reparte los valores atípicos y permite niveles más eficientes para los pesos pequeños. Se ajusta una escala por grupo escogida entre 16 escalas candidatas compartidas cada 1.024 pesos; los 32 grupos comparten dos números FP16 (base y paso). La inferencia se realiza en la base rotada: los kernels OpenCL transforman la entrada una vez por grupo de proyección compatible, desempaquetan códigos y acumulan productos escalares sin construir una copia expandida de cada capa. La rotación conserva los productos escalares antes del redondeo; la pérdida proviene del redondeo y del ajuste de escalas.

## Capacidades

- Generación de texto conversacional y de continuación de prosa en modo autoregresivo.
- Inferencia local en GPU mediante OpenCL, con decodificación voraz (greedy) en el runner incluido.
- Modo "thinking" deshabilitado por defecto en el runner; la model card menciona las etiquetas think como parte del modelo base, pero el runner CLI las desactiva.
- Soporte multiplataforma vía OpenCL; no se documenta soporte de tool calling, function calling, visión, audio ni razonamiento multi-paso.
- Ajuste de presupuesto de memoria (`--budget-gib`) para ejecución con offloading a RAM del sistema.
- Selección de GPU (`--list-devices`, `--gpu N`) y verificación de integridad (`--verify`).

## Casos de uso

- Ejecución local de un modelo de 27B en GPU de 16 GiB: el peso de 13,85 GB cabe en tarjetas como Radeon VII o RTX 4080/4090, permitiendo generar texto sin servicios en la nube y sin conexión.
- Prototipado de chatbots sin filtros de contenido: la variante abliterated elimina los rechazos, útil para investigación sobre latencia de rechazo y comportamiento de seguridad.
- Inferencia en GPUs pequeñas vía streaming desde RAM: el modo `--budget-gib 5` permite usar tarjetas como RX 6600 a costa de ~0,42 tokens/s, adecuado para pruebas de concepto o ejecución nocturna.
- Análisis de formato de cuantización: el paquete incluye `FORMAT.md`, `evaluate_vx4.py` y `benchmark.json`, lo que permite reproducir métricas de perplejidad y comparar VX4 con otros esquemas de 4 bits.
- Evaluación de calidad post-cuantización: la tabla comparativa BF16 / X4c-Q4 / VX4.1 y los intervalos de confianza documentados permiten usar el modelo como caso de estudio de calibración de cuantizadores.
- Generación de texto en entornos aislados sin acceso a repositorios estándar: el runner funciona de forma independiente de los shards BF16 originales y se puede instalar con `pip install -r requirements.txt` y drivers OpenCL.

## Benchmarks y rendimiento

Resultados de perplejidad medidos sobre el mismo checkpoint Heretic (520 tokens puntuados: 12 continuaciones cortas de 112 tokens y ocho pasajes de prosa de 408 tokens).

| Representación | Peso en texto (GB) | PPL continuaciones | PPL prosa | PPL global | Aciertos / 520 |
|---|---:|---:|---:|---:|---:|
| BF16 de origen (Heretic) | 53,792 | 3,2400 | 12,8736 | 9,5643 | 230 |
| X4c-Q4 (baseline) | 14,350 | 3,1998 | 13,2144 | 9,7361 | 233 |
| VX4.1 | 13,846 | 3,2291 | 12,9433 | 9,5979 | 233 |

El intervalo de confianza del 95 % para el cambio de perplejidad de VX4 frente a BF16 es de −2,88 % a +3,42 %, y frente a X4c-Q4 de −4,73 % a +2,05 %; ambos intervalos incluyen cero, por lo que el ranking no es concluyente con este tamaño de muestra. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

Rendimiento del runner incluido:

- Radeon VII (16 GiB), runner OpenCL residente: ~12,78 tokens/s en dos comprobaciones cortas, con 13,17 GiB ocupados por modelo y búfers a 1.024 posiciones.
- RX 6600 con presupuesto de 3,2 GiB y streaming de ~10 GiB por paso: ~0,42 tokens/s tras el primer token.
- Los tiempos excluyen la carga inicial y el procesado del prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,85 GB de pesos más búfers de trabajo; en el ejemplo de Radeon VII, modelo y búfers ocupan ~13,17 GiB a 1.024 posiciones. Se recomienda una GPU con ~14 GiB libres.
- GPUs adecuadas: Radeon VII (16 GiB) como referencia; GPUs de 16 GiB o más con OpenCL (NVIDIA mediante drivers OpenCL, AMD por ROCm/OpenCL).
- GPUs de consumo: cabe en tarjetas de 16 GiB; en tarjetas más pequeñas como RX 6600 (8 GiB) funciona con offloading a RAM del sistema, pero a coste de rendimiento (~0,42 tokens/s).
- Despliegue: runner propietario `vx4.py` con kernels OpenCL; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~12,78 tokens/s en Radeon VII; ~0,42 tokens/s en RX 6600 con presupuesto de 3,2 GiB de búfer. Contexto por defecto 1.024 tokens (hasta 2.048).
- Requisitos de software: Python de 64 bits, `requirements.txt` del repo, drivers OpenCL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-abliterated-VX4 | 26,9B (27B nominal) | 1.024–2.048 (runner) | .vx4 propietario | Apache 2.0 | HF, release 2026-12-27 |
| Qwen3.5-27B-heretic (bf16 original) | 26,9B | No disponible | safetensors (BF16, 53,8 GB) | Apache 2.0 | Hugging Face (coder3101) |
| Formato X4c-Q4 (mismo checkpoint) | 26,9B | No disponible | Cuantización 4 bits custom | Apache 2.0 | Baseline de comparación del repo |
| Otros modelos Qwen3.5 de 27B | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: no hay datos publicados de otros modelos comparables en la información proporcionada; la comparativa se limita a las representaciones del mismo checkpoint Heretic documentadas en la model card.

## Limitaciones y advertencias

- Riesgo de alucinación: el checkpoint base es abliterated/heretic, que elimina los mecanismos de rechazo; puede generar contenido sensible sin advertencias en producción.
- Evaluación muy limitada: la perplejidad se mide sobre solo 520 tokens y 20 ejemplos; la model card indica que el ranking global es incierto y no caracteriza razonamiento, comportamiento de rechazo ni precisión en contexto largo.
- Formato propietario: `.vx4` requiere el lector incluido (`vx4.py`, `opencl_vx4.py`, `vx4_kernels.cl`); no es compatible con ecosistemas estándar (llama.cpp, vLLM, Hugging Face Transformers, GGUF o safetensors).
- Cuantización con pérdida: aunque los pesos rotados preservan productos escalares antes del redondeo, el redondeo y ajuste de escalas cambian las respuestas individuales respecto al BF16 de origen; los intervalos de confianza incluyen cero.
- Contexto muy reducido en el runner: 1.024 tokens por defecto, máximo 2.048; no sirve para casos de contexto largo sin modificar la implementación.
- Solo un prompt a la vez con decodificación voraz y sin modo thinking: el runner incluido no implementa muestreo, batch ni razonamiento explícito.
- Rendimiento degradado con offloading: el streaming desde RAM en GPUs pequeñas reduce el throughput a ~0,42 tokens/s, lo que limita su uso interactivo.
- Idiomas no documentados: la model card no indica cobertura lingüística, por lo que no se puede asumir soporte multilingüe más allá del Qwen3.5 base.
- Dependencia de OpenCL y drivers del fabricante; no hay garantía de compatibilidad con todas las GPUs ni con versiones futuras de drivers.
- Uso comercial: licencia Apache 2.0, pero la variante abliterated puede entrar en conflicto con políticas de seguridad de plataformas y normativas de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ligmaaldrich/Qwen3.5-27B-abliterated-VX4
- Checkpoint base: https://huggingface.co/coder3101/Qwen3.5-27B-heretic
- Guía de inicio: GETTING_STARTED.md (en el repositorio)
- Formato y layout de archivos: FORMAT.md (en el repositorio)
- Script de evaluación: evaluate_vx4.py (en el repositorio)
- Datos de benchmark: benchmark.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
