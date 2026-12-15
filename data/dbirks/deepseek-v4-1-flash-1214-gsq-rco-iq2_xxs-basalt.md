# dbirks/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS para Basalt es un empaquetado en un unico archivo del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, preparado por el usuario dbirks para el motor de inferencia Basalt v0.7.3. Se trata de una cuantizacion de 2 bits (IQ2_XXS) de un modelo MoE (mixture of experts) con 40 capas y 384 expertos enrutados por capa, orientada a ejecutarse en una unica GPU de 96 GB (RTX PRO 6000 Blackwell) mas 96 GB de RAM de sistema, sin leer expertos desde SSD.

El pack integra el backbone (atencion, expertos compartidos, embeddings y cabeza) en 5,9 GiB mas 0,56 GiB densos, los expertos enrutados en 123,0 GiB, una tabla Engram en IQ4_NL de 103,0 GiB que permanece en disco y se lee por filas, un drafter DSpark en Q8_0 de 7,4 GiB y un proyector de vision en BF16 de 0,9 GiB. El archivo completo ocupa 258.562.440.617 bytes (240,8 GiB) y aproximadamente 131 GiB deben residir en VRAM y RAM.

Su relevancia radica en que demuestra inferencia de un modelo MoE de gran escala en hardware de estacion de trabajo con cuantizacion agresiva, decodificacion especulativa y soporte multimodal (image-text-to-text), con mediciones reportadas de throughput y recuperacion en contextos de hasta 774.672 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 40 capas x 384 expertos enrutados, expertos compartidos, atencion y tabla Engram; transformer con proyector de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (max-context configurado en el comando de ejemplo) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), IQ4_NL (tabla Engram), Q8_0 (drafter DSpark), BF16 (proyector de vision), FP8 (KV cache) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (archivo unico `.basalt`, convertido desde GGUF) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un MoE de DeepSeek-AI con 40 capas y 384 expertos enrutados por capa, ademas de expertos compartidos, mecanismo de atencion y una tabla Engram (memoria estructurada externa) de 103 GiB en IQ4_NL que se lee por filas desde disco. El pack incluye un proyector de vision BF16 que habilita la modalidad image-text-to-text, y un drafter DSpark en Q8_0 para decodificacion especulativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada corresponde unicamente al empaquetado cuantizado y no a la model card del modelo base. La innovacion tecnica destacable del pack es la combinacion de cuantizacion IQ2_XXS en expertos con la tabla Engram en disco y decodificacion especulativa (`--spec 3`), que permite cargar 224 de 384 expertos por capa en VRAM y 160 en RAM con un 98,5% de aciertos de expertos en VRAM y cero lecturas de expertos desde el archivo.

## Capacidades

- Generacion de texto y razonamiento: el autor reporta 12/12 en un conjunto pequeno de codigo, razonamiento e instrucciones.
- Codigo: evaluado en el conjunto de prueba del autor con resultados completos.
- Vision: soporte image-text-to-text mediante el proyector de vision BF16 incluido en el pack.
- Tool calling / function calling: todas las llamadas a herramientas pasan, incluyendo argumentos planos, argumentos con etiquetas XML y una llamada paralela triple en un solo turno.
- Agentes y razonamiento multi-paso: la plantilla de chat 1214 soporta llamadas paralelas a herramientas.
- Contexto largo: recuperacion de 5/5 needles en prompts de 99.202, 396.632 y 774.672 tokens.
- Decodificacion especulativa: soportada mediante el drafter DSpark Q8_0 con `--spec 3`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales extensos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling con llamadas paralelas y argumentos XML, por lo que puede integrarse en pipelines de CI/CD para generar parches, invocar herramientas de build y validar resultados en un solo turno.
- Analisis de documentos largos con vision: al combinar el proyector de vision con contexto de 1M tokens, puede procesar informes extensos con figuras y tablas, extrayendo informacion de paginas escaneadas y texto correlacionado.
- Agentes autonomos multi-paso: la plantilla de chat con llamadas paralelas a herramientas y el razonamiento multi-paso permiten orquestar agentes que ejecutan varias acciones por turno.
- Recuperacion en contextos masivos (RAG a gran escala): las mediciones de needles 5/5 en prompts de 774.672 tokens validan su uso para busqueda y sintesis sobre corpus muy grandes en una sola pasada.
- Asistencia de razonamiento y matematicas en estacion de trabajo: con 12/12 en el conjunto de codigo/razonamiento/instrucciones del autor, es adecuado para tareas de analisis tecnico en local con una unica GPU de 96 GB.
- Despliegue con batching concurrente: el throughput agregado escala de 81-84 tok/s con 1 peticion a 121-122 tok/s con 12 peticiones, apto para servir varios usuarios simultaneos en un nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta las siguientes mediciones propias en una RTX PRO 6000 Blackwell Workstation (96 GB, limitada a 300 W), Ryzen 9 5900XT, 96 GB DDR4-2133, NVMe Gen4 y Basalt v0.7.3 con CUDA 13.0:

