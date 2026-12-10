# Kai9987kai/SONAPSE-SUPERMIX-GEOMETRIA

## Resumen

SONAPSE-SUPERMIX-GEOMETRIA es una familia de políticas de navegación recurrentes de tamaño minúsculo entrenadas para el entorno sintético PICO GridWorld. El modelo insignia, `Q2_bf64_teacherinit_s0.gmtr`, es una GRU de 256 unidades cuyos factores de bajo rango se han cuantizado a 1 bit (rango 64) mediante entrenamiento consciente de cuantización (QAT) y destilación desde el profesor PICO-1. Ocupa 23.032 bytes y alcanza un 79,3 % de éxito en validación sobre 1.024 layouts, frente al 83,2 % del profesor en FP32.

El interés del artefacto es metodológico más que de aplicación general: demuestra que la factorización a 1 bit aplicada a posteriori sobre un modelo entrenado colapsa (0-9 % de éxito), pero que el QAT con destilación recupera el rendimiento hasta el 72-77 %. Además, compara los modelos de 1 bit con baselines INT4 ajustados por bytes, con una ventaja de +1,8 pp y +5,5 pp que los propios autores califican de no concluyente por los intervalos de confianza con solo tres semillas.

No es un modelo de lenguaje ni un modelo de propósito general: es un artefacto de investigación con una tarea única (recoger 5 recursos en 60 pasos en un mapa de 13×13 con vista egocéntrica de 5×5, observación de 55 floats y 4 acciones). Se distribuye en el contenedor propietario GMTR v1, con implementaciones de referencia en Python, JavaScript y C99, y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente (256 unidades en el modelo insignia; variantes de 88, 72 y 32 unidades en los baselines) con factores de bajo rango binarios |
| Parametros totales | No disponible (no se declara el recuento; el modelo insignia ocupa 23.032 bytes en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entorno episódico de 60 pasos máximo, observación de 55 floats por paso |
| Tipos de cuantizacion | 1 bit (factores de bajo rango, rangos 64 y 32), INT4 por filas, INT8 (brazo M2) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | GMTR v1 (contenedor propio con checksums SHA256) |

## Arquitectura y entrenamiento

La arquitectura es una GRU recurrente que consume una observación egocéntrica de 55 floats (vista de 5×5 sobre un mapa de 13×13) y emite una de 4 acciones discretas. El modelo insignia usa 256 unidades ocultas cuyos pesos se representan como factores de bajo rango de rango 64 cuantizados a 1 bit. El entrenamiento combina QAT con destilación desde el profesor PICO-1 (GRU-256 en FP32, no redistribuido), que obtiene un 83,2 % en el split de desarrollo. La inicialización desde el profesor aporta +8,7 pp frente a la inicialización aleatoria, con intervalo de confianza que excluye el cero.

El hallazgo técnico central es que la factorización binaria aplicada después del entrenamiento sobre PICO-1 colapsa a un 0-9 % de éxito, mientras que el QAT con destilación lo recupera hasta el 72-77 %. Durante el entrenamiento los modelos de 1 bit requieren una copia sombra en FP32 de 254-461 KB; solo los bytes desplegados cuentan en el tamaño publicado. La comparación con baselines INT4 ajustados por bytes (GRU-88 con 22.236 bytes y GRU-72 con 16.620 bytes) arroja ventajas de +5,5 pp y +1,8 pp respectivamente, pero con tres semillas los intervalos de confianza incluyen el cero y los autores lo declaran no concluyente. Las implementaciones en C99 y JavaScript coinciden con la referencia Python en los 43.792 pasos de bucle cerrado probados, con una diferencia máxima de logits de aproximadamente 1e-5.

## Capacidades

- Navegación en rejilla: selección de una de 4 acciones (movimiento) para recoger 5 recursos en un máximo de 60 pasos sobre mapas de 13×13.
- Percepción egocéntrica limitada: procesa una observación de 55 floats correspondiente a una vista de 5×5 alrededor del agente.
- Política recurrente con memoria a corto plazo: la GRU mantiene estado entre pasos del episodio.
- Inferencia determinista y verificable: el contenedor GMTR incluye checksums y las implementaciones en tres lenguajes coinciden bit a bit en la práctica.
- Ejecución en entornos muy restringidos: 23 KB desplegables permiten correr el modelo en microcontroladores, navegador o Node sin dependencias.
- No soporta tool calling, function calling, agentes multi-paso generales, ni capacidades multilingües, de visión o de audio.

## Casos de uso

- Investigación en cuantización extrema: servir de referencia reproducible para estudiar el colapso de la factorización binaria post-entrenamiento y la recuperación mediante QAT con destilación, con seeds y hashes publicados.
- Benchmark de métodos de compresión: comparar nuevas técnicas de cuantización contra los baselines INT4 ajustados por bytes (GRU-88 y GRU-72) incluidos en el repositorio.
- Validación de runtimes: usar el par Python/JavaScript/C99 como test de equivalencia numérica en pipelines de inferencia embebida, dado el acuerdo documentado de 43.792 pasos con diferencia máxima de 1e-5.
- Educación en reinforcement learning: el entorno PICO GridWorld y las políticas minúsculas permiten reproducir experimentos completos en un portátil sin GPU.
- Pruebas de despliegue en el borde: integrar el runtime JavaScript sin dependencias en un dashboard web o el runtime C99 en firmware para validar cadenas de despliegue de modelos de menos de 25 KB.
- Auditoría de artefactos de investigación: verificar los hashes SHA256 de los 16 ficheros publicados y contrastar los resultados declarados con los scripts del repositorio de GitHub.
- Estudio de inicialización por destilación: reproducir el experimento que mide la ventaja de la inicialización desde profesor (+8,7 pp) frente a inicialización aleatoria.

## Benchmarks y rendimiento

Los datos disponibles son de éxito en validación sobre 1.024 layouts del PICO GridWorld (éxito = recoger los 5 recursos en 60 pasos). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo | Tipo | Bytes | Éxito validación (media de 3 seeds) |
|---|---|---:|---:|
| PICO-1 (profesor) | GRU-256 FP32 | No disponible | 83,2 % (dev) |
| Q2_bf64_teacherinit | GRU-256, 1 bit rango 64 | 23.032 | 77,0 % (79,3 / 77,2 / 74,6) |
| Q1_bf32_teacherinit | GRU-256, 1 bit rango 32 | 16.458 | 71,8 % (73,1 / 69,5 / 73,0) |
| D2_int4_h88 | GRU-88, INT4 | 22.236 | 71,5 % |
| D1_int4_h72 | GRU-72, INT4 | 16.620 | 70,0 % |
| Q3_bf32_randominit | GRU-256, 1 bit rango 32, init aleatoria | 16.458 | 63,2 % |
| A_gru (M2) | GRU-32, INT8 | 10.120 | 68,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo insignia ocupa 23 KB y los baselines entre 10 KB y 22 KB.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; también corre en microcontroladores y en el navegador.
- Cabe en cualquier GPU de consumo y en la mayoría de sistemas embebidos; no hay requisito de memoria relevante.
- Opciones de despliegue: runtime Python del repositorio (`geometria live` o `geometria gui`), runtime JavaScript sin dependencias (`runtime_js/gmtr.js`) y runtime C99 (`runtime_c99/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles de forma explícita; la coincidencia numérica entre runtimes se validó sobre 43.792 pasos de bucle cerrado, lo que sugiere inferencia por paso en el orden de microsegundos en CPU, pero no se publican medidas formales.

## Comparativa con modelos similares

No se conocen modelos públicos comparables en la misma categoría (políticas de navegación en rejilla de menos de 25 KB con cuantización a 1 bit). La comparación más cercana es interna al propio repositorio:

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q2_bf64_teacherinit | GRU-256, 23.032 bytes | Episodio de 60 pasos | 77,0 % éxito | MIT | Hugging Face + GitHub |
| D2_int4_h88 | GRU-88, 22.236 bytes | Episodio de 60 pasos | 71,5 % éxito | MIT | GitHub |
| Q1_bf32_teacherinit | GRU-256, 16.458 bytes | Episodio de 60 pasos | 71,8 % éxito | MIT | GitHub |
| D1_int4_h72 | GRU-72, 16.620 bytes | Episodio de 60 pasos | 70,0 % éxito | MIT | GitHub |
| PICO-1 (profesor) | GRU-256 FP32 | Episodio de 60 pasos | 83,2 % (dev) | MIT | No redistribuido |

## Limitaciones y advertencias

- Una única tarea sintética y pequeña: no es un modelo de propósito general y no debe presentarse como tal.
- Solo 3 semillas de entrenamiento por brazo; la selección de modelo usó el split de desarrollo y los números reportados son de validación, que también se usó para la comparación M3, lo que introduce riesgo de sobreajuste en la selección.
- La ventaja frente a los baselines INT4 ajustados por bytes (+1,8 pp y +5,5 pp) es no concluyente: los intervalos de confianza con tres semillas incluyen el cero.
- Durante el entrenamiento los modelos de 1 bit requieren una copia sombra en FP32 de 254-461 KB; el tamaño publicado solo refleja los bytes desplegados.
- El estudiante PICO de 4.572 bytes y el profesor PICO-1 no se redistribuyen en este repositorio.
- El formato GMTR v1 es propietario del autor; no es compatible con safetensors, GGUF ni otros formatos estándar.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá del propio entorno de rejilla; las métricas de éxito no cubren generalización a mapas o tamaños distintos de los evaluados.
- Licencia MIT permite uso comercial, pero el método de factores binarios es una implementación independiente de las ecuaciones de los papers LittleBit; no se incluye código del repositorio CC BY-NC de LittleBit, lo que conviene verificar si se reutiliza el método.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-SUPERMIX-GEOMETRIA
- Repositorio GitHub (código, experimentos, informes y los 16 ficheros de modelo): https://github.com/kai9987kai/SONAPSE-SUPERMIX-GEOMETRIA
- Papers LittleBit (referencia del método de factores binarios): no disponible en la información proporcionada.
