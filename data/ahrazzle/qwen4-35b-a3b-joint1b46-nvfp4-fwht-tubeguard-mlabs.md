# ahrazzle/Qwen4-35B-A3B-Joint1b46-NVFP4-FWHT-TubeGuard-mlabs

## Resumen

Qwen4-35B-A3B-Joint1b46-NVFP4-FWHT-TubeGuard-mlabs es una copia comprimida a 5,5625 bits por peso del modelo Qwen4-35B-A3B de Qwen, un modelo de mezcla de expertos (MoE) multimodal capaz de procesar texto e imágenes y generar respuestas. Lo publica el usuario ahrazzle bajo el paraguas de moissanite-labs, con licencia Apache 2.0 y pensado para ejecutar el modelo base en una GPU de estación de trabajo con al menos 32 GiB de VRAM.

La innovación del release es el esquema de cuantización denominado Joint1b, que aplica a cada bloque de 16 pesos de los expertos enrutados una elección entre dos encodings NVFP4 (forma cruda de 4/6 bits y una versión rotada mediante transformada rápida de Walsh-Hadamard con media centrada), guardando el ganador en una máscara de 1 bit. El resultado: el backbone en GPU pasa de 66,094 GiB en BF16 a 26,954 GiB (2,45× menor), manteniendo routers, embeddings, codificador visual y capas de atención en BF16 sin tocar.

Se acompaña de TubeGuard, un monitor en tiempo de inferencia que señala los tokens con margen estrecho entre las dos predicciones top, alcanzando un AUROC de 0,9423. Es relevante ahora porque demuestra que es viable comprimir un MoE multimodal de este tamaño sin pérdida severa de calidad (perplejidad WikiText-2 de 9,3132 frente a 9,2252 del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con atención Gated DeltaNet + QSA, 40 capas, 256 expertos por capa |
| Parametros totales | 35B (segun el nombre del modelo base; 32.212.254.720 parametros en las 10.240 proyecciones MoE enrutadas) |
| Parametros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 Joint1b x 4/6 (5,5625 bpw, bloques de 16 pesos); routers, atencion, codificador visual, embeddings y LM head en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards, maximo 4,5 GB por shard) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal con 40 capas, 256 expertos por capa y proyecciones Gated DeltaNet y QSA en la atención. Este release no retrena el modelo: parte de los pesos originales en BF16 y cuantiza únicamente las 10.240 proyecciones de expertos enrutados (32.212.254.720 parámetros), manteniendo en BF16 bit a bit los 40 routers (`mlp.gate.weight`, 41,943 MB), los bloques `shared_expert`, la atención, el codificador visual, las normas, los embeddings (incluida una tabla PLE de n-gramas cifrados de 40,960 GB en BF16, dividida en 10 shards y sujeta en CPU) y la LM head.

La técnica de compresión Joint1b evalúa cada microbloque de 16 pesos con dos codificaciones: una rama NVFP4 adaptativa cruda de 4/6 bits y una rama FWHT-16 ortonormal con media centrada, guardando la elección en una máscara empaquetada de 1 bit. Además, cada experto recibe su propia escala global calculada a partir de su valor máximo, de modo que expertos con rangos dispares no comparten escala. Este diseño consigue un SQNR de 22,2630 dB y un 88,75% de coincidencia top-1 frente al modelo sin cuantizar, con una tasa de cambio de router del 47,50% sobre las 40 capas (inferior a ambas ablaciones de 4 bits en 39 de 39 capas). El monitor TubeGuard compara el margen entre los dos logits más altos y marca los pasos inciertos (`tau_cal = 0,50`).

## Capacidades

