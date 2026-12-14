# Gabt123/ThinkingCap-Qwen4-35B-A3B-IQ4_XS-Ninfer-V3-3090

## Resumen

ThinkingCap-Qwen4-35B-A3B (IQ4_XS) — NInfer-3090 es un artefacto `.ninfer` v3 que empaqueta una cuantización IQ4_XS de ThinkingCap-Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE (mezcla de expertos) derivado de Qwen4-35B-A3B y afinado por bottlecapai. La conversión a este contenedor la ha realizado la comunidad (Gabt123) para el motor de inferencia NInfer-3090, orientado a GPUs con compute capability sm_70/sm_80/sm_86/sm_89 (Ampere y adyacentes, como la RTX 3090). No es una recuantización: los bancos de expertos enrutados provienen directamente del GGUF original y solo cambia el formato de contenedor.

El modelo combina texto, un cabezal de predicción multi-token (MTP) y una torre de visión, lo que lo habilita para tareas image-text-to-text. Su rasgo distintivo es la reducción de tokens de razonamiento ("thinking-reduced") respecto al modelo base, lo que lo hace más eficiente en coste de generación. Está etiquetado como MoE y con 35B parámetros totales y 3B activos por token, lo que permite ejecutarlo en hardware de consumo con cuantización agresiva.

Su relevancia radica en que ofrece una vía práctica de servir un modelo multimodal MoE de 35B en una única GPU de 24 GB (RTX 3090) mediante el motor NInfer, con licencia Apache-2.0 y soporte para inglés y chino. No obstante, el autor advierte que la verificación se realizó solo en una GPU Blackwell con compilación JIT del PTX, sin mediciones en hardware sm_86 real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención, GDN (gated delta network), expertos compartidos, cabezal MTP y torre de visión ViT (Qwen3.5-VL) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo, "A3B") |
| Longitud de contexto | 4096 tokens en la configuración de ejemplo (no se midió contexto largo más allá de 4K) |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados: IQ4_XS gate/up y Q4_K down), Q8_0, Q5_K, Q6_K, BF16, FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (contenedor propietario del motor NInfer) + volumen `.ngram` separado; origen GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal. Los expertos enrutados se almacenan como bloques enteros de 4 bits GGML (`ggml_rec_iq4_xs_q4_k` para 40 objetos y `ggml_rec_q5_k_q5_k` para 1), decodificados mediante las rutas `dp4a` de Ampere. El resto de componentes —atención, GDN, expertos compartidos y el drafter MTP— se guardan en `ggml_q8_0` (190 objetos), `ggml_q5_k` (61) y `ggml_q6_k` (1). La torre de visión y el merger están en BF16 (335 objetos), y las normas, routers, hyper-connections y conv taps en BF16/FP32. El artefacto contiene 1198 objetos en total.

El modelo base es un finetune de bottlecapai sobre Qwen4-35B-A3B, con la característica de reducir tokens de razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La conversión a `.ninfer` se realizó en CPU en 48,4 segundos usando la receta `qwen4_exp_gguf`, con el proyector de visión tomado del conjunto Swift Qwen4 GGUF (BF16, 902.822.048 bytes). El artefacto incluye un volumen n-gram PLE separado que debe mantenerse junto al fichero principal.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento reducido (thinking-reduced), orientado a minimizar tokens de razonamiento.
- Procesamiento de imágenes y texto (pipeline image-text-to-text) mediante torre de visión ViT Qwen3.5-VL.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Arquitectura MoE con 3B parámetros activos, lo que reduce el coste computacional por token.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- Capacidad de lectura de imágenes verificada de forma básica: una imagen con los dígitos "4 2 7 1" produjo la salida "4271".

## Casos de uso

