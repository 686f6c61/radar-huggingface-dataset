# inferdyne/Qwen3.8-Flash-Next-INT4

## Resumen

Qwen3.8-Flash-Next-INT4 es una cuantización publicado por inferdyne del modelo base `Qwen/Qwen3.8-Flash-Next`, desarrollado originalmente por Qwen (Alibaba). Se trata de un recorte de precisión que combina INT4 empaquetado en grupos de 32 para los expertos MoE de las 48 capas, INT8 por canal para QSA, GDN, shared expert y la cabeza MTP, y BF16 para el resto de tensores (embeddings, router, norms, hyper-connections, `lm_head` y encoder de visión). El repositorio ocupa 126,3 GB.

Su relevancia es limitada y muy específica: el propio autor advierte de que los pesos **no funcionan en vLLM, SGLang, transformers ni llama.cpp**, porque usan un formato propietario que requiero multiplicar las entradas por una rotación `R` (matriz de Hadamard con signos en orden Sylvester) antes de ejecutar la capa, y que el motor cerrado de inferdyne aún no puede cargar. No existe ninguna medición de precisión extremo a extremo, ni de KL, ni de benchmark; solo un informe de relación señal-ruido frente a BF16.

Para cualquier caso de uso real lo adecuado es la versión oficial `Qwen/Qwen3.8-Flash-Next` o `Qwen/Qwen3.8-Flash-Next-FP8`. Este repositorio es, a fecha de hoy, un artefacto experimental y de investigación sobre cuantización de expertos MoE.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con QSA, GDN, shared expert, hyper-connections, cabeza MTP y encoder de visión; el formato de pesos se identifica como `qwen4_exp` |
| Parametros totales | No disponible (el recuento de parámetros de Hugging Face está sin verificar y no debe usarse; tamaño del repo: 126,3 GB) |
| Parametros activos | No disponible (arquitectura MoE; número de activos no especificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 empaquetado (grupos de 32) para expertos MoE con entradas INT8; INT8 por canal para QSA, GDN, shared expert y cabeza MTP; BF16 para el resto; tabla de N-gramas en FP8 sin modificar |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`), copyright (c) 2026 Qwen; cuantización realizada por inferdyne |
| Formato de pesos | Safetensors con formato personalizado (`int4`, `custom-format`, `compressed-tensors`); `weight_packed` (U8), `weight_mult` (U8), `weight_scale` (F32); no ejecutable fuera del motor de inferdyne |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.8-Flash-Next` (commit `812d96e10a0dd82b69d749e68693698cf6c36daa`): un transformer con mezcla de expertos (24.576 expertos repartidos en 48 capas), atención QSA, GDN, shared expert, hyper-connections, una cabeza MTP (multi-token prediction) y un encoder de visión. Los expertos MoE se apilan en la primera dimensión y se guardan como tres tensores por proyección (`gate_up_proj` y `down_proj`): `weight_packed` (U8, valores de 4 bits en complemento a dos, nibbles bajos y altos intercalados), `weight_mult` (U8, un multiplicador de 1 a 255 por cada grupo de 32 valores) y `weight_scale` (F32, una escala por canal de salida), con la reconstrucción `((q * m + 8) >> 4) * weight_scale`.

La innovación técnica del cuantizador es el redondeo ajustado (tuned rounding) aplicado a los expertos. Inferdyne reporta, sobre textos que la fase de ajuste no vio, una relación señal-ruido media en 48 capas de 19,1 dB con este redondeo frente a 17,7 dB con redondeo al vecino más cercano; el límite teórico (solo cuantizando las entradas INT8) es de 38,1 dB. 135 de los 24.576 expertos recibieron menos de 64 tokens de los textos de ajuste y conservan redondeo al vecino más cercano. No se ha comparado con la versión FP8 oficial. No hay datos sobre tokens de entrenamiento, composición del dataset ni alineamiento (RLHF/DPO) específicos del base en la información disponible.

Un detalle crítico del formato: todos los pesos INT4 e INT8 se almacenan como `W @ R`, donde `R` es una rotación del vector de entrada. Por tanto, el motor debe multiplicar la entrada por la misma matriz dentro de la cadena de procesamiento (`x @ R`) o el resultado es basura. `R` es diagonal por bloques con bloques iguales de la forma `diag(signs) @ H / sqrt(block)`, con `H` la matriz de Hadamard en orden de Sylvester y `signs` generados con `torch.randint` con semilla igual al tamaño del bloque. Tamaños de bloque: 512 para entradas de capa, 64 para `down_proj` y 256 para `o_proj` y `out_proj`. La descripción completa del formato está en `config.json` bajo `ip_int4_packed` y la receta en `ip_int8`.

## Capacidades

- En teoría, las del modelo base: generación de texto, razonamiento, código y matemáticas.
- Capacidades de visión heredadas del encoder de visión, almacenado en BF16 sin cambios.
- Decodificación multi-token (cabeza MTP) con expertos incluidos en INT8.
- Tabla de N-gramas en FP8 importada de `Qwen/Qwen3.8-Flash-Next-FP8` (commit `7fb48d708ca6cd8eeed8f4db0433be18af96984f`).
- Soporte de tool calling, agentes, razonamiento multietapa y capacidades multilingües: no verificables ni ejecutables con estos pesos, por carecer de motor compatible.
- No se ha realizado ninguna prueba de generación, benchmark o KL que confirme ninguna capacidad.

## Casos de uso

- Investigación de cuantización MoE: el repositorio sirve para estudiar técnicas de redondeo ajustado por experto y su efecto en la relación señal-ruido, comparando 19,1 dB (tuned) frente a 17,7 dB (nearest) y el límite de 38,1 dB.
- Auditoría de formatos propietarios: como ejemplo documentado de esquema `W @ R` con rotación de Hadamard y empaquetado U8/U8/F32 para obtener un lector de checkpoints propio.
- Reproducción de la rotación `R`: su construcción (bloques, orden Sylvester, semillas) es determinista y puede reimplementarse para experimentos de álgebra lineal aplicada a compresión de redes.
- Análisis de sensibilidad por experto: 135 de 24.576 expertos quedan fuera del ajuste y permiten medir el impacto de un ajuste incompleto en tablas como `quant-report.md`.
- Verificación de integridad de checkpoints distribuidos: el fichero `checkpoint.sha256` permite validar de forma automática la descarga de los 126,3 GB y su correspondencia con `config.json` e índice.
- Integración futura en el motor cerrado de inferdyne: como cargador de referencia mientras el motor soporta el formato, aunque actualmente no carga y el propio autor lo desaconseja.
- No se recomienda su uso en producción, atención al cliente, generación de código en CI/CD ni despliegues con vLLM, SGLang, transformers o llama.cpp: el autor indica que no son ejecutables en ninguno de ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la relación señal-ruido de salidas de los expertos MoE frente a BF16:

| Medición (media en 48 capas) | dB |
|---|---:|
| INT4, redondeo al vecino más cercano | 17,7 |
| INT4, redondeo ajustado (estos pesos) | 19,1 |
| Límite: solo entradas INT8 cuantizadas | 38,1 |

No hay comparación con FP8 oficial, ni KL, ni evaluación en MMLU, HumanEval, GSM8K o similares. El informe por capas está en `quant-report.md` (en ruso).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra directa. El repo ocupa 126,3 GB, pero el recuento de parámetros está sin verificar y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; no se ha probado en ningún motor.
- Opciones de despliegue: ninguna operativa. vLLM, SGLang, transformers y llama.cpp no cargan el formato; el motor de inferdyne tampoco puede cargarlo todavía.
- Latencia y throughput: no disponibles; no se ha ejecutado ninguna prueba de generación.
- Protección ante cargas silenciosas: el autor advierte de que el modelo puede cargar sin error y producir basura, porque falta la rotación `R`.
- Alternativas que sí ejecutan: `Qwen/Qwen3.8-Flash-Next` (BF16) y `Qwen/Qwen3.8-Flash-Next-FP8`.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (BF16, oficial) | Safetensors BF16 | Qwen Community License 1.0 | No disponible | Referencia en BF16 | Público y ejecutable |
| Qwen3.8-Flash-Next-FP8 (oficial) | FP8 | Qwen Community License 1.0 | No disponible | Sin dato comparativo con este INT4 | Público y ejecutable |
| inferdyne/Qwen3.8-Flash-Next-INT4 | INT4/INT8 propietario con rotación `R` | Qwen Community License 1.0 | No disponible | SR 19,1 dB en expertos; sin benchmarks extremo a extremo | Público, no ejecutable fuera del motor de inferdyne |

La fuente FP8 oficial se usó para la tabla de N-gramas (`ngram-*`), copiada sin modificar. No se ha publicado ninguna comparación cuantitativa entre las tres variantes.

## Limitaciones y advertencias

- **No ejecutable**: los pesos no funcionan en vLLM, SGLang, transformers ni llama.cpp, y el motor propietario de inferdyne todavía no puede cargar el formato. Ningún test de KL, benchmark o generación se ha pasado sobre ellos.
- **Fallo silencioso**: sin la rotación `x @ R` la salida es basura, aunque el checkout puede cargar sin lanzar error.
- **134 de 24.576 expertos sin ajustar**: 135 expertos recibieron menos de 64 tokens de ajuste y mantienen redondeo al vecino más cercano; su precisión es inferior al resto.
- **Medición parcial de precisión**: 19,1 dB de SR frente a BF16 no implica equivalencia funcional; no sustituye a KL o a evals aguas abajo.
- **Sin datos de contexto ni idiomas**: no hay información sobre longitud de ventana ni idiomas en el repo.
- **Licencia**: Qwen Community License 1.0; es un licencia "other" con términos propios. Verificar el fichero `LICENSE` antes de cualquier uso comercial; los pesos son una versión modificada del base cuantizada por inferdyne.
- **Riesgos del modelo base**: sesgos y alucinaciones heredados del `Qwen/Qwen3.8-Flash-Next`, no mitigados en la cuantización.
- **Cambios en `main`**: el autor recomienda fijar la etiqueta `v2` porque `main` puede cambiar.
- **Integridad**: usar `checkpoint.sha256` para validar los ficheros descargados.

## Enlaces

- Repositorio: https://huggingface.co/inferdyne/Qwen3.8-Flash-Next-INT4
- Base oficial (BF16): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base oficial (FP8): https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Commit del base usado: `812d96e10a0dd82b69d749e68693698cf6c36daa`
- Commit de FP8 usado para los N-gramas: `7fb48d708ca6cd8eeed8f4db0433be18af96984f`
- Informe de cuantización por capas: `quant-report.md` (en el propio repositorio, en ruso)
- Checksums: `checkpoint.sha256` (en el propio repositorio)
- Licencia: `LICENSE` (en el propio repositorio)
