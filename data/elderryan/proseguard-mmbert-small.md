# ElderRyan/ProseGuard-mmBERT-small

## Resumen

ProseGuard-mmBERT-small es un detector de texto generado por IA y localizador de autoría mixta (mixed-authorship) de tipo encoder, desarrollado por ElderRyan. Se construye mediante destilación de conocimiento sobre el encoder multilingüe preentrenado `jhu-clsp/mmBERT-small` (Marone et al., 2025, Johns Hopkins University CLSP). El modelo resuelve el problema de distinguir prosa humana de prosa generada por modelos de lenguaje, incluyendo el caso intermedio de texto asistido por IA, y de señalar qué tramos concretos de un documento han sido insertados o reescritos por una máquina.

Con 141.013.254 parámetros totales y una ventana de contexto de hasta 8.192 tokens, el modelo se distribuye en tres formatos: pesos PyTorch en safetensors (538 MB, FP32 con vocabulario completo de 256.000 tokens), un ONNX INT8 de vocabulario completo (136 MB) para CPU, CoreML y servidores, y una edición Q4 para navegador (51,8 MB) con compactación de vocabulario a 65.536 tokens y cuantización de 4 bits, ejecutable 100% en cliente mediante WASM SIMD y WebGPU.

Su relevancia actual radica en el despliegue en el navegador sin enviar texto a servidores externos, un requisito habitual en entornos académicos y editoriales, y en su calibración asimétrica orientada a reducir falsos positivos sobre prosa humana técnica y académica, incluyendo la de autores no nativos de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer moderno (ModernBERT / mmBERT), con cabeceras multi-tarea de pooling y ventana deslizante |
| Parámetros totales | 141.013.254 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens |
| Tipos de cuantización | FP32 (safetensors), INT8 (ONNX), 4-bit MatMulNBits + UINT8 Gather (ONNX web) |
| Idiomas soportados | Inglés, chino, japonés; multilingüe (heredado de mmBERT) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (INT8 y Q4) |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/mmBERT-small`, un transformer de tipo ModernBERT multilingüe. Sobre él se añaden tres cabeceras: una clasificación de documento en tres clases `[P(Human), P(AI-Assisted), P(AI-Native)]` que combina attention pooling aprendido, token-salience pooling y mean pooling, junto con una puntuación continua de intensidad de edición en el rango [0, 1]; una cabecera a nivel de token que produce probabilidades de IA por token; y una ventana deslizante de 64 tokens que calcula la puntuación máxima por ventana para detectar inserciones localizadas de IA dentro de manuscritos humanos largos.

El entrenamiento emplea destilación de conocimiento desde `ElderRyan/ProseGuard-mmBERT-base` con pérdidas KL multi-cabecera y MSE a nivel de token. El corpus se compone de materiales multilingües con licencias comerciales limpias (MIT, Apache-2.0, CC-BY-SA) y aplica técnicas de aumento como SpanMix (empalme online de párrafos para simular autoría mixta) y des-shortcutting de formato. Destaca una penalización asimétrica de falsos positivos de 12x sobre prosa humana académica y técnica difícil, minada específicamente para reducir el sesgo contra autores no nativos de inglés.

## Capacidades

- Detección de texto generado por IA a nivel de documento, con clasificación en tres clases: humano, asistido por IA y nativo de IA.
- Puntuación continua de intensidad de edición (0 a 1) que estima cuánto se ha modificado un texto.
- Localización de tramos generados por IA dentro de documentos mixtos mediante probabilidades por token y ventanas deslizantes de 64 tokens.
- Soporte multilingüe en inglés, chino y japonés, con cobertura adicional heredada del encoder mmBERT.
- Ejecución en el navegador del cliente sin dependencias de servidor (WASM SIMD y WebGPU).
- Inferencia en CPU sin PyTorch mediante ONNX Runtime.
- Calibración incluida (temperatura y mezcla de ventana) para ajustar umbrales de decisión.

## Casos de uso

- Revisión editorial y académica: detectar si un manuscrito enviado a una revista o congreso contiene secciones generadas por IA, usando la clasificación de tres clases y la puntuación de intensidad de edición para distinguir entre asistencia legítima y generación nativa.
- Herramientas de integridad académica en el navegador: integrar la edición Q4 en portales de envío de trabajos para que el texto del estudiante nunca abandone el dispositivo, cumpliendo requisitos de privacidad y RGPD.
- Detección de autoría mixta en documentos largos: localizar párrafos insertados por IA dentro de un manuscrito predominantemente humano gracias a la cabecera de ventana deslizante de 64 tokens y al contexto de 8.192 tokens.
- Moderación de contenido en plataformas: clasificar publicaciones o comentarios generados automáticamente a escala en servidores con ONNX Runtime en CPU, sin necesidad de GPU.
- Análisis forense de documentos: combinar las probabilidades por token con la puntuación de documento para reconstruir qué partes de un texto han sido reescritas, útil en contextos legales o periodísticos.
- Filtrado de datos de entrenamiento: descartar o etiquetar corpus generados sintéticamente antes de usarlos para entrenar otros modelos, aprovechando el alto TPR a bajo FPR del build INT8.
- Investigación en detección de IA: servir como línea base reproducible y multilingüe con pesos abiertos y licencia MIT para comparar contra detectores comerciales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto OOD-2026 Modern (338 pasajes humanos frente a 56 pasajes de IA de generadores de 2026):

| Build | ROC-AUC | TPR@1%FPR (IC 95%) | Claude Opus 5 @1%FPR | Artículos ESL marcados @0,5 |
|---|---|---|---|---|
| `onnx/model_int8.onnx` (136 MB) | 0,998 | 94,6% (86 a 100) | 11/12 | 13,7% (25/183) |
| `web/model_web_q4.onnx` (51,8 MB) | 0,988 | 76,8% (62 a 91) | 6/12 | 0,5% (1/183) |
| `Oxidane/tmr-ai-text-detector` | 0,867 | 50,0% (38 a 70) | 0/12 | 13,1% (24/183) |
| `TextSight e5-small-lora` | 0,671 | 25,0% (11 a 38) | 1/12 | 10,4% (19/183) |

Divisiones held-out con pesos PyTorch (N=1.400, TPR@1%FPR):

| Conjunto | TPR@1%FPR |
|---|---|
| NLPCC-2025 chino | 75,5% |
| C-ReD | 96,8% |
| AnxForever | 83,6% (subconjunto light-polish 72,7%) |
| RAID+MAGE ataques en inglés | 53,9% |

## Requisitos de hardware

- Pesos PyTorch FP32: aproximadamente 538 MB en disco; VRAM en torno a 1 GB para inferencia con batch pequeño.
- ONNX INT8: 136 MB; ejecutable en CPU sin GPU, con consumo de RAM inferior a 1 GB.
- Edición web Q4: 51,8 MB en bruto (45,1 MiB gzip); funciona en navegadores de escritorio y móviles con WASM SIMD o WebGPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) acelera la variante PyTorch, pero el diseño está optimizado para CPU y navegador.
- Despliegue: ONNX Runtime (CPU, CoreML), PyTorch con safetensors, ejecución en navegador mediante worker JS; compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TPR@1%FPR (OOD-2026) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProseGuard-mmBERT-small (INT8) | 141 M | 8.192 | 94,6% | MIT | Hugging Face, ONNX, navegador |
| ProseGuard-mmBERT-small (Q4 web) | 141 M | 8.192 | 76,8% | MIT | Hugging Face, navegador |
| Oxidane/tmr-ai-text-detector | no disponible | no disponible | 50,0% | no disponible | Hugging Face |
| TextSight e5-small-lora | no disponible | no disponible | 25,0% | no disponible | Hugging Face |

No se dispone de datos de benchmarks de detectores comerciales (GPTZero, Originality.ai, Pangram, ZeroGPT) sobre esta misma división, según indica la propia model card.

## Limitaciones y advertencias

- El build INT8 marca como IA el 13,7% de los artículos de autores no nativos de inglés (ESL) con umbral 0,5; es imprescindible calibrar el umbral sobre texto humano propio antes de usarlo en producción.
- El build Q4 para navegador pierde unos 18 puntos de recall respecto al INT8 por la cuantización a 4 bits y la compactación de vocabulario.
- El rendimiento cae notablemente en ataques adversariales en inglés (RAID+MAGE: 53,9% TPR@1%FPR), por lo que no debe emplearse como única prueba en contextos de alto riesgo.
- Los detectores de texto IA tienen riesgo inherente de sesgo contra determinados estilos, registros y autores; la penalización asimétrica de falsos positivos mitiga pero no elimina este problema.
- La cobertura lingüística verificada se limita a inglés, chino y japonés; el rendimiento en otras lenguas heredadas de mmBERT no está documentado.
- No se han publicado resultados frente a APIs comerciales en la misma división, lo que impide una comparación directa fiable.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre decisiones tomadas a partir de sus puntuaciones (sanciones académicas, moderación) recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-small
- Model card principal de ProseGuard: https://huggingface.co/ElderRyan/proseguard
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo profesor para destilación: https://huggingface.co/ElderRyan/ProseGuard-mmBERT-base
- Paper de mmBERT: https://arxiv.org/abs/2509.06888
- Detector comparativo Oxidane/tmr-ai-text-detector: https://huggingface.co/Oxidane/tmr-ai-text-detector
