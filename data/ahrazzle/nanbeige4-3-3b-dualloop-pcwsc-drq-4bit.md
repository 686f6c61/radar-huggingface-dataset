# ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit

## Resumen

Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit es una copia cuantizada a 4 bits del modelo Nanbeige/Nanbeige4.3-3B, publicada por ahrazzle (Moissanite Labs / Foundation-0). El modelo base es un transformer "looped" (recurrente con pesos compartidos) que ejecuta las mismas 22 capas fisicas dos veces por pasada, comportandose como 44 capas efectivas, con un vocabulario de 166.144 tokens.

El checkpoint aplica cuantizacion post-entrenamiento (PTQ) sobre las 154 matrices lineales del decodificador, empaquetadas a 4,125 bits por peso (int4 simetrico en grupos de 128) mientras embeddings, cabeza de salida y normalizaciones permanecen en 16 bits. La innovacion tecnica principal es el metodo PC-WSC con Hessianos duales conjuntos (promediando la covarianza de las dos pasadas del bucle), amortiguamiento Wishart y refinamiento DRQ, acompanado de un kernel Triton fusionado para decodificacion en CUDA.

Es relevante para quienes necesitan ejecutar un modelo de ~4B parametros unicos en GPU de consumo (3,44 GiB residentes frente a 7,83 GiB en 16 bits) y para investigacion sobre cuantizacion de transformers recurrentes. Se trata de una iteracion de investigacion preservada por reproducibilidad, no de un lanzamiento insignia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (22 capas fisicas ejecutadas 2 veces, 44 capas efectivas) |
| Parametros totales | 2.619.964.416 (metadatos Hub); 4,17B unicos segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simetrico en grupos de 128 (4,125 bpw) en 154 matrices lineales; embeddings, cabeza y normas en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 3,7 GB; checkpoint de 3,6655 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer con pesos compartidos entre iteraciones del bucle: las 22 capas fisicas se ejecutan dos veces por forward pass (`num_loops = 2`), dando 44 capas efectivas con 88 sitios unicos de capa/proyeccion. El vocabulario es de 166.144 tokens. La model card indica 4,17B parametros unicos, de los cuales 3,15B (3.148.873.728 pesos) estan en las 154 matrices cuantizadas.

La cuantizacion es puramente post-entrenamiento, sin QAT, sin destilacion y sin capas de respaldo en 8 bits. El metodo combina: (1) Hessianos duales conjuntos, promediando las covarianzas de entrada de la primera y la segunda pasada del bucle (la covarianza de Loop-2 se desplaza 2,27x en distancia de Frobenius respecto a Loop-1, con 87/88 sitios por encima del nulo); (2) amortiguamiento Wishart (`H_joint = 0,5·(H1 + H2) + 0,15·h̄·I`) para evitar divisiones por valores cercanos a cero; (3) refinamiento DRQ, que prueba inversiones de valores individuales y pares que suman cero, aceptando solo si reduce el error medio y el peor caso sin aumentar el error de calibracion. El proceso completo se ejecuto en 6,3 minutos sobre una L4. Se incluye un kernel Triton fusionado que multiplica directamente los nibbles int4 sin desempaquetar a 16 bits.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento multi-paso limitado por la arquitectura recurrente de doble pasada.
- Carga mediante `transformers` con `trust_remote_code=True` (requiere codigo personalizado).
- Aceleracion de decodificacion en CUDA con el kernel Triton incluido (single-batch).
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.
- Soporte multilingue: solo ingles.

## Casos de uso

- Investigacion en cuantizacion de transformers recurrentes: el checkpoint permite reproducir los experimentos de PC-WSC y DRQ sobre un modelo looped real, comparando perplejidad y acuerdo de tokens frente al original en 16 bits.
- Inferencia en GPU de consumo: con 3,44 GiB residentes y 3,69 GiB de pico, cabe en tarjetas de 8 GB (RTX 3060/4060) y deja margen para el contexto y el runtime.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede usarse para generar respuestas en demos y pruebas de concepto donde el presupuesto de VRAM es limitado.
- Evaluacion de kernels Triton para decodificacion cuantizada: el kernel fusionado (13,64 tok/s en L4 frente a 1,17 tok/s en PyTorch eager) sirve como referencia para medir el impacto de kernels personalizados en modelos int4.
- Benchmarking de degradacion por cuantizacion: la diferencia de perplejidad en WikiText-2 (+0,258%) y el acuerdo top-1 del 81,81% permiten calibrar umbrales de calidad aceptables en pipelines PTQ.
- Reproducibilidad de investigacion: al ser un checkpoint preservado para reproducibilidad, es adecuado como punto de partida fijo en estudios comparativos de metodos de cuantizacion.

## Benchmarks y rendimiento

| Metrica | 4-bit (este modelo) | 16-bit (original) |
|---|---|---|
| Perplejidad WikiText-2 | 31,8153 | 31,7334 (+0,258%) |
| Suite de 16 prompts (exact match) | 9/16 | 9/16 |
| Divergencia KL | 0,1931 | — |
| Acuerdo top-1 | 81,81% | — |
| Tamano del checkpoint | 3,6655 GB | 8,34 GB |
| Memoria GPU residente | 3,442 GiB | 7,832 GiB |
| Memoria GPU pico | 3,686 GiB | — |
| Velocidad de decodificacion (L4) | 13,64 tok/s (Triton) / 1,17 tok/s (PyTorch eager) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,44 GiB residentes y 3,69 GiB de pico con el checkpoint int4; el original en 16 bits requiere 7,83 GiB.
- GPU recomendadas: NVIDIA L4 (medida de referencia, 13,64 tok/s con kernel Triton); cualquier GPU CUDA con al menos 4-6 GB libres para el modelo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060, RTX 4060, RTX 4070); en 6 GB con margen ajustado para contexto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el kernel Triton incluido para CUDA. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,64 tok/s en decodificacion single-batch sobre L4 con Triton; 1,17 tok/s en PyTorch eager (11,66x mas lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit | 2,62B (Hub) / 4,17B unicos | no disponible | safetensors int4 | Apache 2.0 | 3,67 GB, 13,64 tok/s en L4 |
| Nanbeige/Nanbeige4.3-3B (base 16-bit) | 4,17B unicos | no disponible | safetensors 16-bit | Apache 2.0 | 8,34 GB, 7,83 GiB VRAM |
| Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs | no disponible | no disponible | no disponible | Apache 2.0 | Variante enlazada en la model card |

No se dispone de datos de benchmarks ni de especificaciones de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no evaluado en la informacion disponible; no se han publicado benchmarks de razonamiento o fidelidad.
- La cuantizacion introduce una perdida medible: +0,258% de perplejidad en WikiText-2 y 81,81% de acuerdo top-1, con divergencia KL de 0,1931.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; revisar el codigo antes de desplegar en produccion.
- Es una iteracion de investigacion preservada por reproducibilidad, explicitamente no un lanzamiento insignia; el autor advierte de que no debe usarse como referencia completa de razonamiento.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- El rendimiento en PyTorch eager es muy bajo (1,17 tok/s en L4); el uso practico depende del kernel Triton en CUDA.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit
- Variante mlabs: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit-mlabs/blob/main/LICENSE
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Paper DMO (arXiv:2612.14712): https://arxiv.org/abs/2612.14712
- Paper DRQ (arXiv:2610.11226): https://arxiv.org/abs/2610.11226
