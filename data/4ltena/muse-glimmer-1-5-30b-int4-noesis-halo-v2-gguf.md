# 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF es una conversión a formato GGUF (Q4_K) del modelo cuantizado en 4 bits Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2, publicada por Altena Works (usuario 4ltena de Hugging Face). Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parámetros (denominado comercialmente "30B") orientado a generación de texto conversacional y contexto largo, con soporte de inglés, japonés y multilingüismo.

Su relevancia técnica reside en el método de empaquetado: en lugar de descomprimir los pesos QAT (quantization-aware training) a BF16 y recuantizarlos a Q4_K —lo que introduce un deterioro de perplejidad del 3,1 % al 3,7 %—, el conversor mapea directamente la rejilla `fractional_q4` (group size 256) del modelo original al superbloque `Q4_K` de ggml sin recuantización, con una diferencia máxima absoluta de 0,0 frente a la dequantización `Q4_1`. El resultado ocupa 14,61 GiB a 4,50 bits por peso, lo que permite cargar las 52 capas en una sola GPU de 16 GB de VRAM.

El modelo incorpora además los metadatos propios de Noesis-Halo v2 (16 entradas KV `noesis_halo.*`) y un codificador complementario `NoesisTopicGistEncoder` de 8,21 MiB distribuido como `noesis_halo.safetensors`, pensado para un backend de memoria con acceso O(1) estricto y estructura piramidal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (red troncal Muse-Glimmer; 52 capas segun la model card), empaquetado GGUF Q4_K con metadatos Noesis-Halo v2 |
| Parametros totales | 27.854.794.240 (metadatos del Hub); ~30B segun nomenclatura del autor. El codificador complementario `NeuralTopicGistEncoder` suma 2.146.305 parametros |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en detalle; la model card etiqueta el modelo como "long-context" sin cifra concreta |
| Tipos de cuantizacion | Q4_K (superbloque `gs=256`, 4,50 BPW, empaquetado sin recuantizacion desde QAT `fractional_q4`); pesos auxiliares en F32 y escalas en float16 |
| Idiomas soportados | Ingles, japones y multilingue |
| Licencia | MITNC-1.0 (`LicenseRef-MITNC-1.0`) para la conversion GGUF y las anadiduras Noesis-Halo v2; los pesos base originales bajo Apache-2.0 y `USAGE_POLICY.md` |
| Formato de pesos | GGUF (Q4_K) de 14,61 GiB, con 731 tensores (418 Q4_K + 313 F32) y 63 entradas KV; archivo complementario `noesis_halo.safetensors` (5 tensores, 8,21 MiB) |

## Arquitectura y entrenamiento

La model card describe la conversion de pesos en detalle pero no la arquitectura interna mas alla de la red troncal Muse-Glimmer y sus 52 capas. Los pesos originales se entrenaron con quantizacion consciente (QAT) en formato asimetrico `fractional_q4` con `group_size = 256`, donde la dequantizacion sigue `w = (q + offset) * scale` con `q in [0..15]` y todos los `offset` estrictamente negativos en los 418 tensores y 108.802.304 grupos. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineamiento (RLHF o DPO).

La innovacion principal de esta publicacion es el empaquetado sin recuantizacion: cada codigo entero de 4 bits `q` se reempaqueta directamente al layout de nibbles divididos de 64 elementos de `Q4_K`, fijando escalas subbloque unitarias (`sc = 1`, `m = 1`), `d = float16(scale)` y `dmin = float16(-offset * scale)`. Ademas se aplican las conversiones GGUF estandar de muse-glimmer: despermutacion de filas RoPE en `q_proj` y `k_proj` (`rotate_half` a layout intercalado de ggml), plegado LayerNorm `+1.0`, sintesis de pesos QK-norm (`qk_scale_factor / 1.0`), tokenizador completo (gpt2/llama4), `eot_token_id = 200008` y plantilla de chat Jinja embebida con soporte de "reasoning-effort". Los metadatos Noesis-Halo v2 incluyen `noesis_halo.version = "2.0.0"` y el backend de memoria `strict_o1_pyramid` (el texto de la model card aparece truncado en ese punto).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, japones y otros idiomas (etiqueta multilingue).
- Contexto largo, segun la etiqueta `long-context` de la model card (longitud exacta no disponible).
- Plantilla de chat Jinja embebida con soporte de control de esfuerzo de razonamiento ("reasoning-effort"); la model card menciona etiquetas think en el contexto de la plantilla.
- Memoria estructurada mediante Noesis-Halo v2: backend `strict_o1_pyramid` con acceso O(1) estricto a memoria y el codificador de resumen tematico `NeuralTopicGistEncoder` (`d_gist = 256`).
- Inferencia compatible con motores basados en llama.cpp: el autor publica el fork C++17/CUDA `Altena-Works/llama.cpp-noesis`, con carga del archivo gist mediante `llama_noesis_halo_load_gist_safetensors`.
- Soporte de cuantizacion QAT de 4 bits sin perdida en el empaquetado a Q4_K.
- No se documentan en las fuentes disponibles capacidades de tool calling, function calling, agentes, vision (el shard 4 del codificador visual queda excluido de esta publicacion) ni audio.

## Casos de uso