- Generación de texto y razonamiento en inglés.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`).
- Procesamiento multimodal: lectura de texto en imágenes (OCR) y descripción visual, aunque el autor indica que los benchmarks de visión y OCR quedan para un seguimiento posterior.
- Decodificación con mezcla de expertos enrutada: solo se activan unos pocos sub-expertos por token.
- Monitor de incertidumbre TubeGuard: señal en tiempo de inferencia sobre tokens con margen top-2 estrecho, para que el llamante decida ralentizar o pedir más cómputo.
- Carga mediante `transformers` con `trust_remote_code=True` o mediante el cargador PyTorch sin dependencias incluido.
- Compatible con kernels CUDA fusionados publicados aparte para GPU Blackwell.
- Tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local de un MoE multimodal en estación de trabajo: con 26,954 GiB de VRAM residente en GPU y unos 40,96 GB de memoria host para la tabla PLE, se puede servir el modelo en una sola GPU de 32 GiB sin clústeres.
- Investigación en cuantización de baja precisión: el release documenta ficheros, máscaras de bits y métricas (SQNR, perplejidad, tasa de cambio de router), empleables como referencia reproducible para evaluar formatos NVFP4 o FWHT.
- Codificación asistida con validación de incertidumbre: el monitor TubeGuard marca los tokens con margen bajo, de modo que un pipeline puede escalar cómputo o pedir revisión humana en puntos delicados de generación.
- Procesado multimodal de documentos: el modelo hereda del base la lectura de imagen y texto, útil para extracción de información en flujos de trabajo con capturas y escaneos, siempre que se valide por separado la calidad OCR tras cuantizar.
- Generación de respuestas de bajo coste en entornos de laboratorio: la reducción de 2,45× en el backbone en GPU baja los requisitos de hardware frente a la versión BF16 de 66,094 GiB.
- Evaluación comparativa de calidad de cuantización: la diferencia de perplejidad WikiText-2 (9,3132 frente a 9,2252) y la coincidencia top-1 del 88,75% permiten calibrar en qué tareas el impacto es aceptable.
- Inferencia con kernels CUDA fusionados en Blackwell: la publicación separada de los kernels permite medir latencia y desplegar en hardware de última generación.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia (BF16 original) |
|---|---|---|
| Perplejidad WikiText-2 | 9,3132 | 9,2252 |
| SQNR | 22,2630 dB | no aplica |
| Coincidencia top-1 | 88,75% | no aplica |
| Cambios de router (40 capas) | 47,50% | no aplica |
| AUROC TubeGuard | 0,9423 [0,9349, 0,9497] | no aplica |
| VRAM en GPU (backbone residente) | 26,954 GiB | 66,094 GiB |
| Tamaño en GPU | 28,942 GB (2,45× menor) | 70,968 GB |
| Carga en frio | 23,07 s en H200 | no disponible |

El autor señala comparable mejoras del monitor: +34,22 pp de supervivencia emparejada y +40,47 pp fuera de muestra a 64 tokens.

## Requisitos de hardware

- VRAM estimada: 26,954 GiB residentes en GPU para el backbone cuantizado (según el autor); el modelo recomienda al menos 32 GiB de VRAM y 48 GB de memoria host.
- Memoria host: aproximadamente 40,96 GB para la tabla PLE en BF16 sujeta en CPU.
- GPU recomendadas: H200 (medición de carga en frío de 23,07 s); kernels CUDA fusionados publicados aparte para Blackwell.
- ¿Cabe en GPU de consumo? No con los datos disponibles: el requisito mínimo declarado supera los 32 GiB, por encima de GPU de consumo habituales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` o el cargador PyTorch sin dependencias incluido; vLLM, llama.cpp, Ollama o TGI no están mencionados en la documentación disponible.
- Latencia y throughput no disponibles (solo se reporta la carga en frío en H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | WT2 PPL 9,2252; 66,094 GiB VRAM | Apache 2.0 | Hugging Face |
| ahrazzle/Qwen4-35B-A3B-OnlineFWHT-PCWSC-DRQ-4bit-mlabs (v3) | 35B totales, 3B activos | no disponible | WT2 PPL 9,7502; 23,532 GiB VRAM | no disponible | Hugging Face |
| ahrazzle/Qwen4-35B-A3B-Joint1b46-NVFP4-FWHT-TubeGuard-mlabs (este) | 35B totales, 3B activos | no disponible | WT2 PPL 9,3132; 26,954 GiB VRAM | Apache 2.0 | Hugging Face |

Los releases anteriores de moissanite-labs (v1 `SLQW4PLE-8GB-B2-Pro`, v2 `SLQW-v5-8GB-B2-Pro`) apuntaban a un objetivo de 8 GiB en GPU de consumo, pero no están detallados en la ficha.

## Limitaciones y advertencias

- Perplejidad ligeramente peor que el original (9,3132 frente a 9,2252), con 88,75% de coincidencia top-1: no es una copia sin pérdida.
- Tasa de cambio de router del 47,50%: casi la mitad de las decisiones de enrutamiento difieren de las del modelo BF16.
- Los benchmarks de visión y OCR no se han medido en este release, según indica el autor.
- El modelo base está declarado solo en inglés (`en`), sin cobertura multilingüe anunciada.
- La cuantización se limita a las proyecciones MoE enrutadas; routers, atención, codificador visual y tabla PLE permanecen en BF16, por lo que no hay compresión en esas partes.
- Requisito de memoria host de unos 40,96 GB por la tabla PLE: equipos con poca RAM pueden no cargar el modelo.
- TubeGuard es una señal de incertidumbre, no una corrección: no mejora la salida por sí mismo.
- Licencia Apache 2.0, uso comercial permitido según la licencia; conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Requiere `trust_remote_code=True` al cargar con transformers, lo que implica confiar en código del repositorio remoto.
- Alcance del recuento de parámetros no verificado según la información de Hugging Face; las cifras de tamaño se toman del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-Joint1b46-NVFP4-FWHT-TubeGuard-mlabs
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- arXiv referenciado en tags: https://arxiv.org/abs/2512.02010
- Release v3 relacionado: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-OnlineFWHT-PCWSC-DRQ-4bit-mlabs
- Release v1 relacionado: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW4PLE-8GB-B2-Pro-mlabs
- Release v2 relacionado: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW-v5-8GB-B2-Pro-mlabs