| Metrica | Resultado |
|---|---|
| Conjunto propio de codigo/razonamiento/instrucciones | 12/12 |
| Llamadas a herramientas (planas, XML, paralela triple) | Todas pasan |
| Aciertos de expertos en VRAM | 98,5% (224/384 en GPU, 160 en RAM, 0 desde archivo) |
| Tiempo de carga de pesos (NVMe en caliente) | 26 s |
| Throughput decodificacion, 1 peticion | 81-84 tok/s totales (109-116 por stream) |
| Throughput decodificacion, 4 peticiones | 106 tok/s totales (41 por stream) |
| Throughput decodificacion, 8 peticiones | 119-121 tok/s totales (25-26 por stream) |
| Throughput decodificacion, 12 peticiones | 121-122 tok/s totales (17 por stream) |
| Needles, prompt de 99.202 tokens | 5/5, lectura en 24 s |
| Needles, prompt de 396.632 tokens | 5/5, lectura en 93 s |
| Needles, prompt de 774.672 tokens | 5/5, lectura en 192 s (~4,0K tok/s) |

Ademas, AtomicChat reporta para este GGUF en llama.cpp un 85,2% (texto) y 90,3% (codigo) de acuerdo top-1. En el checkpoint 1017, la medicion propia de Basalt situo a GSQ-RCO IQ2_XXS en KLD 0,43 frente a 0,24 de Unsloth UD-IQ2_XXS.

## Requisitos de hardware

- VRAM estimada: aproximadamente 131 GiB deben residir entre VRAM y RAM; el autor indica que cabe en una GPU de 96 GB mas 96 GB de RAM de sistema, con 224 de 384 expertos por capa en la tarjeta y 160 en RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell Workstation (96 GB) es el hardware medido; el pack esta etiquetado para Blackwell.
- Cabe en consumer GPU: no disponible; el tamano (240,8 GiB de archivo, 131 GiB en VRAM+RAM) excede las GPU de consumo habituales.
- Opciones de despliegue: Basalt v0.7.3 (`basalt serve`), con flags `--kv fp8 --max-context 1048576 --max-running 12 --spec 3 --ple-io direct --vision dynamic --ram-reserve-mib 4096 --vram-reserve-mib 1536`. El GGUF de origen es compatible con llama.cpp segun AtomicChat.
- Latencia y throughput: 81-84 tok/s con 1 peticion, 121-122 tok/s agregados con 12 peticiones; lectura de prompts de 774.672 tokens en 192 s (~4,0K tok/s).
- Ajuste critico: el autor advierte que con `--vram-reserve-mib 0` (valor por defecto) un prompt de ~775K tokens se lee bien pero el primer paso de decodificacion falla con `graph instantiate: out of memory`; con 1536 MiB se resuelve.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (Basalt) | no disponible (MoE, 40 capas x 384 expertos) | 1.048.576 tokens | KLD 0,43 en checkpoint 1017; 85,2%/90,3% acuerdo top-1 en llama.cpp | MIT | Hugging Face (dbirks) |
| DeepSeek-V4.1-Flash-1214 (base, BF16) | no disponible | no disponible | referencia BF16 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214 Unsloth UD-IQ2_XXS | no disponible | no disponible | KLD 0,24 en checkpoint 1017 (mejor que GSQ-RCO) | MIT | Hugging Face (unsloth) |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF (AtomicChat) | no disponible | no disponible | 85,2% texto / 90,3% codigo acuerdo top-1 en llama.cpp | MIT | Hugging Face (AtomicChat) |

## Limitaciones y advertencias

- Cuantizacion agresiva: el pack IQ2_XXS no ha sido evaluado con KLD frente a BF16 en Basalt; en el checkpoint 1017 el KLD fue 0,43 frente a 0,24 de Unsloth UD-IQ2_XXS, por lo que se espera que quede por detras de cuantizaciones UD o STQ del mismo tamano.
- Riesgo de alucinacion: no disponible; no se reportan evaluaciones especificas de alucinacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: el contexto maximo configurado es de 1.048.576 tokens, pero los prompts muy largos requieren tiempos de lectura considerables (192 s para 774.672 tokens) y el ajuste de `--vram-reserve-mib` es obligatorio para evitar OOM en decodificacion. Los idiomas soportados no estan documentados.
- Restricciones de licencia: MIT, la misma que todas las fuentes (DeepSeek-AI, AtomicChat, Unsloth, jesdga95); el repositorio solo reempaqueta trabajo ajeno.
- Caveat de produccion: el drafter DSpark de AtomicChat en BF16 es rechazado por el conversor de Basalt 0.7.3 (`fc.weight is BF16, which no decode kernel reads`), por lo que se usa el Q8_0 de Unsloth; la tabla Engram de 103 GiB permanece en disco y se lee por filas, lo que introduce dependencia de E/S.
- Verificacion: el pack se convirtio con `tools/convert/convert.py` de la etiqueta v0.7.3 de Basalt y se verifico con `--verify`, releyendo y hasheando cada seccion y tensor fuente.

## Enlaces

- Hugging Face: https://huggingface.co/dbirks/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de origen (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Drafter Q8_0 (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio de Basalt: https://github.com/jesdga95/basalt
