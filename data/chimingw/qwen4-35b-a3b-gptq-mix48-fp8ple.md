# chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE

## Resumen

Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE es una cuantizacion no oficial del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chimingw. Se trata de un artefacto de pesos comprimidos que combina GPTQ INT4 calibrado con INT8 por canal en las capas de expertos mas sensibles, junto con la tabla de embeddings PLE en FP8 E4M3 oficial de Qwen. El objetivo es claro: hacer viable un modelo MoE de aproximadamente 35 000 millones de parametros totales y unos 3000 millones activos por token en dos GPU de consumo de 24 GB (RTX 3090) mediante tensor parallelism en vLLM.

La arquitectura subyacente es `Qwen4MoeForConditionalGeneration`, con 40 capas, 256 expertos enrutados de los cuales 8 estan activos mas un experto compartido, atencion hibrida lineal/completa y una capa MTP (multi-token prediction). El contexto nativo alcanza 1 048 576 tokens, y el autor verifica ventanas efectivas de hasta 950 272 tokens en la configuracion de 2x3090. El modelo conserva la torre de vision en BF16, por lo que mantiene capacidad image-text-to-text.

La relevancia de esta ficha radica en que demuestra una receta de cuantizacion mixta orientada a hardware Ampere consumer, un segmento habitualmente excluido de los despliegues de modelos frontier. El autor documenta verificacion de integridad tensor a tensor (95 849 tensores, cero discrepancias SHA-256) y metricas de fidelidad frente a referencias INT8, lo que aporta trazabilidad poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, 40 capas, atencion hibrida lineal/completa, 1 capa MTP) |
| Parametros totales | 45 146 319 507 (segun safetensors; el autor declara ~35B en el modelo base mas ~20,5B de tabla PLE n-gram) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1 048 576 tokens nativos; 873 216 tokens verificados con vision y DFlash2 (MAXSEQS=8) o 950 272 tokens (MAXSEQS=2) en 2x RTX 3090 |
| Tipos de cuantizacion | GPTQ INT4 (group_size=32, simetrico) en 29 capas de expertos + MTP; INT8 por canal con recorte MSE en 11 capas de expertos; BF16 en pesos no experto; FP8 E4M3 en tabla PLE; ~5,47 bits efectivos por experto |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (pack-quantized), 52 archivos de checkpoint |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina atencion lineal y atencion completa (hibrida), 256 expertos enrutados con 8 activos por token mas un experto compartido, y una capa de multi-token prediction. Incluye ademas un encoder de vision que se preserva integro en BF16 en esta cuantizacion. La tabla PLE (n-gram embeddings) del modelo original, de aproximadamente 20 500 millones de parametros, se sustituye por la version oficial FP8 E4M3 de Qwen, byte a byte identica a la release upstream, y se descarga a RAM de host o disco.

Esta publicacion no entrena ni ajusta el modelo: solo cuantiza los pesos de los expertos enrutados y sustituye la tabla PLE. La receta MIX48 asigna INT8 por canal con recorte MSE a las 11 capas de expertos mas sensibles (15, 16, 23, 24, 27, 28, 31, 32, 35, 36 y 39) y GPTQ INT4 calibrado a las 29 restantes mas la capa MTP. Los pesos no experto (embeddings, lm_head, atencion, expertos compartidos, routers, hyper-connections y vision) permanecen en BF16. El autor verifico los 95 849 tensores mediante SHA-256 contra sus builds de origen, con cero discrepancias.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) con la torre de vision intacta en BF16.
- Razonamiento multi-paso con modo thinking, desactivable en inferencia (las pruebas de sanity check se ejecutan con thinking off).
- Generacion de codigo: el autor reporta 39/40 en HumanEval con la variante RTN W4A16 y 38/40 con RTN MIX48.
- Razonamiento matematico: 96/100 en GSM8K (n=100) en las variantes RTN documentadas.
- Contexto ultralargo: ventana nativa de 1 048 576 tokens, con configuraciones verificadas de hasta 950 272 tokens en 2x3090.
- Decodificacion especulativa DFlash2 y capa MTP para acelerar la generacion.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con vLLM mediante tensor parallelism TP=2 y KV cache en FP8.
- Tool calling y function calling: no documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: la ventana de hasta 950 272 tokens verificada en 2x3090 permite procesar manuales tecnicos, expedientes o informes con figuras intercaladas en una sola pasada, sin fragmentacion ni perdida de contexto entre secciones.
- Despliegue de un modelo multimodal en hardware de consumo: dos RTX 3090 con 24 GB cada una cargan los pesos en 13,51 GiB por GPU, lo que habilita prototipado e investigacion con un MoE de 35B en estaciones de trabajo sin GPU de datacenter.
- Asistencia sobre bases de codigo con contexto largo: la combinacion de HumanEval alto y ventana de un millon de tokens permite incluir repositorios completos o varios modulos como contexto para tareas de refactorizacion y revision.
- Procesamiento de documentacion tecnica bilingue ingles-chino: util para equipos que operan con proveedores o documentacion en ambos idiomas, con traduccion y resumen asistido dentro del mismo modelo.
- Investigacion en cuantizacion: el artefacto sirve como referencia reproducible para estudiar el impacto de recetas mixtas INT4/INT8 en calidad, con metricas NLL, acuerdo top-1 y KLD top-20 publicadas frente a alternativas RTN y GPTQ puras.
- Evaluacion de decodificacion especulativa: la integracion de DFlash2 y la capa MTP en el runtime de vLLM permite medir ganancias de throughput en configuraciones TP=2 sobre Ampere.
- Fine-tuning o experimentacion sobre el modelo base: al mantener pesos no experto en BF16 y licencia Apache 2.0, es posible adaptar cabezas o modulos de atencion sin descomprimir los expertos.

