# kadzaki/tiny-voca-msa

## Resumen

Tiny Voca MSA es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (Modern Standard Arabic, MSA) desarrollado por el usuario kadzaki. Se trata de un modelo extremadamente compacto, con 4.531.723 parámetros, que genera audio mono a 24 kHz en una única voz sintética identificada como `a000`. El grafo ONNX exportado incluye tanto el modelo acústico como el sintetizador source-filter, lo que permite ejecutar la inferencia completa en CPU procesando una locución cada vez.

El modelo se entrenó desde cero con semilla 20261225 sobre 46.130 locuciones alineadas (91,42 horas) del corpus público MSA Duplex Assistant TTS. Los pesos exportados son la media de los pasos 90.000, 100.000 y 104.000, seleccionada sobre 215 locuciones de validación disjuntas a nivel de diálogo antes de la evaluación comparativa. La arquitectura y el código de entrenamiento provienen del proyecto Tiny Voca de Muhammed Nazeem, mientras que el frontend fonético árabe y las reglas numéricas se redistribuyen desde el port árabe Apache-2.0 de Oddadmix.

Su relevancia actual radica en que ofrece TTS en árabe estándar con un coste computacional mínimo (apto para CPU, sin GPU) y una licencia permisiva Apache-2.0, lo que facilita su integración en asistentes de voz, pipelines de accesibilidad o sistemas embebidos donde el despliegue de modelos TTS de mayor tamaño no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Voca (modelo acústico + sintetizador source-filter), exportado a ONNX |
| Parametros totales | 4.531.723 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, procesa una locución completa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe estándar moderno (MSA) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Voces disponibles | 1 (`a000`) |
| Modo de inferencia | CPU, una locución a la vez |
| Dataset de entrenamiento | oddadmix/msa-duplex-assistant-tts (46.130 locuciones, 91,42 h) |
| Semilla de entrenamiento | 20261225 |
| Checkpoint exportado | Media de pasos 90.000, 100.000 y 104.000 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Tiny Voca, un diseño compacto de TTS que combina un modelo acústico con un sintetizador source-filter, ambos empaquetados en un único grafo ONNX. El modelo se entrenó desde cero con semilla 20261225 sobre 46.130 locuciones alineadas (91,42 horas) del corpus público MSA Duplex Assistant TTS. Los pesos finales son la media de tres checkpoints (pasos 90.000, 100.000 y 104.000), seleccionada sobre 215 locuciones de validación disjuntas a nivel de diálogo antes de la evaluación comparativa.

El pipeline de inferencia no es puramente end-to-end: el backend Tiny Voca Arabic del repositorio Open TTS Leaderboard expande números, restaura las marcas vocálicas (diacríticos) mediante el codificador-decodificador CATT v2, aplica las reglas fonéticas y de acentuación árabes incluidas y pasa el resultado a `onnx/model.onnx`. El código de arquitectura y entrenamiento procede del proyecto Tiny Voca de Muhammed Nazeem; el frontend fonético árabe y las reglas numéricas se redistribuyen desde el port árabe Apache-2.0 de Oddadmix, y el backend de benchmark usa el paquete diacritizador CATT del demo de Oddadmix.

## Capacidades

- Síntesis de voz en árabe estándar moderno (MSA) con una única voz sintética (`a000`).
- Generación de audio mono a 24 kHz por locución completa (whole-utterance).
- Expansión automática de números y restauración de marcas vocálicas (diacríticos) mediante CATT v2.
- Aplicación de reglas fonéticas y de acentuación árabes integradas en el backend.
- Inferencia en CPU, sin necesidad de GPU.
- Empaquetado en un único grafo ONNX que incluye modelo acústico y sintetizador.
- No soporta clonación de voz.
- No dispone de interfaz de streaming.
- No cubre árabe dialectal ni code-switching (fuera de su alcance verificado).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Asistentes de voz en árabe estándar: el modelo puede sintetizar respuestas de un asistente conversacional en MSA con un coste computacional mínimo, ejecutándose en CPU y generando audio a 24 kHz adecuado para reproducción en dispositivos de consumo.
- Accesibilidad y lectura de textos: integración en lectores de pantalla o aplicaciones de accesibilidad que necesiten convertir texto árabe en voz sin depender de servicios en la nube, gracias a su licencia Apache-2.0 y a su ejecución local en ONNX Runtime.
- Sistemas embebidos y de borde (edge): al requerir solo CPU y un grafo ONNX de pequeño tamaño, es adecuado para dispositivos con recursos limitados donde no cabe un TTS de mayor tamaño.
- Generación de avisos y notificaciones pregrabadas: síntesis por lotes de mensajes cortos en MSA (avisos, notificaciones, mensajes de sistema) procesando una locución cada vez.
- Prototipado e investigación en TTS árabe: como modelo base compacto y reproducible (semilla fija, dataset público) para experimentos de síntesis en MSA y comparación con otros sistemas.
- Pipelines de evaluación TTS: integrable en el backend Tiny Voca Arabic del Open TTS Leaderboard para reproducir benchmarks locales con el evaluador y la revisión de Qwen3-ASR indicados.

