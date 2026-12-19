# linroex/Muse-Glimmer-1.5-30B-INT4-assistant-MLX

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant-MLX es una conversión al formato MLX de un modelo borrador (*drafter*) de decodificación especulativa DFlash-2, derivado de `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. No es un modelo de chat autónomo: su función es proponer tokens candidatos que el modelo objetivo `linroex/Muse-Glimmer-1.5-30B-INT4-MLX` verifica, acelerando la generación en Apple Silicon.

El repositorio aplica un reempaquetado afín de 4 bits sobre los pesos cuantizados del original: mantiene los códigos `uint4` bit a bit idénticos, reparte las escalas y sesgos fraccionales de `group_size=256` en cuatro grupos MLX de `group_size=64` almacenados en BF16, y conserva en BF16 los 45 tensores no cuantizados (selector de candidatos, convoluciones y normas). El resultado son 81 tensores en un único `model.safetensors` de 1,87 GB (1,74 GiB).

Su relevancia es práctica: permite ejecutar decodificación especulativa DFlash-2 con modelos Muse-Glimmer de 30B cuantizados a INT4 en hardware Apple Silicon mediante `mlx-vlm` u oMLX, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador DFlash-2 de decodificación especulativa (transformer con proyecciones cuantizadas y selector de candidatos); no disponible el detalle completo de capas |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 afín MLX (`bits=4`, `group_size=64`, `mode=affine`); 45 tensores no cuantizados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (MLX), 81 tensores, 1,87 GB (1,74 GiB) |

## Arquitectura y entrenamiento

El modelo es un *drafter* DFlash-2 para decodificación especulativa. El original de Meta emplea `fractional_q4` empaquetado (`group_size=256`, fórmula `w = (q + offset) * scale`) en 36 matrices de proyección: `fc`, cinco capas de `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`. La conversión a MLX mantiene los códigos de peso `uint4` sin recuantizar, reempaquetando `uint8` a `uint32`, y expande cada escala y sesgo fraccional (`offset * scale` calculado en FP32) cuatro veces para obtener `group_size=64` en BF16. Los 45 tensores restantes (selector de candidatos, kernels y proyecciones de convolución, normas) se mantienen en BF16 sin cambios, y las claves se renombran al layout canónico MLX del drafter DFlash-2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se indica que el modelo base contiene pesos de drafter QAT de 4 bits, por lo que en oMLX debe desactivarse la cuantización del borrador al cargar (`"dflash_draft_quant_enabled": false`). La verificación reportada confirma códigos de peso bit a bit idénticos al origen y que los 81 tensores de salida coinciden con los valores esperados; el almacenamiento en BF16 de escalas y sesgos expandidos introduce aproximadamente un 0,5 % de error relativo medio de redondeo frente a la desquantización FP32 de Meta.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa DFlash-2 junto al modelo objetivo `linroex/Muse-Glimmer-1.5-30B-INT4-MLX`.
- No es un modelo de chat autónomo ni genera respuestas por sí solo.
- No disponible información sobre razonamiento, código, matemáticas, visión o tool calling propios del drafter.
- No disponible información sobre capacidades multilingües.
- Compatible con `mlx-vlm` 0.8.5 con decodificación especulativa activada (`--draft-kind dflash`) y con oMLX ≥ 0.8.7 mediante `dflash_draft_model`.
- Incluye pesos QAT de 4 bits, lo que permite usarlo sin recuantización adicional del borrador.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: usar el drafter junto al modelo objetivo de 30B INT4 en MLX para reducir la latencia de generación mediante verificación especulativa de tokens candidatos.
- Despliegue en estaciones de trabajo Mac con memoria unificada: el drafter ocupa 1,87 GB, por lo que se suma al modelo objetivo sin exigir una GPU dedicada.
- Integración en oMLX: configurar `dflash_draft_model` apuntando a este repositorio y desactivar la cuantización del borrador al cargar para aprovechar los pesos QAT ya cuantizados.
- Pruebas de paridad y reproducibilidad: emplear los scripts `convert_glimmer15_mlx.py` y `verify_mlx_conversion.py` para auditar la conversión de pesos y validar checksums con `SHA256SUMS`.
- Evaluación de pipelines de decodificación especulativa: comparar latencia y throughput con y sin drafter en `mlx-vlm` para decidir si compensa en el flujo de trabajo concreto.
- Servicio de inferencia con modelos Muse-Glimmer cuantizados: desplegar el par objetivo + drafter en entornos donde el modelo objetivo ya está en MLX y se busca mejorar el tiempo por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria para el drafter: 1,87 GB (1,74 GiB) en un único `model.safetensors`, más el modelo objetivo `Muse-Glimmer-1.5-30B-INT4-MLX` que debe cargarse aparte.
- Hardware objetivo: Apple Silicon con MLX; no se indica compatibilidad con GPU NVIDIA o AMD.
- No disponible información sobre GPU concretas recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPUs de consumo no Apple.
- Opciones de despliegue: `mlx-vlm` 0.8.5 (con `--draft-model` y `--draft-kind dflash`) y oMLX ≥ 0.8.7 (`dflash_draft_model`).
- Latencia y throughput: no disponibles; el README indica que la decodificación especulativa se verificó con `mlx-vlm` 0.8.5, pero no aporta cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (borradores DFlash-2 en MLX) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de chat independiente: requiere el modelo objetivo `linroex/Muse-Glimmer-1.5-30B-INT4-MLX` para producir respuestas.
- El redondeo en BF16 de escalas y sesgos expandidos introduce aproximadamente un 0,5 % de error relativo medio frente a la desquantización FP32 original.
- En oMLX debe desactivarse la cuantización del borrador al cargar (`"dflash_draft_quant_enabled": false`) porque los pesos ya son QAT de 4 bits.
- Licencia Apache 2.0, con `USAGE_POLICY.md` incluido en el repositorio; conviene revisar ese documento antes de uso comercial.
- No disponible información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linroex/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Modelo objetivo MLX: https://huggingface.co/linroex/Muse-Glimmer-1.5-30B-INT4-MLX
- Modelo base (drafter original): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Conversión de referencia: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
