# jj90/VLX-Decide-1.0-2B-RKNN3-RK1828

## Resumen

VLX-Decide-1.0-2B-RKNN3-RK1828 es la conversión a RKNN3 del modelo omlab/VLX-Decide-1.0-2B, un clasificador multimodal (texto e imagen) orientado a la toma de decisiones estructurada, empaquetado para ejecutarse en la NPU Rockchip RK1828. No es un modelo generativo ni de chat: realiza un único forward pass sobre un prompt (con imagen opcional) y emite probabilidades sobre hasta 255 candidatos (`choice`), verdadero/falso (`noul`) o niveles ordenados (`score`). Carece de `lm_head` y nunca genera tokens.

El backbone textual procede de Qwen3.5-2B (24 capas: 18 de atención lineal Gated DeltaNet y 6 de atención completa, hidden 2048) y se acompaña de una torre de visión ViT de 0,33B parámetros. En esta conversión, el texto se divide en 4 segmentos de longitud fija (L=512) no causales y la torre de visión se exporta como modelo fijo de 256x256; el tokenizador, la búsqueda de embeddings, el mRoPE y la cabeza de lectura se ejecutan en el host en Python/C++.

Su relevancia radica en demostrar la viabilidad de desplegar un clasificador visión-lenguaje de 2B parámetros en hardware de borde con NPU de bajo consumo, con latencias del orden de 1,4 s por petición imagen-a-respuesta y 1,2 s en modo solo texto, lo que lo hace útil para robótica embebida y control local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Qwen3.5-2B (18 capas Gated DeltaNet de atención lineal + 6 capas de atención completa, hidden 2048) más torre de visión ViT de 24 capas (0,33B) |
| Parametros totales | ~2B (backbone textual) + 0,33B (torre de visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos fijos de L=512 tokens (4 segmentos en el grafo RKNN); contexto efectivo no documentado |
| Tipos de cuantizacion | fp16 (sin cuantizacion en la conversion RKNN3); pesos del host en fp16 y fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | OmAI Model License v1.0 (uso comercial solo por debajo de 10M USD de ingresos anuales) |
| Formato de pesos | RKNN3 (.rknn + .weight) para NPU; fp16/fp32 (.npy, .npz, .fp16) para el host |
| Hardware objetivo | Rockchip RK1828 NPU (probado por USB desde host Linux x86_64 con librknn3_api) |
| Toolchain | RKNN3 toolkit/runtime/firmware 1.2.0, target_platform='rk1828', float_dtype='float16', core_num=2 |
| Tamaño del repositorio | ~4,45 GB |

## Arquitectura y entrenamiento

El modelo base combina un backbone textual Qwen3.5-2B con una torre de visión ViT de 0,33B parámetros. La atención del backbone es híbrida: 18 de las 24 capas emplean Gated DeltaNet (atención lineal) y 6 emplean atención completa. En la exportación a RKNN3 se preserva la atención no causal completa (`noncausal_full_attention`), ya que causalizar el grafo cuesta aproximadamente 6,4 puntos de precisión en el conjunto oficial de prompts. El texto se divide en 4 segmentos de longitud fija L=512 con hidden de entrada/salida `[1, 512, 2048]` en fp32, y la torre de visión procesa imágenes fijas de 256x256 (256 parches) que producen 64 características de dimensión 2048.

La cabeza de decisión no es generativa: el host aplica `readout` (matriz `[255, 2048]` en fp32) y `pointer` (`query/key [256, 2048]` más `gate`) para emitir probabilidades sobre candidatos, valores booleanos o niveles ordenados. El pipeline del host implementa mRoPE, posición de visión con interpolación bilineal, ids de posición 3D con padding a la izquierda y softmax final. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación estructurada de texto: elección entre hasta 255 candidatos (`choice`), verdadero/falso (`noul`) y niveles ordenados (`score`).
- Clasificación multimodal imagen-texto: un forward pass con una imagen de 256x256 y un prompt.
- Toma de decisiones de acción para robótica de bajo nivel (p. ej. evitar colisiones y seguir líneas en un coche robot).
- Ejecución en NPU de borde (RK1828) con modo residente y modo servidor (`--serve` / `--serve-any`).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni modo thinking.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Robótica embebida con coche robot: el modelo clasifica frames de cámara de 256x256 y decide acciones de evitación de colisiones o seguimiento de línea en un único forward pass, adecuado por su latencia de ~1,4 s y su ejecución local en NPU.
- Clasificación de intenciones en asistentes de voz o texto: con la modalidad `choice` puede elegir entre hasta 255 etiquetas predefinidas en una sola pasada, útil para enrutado de comandos en dispositivos sin conexión.
- Moderación o filtrado binario de contenido: la modalidad `noul` (verdadero/falso) permite cribar textos o imágenes con un coste de inferencia mínimo.
- Puntuación ordinal en encuestas o evaluación automática: la modalidad `score` asigna niveles ordenados a respuestas, aprovechable en formularios o sistemas de feedback.
- Control de calidad en líneas de producción: integrado en un host Linux x86_64 con módulo USB RK1828, clasifica imágenes de inspección y emite decisiones de aceptación o rechazo sin depender de la nube.
- Prototipado de visión-lenguaje en borde: el repositorio incluye pipeline de conversión reproducible y scripts de benchmark, útil para equipos que quieran validar modelos de decisión en NPUs Rockchip antes de pasar a producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Clasificación de texto (decisión estructurada) | VLX-Decide handcrafted text probes (47 muestras) | Accuracy (RK1828, fp16 RKNN) | 0,8085 |
| Clasificación de texto (decisión estructurada) | VLX-Decide handcrafted text probes (47 muestras) | Accuracy (referencia fp32, CPU) | 0,8298 |
| Clasificación de imagen (acción de coche robot) | NVIDIA JetBot públicos (44 frames 224x224) | Accuracy zero-shot (RK1828) | 0,5682 |
| Clasificación de imagen (acción de coche robot) | NVIDIA JetBot públicos (44 frames 224x224) | Accuracy zero-shot (fp32 CPU) | 0,5682 |

Latencia declarada en RK1828 en modo residente: ~1,4 s por petición imagen-a-respuesta (visión 115 ms + texto 1,05 s en NPU + sincronización/IO) y ~1,2 s en modo solo texto.

## Requisitos de hardware

- NPU objetivo: Rockchip RK1828, con pesos fp16 divididos entre 2 cores por modelo (texto: 4 segmentos, 2,75 GB; visión: 0,66 GB).
- Host: Linux x86_64 con `librknn3_api` y conexión USB al módulo RK1828; pesos del host ~1,04 GB (embeddings 1,02 GB, readout/pointer/pos_embed ~16 MB).
- No está pensado para GPU consumer: el artefacto es específico de NPU Rockchip y no se distribuyen pesos GGUF ni safetensors ejecutables en GPU.
- Despliegue: runtime RKNN3 1.2.0 con `vlx_board_runner.cpp` (modos one-shot y residente `--serve` / `--serve-any`) y CLI `vlx_infer.py` en el host.
- Throughput estimado: ~0,7-0,8 peticiones por segundo en modo residente según la latencia declarada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base omlab/VLX-Decide-1.0-2B comparte arquitectura pero no está optimizado para RKNN3; no se han encontrado otros clasificadores de decisión visión-lenguaje convertidos a RK1828 en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VLX-Decide-1.0-2B-RKNN3-RK1828 | ~2B + 0,33B visión | Segmentos L=512 | OmAI v1.0 | Hugging Face (este repo) |
| omlab/VLX-Decide-1.0-2B | ~2B + 0,33B visión | No disponible | OmAI v1.0 | Hugging Face |
| Otros clasificadores de borde RKNN | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta chat ni tool calling.
- Precisión zero-shot moderada en decisión visual (0,5682 en JetBot), insuficiente para aplicaciones críticas sin ajuste o validación adicional.
- Solo inglés; no hay soporte multilingüe documentado.
- La atención no causal es obligatoria: causalizar el grafo degrada ~6,4 puntos de precisión.
- Licencia OmAI v1.0: el uso comercial solo se permite por debajo de 10M USD de ingresos anuales; la descarga y el alojamiento son libres.
- Dependencia fuerte del toolchain RKNN3 1.2.0 y del hardware RK1828; no es portable a GPU sin reconversión.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en entradas fuera de distribución.
- Los benchmarks declarados no están verificados (`verified: false`) y se basan en conjuntos pequeños (47 y 44 muestras).

## Enlaces

- Hugging Face: https://huggingface.co/jj90/VLX-Decide-1.0-2B-RKNN3-RK1828
- Modelo base: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
