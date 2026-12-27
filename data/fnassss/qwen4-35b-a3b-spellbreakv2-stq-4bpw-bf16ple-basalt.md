# fnassss/Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt

## Resumen

Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos) en formato Basalt, una variante de la familia Qwen4 orientada a inferencia local en GPU Blackwell. El paquete lo ha publicado el usuario fnassss a partir de tres componentes upstream: los expertos enrutados cuantizados a 4,000 bpw en STQ PAIR1, una edición "uncensored" de benthecarman/spellbreak aplicada solo a 100 proyecciones de atención, y la tabla PLE en BF16 sin recuantizar.

Su relevancia radica en ocupar un tramo de cuantización (4,000 bpw) poco cubierto en la comunidad: según el autor, a ese nivel STQ supera en fidelidad de pesos a NVFP4 (KLD BF16 de 0,0628 frente a 0,0721 en el benchmark basalt-quality-v2) y reduce el tamaño de los expertos enrutados en torno a 1,73 GiB. El paquete incluye además decodificación especulativa con el drafter DFlash 2, caché KV NVFP4 y carga directa de la tabla PLE desde NVMe para minimizar el uso de VRAM y RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con routing top-k; 40 capas con 256 expertos por capa (10.240 expertos enrutados), expertos compartidos, módulo PLE (n-gram), torre de visión y MTP (multi-token prediction) |
| Parametros totales | 35B (designación del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (designación A3B del modelo) |
| Longitud de contexto | Hasta 524.288 tokens con `--max-context 524288` en Basalt |
| Tipos de cuantizacion | STQ PAIR1 uniforme a 4,000 bpw (`n64`) en expertos; int8 denso (`dense_i8`) en 100 proyecciones de atención; Q8_0 en embeddings; FP8 en `head`/`hc`; BF16 en la tabla PLE (128 × 160.003.584, 38,15 GiB) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (único archivo de 61.968.107.551 bytes, 57,712 GiB); librería `basalt`, requiere Basalt ≥ 0.7.3 (probado en v0.11.0) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, acompañada de expertos compartidos, un módulo PLE (Per-Layer Embedding o tabla de n-gramas) de 128 × 160.003.584 entradas, torre de visión (pipeline image-text-to-text) y módulo MTP. Sobre el checkpoint original, la edición de benthecarman/spellbreak ("v2 Zero-SFT Bounded-IPO") modifica únicamente 100 tensores lineales de atención y deja intactos expertos enrutados, routers, expertos compartidos, PLE, visión, MTP, tokenizador y plantilla de chat. El paquete Basalt convierte esos 100 tensores a filas int8 (`dense_i8`, `i8_quantize`) sin recuantizar los expertos.

La cuantización STQ PAIR1 a 4,000 bpw se tomó byte a byte del pack STQ-Basalt de florian862-art (`stq-quant 2.3.0`, cuantizado directamente desde BF16 puro), lo que supone 15,15 GiB de expertos frente a 16,88 GiB en NVFP4. La tabla PLE se copia en BF16 sin recuantización y se transmite desde NVMe con `--ple-io direct` (0 GiB de RAM/VRAM). El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la model card.

## Capacidades

- Generación de texto multilingüe (inglés, chino y otros idiomas).
- Comprensión de imagen y texto (pipeline `image-text-to-text`): el paquete conserva la torre de visión original.
- Razonamiento de múltiples pasos mediante el modo de pensamiento del modelo (etiquetas think).
- Atención de contexto largo: hasta 524.288 tokens con la caché KV configurada.
- Generación especulativa con el drafter DFlash 2 (`--drafter dflash2 --spec 8`) para acelerar la inferencia.
- Predicción multi-token (MTP) integrada en la arquitectura.
- Comportamiento "uncensored": la edición de spellbreak elimina el filtrado de rechazo de los 100 tensores de atención, sin tocar el resto de la red.
- Integración en el motor Basalt con muestreo por defecto del autor: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `repetition_penalty=1.0`.
- No se documenta explícitamente soporte de tool calling ni function calling en la información proporcionada (el hereda lo que tenga el modelo base, no disponible).

## Casos de uso

- Asistencia conversacional de contexto largo: con hasta 524.288 tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos (libros, expedientes, código de repositorios) sin truncar, aprovechando la caché KV NVFP4 para contener la VRAM.
- Atención al cliente automatizada: el modelo gestiona diálogos multi-turno con historial largo y puede ejecutarse en una GPU de 12 GB como una RTX 5070 Ti, con lo que es viable para despliegues de pyme o pruebas locales.
- Análisis de documentos e imágenes: al conservar la torre de visión y el pipeline image-text-to-text, sirve para extraer información de capturas, formularios o diagramas acompañados de texto.
- Asistente de desarrollo de software: con generación de código y razonamiento multilingüe, puede usarse como copiloto local en entornos donde no se permite enviar código a APIs externas; el paquete Basalt + DFlash 2 acelera la respuesta con decodificación especulativa.
- Investigación en modelos sin filtrado: la variante uncensored permite estudiar comportamientos de seguridad, sesgo o evaluación de riesgos sin el filtrado de rechazo del checkpoint original.
- Generación de contenido creativo sin restricciones: guiones, narrativa o material de ficción donde el modo censurado del modelo base rechaza solicitudes legítimas.
- Evaluación de cuantizaciones: como pack STQ a 4,000 bpw con métricas KLD documentadas (0,0628 frente a 0,0721 de NVFP4), sirve de referencia para comparar fidelidad de cuantización en modelos MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una métrica de fidelidad de cuantización en el benchmark `basalt-quality-v2`:

| Metrica | Este pack (STQ 4,000 bpw) | NVFP4 oficial |
|---|---|---|
| KLD frente a BF16 (`basalt-quality-v2`) | 0,0628 | 0,0721 |
| Tamaño de expertos enrutados | 15,15 GiB | 16,88 GiB |

No se dispone de resultados de velocidad o perplejidad medidos en la información proporcionada (la sección de resultados medidos del autor estaba truncada).

## Requisitos de hardware

- GPU: NVIDIA Blackwell (`sm_120` / `sm_121`, serie RTX 50). El autor lo probó en una RTX 5070 Ti Laptop de 12 GB con límite de 130 W.
- VRAM: con `--kv nvfp4 --resident-budget-gib 12 --vram-reserve-mib 384`, el paquete cabe en 12 GB de VRAM en GPUs Blackwell. No se documenta VRAM para otros niveles de presupuesto residencial.
- RAM y disco: se recomiendan 32 GB de RAM y SSD NVMe para `--ple-io direct`; la tabla PLE de 38,15 GiB permanece en NVMe con 0 GiB de RAM/VRAM dedicados.
- Opciones de despliegue: exclusivamente Basalt (≥ 0.7.3, v0.11.0 recomendada). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Decodificación especulativa: `--drafter dflash2 --spec 8`; la caché KV puede ser `nvfp4` (por defecto) o `int8` si hay margen de VRAM.
- Latencia y throughput: no disponibles en la información proporcionada.
- Descarga: archivo único de 61,97 GB, por encima del límite de 50 GB de las descargas HTTP básicas de Hugging Face; el autor recomienda usar `hf download` (Xet).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack: Qwen4-35B-A3B Spellbreak v2 STQ 4,000 bpw | 35B totales / 3B activos | 524.288 tokens | KLD 0,0628 frente a BF16 | Apache-2.0 | Basalt, creado 2026-12-27, 0 descargas |
| florian862-art/Qwen4-35B-A3B-STQ-Basalt | 35B totales / 3B activos | No disponible | KLD 0,0628 (base del pack actual) | No disponible | Basalt, comunidad |
| NVFP4 oficial de Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | KLD 0,0721 frente a BF16 | Apache-2.0 (modelo base) | Pack oficial |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | No disponible | Editado sin benchmarks | Apache-2.0 | Pack upstream del uncensoring |

No se dispone de datos de modelos de otras familias (Llama, DeepSeek, etc.) en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Es un paquete de tercera parte, sin verificación oficial de Qwen ni proceso de revisión de la comunidad (0 descargas, 0 likes en el momento de crear la ficha). Conviene verificar el SHA-256 del archivo y de las 20 secciones del contenedor antes de usarlo.
- La edición "uncensored" elimina los mecanismos de rechazo en las 100 proyecciones de atención; el comportamiento puede desviarse del modelo base en temas sensibles y no se ha documentado ninguna evaluación de seguridad. Aunque la licencia es Apache-2.0, el uso comercial queda sujeto a las obligaciones de la licencia y a la responsabilidad del desplegador sobre el contenido generado.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay evaluación de fiabilidad publicada.
- Dependencia estricta de GPU NVIDIA Blackwell (`sm_120`/`sm_121`): no es ejecutable en GPUs anteriores ni en Apple Silicon, CPUs u otros aceleradores según la información disponible.
- El archivo pesa 61,97 GB y la tabla PLE 38,15 GiB; se necesita almacenamiento NVMe suficiente y la descarga debe hacerse con `hf download`, no por HTTP básico.
- El requisito de Basalt v0.11.0+ y el soporte STQ v8 quedan restringidos a versiones recientes del motor; la versión recomendada debe fijarse en producción.
- El autor no documenta la procedencia exacta de los datos de entrenamiento ni evaluaciones multilingües; el soporte real de idiomas más allá de inglés y chino no está cuantificado.
- Requiere explícitamente el ajuste `--ple-io direct` para evitar consumir RAM/VRAM con la tabla PLE; sin él, el uso de memoria es desconocido.
- La model card está parcialmente truncada (sección de resultados de velocidad), por lo que no se pueden citar cifras de throughput fiables.

## Enlaces

- Hugging Face: https://huggingface.co/fnassss/Qwen4-35B-A3B-SpellbreakV2-STQ-4bpw-BF16PLE-Basalt
- Modelo base (uncensored): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Pack STQ de origen de los expertos: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Repositorio del modelo base oficial Qwen4-35B-A3B: no disponible como enlace directo en la información proporcionada (la model card cita `Qwen/Qwen4-35B-A3B`).
- Motor Basalt: no disponible como enlace directo; la model card cita el commit `14a54d7236` de Basalt v0.11.0.
- Script de conversión `qwen4_attn_swap.py` (receta de svpak): no disponible como enlace directo.
- Script de cuantización `stq-quant 2.3.0`: no disponible como enlace directo.
- Benchmark `basalt-quality-v2`: no disponible como enlace directo.
