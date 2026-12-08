# CosmicBee/plato-key-transplant-qwen3-0.6b

## Resumen

plato-key-transplant-qwen3-0.6b es un artefacto de investigación publicado por Tim Lovett (LovettLabs) bajo el identificador CosmicBee en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de un conjunto de pesos de transferencia (un mapa lineal de rango completo más un adaptador residual de bajo rango) diseñado para inyectar capacidades de razonamiento matemático de un modelo donante grande, Qwen4-35B-A3B, en un modelo receptor denso pequeño, Qwen3-0.6B, sin reentrenar ninguno de los pesos base del receptor.

La técnica, denominada Plato's Key, construye una correspondencia rectangular entre los estados residuales del donante (2048 dimensiones, 40 capas, 4 streams de hyper-connections) y los del receptor (1024 dimensiones, 28 capas), emparejando capas por profundidad relativa mediante la razón áurea. Sobre ese mapa se añade una agrupación e-means de 64 centroides euclídeos y un adaptador ARA de rango 16 con protección de tokens de control, todo ello empaquetado en un fichero safetensors de apenas 540,2 KiB.

El interés del artefacto es metodológico: demuestra que es posible transferir señal de razonamiento entre arquitecturas, anchos ocultos, número de capas y tokenizadores distintos con cero ajuste fino de los pesos base. El repositorio incluye el paper, el código de entrenamiento reproducible y los resultados de recuperación y de benchmarks matemáticos en GSM8K y MATH-500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con hooks de transferencia residual; donante MoE Qwen4-35B-A3B |
| Parametros totales | Aproximadamente 0,6 mil millones en el receptor; el artefacto de transferencia añade 553.192 bytes (540,2 KiB) |
| Parametros activos | No aplica al receptor (denso); el donante es MoE con 35B totales y A3B activos |
| Longitud de contexto | No disponible (heredada de Qwen3-0.6B, no especificada en la información) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en FP32; el receptor puede cuantizarse según Qwen3-0.6B) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador de 540,2 KiB) más JSON de metadatos; pesos base en safetensors vía transformers |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas. Primero se capturan los estados residuales del último token en 4.917 prompts de texto general (sin contenido matemático) en el donante, promediando sus 4 streams, en capas emparejadas por profundidad relativa phi = (0,45; 0,60; 0,75; 0,88), que corresponden a las capas (18, 23, 29, 34) del donante y (12, 16, 20, 24) del receptor. Sobre esos pares se resuelve en FP64 un mapa rectangular R^2048 -> R^1024 mediante CCA-Procrustes blanqueado (modo polar_ot), Procrustes semiortogonal o ridge.

La segunda etapa agrupa los prefijos de razonamiento emparejados (receptor, donante mapeado) en K=64 centroides euclídeos con actualización EMA de decaimiento coseno y sembrado farthest-first, preservando las normas exactas de activación. La tercera etapa ajusta un adaptador residual de bajo rango (rango 16, 131.072 parámetros FP32 más 7.168 entradas de base) sobre 4 capas, con regularización de conservación a nivel de token y ortogonalización QR frente a los tokens de control del lm_head del receptor (etiquetas de fin de turno, fin de texto y etiquetas think). El adaptador se entrena sobre 1.500 prefijos matemáticos disjuntos de GSM8K [800:1300], con la ganancia seleccionada en un dev de GSM8K [740:790]; los pesos base del receptor permanecen congelados en todo momento.

## Capacidades

- Generación de texto y razonamiento paso a paso en inglés, con modo thinking desactivable mediante la plantilla de chat de Qwen3.
- Razonamiento matemático aritmético y de problemas verbales, reforzado por la transferencia desde el donante.
- Recuperación de representaciones entre modelos: el mapa permite alinear estados ocultos del donante con los del receptor (Top-1 de hasta 66,5% en textos no vistos frente a 0,16% de azar).
- Integración con transformers mediante hooks de forward y con vLLM (enforce_eager=True, batch_size=1).
- Adaptador residual de bajo rango con protección de tokens de control para no degradar el formato de chat.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en interpretabilidad y representaciones: usar el mapa Plato's Key para estudiar qué información geométrica comparten modelos de distinta profundidad y ancho, comparando los tres modos de resolución (polar_ot, procrustes, ridge).
- Transferencia de capacidades sin ajuste fino: replicar el pipeline con train_transplant.py sobre otros pares donante/receptor para evaluar si la señal de razonamiento se transfiere entre arquitecturas.
- Prototipado de asistentes matemáticos ligeros: desplegar Qwen3-0.6B con el adaptador en entornos con poca VRAM para resolver problemas de GSM8K en inglés, aceptando la pérdida de calidad frente al donante.
- Docencia y divulgación: el repositorio incluye un demo CLI (run_demo.py) que muestra lado a lado la generación con y sin transferencia, útil para explicar representación distribuida.
- Evaluación de técnicas de alineación entre tokenizadores: el artefacto sirve como banco de pruebas para medir recuperación Top-1/Top-5 en textos no vistos y analizar el efecto del vocabulario distinto (248.320 frente a 151.936).
- Base para experimentos de adaptadores de bajo rango: el módulo ara.py puede reutilizarse como hook residual norm-preserving en otros modelos Qwen para tareas de estilo o formato.

