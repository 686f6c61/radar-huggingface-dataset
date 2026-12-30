# mavis-ai/Muse-G1.5-Q4T

## Resumen

Muse-G1.5-Q4T es una compilacion cuantizada del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por Meta, redistribuida por mavis-ai como derivada sin entrenamiento adicional (no es un fine-tune). El modelo base es un transformer denso de 52 capas con arquitectura hibrida de atencion: 39 capas de atencion de ventana deslizante (2048 tokens) y 13 capas de atencion global, con gate en la salida de atencion, hidden size de 6656, MLP intermedio de 19968, vocabulario de 202048 tokens y una longitud de contexto de 1048576 tokens.

El problema que resuelve es ofrecer una version de menor huella de memoria (18,77 GB decimales / 17,48 GiB en pesos) orientada a Apple silicon para el sistema R.E.V.I.S. de mavis-ai, un Cognitive OS local para IA multiagente en Mac. El modelo acepta texto, imagenes y video como entrada y genera texto, con capacidades conversacionales y de razonamiento visual.

La relevancia ahora es que combina un modelo multimodal de 30B con una cuantizacion data-free de tipo Q4T (trellis K4 + proyecciones afines de 6 y 8 bits) y un drafter de decodificacion especulativa empaquetado (INT4-assistant, 1,87 GB). Esta version solo funciona con los kernels de decodificacion trellis del motor Q.E.L.V.A.R.I.; no es compatible con `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con atencion hibrida (39 capas sliding-window de 2048 tokens + 13 capas global), gated attention output, 52 capas |
| Parametros totales | Modelo base de 30B (los parametros exactos no se detallan en la informacion disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1048576 tokens |
| Tipos de cuantizacion | Q4T: MLP (gate/up/down) y gate de atencion en trellis K4 (4 bits); q/o 6-bit affine; k/v 8-bit affine; group size 64; normas y vision tower en BF16; drafter en MLX affine 4-bit (grupo 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (redistribucion de la licencia del modelo base) |
| Formato de pesos | Safetensors; tensores trellis en `.trellis`, `.suh`, `.svh`; manifiestos JSON (q4t_manifest, quantization_policy, entre otros) |

## Arquitectura y entrenamiento

El modelo base Muse Glimmer 1.5 30B es un transformer denso multimodal que procesa texto, imagenes y video. Su arquitectura intercala 39 capas de atencion de ventana deslizante con ventana de 2048 tokens y 13 capas de atencion global, e incorpora gates en la salida de atencion (`self_attn.gate_proj`) en las 52 capas. Otras dimensiones del base: hidden size 6656, tamano intermedio del MLP 19968, vocabulario de 202048 tokens y contexto maximo de 1 048 576 tokens. El tower de vision, su adaptador y proyeccion se conservan en BF16.

Sobre el entrenamiento del modelo base no se proporciona informacion (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la documentacion disponible. Respecto al proceso de cuantizacion, Q4T es una receta fija y data-free: no se uso conjunto de calibracion, redondeo basado en Hessiana, matriz de importancia ni entrenamiento con reconocimiento de cuantizacion. Los tensores trellis se codifican con un codebook MCG estilo EXL3, receta `v3-gss110`, 4 bits por peso, rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); el encoding minimiza el MSE de pesos rotados. Las proyecciones de atencion q/o y k/v se cuantizaron con `mx.quantize` round-to-nearest desde la fuente BF16. El embedding y la LM head se codificaron con sus 202048 filas rellenadas a 202112. El paquete incluye un drafter de decodificacion especulativa (INT4-assistant oficial) almacenado como MLX affine 4-bit con grupos de 64.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `image-text-to-text`).
- Comprension de imagenes y video como entrada multimodal.
- Atencion con contexto largo de hasta 1 048 576 tokens, gracias a la combinacion de capas globales y de ventana deslizante.
- Decodificacion especulativa mediante el drafter INT4-assistant empaquetado para acelerar la generacion.
- Capacidades de razonamiento visual y conversacion multimodal multi-turno.
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking).
- Capacidad multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Analisis de imagenes y video locales en Mac: el modelo procesa imagenes y video como entrada y genera texto, adecuado para describir o resumir contenido visual sin salida a la nube en el contexto de R.E.V.I.S.
- Asistente conversacional con contexto largo: la ventana de 1 048 576 tokens permite mantener conversaciones extensas o procesar documentos largos acompanados de imagenes.
- Automatizacion documental multimodal: extraer informacion de capturas, fotografias de documentos o frames de video dentro de un flujo local en Apple silicon.
- Orquestacion multiagente local: forma parte del Cognitive OS R.E.V.I.S. para agentes en Mac, aprovechando la decodificacion especulativa con el drafter incluido.
- Analisis de contenido de video con resumen de frames: la combinacion de ventana deslizante y capas globales permite razonar sobre secuencias visuales extensas.
- Prototipado en estaciones de trabajo Apple silicon: al tener una huella de pesos de 17,48 GiB y no requerir calibracion adicional, es util para pruebas locales de modelos multimodales de gran tamano en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica cualitativamente que la KLD del formato Q4T es inferior a la del checkpoint INT4 oficial, pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada: pesos del modelo 18,77 GB decimales (17,48 GiB) mas drafter de 1,87 GB; se requiere memoria adicional para activaciones y contexto, que no se especifica.
- GPU recomendadas: orientado a Apple silicon (Mac). No se indican modelos de GPU NVIDIA concretos.
- Caben en consumer GPU: el objetivo declarado es Apple silicon; no se documenta compatibilidad con GPU de consumo NVIDIA u otras.
- Opciones de despliegue: unicamente el motor Q.E.L.V.A.R.I. (parte de R.E.V.I.S.) con sus kernels de decodificacion trellis. No funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| Muse-G1.5-Q4T (este) | Base de 30B | 1 048 576 tokens | Texto, imagen, video | Apache 2.0 | Solo Q.E.L.V.A.R.I. / R.E.V.I.S. |
| Muse Glimmer 1.5 30B (base) | Base de 30B | 1 048 576 tokens | Texto, imagen, video | Apache 2.0 | Formatos nativos del modelo base |
| Checkpoint INT4 oficial | Base de 30B (cuantizado INT4) | 1 048 576 tokens | Texto, imagen, video | Apache 2.0 | Inferencia con el drafter INT4-assistant |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: requiere los kernels trellis de Q.E.L.V.A.R.I.; no ejecutable en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- La cuantizacion es data-free: puede introducir degradaciones de calidad no medidas en la documentacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no declara cobertura linguistica.
- Licencia Apache 2.0: permite uso comercial, pero los derechos del modelo base siguen siendo de Meta y se aplican las politicas del modelo base y del drafter (`USAGE_POLICY.md`).
- Los parametros totales exactos no estan verificados en la fuente (el recuento se marca como no verificado); no debe inferirse el tamano de los pesos a partir de ese dato.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria registrada; creado y actualizado el 30 de diciembre de 2026.
- No se documentan capacidades de tool calling ni de agentes fuera del ecosistema R.E.V.I.S.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Muse-G1.5-Q4T
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
