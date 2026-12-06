# 1of2/h2o-lightning-4b-metal-q4q8

## Resumen

H2O-Lightning-4B Metal Q4/Q8 es un artefacto de pesos cuantizados y empaquetados para inferencia nativa en Apple Silicon del modelo multimodal h2oai/h2o-lightning-4b (v2.0.3), desarrollado por el usuario 1of2. No se trata de un modelo nuevo ni de un lanzamiento oficial de H2O.ai, Qwen o Apple, sino de una conversión del modelo base a un contenedor binario propietario (`H2OMETL1`) optimizado para Metal 4 y `MetalPerformancePrimitives` en macOS 26.2 o superior.

El modelo base es un modelo de decisión multimodal calibrado: responde consultas tipadas sobre texto y hasta cuatro imágenes mediante clasificación de opciones nombradas (`choice`, hasta 255 `wide_labels`), verificación binaria (`noul`), escalas discretas (`score`) y localización de cajas delimitadoras en JSON restringido (`box`). Incorpora atención bidireccional en dos sentidos y un calibrador residual de cuatro capas (`Y_FR`).

La relevancia de este repositorio es práctica: empaqueta 684 tensores en un único archivo alineado a 16 KB y mapeable con `mmap` de copia cero (4,08 GiB en disco, 2,85 GiB de pesos activos del backbone), con cuantización mixta INT8/UINT4/FP16 y una torre de visión en FP16. El repositorio contiene únicamente el artefacto de pesos, no un runtime; el usuario debe aportar un host que implemente el contrato de servicio `H2OMETL1` y `/v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas Gated DeltaNet y 8 capas de atención completa, más torre de visión de 24 bloques; calibrador residual de 4 capas |
| Parametros totales | no disponible (el modelo base se denomina 4B; no se detalla el recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona `box_ctx = 4096` para decodificación de cajas) |
| Tipos de cuantizacion | Mixta: `int8_g32` simétrico por grupo de 32, `uint4_g32` asimétrico por grupo de 32, `int8_row` para embeddings, FP16 y FP32 para normas y proyecciones específicas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor binario `H2OMETL1` (`h2o_lightning_4b_q4q8.h2ometal`), alineado a 16.384 bytes, con manifiesto JSON y payload de tensores mapeable con `mmap` |

## Arquitectura y entrenamiento

El modelo base combina 24 capas Gated DeltaNet (GDN) con 8 capas de atención completa (en los índices 3, 7, 11, 15, 19, 23, 27 y 31), una torre de visión de 24 bloques y un calibrador residual de cuatro capas (`Y_FR`) que consume estados post-residuales de las capas 10, 16, 21 y 26. Las proyecciones GDN `qkvz` y `ab` están prefusionadas, al igual que las proyecciones `qgkv` de las capas de atención completa. El modelo emplea atención bidireccional de dos sentidos para la tarea `decide` y máscara causal para `PrefixSession` y `Box`.

La conversión de 1of2 aplica una receta de cuantización diferenciada: 128 tensores sensibles (todas las proyecciones GDN y de atención completa, los MLP de frontera en las capas 0, 1, 30 y 31 y 16 capas `down_proj`) se almacenan en INT8 simétrico por grupo de 32; los 72 MLP interiores restantes usan UINT4 asimétrico por grupo de 32; `in_proj_a`/`in_proj_b` y la cabeza de lectura exacta de 283 filas (`readout_lm_head`, 49 tensores) van en FP16; los embeddings de tokens usan INT8 simétrico por fila con paginación bajo demanda; y la torre de visión se guarda en FP16 con LayerNorm y residuales en FP32. Las normas RMS se precalculan como `1.0 + w` salvo en `RMSNormGated`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de opciones nombradas (`choice`) con hasta 255 etiquetas anchas (`wide_labels`).
- Verificación binaria (`noul`) con umbral de suelo `noul_floor = 0.801`.
- Puntuación en escalas discretas (`score`) con corte de abstención `idk.cutoff = 0.80`.
- Localización de cajas delimitadoras en JSON restringido (`box`) mediante autómata de estados finitos y calibración de Platt, con contexto de 4096.
- Procesamiento multimodal de texto y hasta cuatro imágenes por consulta, con seis cubos de aspecto precalculados (`s448`, `l960x544`, `p544x960`, `s896`, `l1280x736`, `p736x1280`).
- Atención bidireccional de dos sentidos para la tarea `decide`.
- Calibración de confianza mediante el calibrador residual `Y_FR` y abstención explícita.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: desactivado en el contrato de servicio (`thinking off`).

## Casos de uso

- Moderación de contenido visual con decisión tipada: el modelo puede clasificar imágenes y texto en un conjunto acotado de etiquetas (`choice`) y abstenerse cuando la confianza cae por debajo de `idk.cutoff`, lo que encaja en pipelines de revisión que requieren decisiones auditables.
- Verificación de pares imagen-texto: la tarea `noul` permite comprobar si una imagen satisface una condición descrita en texto, con umbral calibrado, útil en control de calidad de catálogos o inventarios.
- Puntuación de calidad en escalas discretas: la tarea `score` sirve para asignar notas acotadas a pares imagen-texto en evaluación de datasets o filtrado de muestras de entrenamiento.
- Localización de objetos en documentos e imágenes: la tarea `box` con JSON restringido y FSM permite extraer coordenadas de regiones de interés en capturas, formularios o fotografías, con calibración de Platt para ajustar la confianza.
- Asistencia en el dispositivo en macOS: al ejecutarse sobre Apple Silicon con Metal 4 y `mmap` de copia cero, es adecuado para aplicaciones de escritorio que necesitan inferencia local sin enviar imágenes a la nube.
- Clasificación de capturas de pantalla en herramientas de accesibilidad: el modelo puede decidir entre opciones predefinidas y localizar regiones concretas de la interfaz, con contexto de 4096 para la tarea de cajas.
- Enrutamiento de consultas multimodales en un backend: la salida tipada y calibrada permite usar el modelo como clasificador de primer nivel que deriva cada consulta a un modelo mayor o a un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación directa contra el modelo BF16/FP32 de PyTorch de referencia, pero no incluye cifras numéricas en el extracto proporcionado.

## Requisitos de hardware

- VRAM/espacio en disco: 4,08 GiB en disco; 2,85 GiB de pesos activos del backbone; embeddings de tokens paginados bajo demanda mediante `mmap`.
- Plataforma: Mac con Apple Silicon (M1–M6+) y macOS 26.2 o superior (Metal 4 + MPP v2 `matmul2d` ABI).
- Validación: ejecución validada en Apple M4 Max con macOS 27.2.1; el código GPU para M1–M6 se verificó offline (`metal-tt` `applegpu_g13s`–`g18g`) y con pruebas de paridad simuladas, pero las mediciones físicas en chips distintos de M4 no están cualificadas.
- GPU recomendadas: M3/M4 Max y Ultra para máxima velocidad de prefill y paridad más ajustada; la variante hermana `metal-q4` está pensada para Macs de 8 GB y chips Base/Pro limitados por ancho de banda.
- Cabe en GPU consumer: sí, en Macs con 16 GB o más para esta variante Q4/Q8; la variante Q4 cabe en 8 GB.
- Opciones de despliegue: no hay runtime incluido; se requiere un host que implemente el contenedor `H2OMETL1` y el contrato `/v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| 1of2/h2o-lightning-4b-metal-q4q8 | no disponible (base 4B) | no disponible (`box_ctx = 4096`) | `H2OMETL1` mixto INT8/UINT4/FP16 | Apache 2.0 | macOS 26.2+, Apple Silicon |
| 1of2/h2o-lightning-4b-metal-q4 | no disponible (base 4B) | no disponible | `H2OMETL1` `affine_q4_all_g32`, 3,40 GiB | Apache 2.0 | macOS 26.2+, Apple Silicon |
| 1of2/h2o-lightning-4b-coreai-q4km | no disponible (base 4B) | no disponible | Core AI `.aimodel` `q4_km_attn6`, 3,39 GiB | Apache 2.0 | macOS 27.0+ |
| h2oai/h2o-lightning-4b (base) | 4B (denominación) | no disponible | PyTorch BF16/FP32 | Apache 2.0 | Multiplataforma |

## Limitaciones y advertencias

- El repositorio contiene solo el artefacto de pesos; sin un runtime que implemente `H2OMETL1` y `/v1/systemone` el modelo no es utilizable.
- Requiere macOS 26.2 o superior y Apple Silicon; no funciona en GPU NVIDIA, AMD ni en CPU convencional.
- Las mediciones físicas solo están cualificadas en Apple M4 Max; el resto de chips se validó de forma simulada u offline.
- El modelo es un modelo de decisión con salidas tipadas y acotadas, no un generador de texto libre general.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara explícitamente que no es un lanzamiento oficial de H2O.ai, Qwen ni Apple.
- En producción se recomienda fijar una revisión o el tag `v2.0.3` en lugar de seguir `main`, y verificar la integridad con `SHA256SUMS`.
- El calibrador `calhead_4b_yfr.npz` debe verificarse con MD5 y aplicarse junto con los umbrales `noul_floor` e `idk.cutoff` de `serve_config.json` para que las decisiones calibradas sean válidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1of2/h2o-lightning-4b-metal-q4q8
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Variante Q4: https://huggingface.co/1of2/h2o-lightning-4b-metal-q4
- Variante Core AI: https://huggingface.co/1of2/h2o-lightning-4b-coreai-q4km