## Benchmarks y rendimiento

Alineación de texto general (4.917 entrenamiento, 618 textos no vistos; azar 0,16% Top-1 y 0,81% Top-5):

| Par de capas | Profundidad | Ridge (cos / Top-1 / Top-5) | CCA-Procrustes polar_ot | Procrustes semiortogonal |
|---|---:|---|---|---|
| L18 -> L12 | 45% | 0,7776 / 65,2% / 81,9% | 0,6689 / 65,0% / 82,0% | 0,7217 / 66,5% / 83,3% |
| L23 -> L16 | 60% | 0,7228 / 61,2% / 79,3% | 0,6071 / 57,9% / 77,3% | 0,6585 / 63,4% / 80,3% |
| L29 -> L20 | 75% | 0,7483 / 63,9% / 82,2% | 0,6263 / 63,4% / 81,7% | 0,6903 / 63,3% / 82,4% |
| L34 -> L24 | 88% | 0,8211 / 58,4% / 83,7% | 0,7178 / 58,6% / 81,5% | 0,7712 / 61,5% / 82,8% |

Benchmarks matemáticos retenidos (GSM8K [0:200], MATH-500 [0:100], greedy, thinking desactivado): la información proporcionada no incluye la tabla numérica de resultados, solo la descripción de los splits (clave ajustada en 4.917 prefijos de texto general sin matemáticas, transplant ajustado en 1.500 prefijos disjuntos de GSM8K [800:1300], ganancia elegida en dev GSM8K [740:790]). No se han publicado en la información disponible los valores concretos de exactitud para GSM8K y MATH-500.

## Requisitos de hardware

- VRAM estimada para inferencia: el receptor Qwen3-0.6B en bfloat16 ocupa aproximadamente 1,2 GB de pesos; en FP16 similar. El adaptador añade 540,2 KiB, despreciable.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar el receptor; para el pipeline de entrenamiento con donante Qwen4-35B-A3B se requiere hardware de clase A100/H100 o mapas de dispositivo con offload (--donor-device-map auto).
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares para inferencia; el donante de 35B MoE requiere múltiples GPU o cuantización agresiva.
- Opciones de despliegue: transformers con los hooks de plato_transplant, vLLM con enforce_eager=True y batch_size=1, y cualquier runtime compatible con Qwen3-0.6B para el modelo base sin hooks.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plato-key-transplant-qwen3-0.6b | 0,6B + 540 KiB | No disponible | Transferencia representacional sin ajuste fino | Apache-2.0 | Hugging Face (CosmicBee) |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Modelo base denso | Apache-2.0 | Hugging Face (oficial) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | MoE donante | No disponible | Hugging Face (oficial) |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y naturaleza del artefacto.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: requiere cargar Qwen3-0.6B y aplicar los hooks; sin ellos, el rendimiento es el del modelo base.
- Solo se ha validado en inglés; no hay evidencia de comportamiento multilingüe.
- La evaluación matemática se limita a GSM8K [0:200] y MATH-500 [0:100] con decodificación greedy y thinking desactivado; no cubre otros regímenes.
- Riesgo de alucinación heredado de un modelo de 0,6B; la transferencia no corrige errores factuales del receptor.
- La licencia Apache-2.0 se mantiene del modelo base, pero el uso comercial del artefacto no está avalado por una evaluación de robustez o seguridad.
- El adaptador está ajustado específicamente para el par Qwen4-35B-A3B -> Qwen3-0.6B; su reutilización con otros pares requiere reejecutar train_transplant.py.
- El soporte en vLLM está restringido a enforce_eager=True y batch_size=1, lo que limita el throughput en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CosmicBee/plato-key-transplant-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo donante: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: https://github.com/LovettLabs
- Referencias citadas en la model card: arXiv:2405.07987, arXiv:2209.15430, arXiv:2505.12540, arXiv:2611.09501, arXiv:2310.01405, arXiv:2312.06681, arXiv:2106.09685, arXiv:2110.14168, arXiv:2103.03874, arXiv:2305.20050, arXiv:2505.09388
