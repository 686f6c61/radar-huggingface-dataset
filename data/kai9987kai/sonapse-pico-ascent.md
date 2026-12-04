# Kai9987kai/SONAPSE-PICO-ASCENT

## Resumen

SONAPSE-PICO-ASCENT es una colección de políticas GRU ultracompactas para el entorno sintético SONAPSE-PICO, un GridWorld de 13×13 con observaciones binarias de 55 dimensiones y 4 acciones posibles. El modelo lo desarrolla Kai9987kai y se publica bajo licencia MIT como artefacto de investigación centrado en compresión extrema y robustez frente a ruido, no como un modelo de lenguaje ni un sistema de propósito general.

Técnicamente no es un transformer ni un LLM: son redes recurrentes GRU destiladas del profesor PICO-1 (129,896 bytes, H=256) mediante imitación (DAgger con etiquetas de MapperExpert), destilación de conocimiento a temperatura T=2 y entrenamiento con cuantización consciente (QAT) que replica exactamente el exportador. Los finalistas van desde 444 bytes (INT3, H=4) hasta 9,774 bytes (INT4, H=52), con precisión limpia entre el 25,0% y el 74,5% en un conjunto bloqueado de 4.096 episodios.

Su relevancia es acotada pero clara para quien investigue tiny-ML: ofrece un banco de pruebas reproducible de compresión de políticas, cuantización INT2/INT3/INT4, robustez ante ruido de flip del 5% y aprendizaje continuo (EWC, replay), con runtimes en Python, C99 y navegador, todo verificable mediante checksums y trazas entre runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente (política de agente), no transformer |
| Parametros totales | No disponible (expresado en bytes: de 444 B a 9.774 B según finalista; profesor de 129.896 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (observación de 55 dimensiones por paso; estado oculto H de 4 a 52 unidades) |
| Tipos de cuantizacion | INT2, INT3 e INT4 (formato PICO v1 con cabecera JSON e INT4; PICO v2 binario con 2/3/4 bits) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `.pico` (v1 y v2), con checksums; cabezas predictivas auxiliares en `.npz` |

## Arquitectura y entrenamiento

Cada finalista es una GRU de tamaño oculto variable (H=4, 9, 14, 28 o 52) que recibe un vector binario de 55 dimensiones y emite una de 4 acciones. El entrenamiento combina DAgger con etiquetas de acción de MapperExpert (experto no privilegiado), destilación del profesor PICO-1 a temperatura T=2, inicialización de unidades causales con reconstrucción ridge, retropropagación a través del tiempo (BPTT) y QAT que replica bit a bit el exportador. No se emplea aprendizaje por refuerzo ni información privilegiada en inferencia.

La innovación principal es el formato PICO v2, que permite ejecutar modelos sin expansión a FP32 mediante un modo packed-stream opcional (con flags `--lazy-bias` y `--borrow`), obteniendo resultados idénticos bit a bit. Por ejemplo, Plus52 consume 13.362 B de RAM con la compuerta c548 frente a 71.660 B en modo expandido. El runtime C99 incluido es upstream `sonapse-pico-c99` en el commit `f1cea07`, y existe un verificador de trazas entre runtimes (`ascent_cli verify`).

## Capacidades

- Política de control en un GridWorld 13×13 con observación binaria de 55 dimensiones y 4 acciones discretas.
- Razonamiento secuencial a través del estado oculto de la GRU (memoria recurrente de H pasos).
- Robustez parcial ante ruido de flip del 5% en la observación (evaluada con la compuerta c548).
- Ejecución en tres runtimes: Python (`ascent.policy.GRUAgent`), C99 (`ascent_cli`) y navegador (archivo único `lab/index.html` offline).
- Verificación de integridad mediante checksums y trazas cross-runtime.
- Aprendizaje continuo: variantes con EWC, replay y naive (`cl_dense_*`).
- Predicción auxiliar MPMC con cabeza de 1.000 B en INT4.
- No soporta tool calling, function calling, agentes multi-paso genéricos, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en compresión de políticas: comparar recetas (pico4, nano9, micro14, core28, plus52) bajo el mismo protocolo bloqueado de 4.096 episodios para medir el compromiso tamaño/precisión.
- Estudio de cuantización extrema: usar los formatos PICO v1 y v2 con INT2/INT3/INT4 para analizar la degradación de precisión a 444 bytes y validar QAT exacto frente al exportador.
- Evaluación de robustez ante ruido: aplicar el 5% de flip y la compuerta c548 para medir la caída de rendimiento (por ejemplo, Plus52 pasa de 74,5% a 61,9%).
- Benchmark de aprendizaje continuo: reproducir los experimentos `cl_dense_{naive,ewc,replay}` para comparar olvido catastrófico en políticas tiny.
- Validación de runtimes embebidos: usar el runtime C99 con packed-stream para medir huella de RAM (13.362 B en Plus52) antes de portar a microcontroladores.
- Docencia y demostraciones: abrir `lab/index.html` en el navegador sin conexión para ejecutar todos los finalistas con sus compuertas sensoriales.
- Verificación de reproducibilidad: comprobar trazas cross-runtime con `ascent_cli verify` y checksums de los archivos `.pico`.

## Benchmarks y rendimiento

Resultados sobre el conjunto bloqueado final (n=4.096), precisión limpia y con ruido de flip del 5% más compuerta c548:

| Archivo | Bytes | Formato | Limpio | Ruido 5% + c548 |
|---|---:|---|---:|---:|
| ascent_pico4_512.pico | 444 | v2 INT3, H=4 | 25,0% | 22,0% |
| ascent_nano9_1k.pico | 955 | v2 INT3, H=9 | 35,1% | 27,6% |
| ascent_micro14_2k5.pico | 2.480 | v1 INT4, H=14 | 60,5% | 50,5% |
| ascent_core28_5k.pico | 4.888 | v1 INT4, H=28 | 67,7% | 56,8% |
| ascent_core28n_5k.pico | 4.888 | v1 INT4, H=28, noise-aware | 63,6% | 50,7% |
| ascent_plus52_10k.pico | 9.774 | v2 INT4, H=52 | 74,5% | 61,9% |
| pico1_teacher.pico (profesor) | 129.896 | v1 INT4, H=256 | 80,1% | 69,7% |

Medias por semilla de entrenamiento (semillas 1 y 2, conjunto limpio bloqueado):

| Receta | Media ± desviación |
|---|---|
| plus52 | 75,8 ± 1,2% |
| core28 | 68,0 ± 0,8% |
| core28n | 61,5 ± 2,5% |
| micro14 | 57,1 ± 3,9% |
| nano9 | 37,5 ± 3,2% |
| pico4 | 17,0 ± 6,9% |

Como referencia, el estudiante histórico de 4.572 B (no incluido por falta de licencia) alcanza el 52,1% limpio en el mismo split.

## Requisitos de hardware

- VRAM: no aplica; los modelos ocupan entre 444 B y 9.774 B en disco, y de decenas a miles de bytes en RAM según el modo de ejecución.
- RAM en modo expandido: hasta 71.660 B para Plus52; en packed-stream con c548, 13.362 B.
- GPU: no necesaria; la inferencia es de un único paso GRU sobre vectores de 55 dimensiones.
- CPU: cualquier procesador moderno; el runtime C99 está pensado para entornos con recursos mínimos.
- Cabe en cualquier GPU de consumo, pero no está optimizado para ellas; el despliegue natural es CPU, navegador o microcontrolador (aunque el autor indica que ningún modelo se ha probado en microcontrolador).
- Opciones de despliegue: Python (`ascent.policy.GRUAgent`), C99 (`ascent_cli info|run|bench|sizes|selftest`), navegador (`lab/index.html`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Precisión limpia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ascent_plus52_10k | GRU H=52, INT4 | 9.774 B | 74,5% | MIT | Incluido |
| ascent_core28_5k | GRU H=28, INT4 | 4.888 B | 67,7% | MIT | Incluido |
| pico1_teacher | GRU H=256, INT4 | 129.896 B | 80,1% | MIT | Incluido |
| Estudiante histórico 4.572 B | GRU | 4.572 B | 52,1% | No disponible | No incluido |
| Modelos de lenguaje de propósito general | Transformer | Miles de millones | No comparable | Variable | No comparable |

No se dispone de otros modelos comparables de la misma categoría (políticas tiny en GridWorld) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no apto para control de sistemas reales.
- Entrenado con una única familia sintética; otras familias se evalúan solo en zero-shot.
- La compuerta sensorial asume un mapa estático.
- Cada receta tiene tres semillas; los archivos de la semilla 0 a menudo son la mejor semilla, por lo que debe citarse la media, no el mejor caso.
- El runtime C por defecto (v0.2) desquantiza a FP32; el modo packed-stream es opt-in en v0.3 (en desarrollo).
- Ningún modelo se ha probado en un microcontrolador.
- No procesa lenguaje natural, por lo que no hay sesgos lingüísticos evaluables, pero tampoco capacidades de diálogo.
- Riesgo de alucinación no aplicable en el sentido habitual; el fallo se manifiesta como acciones subóptimas en el GridWorld.
- Licencia MIT permite uso comercial, pero el valor práctico fuera del entorno de investigación es nulo.
- Detalles adicionales en `reports/LIMITATIONS.md` del dataset de evidencias.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-PICO-ASCENT
- Repositorio GitHub (código, runtimes e informes): https://github.com/kai9987kai/SONAPSE-PICO-ASCENT
- Runtime C99 upstream `sonapse-pico-c99` (commit `f1cea07`): referenciado en la model card, sin URL directa disponible.
