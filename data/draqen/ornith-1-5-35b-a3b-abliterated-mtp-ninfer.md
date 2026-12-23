# Draqen/Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer

## Resumen

Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer es un artefacto cuantizado en formato `.ninfer` derivado de Huihui-Ornith-1.5-35B-A3B-abliterated, una variante "abliterated" (sin rechazo por alineamiento de seguridad) de un modelo MoE de 35B parámetros totales y 3B activos, con capacidades multimodales de imagen-a-texto. El autor, Draqen, ha sustituido la cabeza MTP original por la cabeza entrenada por Shisa AI para mejorar la decodificación especulativa, e integra también un compañero DFlash de z-lab/Qwen3.6-35B-A3B-DFlash.

El artefacto está empaquetado específicamente para el backend NInfer (v0.16.1 o superior, formato de contenedor v3) y ha sido validado en una única RTX 3090 de 24 GB, con un contexto por defecto de 237.568 tokens y visión activada manteniendo la torre visual en RAM del sistema. El modelo descargable ocupa 21,23 GiB y el repo completo 45,6 GB.

Su relevancia radica en demostrar que un MoE de 35B con contexto de ~237K y multimodalidad puede servirse en una GPU de consumo con cuantización groupwise-int y decodificación especulativa MTP, alcanzando 175–330 tokens/s en pruebas puntuales del mantenedor. La licencia es Apache 2.0, aunque el etiquetado "uncensored" y "not-for-all-audiences" condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con cabeza MTP para decodificación especulativa y torre de visión; base Qwen3.6 |
| Parametros totales | 35B (según nomenclatura 35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 237.568 tokens por defecto (KV rk4v4); configurable (p. ej. 196.608 para más margen de VRAM) |
| Tipos de cuantizacion | Cuantización groupwise-int en contenedor `.ninfer` (formato v3) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario NInfer v3); repo de 45,6 GB; artefacto descargable de 21,23 GiB (22.791.114.843 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B parámetros totales con 3B activos por token, identificado en los tags como derivado de Qwen3.6. Sobre esa base, Huihui aplicó una técnica de "abliteration" para eliminar los mecanismos de rechazo del alineamiento de seguridad, produciendo la variante abliterated. Draqen ha compuesto tres componentes: el checkpoint abliterated de Huihui, la cabeza MTP entrenada por Shisa AI (destilada por KL) y un compañero DFlash de z-lab.

La innovación técnica principal es la decodificación especulativa mediante MTP (Multi-Token Prediction). La cabeza MTP original de Ornith mostraba una aceptación de borrador del 32,19% en las pruebas publicadas por Shisa, mientras que la cabeza destilada de Shisa alcanza el 60,51%, lo que se traduce en mayor velocidad de generación al aceptar tokens predichos en lotes. El camino validado en RTX 3090 usa MTP con ventana de borrador de cuatro (`--draft-tokens 4 --lm-head-draft`). El artefacto incluye además DFlash, pero no está validado en la ruta de referencia. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en las etapas originales.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidades multimodales de imagen-a-texto (`pipeline: image-text-to-text`), con torre de visión activada por defecto en modo overlay (torre en RAM del sistema) y contexto completo.
- Decodificación especulativa mediante cabeza MTP (ventana de borrador de 4) y compañero DFlash.
- Contexto muy largo: 237.568 tokens por defecto, con KV rk4v4.
- Modelo "abliterated" y "uncensored": sin los mecanismos de rechazo típicos del alineamiento de seguridad.
- Compatible con clientes OpenAI-compatible (API en `http://127.0.0.1:8080/v1`, streaming con `stream: true`).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo: el modelo procesa imágenes (p. ej. capturas de 1920×1080 con primer token en 0,9–1,5 s) junto con texto en una única RTX 3090, adecuado para análisis de documentos, capturas o diagramas sin depender de la nube.
- Procesamiento de documentos extensos: con 237.568 tokens de contexto, permite resumir, extraer y razonar sobre libros técnicos, expedientes o bases de código completas en una sola pasada.
- Generación de texto creativo sin restricciones de contenido: la variante abliterated está pensada para usuarios que necesitan respuestas sin filtros de seguridad, con la advertencia de uso responsable.
- Investigación en decodificación especulativa: el artefacto sirve como banco de pruebas para comparar cabezas MTP (original vs. Shisa) y DFlash en un backend concreto (NInfer), midiendo aceptación de borrador y throughput.
- Servicio local OpenAI-compatible para herramientas de desarrollo: integrable con clientes como OpenCode apuntando a `http://127.0.0.1:8080/v1` con streaming, útil para autocompletado y asistencia en IDE en un entorno aislado.
- Experimentación con cuantización groupwise-int en GPU de consumo: referencia práctica de cómo servir un MoE de 35B en 24 GB de VRAM con KV rk4v4 y gráficos CUDA.
- Evaluación de robustez y alineamiento: al ser una variante abliterated, es útil para estudiar el efecto de eliminar el rechazo en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones del mantenedor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de decodificación | ~175–330 tokens/s | NInfer v0.16.1, rk4v4 KV, CUDA graphs, MTP4, RTX 3090, peticiones cortas |
| Tiempo hasta primer token (imagen 1920×1080) | 0,9–1,5 s | RTX 3090, visión activada |
| Aceptación de borrador MTP (cabeza original Ornith) | 32,19% | Prueba upstream de Shisa |
| Aceptación de borrador MTP (cabeza Shisa KL-distilled) | 60,51% | Prueba upstream de Shisa |
| Solicitudes completadas de referencia | 4.298 elegibles (24 oct – 11 nov 2026) | NInfer-3090 v0.6, rk8v4 KV, v2 con pesos idénticos |

Estos datos son comprobaciones puntuales del mantenedor, no benchmarks reproducibles; la velocidad en contexto largo con v0.16.1 no se ha medido.

## Requisitos de hardware

- VRAM estimada: 24 GB para el artefacto de 21,23 GiB en RTX 3090 con contexto por defecto (237.568 tokens, KV rk4v4) y visión en overlay (torre en RAM del sistema). Reducir a `--context 196608` libera VRAM.
- GPU recomendadas: RTX 3090 24 GB es la configuración validada. Otras GPU pueden funcionar con NInfer upstream, pero no están verificadas para este artefacto.
- Cabe en GPU de consumo: sí, en RTX 3090 24 GB con el backend NInfer-3090 v0.16.1 (Windows x64, `ninfer-rtx3090-windows-x64-0.16.1-rtx3090.zip`).
- Opciones de despliegue: NInfer v0.16.1+ (formato contenedor v3; versiones v0.6.x y anteriores no cargan el artefacto). El lanzador `launch-ornith-3090.py` requiere Python 3 en PATH sin dependencias externas; opciones `--exe`, `--model`, `--context`, `--vision off`, `--no-gpu-reset`. Servidor OpenAI-compatible en puerto 8080 (con watchdog) y 8081 (backend directo).
- Watchdog opcional: `ninfer-watchdog.py` con `watchdog_stream.py` y `watchdog_probe.py`; reinicia el backend si detecta bucles de salida repetitiva (históricamente con >110K tokens activos en v0.6).
- Latencia y throughput: ~175–330 tokens/s en decodificación (RTX 3090, MTP4, peticiones cortas); primer token de imagen 1080p en 0,9–1,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer (este) | 35B totales / 3B activos | 237.568 tokens (rk4v4) | Apache 2.0 | HF, formato `.ninfer` v3 | Cabeza MTP Shisa (60,51% aceptación), multimodal, validado en RTX 3090 |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated | 35B / 3B | No disponible | Apache 2.0 | HF | Modelo base abliterated sin cabeza MTP mejorada ni empaquetado NInfer |
| shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY | 35B / 3B | No disponible | No disponible | HF | Solo la cabeza MTP destilada por KL, para sustituir la original |
| z-lab/Qwen3.6-35B-A3B-DFlash | 35B / 3B | No disponible | No disponible | HF | Compañero DFlash incluido en el artefacto, no validado en la ruta RTX 3090 |

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se ha eliminado el rechazo por alineamiento de seguridad, por lo que puede generar contenido inapropiado; etiquetado "not-for-all-audiences". Uso responsable obligatorio.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que midan fiabilidad factual.
- Idioma: no se especifican idiomas soportados; el rendimiento multilingüe no está verificado.
- Restricción de backend: requiere NInfer v0.16.1+ y formato contenedor v3; versiones anteriores no cargan el artefacto y otras GPU no están verificadas.
- Historial de bucles: en NInfer-3090 v0.6 se observaron salidas repetitivas o infinitas con más de ~110K tokens activos; el mantenedor considera el problema resuelto en v0.16.1, pero el watchdog sigue disponible como salvaguarda.
- Medidas de rendimiento no reproducibles: los 175–330 tokens/s son comprobaciones puntuales, no benchmarks; la velocidad en contexto largo no se ha medido.
- Visión en modo overlay: la torre visual reside en RAM del sistema, lo que exige memoria RAM suficiente además de la VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por un modelo sin filtros de seguridad debe revisarse antes de producción.
- El artefacto incluye DFlash pero la ruta validada solo usa MTP con ventana de 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Draqen/Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Cabeza MTP de Shisa: https://huggingface.co/shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY
- Compañero DFlash: https://huggingface.co/z-lab/Qwen3.6-35B-A3B-DFlash
- Backend NInfer-3090 v0.16.1: https://github.com/Don-Chad/ninfer-3090/releases/tag/v0.16.1-rtx3090
- NInfer upstream: https://github.com/Neroued/ninfer
