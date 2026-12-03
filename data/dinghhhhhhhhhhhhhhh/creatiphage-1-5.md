# dinghhhhhhhhhhhhhhh/CreatiPhage-1.5

## Resumen

CreatiPhage-1.5 es un modelo de lenguaje de ADN autorregresivo de 140.271.798 parametros, desarrollado por Hao Ding, Nannan Wu y Tianyi Qiu, especializado en la comprension y generacion de genomas de bacteriofagos. Se trata de la version mejorada de CreatiPhage-1, entrenada sobre 787.316 registros que abarcan 33.06 Gbp, y resuelve la tarea de modelado de secuencias genomicas mediante prediccion del siguiente nucleotido sobre un vocabulario restringido a ACGT mas tokens especiales.

El modelo emplea un backbone transformer de 13 capas con anchura oculta de 768, 12 cabezas de consulta y 2 cabezas clave/valor (atencion GQA), combinando atencion causal local de 4.096 tokens con capas globales en los indices 0, 4, 8 y 12. Incorpora componentes poco habituales como memoria de k-mers Engram, residuales de atencion por bloques, normalizacion QK, RoPE y SwiGLU. Su ventana de contexto alcanza los 131.072 tokens, lo que permite procesar genomas de fagos completos en una sola pasada.

La relevancia actual del modelo radica en su rendimiento frente a alternativas del dominio genomico: obtiene una perplejidad de validacion de 2,9944 y de test de 2,9753, inferior a CreatiPhage-1 (3,3677 y 3,3550) y a megaDNA (3,5590 y 3,5491), ademas de la mayor correlacion media de Spearman en cinco ensayos bacterianos. Se distribuye con licencia CC BY 4.0 y pesos en FP32, lo que facilita su inspeccion y reutilizacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con atencion local causal (4.096 tokens) y capas globales (0, 4, 8, 12); memoria de k-mers Engram, residuales de atencion por bloques, QK normalization, RoPE, SwiGLU |
| Parametros totales | 140.271.798 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (incluyendo tokens especiales) |
| Tipos de cuantizacion | no disponible; el autor recomienda mantener pesos en FP32 (BF16 autocast solo en CUDA para aceleracion, sin castear los pesos almacenados) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | CC BY 4.0 (pesos); codigo bajo Apache 2.0 |
| Formato de pesos | safetensors (FP32, 210 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de 13 capas con anchura oculta de 768, 12 cabezas de consulta y 2 cabezas clave/valor, lo que supone una relacion GQA de 6:1. La atencion combina ventanas causales locales de 4.096 tokens con capas de atencion global en los indices 0, 4, 8 y 12, patron que permite modelar dependencias de largo alcance en genomas de fagos sin coste cuadratico completo. La capa feed-forward final tiene anchura 1.920 en lugar de 3.776, decision de diseno que reduce parametros en la salida. Incorpora memoria de k-mers Engram, residuales de atencion por bloques, normalizacion QK, RoPE y activacion SwiGLU.

El entrenamiento utilizo 787.316 registros que suman 33.06 Gbp, con dos pasadas principales en orientaciones opuestas y segmentos de calidad media rellenando el espacio de ventana no utilizado. El checkpoint publicado corresponde al paso 32.440 de la receta final de preentrenamiento. Dispone de dos cabezas de lectura: una cabeza de siguiente token con pesos atados (la principal, usada para verosimilitudes y generacion) y una cabeza auxiliar de 64 clases para los tres siguientes nucleotidos, retenida por haber formado parte del entrenamiento aunque no es necesaria para inferencia. La tokenizacion usa `BOS/PAD=0`, `A=1`, `T=2`, `C=3`, `G=4`, `EOS=5`, `FRAGMENT=6`, y solo acepta entrada de secuencia ACGT.

## Capacidades

- Prediccion del siguiente nucleotido sobre secuencias de ADN con vocabulario restringido a ACGT y tokens especiales.
- Generacion autorregresiva de secuencias de ADN a partir de un primer (primer) y una longitud objetivo, deteniendose en el primer token EOS.
- Modelado de genomas completos de bacteriofagos gracias a una ventana de contexto de 131.072 tokens.
- Calculo de verosimilitudes y perplejidad sobre secuencias de ADN, util para evaluacion y filtrado.
- Prediccion auxiliar de los tres siguientes nucleotidos mediante cabeza de 64 clases (solo si se invoca explicitamente).
- Evaluacion de efectos funcionales: el informe reporta correlaciones de Spearman en cinco ensayos bacterianos y AUROC para perturbaciones de codificacion, inicio y parada en 62 genes del fago lambda.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision, audio) en el sentido de los LLM de lenguaje natural.
- No soporta lenguaje natural multilingue; su dominio es exclusivamente genomico.

## Casos de uso