- Generacion de texto conversacional en japones e ingles: el modelo cubre ambos idiomas de forma nativa y cuenta con plantilla Jinja de chat embebida, lo que simplifica el despliegue de asistentes conversacionales con llama.cpp sin capas de adaptacion adicionales.
- Inferencia en una unica GPU de consumidor de 16 GB: gracias al empaquetado Q4_K de 4,50 BPW (14,61 GiB) sin recuantizacion, es posible servir las 52 capas completas en tarjetas como RTX 4080, RTX 4090 o A4000, con la degradacion del QAT original intacta frente a la deconversion a BF16 y recuantizacion.
- Evaluacion de cuantizacion QAT sin perdida: los investigadores pueden comparar directamente el GGUF Q4_K con el modelo Safetensors padre para reproducir el argumento de conservacion de la rejilla (`max_abs_diff = 0.0`), validando tecnicas de empaquetado directo de formatos cuantizados.
- Escenarios de contexto largo: la etiqueta `long-context` indica uso previsto en tareas de documentos extensos, resumen o analisis de corpus; el codificador `NeuralTopicGistEncoder` permite construir resumenes tematicos comprimidos (`d_gist = 256`) para un sistema de memoria de acceso O(1) estricto.
- Agentes con memoria piramidal persistente: el backend `strict_o1_pyramid` y el runtime `llama.cpp-noesis` permiten integrar recuperacion de memoria de coste constante en pipelines conversacionales de varios pasos.
- Prototipado local en portatiles o estaciones con GPU unica: el formato GGUF es el estandar de llama.cpp, y el tamaño de 14,61 GiB encaja en configuraciones consumer con 16 GB de VRAM, reduciendo la barrera de entrada frente a pesos en BF16.
- Archivado y distribucion de modelos cuantizados: los manifiestos `gguf_q4_k_verification.json` y `noesis_halo_verification.json` incluyen SHA-256 por archivo, lo que facilita la verificacion de integridad en despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,61 GiB para los pesos Q4_K (15.686.274.720 bytes), mas 8,21 MiB del codificador complementario y el espacio de contexto KV, que depende de la longitud de secuencia y de la configuracion del runtime (no detallada en las fuentes).
- El autor indica explicitamente que las 52 capas caben en una sola GPU con 16 GB de VRAM.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A4000 (16 GB), RTX 5090 (si disponible), A100/H100 (80 GB) para mayor margen de contexto y batching.
- Cabe en GPU de consumidor de 16 GB o superiores; en GPUs de 12 GB no hay datos publicados.
- Opciones de despliegue: llama.cpp estandar con soporte GGUF; el autor proporciona `Altena-Works/llama.cpp-noesis` (C++17/CUDA) para cargar los metadatos y el codificador Noesis-Halo v2. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF (este) | 27.854 M (Q4_K, 4,50 BPW) | No disponible (etiqueta long-context) | GGUF Q4_K, 14,61 GiB | MITNC-1.0 + Apache-2.0 upstream | Empaquetado sin recuantizacion, metadatos Noesis-Halo v2 |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2 (padre) | 27.854 M | No disponible | Safetensors, 4 bits QAT | MITNC-1.0 + Apache-2.0 upstream | Mismo modelo sin conversion GGUF; requiere GPU mayor o runtime especifico |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF (v1) | 27.854 M | No disponible | GGUF | MITNC-1.0 + Apache-2.0 upstream | Version publica anterior, sin metadatos v2 documentados |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (upstream) | 27.854 M | No disponible | Safetensors, INT4 | Apache-2.0 + USAGE_POLICY | Modelo base original sin capa Noesis-Halo |

## Limitaciones y advertencias

- La model card no reporta benchmarks, numero de tokens de entrenamiento ni composicion del dataset, por lo que el rendimiento real frente a modelos comparables no puede verificarse con datos publicados.
- Riesgo de alucinacion habitual en modelos generativos de este tamano; sin datos de evaluacion disponibles.
- La cobertura de idiomas solo se garantiza de forma explicita para ingles y japones; otros idiomas estan solo sugeridos por la etiqueta "multilingual".
- La longitud de contexto exacta no se especifica, aunque la etiqueta indique "long-context".
- El shard 4 del codificador visual se ha excluido de esta publicacion: si el modelo base tenia capacidades multimodales, este GGUF no las incluye.
- Licencia dual: la conversion y las anadiduras estan bajo MITNC-1.0, mientras que los pesos base originales quedan bajo Apache-2.0 y, segun la model card, un `USAGE_POLICY.md`. Es necesario revisar ambos documentos antes de uso comercial.
- El uso de la capa Noesis-Halo v2 y del codificador `noesis_halo.safetensors` requiere el runtime `llama.cpp-noesis` o una implementacion compatible; llama.cpp estandar puede no interpretar los metadatos `noesis_halo.*`.
- El autor es un usuario individual (Altena Works) y el modelo base se atribuye a `meta-models`; conviene verificar la procedencia del modelo upstream antes de desplegarlo en produccion.
- El repo pesa 33,1 GB en total pese a que el archivo Q4_K principal son 14,61 GiB; probablemente por artefactos adicionales o versiones previas (no detallado).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF
- Modelo padre (Safetensors): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2
- Modelo base upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio oficial Noesis-Halo: https://github.com/Altena-Works/Noesis-Halo
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Publicacion GGUF previa (v1): https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-GGUF
- Licencia MITNC-1.0: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/LICENSE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/LICENSE-APACHE-2.0
- Politica de uso upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/USAGE_POLICY.md
- Manifiesto de verificacion Q4_K: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF/blob/main/gguf_q4_k_verification.json
