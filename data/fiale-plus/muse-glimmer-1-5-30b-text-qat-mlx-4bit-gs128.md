# fiale-plus/Muse-Glimmer-1.5-30B-Text-QAT-MLX-4bit-gs128

## Resumen

Muse-Glimmer-1.5-30B-Text-QAT-MLX-4bit-gs128 es una conversión comunitaria, solo texto, del checkpoint cuantizado con QAT de Meta Muse Glimmer 1.5 30B INT4 al formato MLX de Apple, publicada por el usuario fiale-plus. No es un lanzamiento oficial de Meta: es un export de inferencia que conserva los códigos nibble de 4 bits entrenados por Meta y reorganiza sus fronteras de grupo para que MLX pueda dequantizarlos con su layout afín.

El interés técnico del export está en que evita la recuantización que Meta documenta como costosa en perplejidad (+3,1 % a +3,7 % relativo al recuantizar los pesos QAT en una rejilla menor). Para ello duplica cada escala y sesgo afín de un grupo de 256 pesos en dos grupos de 128, manteniendo el coste empaquetado en 4,25 bits por peso. El resultado son tres shards safetensors que suman 14.800.085.016 bytes (13,78 GiB).

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX 0.32.1 y una implementación de referencia greedy incluida en el repositorio del autor, no para servidores de producción estándar ni para despliegues con visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse Glimmer 1.5, etiqueta `muse_glimmer`) |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT 4-bit con grupo de 128 pesos (`fractional_q4`, coste empaquetado 4,25 bits/peso); modos de activación W4A16 (por defecto) y W4A8 (oráculo opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` heredado de Meta que debe conservarse) |
| Formato de pesos | safetensors (3 shards, 14.800.085.016 bytes en total) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura del modelo base en la información proporcionada (ni tipo de transformer, ni número de capas, ni tokens de entrenamiento, ni si hubo RLHF o DPO). Lo que sí documenta la model card es el procedimiento de conversión: Meta almacena el Q4 fraccional como `(q + offset) × scale` con grupo de 256; el conversor reempaqueta los mismos códigos nibble para MLX y duplica cada escala y sesgo afín en dos grupos de 128, calculando el sesgo como `FP16(FP32(offset) × FP32(scale))`. No se añaden pesos aprendidos nuevos ni se reentrena nada.

La conversión es preservadora de códigos, no bit-idéntica en la dequantización. En la comprobación de paridad de 16 módulos, el RMSE máximo en FP32 fue `3,998210740974173e-05` en `lm_head` y el mayor RMSE muestreado en proyecciones del transformer fue `4,354212251200806e-06` (capa 1, `mlp.down_proj`); la capa 0, `mlp.down_proj`, dio `4,334050117904553e-06`. La comparación incluye la dequantización FP16 de MLX y el redondeo del sesgo afín plegado, y no constituye una cota de error para el modelo completo. Existe además un workaround explícito para MLX 0.32.1: los metadatos expandidos con `mx.repeat` podían quedar no contiguos y producir resultados incorrectos en `mx.dequantize`, por lo que el conversor llama a `mx.contiguous` sobre escalas y sesgos repetidos.

## Capacidades

- Generación de texto y código en modo solo texto (no incluye torre de visión, ni asistente DFlash-2, ni pesos afinados).
- Evaluación de llamadas a herramientas (tool calling) prevista como uso principal, según la model card.
- Ejecución greedy de referencia mediante `tools/mlx_glimmer_oracle.py`, con prompts en texto crudo o secuencias exactas de tokens vía `--tokens`.
- Modos de activación W4A16 y W4A8 (este último como oráculo opcional, no como pesos descargables distintos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento, visión, audio o agentes multi-paso: no disponibles.

## Casos de uso

- Evaluación de cuantización en Apple Silicon: usar el export para comparar la fidelidad de los códigos QAT originales frente a conversiones PTQ derivadas de BF16 (la card cita una diferencia de 4,74 GB frente a los 19,54 GB reportados para la conversión de `mlx-community`), sin necesidad de reentrenar.
- Prototipado local de generación de texto en un Mac con chip de la serie M: el runtime de referencia permite cargar los tres shards y ejecutar generación greedy para validar prompts antes de integrar el modelo en una aplicación.
- Verificación de reproducibilidad de checkpoints: los SHA-256 por shard publicados (`shasum -a 256 model-*.safetensors` y `wc -c`) permiten auditar la integridad de la descarga en pipelines de datos o modelos.
- Revisión de código y generación de código asistida: el modelo está orientado a texto y código y admite tool calling, por lo que encaja en flujos donde el desarrollador revisa la salida antes de ejecutarla (la propia card advierte de revisar siempre código y llamadas a herramientas).
- Investigación sobre cuantización QAT: sirve como referencia para estudiar cómo se traduce un esquema de grupo 256 con offset y escala a un layout afín de grupo 128 en MLX, incluyendo el efecto del redondeo FP16 del sesgo plegado.
- Banco de pruebas de paridad numérica: los fixtures greedy publicados (24/24 tokens idénticos entre W4A16 y W4A8, a 8,84 y 8,53 tok/s respectivamente, y 24/24 en el resultado nativo M1) permiten montar tests de regresión de runtime sin depender de un servicio externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los únicos datos numéricos publicados son de paridad y velocidad de la implementación de referencia:

| Prueba | Resultado |
|---|---|
| Paridad greedy W4A16 vs W4A8 (un prompt) | 24/24 tokens idénticos |
| Velocidad W4A16 | 8,84 tok/s |
| Velocidad W4A8 | 8,53 tok/s |
| Paridad resultado nativo M1 | 24/24 tokens idénticos |
| RMSE máximo FP32 en `lm_head` (16 módulos) | 3,998210740974173e-05 |
| RMSE máximo en proyección del transformer | 4,354212251200806e-06 (capa 1, `mlp.down_proj`) |
| RMSE capa 0, `mlp.down_proj` | 4,334050117904553e-06 |

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 14,80 GB (13,78 GiB) en disco; no se publica la memoria pico de inferencia. El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- GPU recomendadas: Apple Silicon con MLX 0.32.1; el autor publica resultados en un M1 y en un M3 Pro (repositorio `glimmer15-m3pro-turbo`). No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el export está pensado para Mac con memoria unificada; no se documenta soporte en GPU NVIDIA.
- Opciones de despliegue: implementación de referencia propia (`tools/mlx_glimmer_oracle.py`) dentro del checkout del runtime; la card indica explícitamente que no es soporte de `mlx_lm` estándar ni throughput de servidor nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este export (el benchmark GGUF de Track A es una comparación separada).
- Latencia y throughput: 8,84 tok/s en W4A16 y 8,53 tok/s en W4A8 para el fixture greedy de 24 tokens; son medidas de un solo prompt, no de un servidor.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| fiale-plus/Muse-Glimmer-1.5-30B-Text-QAT-MLX-4bit-gs128 | MLX safetensors, QAT 4-bit gs128 | 14,80 GB (3 shards) | Apache 2.0 | Conserva códigos QAT; solo texto; runtime de referencia |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | Checkpoint original de Meta | no disponible | Apache 2.0 + `USAGE_POLICY.md` | Usado por el runtime Metal nativo con los shards originales |
| Conversión `mlx-community` derivada de BF16 (PTQ) | MLX | 19,54 GB reportados | no disponible | Comparación archivística citada en la card; no aislada localmente |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes.

## Limitaciones y advertencias

- Solo texto: no hay torre de visión ni soporte de imágenes.
- No es un lanzamiento de Meta; es una conversión comunitaria. El runtime Metal nativo del autor usa los shards originales de Meta, no este export.
- La paridad verificada se limita a un fixture greedy de 24 tokens y a 16 módulos; no es una garantía de paridad a nivel de suite.
- Workaround dependiente de versión: con MLX 0.32.1 los metadatos repetidos podían ser no contiguos y producir dequantizaciones incorrectas; el conversor lo mitiga con `mx.contiguous`, pero no se afirma que upstream haya corregido el problema.
- La diferencia de 4,74 GB frente a la conversión PTQ de `mlx-community` es una comparación archivística, no una medición local, y no aísla la sobrecarga de PTQ ni demuestra diferencia de calidad.
- El +3,1 % a +3,7 % de perplejidad relativa es el resultado de Meta para recuantizar pesos QAT dequantizados en una rejilla menor; no es una medición de perplejidad de este export.
- Advertencia heredada de Meta: el modelo no está destinado a usuarios menores de 18 años y puede producir salidas inexactas, sesgadas o inseguras; hay que revisar código y llamadas a herramientas antes de ejecutarlas.
- Licencia Apache 2.0, pero debe conservarse y revisarse el `USAGE_POLICY.md` de Meta antes de usar o redistribuir.
- Riesgo de alucinación, sesgos conocidos y cobertura de idiomas: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fiale-plus/Muse-Glimmer-1.5-30B-Text-QAT-MLX-4bit-gs128
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Especificación de cuantización QAT de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/blob/main/qat_quantization_spec.json
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/blob/main/USAGE_POLICY.md
- Runtime Metal nativo y herramientas de conversión: https://github.com/fiale-plus/glimmer15-m3pro-turbo
- Informe de paridad de conversión (16 módulos): https://github.com/fiale-plus/glimmer15-m3pro-turbo/blob/main/results/track_b_parity/conversion_parity_report.json
- Comparativa W4A16 vs W4A8 (Track B): https://github.com/fiale-plus/glimmer15-m3pro-turbo/blob/main/results/track_b_w4a16_vs_w4a8.json
- Resultado nativo M1: https://github.com/fiale-plus/glimmer15-m3pro-turbo/blob/main/results/m1_gate.md
