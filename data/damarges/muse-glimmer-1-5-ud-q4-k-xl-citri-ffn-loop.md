# damarges/Muse-Glimmer-1.5-UD-Q4-K-XL-Citri-FFN-Loop

## Resumen

Muse-Glimmer-1.5-UD-Q4-K-XL-Citri-FFN-Loop es un repositorio experimental publicado por el usuario damarges que no contiene pesos nuevos, sino un parche de ejecución (runtime patch) y datos de evaluación para el motor Citri 0.5.8 sobre el modelo Muse-Glimmer-1.5-30B en cuantización Unsloth UD-Q4_K_XL. La idea es una repetición de capa (layer repetition): en cada token se ejecuta dos veces la red feed-forward del bloque 48, de modo que el modelo dispone de un paso adicional de refinamiento antes de predecir el siguiente token.

El parche reutiliza los pesos existentes, no entrena adaptadores ni modifica los archivos del GGUF, y se puede desactivar con la variable de entorno `REPEAT=0`. El objetivo declarado es mejorar la precisión en código generado a velocidad de inferencia similar, orientado a GPU AMD RDNA3 (RX 7900 XTX, 24 GiB). Los resultados publicados son un piloto muy pequeño de nueve problemas de LiveCodeBench v6 que no se replicó con una segunda semilla, por lo que debe considerarse una prueba de concepto y no una mejora establecida.

El repositorio está marcado con etiquetas de experimental, amd, rdna3, layer-repetition y citri, licencia MIT, idioma inglés y el tamaño del repo es de 0,0 GB (solo código y datos, sin pesos).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B) con repetición de la FFN del bloque 48; el parche no cambia la topología de atención |
| Parametros totales | 30B (según el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 524.288 tokens en el piloto (ventana usada); 131.072 tokens recomendados en la instalación inicial |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Unsloth Dynamic 4-bit); el piloto usó además un drafter DFlash2 Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos no incluidos; parche de código + CSV de benchmarks) |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B en formato GGUF (variante Unsloth UD-Q4_K_XL). El repositorio no entrena parámetros: es un parche de runtime para el motor Citri 0.5.8. Tras el paso normal por el bloque 48, el motor suma al residual stream el resultado de la primera pasada de la FFN, vuelve a normalizar y ejecuta de nuevo las proyecciones gate, up y down con los mismos pesos. Una copia separada del vector de normalización posterior a la FFN escala esta contribución extra por 0,25. La atención se ejecuta una sola vez y el parche se controla con `REPEAT=0`/`REPEAT=48×1`.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base se entrenó con RLHF o DPO. Tampoco hay información sobre innovaciones de entrenamiento; la única innovación técnica documentada es la repetición de la FFN en inferencia, implementada en Vulkan para RDNA3 y compatible con un drafter DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto en inglés y generación de código (Python, según los benchmarks de LiveCodeBench).
- Razonamiento en modo "xhigh reasoning" (parámetro de configuración del motor Citri), con temperaturas y muestreo configurables (temperature 1, top-p 0,95, top-k 64, min-p 0).
- Repetición opcional de la FFN del bloque 48 para refinamiento por token, activable o desactivable en tiempo de ejecución.
- Compatibilidad con cuantización GGUF y decodificación especulativa mediante drafter DFlash2.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Evaluación de investigación sobre layer repetition: el repositorio permite reproducir el piloto de LiveCodeBench v6 y medir el efecto de una segunda pasada por la FFN del bloque 48 en una GPU RDNA3 de consumo (RX 7900 XTX).
- Generación de código Python asistida: usando el modelo base Muse-Glimmer-1.5-30B con UD-Q4_K_XL y el motor Citri, se pueden generar soluciones a problemas algorítmicos con razonamiento extendido y muestreo configurable.
- Despliegue local en GPU AMD: el parche está orientado a Vulkan/RDNA3 y permite ejecutar un modelo de 30B cuantizado a 4 bits en 24 GiB de VRAM sin depender de CUDA.
- Ablación y tuning de inferencia: comparar configuraciones con `REPEAT=0` y `REPEAT=48×1` sobre el mismo GGUF y la misma GPU para medir impacto en calidad y throughput.
- Experimentación con decodificación especulativa: combinación de UD-Q4_K_XL con DFlash2 Q4_K_M para acelerar la generación en ventanas de 131.072 o 524.288 tokens.
- Reproducibilidad de benchmarks: el CSV con 22 filas (IDs de pregunta, resultados originales y auditados, tokens y tiempos) sirve para auditar metodologías de evaluación de código, incluidas correcciones de grading.

