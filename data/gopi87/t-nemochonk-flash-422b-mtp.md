# gopi87/T-NemoChonk-Flash-422B-MTP

## Resumen

T-NemoChonk-Flash-422B-MTP es una cabeza de predicción multi-token (MTP, Multi-Token Prediction) independiente, convertida para su uso como borrador de decodificación especulativa con el motor nativo Strata (`strata-nemochonk`). No es un modelo generativo completo: es un componente auxiliar que debe combinarse con un checkpoint objetivo compatible, como el GGUF de TernaryNet. La cabeza deriva de `mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp`, a su vez conversión del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` de Mistral AI.

Su publicación resulta relevante porque permite acelerar la inferencia de un modelo Mixture-of-Experts de ~422B parámetros totales y 24B activos mediante decodificación especulativa de profundidad 1, manteniendo la geometría original de la cabeza borrador (1 capa DSA + MoE, dimensión oculta 5632, 512 expertos enrutados con top-10). Los pesos ocupan 6,52 GB en safetensors y combinan proyecciones BF16 desquantizadas con expertos MXFP4 nativos en bruto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (1 capa DSA + MoE, DSA de 8 cabezas × 128); H=5632, L=1536, I=7168 |
| Parámetros totales | 6.255.563.520 (cabeza MTP; el modelo objetivo asociado tiene ~422B totales y 24B activos) |
| Parámetros activos | 24B en el modelo objetivo (A24B); 512 expertos enrutados con top-10 en la cabeza MTP |
| Longitud de contexto | No disponible para la cabeza MTP; el ejemplo de uso de Strata configura `--ctx 8192` y menciona 1M en configuraciones mixtas |
| Tipos de cuantización | Proyecciones MTP en BF16 (dequantizadas desde affine-8, grupo 64); expertos enrutados en MXFP4 nativo en bruto (`U8`); el modelo objetivo usa GGUF TernaryNet |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (`model.safetensors`, 6.521.895.400 B, 2072 tensores) |

## Arquitectura y entrenamiento

La cabeza MTP reproduce la geometría del borrador original de Mistral: una única capa que combina atención DSA (8 cabezas de dimensión 128) con un bloque MoE de 512 expertos enrutados mediante top-10, más un experto compartido, normas de atención y FFN, y una proyección lineal MTP `[2H, H]` de dimensiones `[11264, 5632]`. Los tensores de proyección densa venían cuantizados en affine-8 con tamaño de grupo 64 y se desquantizaron a BF16; los expertos del `switch_mlp` conservan los bytes MXFP4 originales, divididos en 512 tensores `U8` por experto (`w1` de forma `[7168, 768]` con escala `[7168, 48]`, y `w2` de forma `[1536, 3584]` con escala `[1536, 224]`).

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La conversión se realizó mediante el script `tools/nc/convert_mlx_mtp.py` del repositorio `fast-multi-gpu-cpu-maya` de Gopi, a partir de la revisión `c01ffa8780a21de45346f751bc9891bbb5cd7842` del repositorio MLX de origen.

## Capacidades

- Decodificación especulativa mediante predicción multi-token: actúa como borrador para el modelo objetivo y acelera la generación autorregresiva.
- Integración con el motor Strata (`strata-nemochonk`) mediante la opción `--mtp-dir` y profundidad configurable (`--mtp-depth`).
- Participación en el mecanismo de promoción Aged-LFU de expertos MXFP4 dentro de la arena de memoria T3 del motor Strata.
- No genera texto de forma autónoma: requiere un checkpoint objetivo compatible (por ejemplo, `TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF`).
- Capacidades multilingües, de razonamiento, código, matemáticas, visión o tool calling: no disponibles para esta cabeza; dependen del modelo objetivo.

## Casos de uso

- Aceleración de la inferencia del modelo 422B en producción: usar la cabeza como `--mtp-dir` con `--mtp 1` y `--mtp-depth 1` reduce la latencia por token del modelo objetivo en flujos de generación de un solo hilo, que es el compromiso medido recomendado por el autor para este modelo.
- Despliegue en configuraciones multi-GPU heterogéneas: la cabeza se ejecuta en la última GPU, por lo que conviene colocar allí la GPU de mayor VRAM; útil en rigs mixtos que sirven modelos de 422B con contexto ampliado.
- Servicio con ventanas de contexto largas (hasta 1M en configuraciones mixtas): combinada con el objetivo TernaryNet, la cabeza permite mantener contextos extensos con `--ctx` y `--chunk` configurables y `--kv-fp8 1`.
- Evaluación de la decodificación especulativa en investigación: permite medir el impacto de profundidades MTP (por ejemplo, `--mtp-depth 1`) sobre throughput y tasa de aceptación en el modelo 422B.
- Integración en un pipeline de inferencia con presupuesto de VRAM ajustado: los expertos MXFP4 de la cabeza comparten la arena T3 en modo slot-major con préstamo y devolución a host, lo que facilita servir el modelo en GPUs con memoria limitada usando `--borrow 1` y `--vram-reserve-gb`.
- Comparación de cabezas borrador en motores nativos: al ser un safetensors independiente con suma SHA-256 publicada, sirve para pruebas reproducibles de conversiones MLX frente a GGUF en el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~6,5 GB de pesos en safetensors (BF16 y MXFP4 en bruto); el autor indica ejecutar con `--vram-reserve-gb 0.25` y precisa una GPU para el modelo objetivo aparte.
- La cabeza MTP se ejecuta en la última GPU, por lo que en rigs heterogéneos debe asignarse la GPU de mayor VRAM a esa posición.
- No cabe en una GPU de consumo junto con el modelo objetivo de 422B; el objetivo GGUF TernaryNet requiere despliegue multi-GPU o descarga a host.
- Opciones de despliegue: motor Strata (`strata-nemochonk`); el modelo objetivo asociado está en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gopi87/T-NemoChonk-Flash-422B-MTP (cabeza MTP) | 6,26B en la cabeza | No disponible (objetivo con `--ctx 8192` en ejemplo) | Mistral 5 Ecosystem Open-Weight | Hugging Face safetensors |
| mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | ~422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF | ~422B totales / 24B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (GGUF) |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin un checkpoint objetivo compatible no produce texto.
- Uso restringido por la Mistral 5 Ecosystem Open-Weight License; es necesario revisar `LICENSE.md` antes de uso comercial o redistribución.
- El modelo base tiene 422B parámetros totales y 24B activos, lo que exige infraestructura multi-GPU o descarga a host; la cabeza añade ~6,5 GB de memoria residente.
- En rigs heterogéneos la colocación de la GPU importa: la cabeza debe situarse en la última GPU, idealmente la de mayor VRAM.
- Sesgos y riesgo de alucinación: hereda los del modelo objetivo, del que no se proporcionan detalles en esta ficha.
- Idiomas soportados: no disponibles.
- La conversión de los expertos MXFP4 se ha realizado a partir de pesos MLX; conviene verificar el hash SHA-256 de `model.safetensors` antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gopi87/T-NemoChonk-Flash-422B-MTP
- Repositorio MLX de origen: https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF objetivo TernaryNet: https://huggingface.co/TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF
- Script de conversión: https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/tools/nc/convert_mlx_mtp.py
- Repositorio de benchmarks y optimización: https://github.com/gopinath87607/fast-multi-gpu-cpu-maya