- Inferencia multimodal en GPU de consumo: ejecutar un modelo de 35B con visión en una RTX 3090 (24 GB) mediante NInfer, usando cuantización IQ4_XS y el volumen n-gram para reducir huella de memoria.
- Asistente de lectura de documentos con imágenes: el modelo puede procesar capturas o escaneos y extraer texto o responder preguntas sobre ellos, aprovechando la torre de visión ViT y el contexto de 4096 tokens.
- Generación de texto en inglés y chino: útil para aplicaciones bilingües donde se requiera un modelo MoE eficiente con 3B parámetros activos y bajo coste por token.
- Prototipado de sistemas de razonamiento eficiente: el modo thinking-reduced permite experimentar con modelos que reducen tokens de razonamiento, adecuado para entornos donde el coste de generación es crítico.
- Despliegue en servidor local con NInfer: el artefacto está pensado para `ninfer-serve` con opciones de KV en int8 y caché de contexto ajustada, útil para entornos de laboratorio o investigación con RAM limitada (64 GB o configuración reducida).
- Evaluación comparativa de cuantizaciones: sirve como referencia para comparar IQ4_XS frente a otras cuantizaciones (IQ3, NVFP4) del mismo modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se midieron perplejidad, divergencia KL, contexto largo más allá de 4K ni serving por lotes. La única verificación funcional reportada es la lectura de una imagen con los dígitos "4 2 7 1" que produjo "4271", con un calentamiento de la torre de visión de 3,5 segundos en un host de 29,6 GiB.

## Requisitos de hardware

- VRAM estimada: el artefacto principal ocupa 21,8 GB y el volumen `.ngram` 11,7 GB; el conjunto de expertos (16,2 GiB) se fija en memoria host, por lo que se requiere RAM adicional. En un host de 29,6 GiB con configuración por defecto el arranque falla por 0,9 GiB; con `--host-context-mib 0` y `--ram-headroom-mib 256` arranca.
- GPU recomendadas: el artefacto está compilado para sm_86 (RTX 3090) y arquitecturas sm_70/sm_80/sm_89; la verificación se hizo en una NVIDIA RTX PRO 4500 Blackwell (sm_120, 32 GB) con compilación JIT del PTX.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) según el diseño del artefacto, aunque no se han medido velocidad ni comportamiento de memoria en esa tarjeta.
- Opciones de despliegue: motor NInfer-3090 (`ninfer-serve`), revisión `76f53100f`; requiere `ulimit -l unlimited` o `--ulimit memlock=-1` en Docker para fijar memoria host.
- Latencia y throughput: no disponibles; no se midieron en hardware sm_86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B IQ4_XS (NInfer-3090) | 35B totales / 3B activos | 4096 (config. ejemplo) | Apache-2.0 | `.ninfer` v3 | Hugging Face (Gabt123) |
| ThinkingCap-Qwen4-35B-A3B-GGUF (bottlecapai) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Hugging Face (bottlecapai) |
| ThinkingCap-Qwen4-35B-A3B-NVFP4 (NInfer-V3) | 35B totales / 3B activos | no disponible | Apache-2.0 | `.ninfer` v3 (NVFP4) | Hugging Face (repo separado) |

El artefacto aquí descrito es una importación del GGUF de bottlecapai, no una recuantización; la variante NVFP4 es un formato distinto para Blackwell (sm_120a) y no debe confundirse con esta build de enteros de 4 bits para Ampere.

## Limitaciones y advertencias

- El autor advierte que el artefacto se ofrece "tal cual", sin garantía, y que debe validarse en la propia tarjeta antes de confiar en él.
- No se ha medido corrección a nivel SASS ni velocidad, memoria o planificación en hardware sm_86/sm_89 real; solo se verificó en una GPU Blackwell con JIT.
- No se midieron perplejidad, divergencia KL, contexto largo más allá de 4K ni serving por lotes.
- En hosts de 29,6 GiB con configuración por defecto el motor rechaza el arranque por falta de RAM; es necesario ajustar `--host-context-mib 0` y `--ram-headroom-mib 256`.
- El volumen `.ngram` debe mantenerse junto al artefacto principal; `--ngram-volume` no está permitido para este modelo.
- Idiomas limitados a inglés y chino; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Riesgo de alucinación no evaluado; no hay datos de sesgos.
- Licencia Apache-2.0 heredada del modelo base, con las obligaciones habituales de atribución.