## Benchmarks y rendimiento

| Tarea (LiveCodeBench v6, subconjunto de 9 problemas) | Baseline | Glimmer Loop | Diferencia |
|---|---:|---:|---:|
| 9 problemas, seed 42 | 7/9 (77,8 %) | 9/9 (100 %) | +22,2 puntos porcentuales |
| Solo las 2 mejoras retesteas, seed 43 | 0/2 | 0/2 | 0 |
| Tokens de salida, seed 42 | 222.293 | 222.792 | +499 |
| Tiempo de pared, seed 42 | 1.384 s | 1.382 s | −2 s |

Notas: las mejoras observadas fueron en `arc190_c` y `arc196_d`; en el retesteo ambas salidas del loop alcanzaron 65.536 tokens. Los totales corregidos tras auditar el grading fueron 7/9 y 9/9 (el checker original daba 3/9 y 5/9). El piloto se ejecutó en una única RX 7900 XTX con el motor Citri 0.3.6 y el parche público porta el loop a la versión 0.5.8. No hay más benchmarks publicados en la información disponible.

## Requisitos de hardware

- GPU: AMD Radeon RX 7900 XTX con 24 GiB de VRAM y drivers Vulkan en funcionamiento (piloto y documentación de instalación).
- VRAM estimada: no disponible de forma explícita; el rango de trabajo documentado es de 24 GiB con el GGUF UD-Q4_K_XL y contexto de 131.072 a 524.288 tokens (este último según el piloto).
- No se documenta compatibilidad con NVIDIA (A100, H100, RTX 4090) ni con macOS/CPU en la información disponible.
- Despliegue: motor Citri (gem `citri` 0.2.6 y `citri-museglimmer15-rx7900xtx` 0.5.8), sobre una revisión fijada de llama.cpp; soporte Vulkan y shaderc 2025.2 o superior.
- Herramientas de compilación: Ruby 3.2 o superior, CMake, build-essential, libvulkan-dev, mesa-vulkan-drivers, vulkan-tools, glslc.
- Latencia y throughput: no disponibles en cifras absolutas; en el piloto se reporta tiempo de pared de 1.384 s para 9 problemas con 222.293 tokens de salida en el baseline, prácticamente idéntico con el loop (1.382 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mejora en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-UD-Q4-K-XL-Citri-FFN-Loop | 30B (base) | 524.288 en piloto | +22,2 pp en piloto de 9 problemas, no replicado | MIT | HF (código y datos, sin pesos) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | baseline del anterior | no disponible en la información | HF (pesos GGUF) |
| Otros modelos de 30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultado experimental no replicado: los dos aciertos extra desaparecieron con una semilla distinta (seed 43), por lo que no hay evidencia de mejora general.
- El subconjunto de 9 problemas se usó para tuning y no constituye una puntuación de suite completa.
- El piloto se ejecutó con Citri 0.3.6; el parche público porta el loop a 0.5.8 y esa versión no está validada con los mismos resultados.
- Los pesos del modelo no están en este repositorio (tamaño 0,0 GB); hay que descargar `unsloth/Muse-Glimmer-1.5-30B-GGUF` por separado.
- Restricción de hardware y plataforma: instalación documentada solo para Linux con GPU AMD RDNA3 y Vulkan; no hay soporte documentado para CUDA ni otros backends.
- El modelo base solo declara inglés como idioma soportado.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.
- Licencia MIT declarada en el repositorio, pero la licencia de los pesos base no se detalla aquí y debe verificarse antes de uso comercial.
- 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin soporte comunitario ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/damarges/Muse-Glimmer-1.5-UD-Q4-K-XL-Citri-FFN-Loop
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Parche: https://huggingface.co/damarges/Muse-Glimmer-1.5-UD-Q4-K-XL-Citri-FFN-Loop/resolve/main/citri-0.5.8.patch
- Datos de benchmarks: ./benchmarks.csv (en el repositorio)
- LiveCodeBench: https://github.com/LiveCodeBench/LiveCodeBench
- Vulkan SDK: https://vulkan.lunarg.com/sdk/home#linux
- No se han publicado otros papers, blogs, demos o repositorios en la información disponible.