## Benchmarks y rendimiento

Resultados de la reproducción local del benchmark proporcionados en la model card (mismo evaluador y revisión de Qwen3-ASR para ambos checkpoints):

| Split de test oficial árabe | Locuciones | WER Tiny Voca MSA | WER Oddadmix |
|---|---:|---:|---:|
| MiniMax | 100 | 1,50% | 1,80% |
| ZTTS2-Eval Mini clean | 107 | 4,66% | 4,82% |
| Composite | 207 | 3,08% | 3,31% |

El intervalo de confianza pareado al 95% para la diferencia de WER compuesto fue de −0,66 a +0,22 puntos porcentuales. Los resultados oficiales alojados están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU (no se especifica requisito de VRAM).
- GPU recomendadas: no disponible; la inferencia documentada es en CPU.
- ¿Cabe en GPU de consumo? No aplica según la documentación; el despliegue previsto es en CPU.
- Opciones de despliegue: ONNX Runtime con el backend Tiny Voca Arabic del repositorio Open TTS Leaderboard; invocación directa colocando el directorio `scripts` del leaderboard en `PYTHONPATH` y pasando el Hub ID y la revisión como `--model_id` y `--revision`. Las dependencias de runtime se especifican en `job_image.sh` del backend.
- Latencia y throughput estimados: no disponibles; el modelo procesa una locución a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tiny Voca MSA (kadzaki) | 4.531.723 | MSA | Apache-2.0 | ONNX | 1 voz, CPU, sin streaming ni clonación |
| Oddadmix Tiny Voca Arabic | no disponible | Árabe | Apache-2.0 | no disponible | Port árabe del que se redistribuyen frontend fonético y reglas numéricas; WER compuesto 3,31% en la reproducción local |
| Tiny Voca (n4ze3m) | no disponible | no disponible | no disponible | no disponible | Proyecto original de arquitectura y código de entrenamiento |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos TTS árabes de referencia.

## Limitaciones y advertencias

- Una única voz sintética (`a000`); no hay clonación de voz ni selección de hablante.
- Sin interfaz de streaming: genera audio por locución completa.
- Alcance verificado limitado al árabe estándar moderno; el árabe dialectal y el code-switching quedan fuera de su alcance verificado.
- Dependencia de un frontend externo (expansión de números, diacritización con CATT v2, reglas fonéticas) para el pipeline completo; el grafo ONNX por sí solo no cubre esa normalización.
- Los resultados de benchmark son reproducciones locales; los resultados oficiales alojados están pendientes.
- Riesgo de sesgos y alucinaciones acústicas: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución a los proyectos de origen (Tiny Voca de Muhammed Nazeem, port árabe de Oddadmix, CATT).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kadzaki/tiny-voca-msa
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/msa-duplex-assistant-tts
- Backend Tiny Voca Arabic (Open TTS Leaderboard): https://github.com/huggingface/open-tts-leaderboard/tree/bb195d50ff84d44650e1fffa19e32a87bf1bf08e/tiny-voca-arabic
- Evaluador (Open TTS Leaderboard): https://github.com/huggingface/open-tts-leaderboard/tree/bb195d50ff84d44650e1fffa19e32a87bf1bf08e
- Revisión de Qwen3-ASR usada en el benchmark: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf/tree/bcd2b5b7f32b480ab5790554cfa8347f246a14f3
- Tiny Voca (proyecto original): https://github.com/n4ze3m/tiny-voca
- Oddadmix Arabic port: https://huggingface.co/oddadmix/tiny-voca-arabic/tree/e529f716965142f51835adc9e5661f224c3fa103
- CATT (diacritizador): https://github.com/abjadai/catt
