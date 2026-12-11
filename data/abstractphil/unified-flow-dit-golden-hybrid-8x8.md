# AbstractPhil/unified-flow-dit-golden-hybrid-8x8

## Resumen

`AbstractPhil/unified-flow-dit-golden-hybrid-8x8` es un checkpoint de investigación de difusión basada en transformer (DiT) con flujo rectificado, publicado por el autor AbstractPhil dentro del programa de investigación geométrica AbstractEyes / geofractal. No es un modelo de lenguaje: es un modelo de generación de disposiciones espaciales multiobjeto sobre rejillas de 8×8 parches, empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`. Su interés no está en la escala (15,2 millones de parámetros totales, 10,5 millones en el tronco), sino en la auditoría empírica de seis primitivas geométricas combinadas en un único tronco uniforme de 8 capas.

El modelo unifica atención axial 2D con RoPE de proporción áurea, atención autoalternada `Golden_HybridChordal` (chordal y softmax intercaladas), un bus de atención cruzada rotatoria denominado `FIND`, un especialista `E10` de inicialización en cero con abstención KL fuera de dominio, EMA de función de potencia post hoc (`pHEMA`, `g=8`) y un `AdamW` con alcance matricial auditado. El objetivo declarado es demostrar causalidad de las primitivas: el autor publica recibos de verificación con condiciones de control que fallan deliberadamente (`FIND_OFF`, `WRONG_PHASE`, ausencia de abstención).

Es relevante ahora como referencia reproducible para investigadores que trabajan en enrutamiento geométrico, atención chordal sobre esferas unitarias o mecanismos de abstención en modelos generativos. El propio autor acota su alcance: es un banco de pruebas controlado de disposición espacial, no un modelo de difusión de imágenes naturales fotorrealistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Flow DiT (transformer de difusión), 8 capas, `hidden_dim=256`, `num_heads=4`, rejilla 8×8 |
| Parametros totales | 15.232.688 (10.499.680 en el tronco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre N = H×W = 64 parches por muestra) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32/fp16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco es un DiT de flujo rectificado de 8 capas con dimensión oculta 256 y 4 cabezas, que procesa parches de 8×8 (cada parche, 4×4 píxeles RGB, con dimensión de parche 48 según la salida del ejemplo). Sobre él se superponen seis primitivas: (1) RoPE axial 2D con desplazamiento de Weyl basado en la proporción áurea, sin búsqueda de números primos y con lóbulo lateral de kernel de direccionamiento de 0,479; (2) atención autoalternada `Golden_HybridChordal`, que intercala atención chordal diferencial sobre esfera unitaria (representando 2·sin(θ/2) en S^(d−1) dentro de una única llamada a `F.scaled_dot_product_attention`) con capas softmax con QK-norm y logits en fp32; (3) un bus `FIND` de atención cruzada rotatoria en las capas 1, 3, 5 y 7, con direccionamiento de claves codificado en fase ortogonal sobre flujos de consulta y condicionamiento disjuntos; (4) un especialista `E10` congelado con inicialización en cero de pesos y sesgos y omisión explícita de ruta de código con `scale=0.0`; (5) EMA de función de potencia post hoc (`pHEMA`, `g=8`) integrada en los pesos guardados; y (6) `AdamW` con decaimiento de peso 0,1 en lineales 2D de transporte y lecturas, y 0,0 en normas, sesgos, embeddings, ganancias y compuertas chordales.

El entrenamiento del especialista usa una formulación de flujo-Girsanov con abstención KL fuera de dominio, penalizando λ·‖v_spec − v_trunk‖². No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplica a un modelo generativo de este tipo). Las innovaciones técnicas destacables son la atención chordal fusionada, el direccionamiento rotatorio por fase y la abstención KL con paridad de conmutación bit-exacta.

## Capacidades

- Generación de disposiciones espaciales multiobjeto sobre rejillas de 8×8 parches (hasta 12 objetos barajados por escena en el banco de pruebas).
- Muestreo por flujo rectificado con integrador Euler frontal de 16 pasos.
- Condicionamiento por fase: banco de fases con `make_phase_bank`, consulta por fases y permutación de ranuras.
- Enrutamiento causal mediante el bus `FIND` (activación y desactivación controlada con `find_enabled`).
- Conmutación bit-exacta de especialistas (`active_specialists`, `scale=0.0` produce 0.0 exacto).
- Abstención fuera de dominio mediante el especialista `E10` entrenado con KL de flujo.
- Extracción de características (pipeline declarado: `feature-extraction`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión, audio ni etiquetas think.

## Casos de uso

- Investigación en mecanismos de atención geométrica: reproducir la comparativa chordal frente a softmax con QK-norm usando los recibos publicados y las condiciones de control (`FIND_OFF`, `WRONG_PHASE`) para validar la causalidad de la primitiva.
- Estudio de enrutamiento por fase rotatoria: emplear el bus `FIND` como banco de pruebas para experimentos de direccionamiento de claves por fase ortogonal en flujos de consulta y condicionamiento disjuntos.
- Evaluación de técnicas de abstención en modelos generativos: el especialista `E10` con abstención KL permite medir la deriva fuera de dominio (5,1e-05 frente a 1,201566 del control sin abstención) en un entorno controlado.
- Reproducción de resultados de investigación: el script `example_inference.py` cubre `FIND_ON`, `FIND_OFF` y `WRONG_PHASE`, lo que facilita la verificación independiente de los recibos de verificación del autor.
- Prototipado de condicionamiento por parches para futuros modelos de difusión: el tronco verificado sirve como base para conectar embeddings de condicionamiento por celda y latentes VAE en la siguiente etapa del programa.
- Docencia y formación en arquitecturas DiT: con 15,2 millones de parámetros y un repositorio de 0,1 GB, el modelo se ejecuta en GPU de consumo y permite ilustrar flujo rectificado, RoPE axial y atención chordal con código real.
- Análisis de inicialización en cero y conmutación de módulos: la paridad bit-exacta del especialista facilita experimentos sobre módulos conmutables en producción sin efectos colaterales medibles.

## Benchmarks y rendimiento

Los datos proceden de los recibos de verificación del autor en `cuda`, no de benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a este modelo).

Etapa 1, tronco uniforme con `pHEMA g=8` y Euler frontal de 16 pasos:

| Condición | MSE todos los parches ↓ | MSE celdas de objeto ocupadas ↓ | Levantamiento causal (OFF/ON) ↑ |
|---|---:|---:|---:|
| `FIND_ON` (`pHEMA g=8`) | 0,00021 | 0,00035 | 2122,65× |
| `FIND_ON` (`last_weights`) | 0,00021 | 0,00035 | 2145,79× |
| Control fallido: `FIND_OFF` | 0,13942 | 0,74176 | 1,0× |
| Control fallido: `WRONG_PHASE` | 0,26509 | 0,77354 | No disponible |

Etapa 2, especialista `E10` con tronco congelado:

| Variante | Error máximo en nacimiento cero | Error máximo con conmutación apagada (`scale=0`) | MSE de v en dominio (tronco → especialista) ↓ | MSE de deriva fuera de dominio ↓ |
|---|---:|---:|---:|---:|
| Con abstención KL de flujo | 0,0 | 0,0 | 2,0798 → 0,0013 | 5,1e-05 (23560,12× menor) |
| Control fallido: sin abstención (`λ=0`) | 0,0 | 0,0 | 2,0798 → 0,00116 | 1,201566 |

El autor reporta además que la atención `Golden_HybridChordal` supera a softmax puro con QK-norm en 1,73× menos MSE multiobjeto en GPU (`M010`) y un 15,8% en recuperación desplazada con `L=1024` (`M009`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 15,2 millones de parámetros (unos 61 MB de pesos), más activaciones mínimas para lotes pequeños sobre 64 parches.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor verifica en `cuda` sin especificar modelo de tarjeta.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para pruebas puntuales.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / rejilla | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-golden-hybrid-8x8` | 15,2 M | 8×8 parches (64) | Difusión de disposición espacial (investigación) | MIT | Hugging Face |
| DiT (Peebles y Xie, 2022) | ~33 M (DiT-S) a ~675 M (DiT-XL) | 32×32 parches | Difusión de imágenes | No disponible | Pesos públicos |
| Modelos de difusión de imágenes naturales de escala media | Cientos de millones a miles de millones | Latentes VAE | Generación fotorrealista | Variables | Hugging Face |