- Anotacion de genomas de bacteriofagos: el modelo puede puntuar verosimilitudes por posicion para identificar regiones codificantes o limites de genes, apoyandose en su contexto de 131.072 tokens para cubrir genomas completos en una sola pasada.
- Diseno de bibliotecas de fagos sinteticos: la generacion condicionada por un primer permite muestrear secuencias candidatas que luego se filtran por perplejidad y se validan in silico antes de cualquier sintesis.
- Priorizacion de variantes en ensayos bacterianos: las correlaciones de Spearman reportadas en cinco ensayos sugieren su uso como predictor de efecto funcional para clasificar mutaciones antes de experimentos de laboratorio.
- Filtrado de calidad en pipelines de secuenciacion metagenomica: la perplejidad por secuencia sirve como criterio para descartar lecturas anomalas o contaminantes en flujos con fagos.
- Investigacion en virologia computacional: analisis de regiones regulatorias y motivos de union mediante mapas de atencion y memoria de k-mers Engram.
- Generacion de candidatos para terapia fagica: produccion de secuencias con caracteristicas deseadas (por ejemplo, lisis especifica) que se evaluan computacionalmente antes de ensayos in vitro.
- Benchmarking de modelos genomicos: referencia publica con pesos FP32 y perplejidades reportadas para comparar nuevos modelos de ADN en las mismas particiones congeladas.

## Benchmarks y rendimiento

| Modelo | Perplejidad validacion (3.000 genomas) | Perplejidad test (7.500 genomas) |
|---|---:|---:|
| CreatiPhage-1.5 | 2,9944 | 2,9753 |
| CreatiPhage-1 | 3,3677 | 3,3550 |
| megaDNA | 3,5590 | 3,5491 |

CreatiPhage-1.5 obtuvo la menor perplejidad en ambas particiones y la mayor correlacion media de Spearman en los cinco ensayos bacterianos, con barras de error de una desviacion tipica sobre cinco folds. En un panel separado de 62 genes del fago lambda, CreatiPhage-1 supero a CreatiPhage-1.5 en AUROC para perturbaciones de codificacion, inicio y parada (segun el informe tecnico, Tabla 1). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje natural, dado que el modelo no opera en ese dominio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,56 GB solo para pesos (140,27 M parametros x 4 bytes), mas activaciones y cache KV; con contexto de 131.072 tokens la cache KV puede dominar el consumo y requerir decenas de GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB para contextos cortos en FP32; para contextos largos se recomienda A100 (40/80 GB) o H100 por la cache KV.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares para secuencias cortas o moderadas; el autor ejecuta el ejemplo de inicio rapido en CPU.
- Opciones de despliegue: el loader propio `creatiphage` (sin necesidad de `trust_remote_code` ni Transformers); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona BF16 autocast en CUDA como aceleracion sin castear los pesos almacenados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad test | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CreatiPhage-1.5 | 140,27 M | 131.072 | 2,9753 | CC BY 4.0 | Hugging Face |
| CreatiPhage-1 | no disponible | no disponible | 3,3550 | no disponible | Hugging Face |
| megaDNA | no disponible | no disponible | 3,5491 | no disponible | Hugging Face |

CreatiPhage-1.5 supera a CreatiPhage-1 y megaDNA en perplejidad de test sobre las mismas particiones congeladas, y en CreatiPhage-1 se observa mejor AUROC en perturbaciones sobre 62 genes del fago lambda. Los datos de parametros, contexto y licencia de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en genomas de bacteriofagos (787.316 registros, 33.06 Gbp), por lo que el rendimiento fuera de ese dominio (genomas eucariotas, bacterianos o virales no fagicos) no esta caracterizado.
- Riesgo de alucinacion: las secuencias generadas son resultados computacionales; el autor advierte explicitamente que no demuestran actividad biologica ni seguridad experimental.
- Limitaciones de contexto: la ventana de 131.072 tokens es amplia pero finita; genomas mayores requieren fragmentacion con el token FRAGMENT, lo que puede degradar la coherencia.
- Restricciones de licencia: CC BY 4.0 exige atribucion; el codigo se distribuye aparte bajo Apache 2.0, por lo que conviene revisar ambas licencias en uso comercial.
- Solo acepta entrada ACGT; no procesa lenguaje natural ni secuencias con caracteres ambiguos (N, IUPAC).
- Mantener pesos en FP32 segun recomendacion del autor; el casteo a BF16 de los pesos almacenados no esta soportado.
- La cabeza auxiliar de tres bases se conserva pero no es necesaria para inferencia; su uso requiere invocacion explicita.
- No se documentan evaluaciones de seguridad biologica ni protocolos de bioseguridad para las secuencias generadas.

## Enlaces

- Hugging Face: https://huggingface.co/dinghhhhhhhhhhhhhhh/CreatiPhage-1.5
- Codigo: https://github.com/dhnihaoya/CreatiPhage-1.5
- Informe tecnico (PDF): https://github.com/dhnihaoya/CreatiPhage-1.5/blob/main/paper/CreatiPhage-1.5.pdf
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Cita: Ding, Hao; Wu, Nannan; Qiu, Tianyi (2026). CreatiPhage-1.5: An improved DNA language model for bacteriophages. Technical report.
