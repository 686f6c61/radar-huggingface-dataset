# CodeDoes/RWKV7-G1n-2.9B-BitNet-b1.58

## Resumen

RWKV7-G1n-2.9B-BitNet-b1.58 es una variante con cuantización ternaria (1,58 bits) y entrenamiento consciente de la cuantización (QAT, *quantization-aware training*) del modelo base RWKV/RWKV7-G1n-2.9B-20261212, publicado por el usuario CodeDoes. El objetivo es comprobar si una arquitectura RWKV7 de 2,9B parámetros puede sobrevivir a un reemplazo de pesos ternarios (esquema W1.58A8) sin colapso de calidad, un paso previo habitual para modelos ejecutables en hardware de bajo consumo.

Se trata de un experimento parcial: el entrenamiento se detuvo por límite de tiempo tras 2,47M de tokens (301 de 610 pasos previstos), con una perplejidad de evaluación de 116,88 frente a 10,183 del modelo base en bf16. La curva de pérdida seguía bajando en el momento del corte, por lo que el artefacto debe considerarse un punto de partida reproducible y no un modelo convergido.

La relevancia actual es metodológica: documenta de forma transparente el proceso, los scripts de entrenamiento, la dequantización y los resultados intermedios de una receta BitNet b1.58 aplicada a RWKV7, con licencia Apache 2.0 y todos los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (G1n), 32 capas, recurrencia WKV7 con scan asociativo por chunks |
| Parametros totales | 2.954M (2,9B) |
| Parametros activos | no disponible (no es MoE) |
| Parametros cuantizados | 2.517M (85,2%) en 6 proyecciones por capa |
| Longitud de contexto | 65.536 tokens (según checkpoint base `ctx65536`) |
| Tipos de cuantizacion | Pesos ternarios b1.58 (absmean por tensor, códigos int8 + escala) y activaciones int8 por fila (W1.58A8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model_ternary.pt` (códigos int8 + escalas), `.pth` dequantizado en bf16 (5,90 GB) |
| Tamano del repo | 8,4 GB |
| Modelo base | RWKV/RWKV7-G1n-2.9B-20261212 |
| Libreria | rwkv |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RWKV7-G1n del checkpoint base: 32 capas con mecanismo de atención lineal recurrente WKV7, sin atención cuadrática, lo que permite contexto de 65.536 tokens con coste lineal. La cuantización QAT se aplica a seis matrices por capa (receptance, key y value apiladas en 3×2560×2560; salida de atención 2560×2560; key de FFN 2560×10240; value de FFN 10240×2560), que suman el 85,2% de los parámetros. El resto (LoRA, normalizaciones, parámetros de mezcla x-mix, embeddings y lm head) permanece congelado en bf16.

El método W1.58A8 usa estimadores de gradiente recto (*straight-through estimators*): los pesos se cuantizan a ternario con escala absmean recalculada en cada paso forward (`s = 1/mean|w|`, `q = round(w·s).clamp(-1,1)`), y las activaciones a int8 por fila. El optimizador es AdamW (β 0.9/0.95, weight decay 0.01, lr 2e-5 con warmup de 50 pasos y decaimiento coseno), con copias maestras en fp32. Los datos son 5,0M de tokens de fineweb-edu (`sample-10BT`), tokenizados con el tokenizador WordPiece G1l de 65.536 entradas (el tokenizador `RwkvTrie` de G1n no es cargable con `tokenizers 0.23.3`). La recurrencia usa un scan asociativo diferenciable por chunks (`ck=8, nsub=8`) con `torch.compile` por macro-bloque de 64 tokens; el forward coincide con el kernel Triton del motor hasta 3,7e-09 y los gradientes con diferencias finitas en fp64 hasta 4,5e-06.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 65.536 tokens (heredada del modelo base).
- Razonamiento y matemáticas: capacidad del modelo base, degradada severamente en este checkpoint por el estado parcial del entrenamiento QAT.
- Generación de código: capacidad del modelo base, igualmente degradada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.
- Inferencia con pesos ternarios: el artefacto `model_ternary.pt` permite ejecutar el modelo con códigos int8 y escalas por tensor, o bien dequantizarlo a bf16 para cargarlo en el motor roco con el layout estándar de G1n-2.9B.

## Casos de uso

- Investigación en cuantización QAT: reproducir la receta W1.58A8 sobre RWKV7 con los scripts incluidos (`qat_g1l.py`, `wkv7_scan.py`, `qat_data.py`) y continuar el entrenamiento hasta convergencia (≥30M tokens con destilación del profesor bf16, según la receta de referencia).
- Estudio de curvas de recuperación tras el reemplazo ternario: el log completo (`log.jsonl`, `stats.csv`, `eval.csv`, `curve.svg`) permite analizar la evolución de la perplejidad paso a paso y calibrar presupuestos de entrenamiento.
- Validación de infraestructura de entrenamiento: el scan asociativo diferenciable y la verificación numérica frente al kernel Triton sirven como referencia para implementar QAT en RWKV7 en otros tamaños.
- Punto de partida para modelos ternarios pequeños: si se completa el entrenamiento, el artefacto de 2,52 GB (frente a 5,90 GB en bf16) es adecuado para despliegue en dispositivos con memoria limitada.
- Comparación con el hermano de 1,5B (`CodeDoes/RWKV7-G1n-1.5B-BitNet-b1.58`, 10M tokens, PPL 27,18) para estudiar el efecto del tamaño en la recuperación tras cuantización ternaria.
- Evaluación de pipelines de dequantización: el código de `dequant_state_dict()` permite verificar la equivalencia entre el modelo ternario en vivo (PPL 116,88) y el `.pth` dequantizado (PPL 115,11) antes de integrarlo en el motor roco.

## Benchmarks y rendimiento

Evaluación sobre 16 chunks de 512 tokens de fineweb-edu en held-out (mismo slice que el hermano de 1,5B):

| Etapa | Tokens | Eval PPL |
|---|---|---|
| Base bf16 | — | 10,183 |
| Paso 0 — reemplazo ternario | — | 103.270 |
| Paso 100 | 0,82M | 244,86 |
| Paso 200 | 1,64M | 151,22 |
| Paso 300 | 2,46M | 116,88 |
| Final (`.pth` dequantizado, eval bf16) | 2,47M | 115,11 |

Entrenamiento: 301 de 610 pasos planificados (2.465.792 tokens), 5.889 s en una A100-80GB con límite de 1,6 horas, ~427 tok/s, pico de 48,9 GB de VRAM.

## Requisitos de hardware

- VRAM para inferencia en bf16 (`.pth` dequantizado): aproximadamente 6 GB de pesos más overhead de contexto; estimación orientativa de 8-10 GB para contexto largo.
- VRAM para el artefacto ternario: 2,52 GB de códigos int8 y escalas, más el resto de parámetros congelados en bf16 (embeddings, lm head, normas, LoRA), lo que reduce el requisito total respecto al bf16.
- GPU recomendadas: A100-80GB para entrenamiento (pico medido de 48,9 GB); para inferencia, cualquier GPU con ≥8-10 GB de VRAM en bf16 (RTX 3090, RTX 4090, A10, L4).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; el artefacto ternario reduce aún más el requisito, aunque no se han publicado mediciones de VRAM en inferencia ternaria.
- Opciones de despliegue: motor roco (carga directa del `.pth` dequantizado con layout G1n-2.9B); para el artefacto ternario no se indica un runtime de inferencia ternario específico en la información disponible.
- Latencia y throughput: no disponibles en inferencia; en entrenamiento se midieron ~427 tok/s en A100-80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Eval PPL (fineweb-edu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-2.9B-BitNet-b1.58 (este) | 2,9B (85,2% ternario) | 65.536 | 116,88 (2,47M tokens) | Apache 2.0 | Hugging Face |
| RWKV7-G1n-2.9B-20261212 (base) | 2,9B | 65.536 | 10,183 | Apache 2.0 | Hugging Face |
| RWKV7-G1n-1.5B-BitNet-b1.58 | 1,5B | no disponible | 27,18 (10M tokens) | Apache 2.0 | Hugging Face |

El modelo base bf16 es la referencia de calidad; el hermano de 1,5B muestra que con más tokens de QAT (10M frente a 2,47M) la perplejidad se reduce sustancialmente, aunque sigue lejos del bf16.

## Limitaciones y advertencias

- Modelo no convergido: el entrenamiento se cortó por límite de tiempo en el paso 301 de 610; la perplejidad de 116,88 es más de diez veces la del base (10,183) y la curva seguía bajando.
- Calidad de generación degradada: no debe usarse en producción para tareas de texto, código o razonamiento hasta completar el entrenamiento (≥30M tokens con destilación del profesor bf16 según la receta de referencia).
- Tokenizador: el checkpoint base G1n usa un tokenizador `RwkvTrie` que `tokenizers 0.23.3` no puede cargar; el entrenamiento usó el tokenizador WordPiece G1l de 65.536 entradas, lo que introduce una discrepancia respecto al base.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingües.
- Sesgos y riesgo de alucinación: no evaluados en la información disponible; el modelo base y los datos fineweb-edu condicionan el comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue.
- El artefacto ternario no incluye un runtime de inferencia ternario documentado; la vía práctica es dequantizar a bf16 y usar el motor roco.
- Restricciones de contexto: 65.536 tokens según el base, sin evaluación específica del modelo ternario en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/CodeDoes/RWKV7-G1n-2.9B-BitNet-b1.58
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1n-2.9B-20261212
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1
- Hermano de 1,5B: https://huggingface.co/CodeDoes/RWKV7-G1n-1.5B-BitNet-b1.58