## Benchmarks y rendimiento

Fidelidad respecto a la referencia INT8ALL en el mismo motor (2x RTX 3090, TP=2, KV FP8, MTP=0), sobre 46 900 posiciones de token:

| Cuantizacion | NLL | Acuerdo top-1 | KLD top-20 |
|---|---:|---:|---:|
| RTN W4A16 | 0,492860 | 95,6631% | 0,052753 |
| RTN MIX48 | 0,485543 | 96,1514% | 0,042741 |
| GPTQ W4A16 | 0,485979 | 96,1684% | 0,041445 |
| GPTQ MIX48 (este repo) | 0,482598 | 96,4094% | 0,035196 |

Comparacion entre motores (referencia H200 TP=1 con KV BF16 frente a 2x3090 TP=2 con KV FP8):

| Candidato | NLL referencia BF16 | NLL candidato | Acuerdo top-1 | KLD top-20 |
|---|---:|---:|---:|---:|
| GPTQ W4A16 | 0,484006 | 0,485979 | 96,0277% | 0,045712 |
| GPTQ MIX48 | 0,484006 | 0,482598 | 96,2090% | 0,039841 |

Pruebas de tarea (thinking off, temperatura 0):

| Cuantizacion | GSM8K (n=100) | HumanEval (n=40) |
|---|---:|---:|
| RTN W4A16 | 96/100 | 39/40 |
| RTN MIX48 | 96/100 | 38/40 |

El autor no publica resultados de GSM8K ni HumanEval para la variante GPTQ MIX48 de este repositorio. No se han publicado resultados de benchmarks estandar (MMLU, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 13,51 GiB por GPU en la configuracion TP=2 sobre 2x RTX 3090, segun el autor. El repositorio ocupa 49,6 GB en total, de los cuales 19,07 GiB corresponden a la tabla PLE FP8 que se descarga a RAM de host o disco.
- GPU recomendadas: 2x RTX 3090 (24 GB, sm_86) como plataforma objetivo y probada; el autor indica compatibilidad con NVIDIA Ampere o superior con 2x 24 GB. No se documenta funcionamiento en una sola GPU.
- GPU de consumo: si, en dos RTX 3090. No cabe en una unica GPU consumer de 24 GB segun la receta publicada.
- RAM de host: 32 GB en la maquina de pruebas del autor.
- Despliegue: vLLM con tensor parallelism TP=2 mediante el runtime `lulakien/qwen4-35b-a3b-2x3090`; compatible con transformers a nivel de formato, pero el autor marca `inference: false` en el Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE (este) | ~35B totales / ~3B activos (+20,5B PLE) | 1 048 576 nativo; 950 272 verificado en 2x3090 | GPTQ INT4 + INT8 mixto, PLE FP8 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | 1 048 576 | BF16 (original) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE | ~35B totales / ~3B activos | no disponible | GPTQ INT4 + INT8 mixto, PLE FP8 | no disponible | Hugging Face |
| Cyber-Frost-35B-GPTQ-MIX48-FP8PLE | ~35B totales / ~3B activos | no disponible | GPTQ INT4 + INT8 mixto, PLE FP8 | no disponible | Hugging Face |

Las tres variantes de la familia comparten la misma receta de cuantizacion y se diferencian en el modelo base (normal, sin censura y Cyber-Frost). No se dispone de datos de benchmarks comparativos entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: el artefacto lo publica un tercero (chimingw) y no esta respaldado por Alibaba Qwen; el autor declara explicitamente que no realizo entrenamiento, fine-tuning ni modificaciones de alineacion.
- Perdida de fidelidad medible: incluso la mejor variante presenta un acuerdo top-1 del 96,41% frente a la referencia INT8ALL, lo que implica divergencias en la distribucion de salida respecto al modelo sin cuantizar.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano ni de otras lenguas.
- La tabla PLE FP8 requiere offload a RAM de host o disco, lo que anade latencia de acceso y dependencia de 32 GB de RAM en la configuracion probada.
- Video deshabilitado y no probado en el perfil por defecto para 3090; solo texto e imagen estan soportados de forma verificada.
- Requiere un runtime especifico (repositorio de GitHub de terceros) y vLLM con TP=2; no funciona en una sola GPU de 24 GB.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion; el autor no documenta evaluaciones de seguridad ni de sesgo.
- La licencia Apache 2.0 del artefacto permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en produccion.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion independiente de la receta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura: https://huggingface.co/chimingw/Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante Cyber-Frost: https://huggingface.co/chimingw/Cyber-Frost-35B-GPTQ-MIX48-FP8PLE
- Modelo base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Runtime vLLM para 2x3090: https://github.com/lulakien/qwen4-35b-a3b-2x3090