La comparación directa con DiT canónico es la más pertinente por familia arquitectónica, aunque este checkpoint opera a una resolución y escala mucho menores y con un objetivo de investigación geométrica, no de calidad fotográfica. No se dispone de comparativas publicadas con alternativas de la misma categoría (atención chordal o enrutamiento por fase) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de difusión de imágenes naturales: el autor lo describe explícitamente como banco de pruebas controlado de disposición espacial multiobjeto.
- Resolución muy baja: rejillas de 8×8 parches con 4×4 píxeles RGB por parche; no produce imágenes fotorrealistas.
- No es un modelo de lenguaje: sin capacidades de texto, código, matemáticas, tool calling ni agentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar `example_inference.py` y el módulo de modelado antes de usarlo en entornos de producción.
- Sesgos conocidos: no documentados; el banco de pruebas sintético no permite evaluar sesgos sociales o demográficos.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede generar disposiciones espaciales incoherentes fuera del dominio de entrenamiento si se desactiva `FIND` o se usan fases incorrectas.
- Limitaciones de contexto e idioma: no hay ventana de contexto lingüística; el condicionamiento es por fases y parches.
- Licencia MIT: permite uso comercial, pero el estado de investigación y la ausencia de validación en producción desaconsejan su uso fuera de experimentación.
- El especialista `E10` solo opera correctamente con la abstención KL activa; el control sin abstención muestra una deriva fuera de dominio de 1,201566, más de cuatro órdenes de magnitud superior.
- Los resultados publicados son recibos de verificación del propio autor, no evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-golden-hybrid-8x8
- Script de ejemplo: https://huggingface.co/AbstractPhil/unified-flow-dit-golden-hybrid-8x8/blob/main/example_inference.py
- Imagen de verificación visual: https://huggingface.co/AbstractPhil/unified-flow-dit-golden-hybrid-8x8/blob/main/stage1_phema_seed1.png
- Librería fuente: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Registro de investigación: `AbstractEyes/gemini-mind` (módulos M007–M010)
