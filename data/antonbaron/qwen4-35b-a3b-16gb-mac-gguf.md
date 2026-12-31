# AntonBaron/Qwen4-35B-A3B-16GB-Mac-GGUF

## Resumen

Qwen4-35B-A3B-16GB-Mac-GGUF es una cuantizacion GGUF de terceros del modelo Qwen4-35B-A3B de Qwen, publicada por AntonBaron el 28 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (mixture of experts) que el autor del repositorio describe con 35B de parametros y 3B activos, con soporte para ejecucion en Macs de 16 GB mediante llama.cpp y el motor Splash. El objetivo es hacer viable un modelo MoE de gran tamano en Apple Silicon de gama de entrada, a costa de leer desde SSD la mayor parte de los expertos.

La relevancia de esta ficha radica en su enfoque de cuantizacion sin calibracion ("calibration-free"): no emplea imatrix ni GPTQ, solo tipos nativos de llama.cpp, y mantiene los tensores generales en Q8_0 (copiados del GGUF Q8_0 de unsloth) mientras cuantiza los expertos enrutados a IQ4_XS y Q5_K. El resultado son dos ficheros: una parte principal de 22,4 GB y una tabla n-gram (PLE) de 21,8 GB, sumando un repositorio de 45,1 GB.

El repositorio incluye scripts de instalacion (`app/install.sh`) y un lanzador (`qwen4`) que descarga el modelo, levanta una pagina de chat y expone una API compatible con OpenAI en `http://127.0.0.1:8000`. La licencia del modelo base es Apache-2.0. El pipeline no esta especificado en el Hub y no se detallan idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), formato GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el autor indica modelo base de 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del autor; no se detalla en la tarjeta) |
| Longitud de contexto | 32K tokens por defecto; ampliable a 65.536 con `--context 65536` (con penalizacion de memoria) |
| Tipos de cuantizacion | IQ4_XS (`ffn_gate_exps`, `ffn_up_exps`), Q5_K (`ffn_down_exps`), Q8_0 (resto de tensores, tabla n-gram/PLE) |
| Idiomas soportados | no disponible en la model card (en la tabla de calidad se evaluan ruso, ingles y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen4exp`, leible por llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE). Esta publicacion concreta no entrena el modelo: parte del GGUF Q8_0 de unsloth y recuantiza los tensores de expertos enrutados a IQ4_XS (`ffn_gate_exps`, `ffn_up_exps`) y Q5_K (`ffn_down_exps`), dejando el resto de tensores (incluida la tabla n-gram/PLE) en Q8_0 copiados byte a byte del original. No se usa imatrix ni GPTQ ni rotacion Hadamard, y el autor indica que la rotacion no aporto mejora medible a esta precision, por lo que se descarta.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. Tampoco se especifica el metodo de alineacion (RLHF, DPO u otros).

La innovacion tecnica destacable esta en el runtime: el modo `--fast` controla cuantos de los ocho expertos enrutados por token se esperan antes de continuar, leyendo el resto desde SSD segun el orden de paso (token siguiente, primero/segundo/tercer borrador y resto). El autor reporta con `--fast=43222` un KL frente a Q8_0 de ~0,064 (frente a 0,042 en modo exacto), y con `--fast=11111` ~0,089. La velocidad depende principalmente del SSD (benchmarks hechos sobre un M5 Max ralentizado para simular un M2 Pro, 5 GB/s SSD y `--max-memory 11300M`).

## Capacidades

- Generacion de texto conversacional (el repositorio incluye pagina de chat).
- API compatible con OpenAI en `http://127.0.0.1:8000`.
- Modo de razonamiento multi-paso con borradores encadenados tipos n-gram/PLE y decodificacion especulativa.
- Ejecucion sobre Apple Silicon (M1/M2 y posteriores) con macOS 26.4+.
- Uso de GPU via la compilacion Apple8 de Splash 1.9.2 (parche del PR #767).
- Solo texto: el autor indica explicitamente "text only".
- No se documentan tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de chat local en un Mac de 16 GB: el modelo sirve una pagina de chat y una API OpenAI-compatible sin privilegios de administrador, lo que permite integrarse en herramientas de desarrollo locales.
- Desarrollo offline en portatiles Apple Silicon: al ejecutarse por completo con llama.cpp/Splash y no requerir conexion a la nube, resulta util en entornos sin red o con politicas de datos estrictas.
- Prototipado de agentes ligeros sobre API compatible con OpenAI: la misma URL puede conectarse a un cliente que use el estandar OpenAI, aunque el soporte de tool calling no esta documentado en la model card.
- Evaluacion de estrategias de cuantizacion sin calibracion: el repositorio y su comparativa de KL frente a Q8_0 (0,065 en ruso, 0,053 en ingles, 0,033 en codigo) sirven de referencia para validar cuantizaciones IQ4_XS/Q5_K en modelos MoE.
- Inferencia con streaming desde SSD: la lectura de expertos bajo demanda permite atender tareas de generacion con contexto de 32K sin cargar todos los expertos en memoria, util en maquinas con 10-12 GB disponibles para el proceso.
- Analisis de codigo y textos en ingles o ruso: los benchmarks del autor sugieren un uso razonable para esas lenguas, aunque no hay datos para espanol.

## Benchmarks y rendimiento

Resultados reportados por el autor (perplejidad con `llama-perplexity -c 512 --chunks 40`, KL en nats por token contra logits Q8_0 del GGUF de unsloth, no BF16):

| Version | ru | en | code |
|---|---|---|---|
| Esta cuantizacion | 0,065 | 0,053 | 0,033 |
| H128-M2 (misma receta, rotacion Hadamard) | 0,064 | no disponible | 0,033 |
| unsloth UD-Q4_K_XL (imatrix, 24,7 GB) | 0,059 | no disponible | 0,023 |
| Perplejidad vs Q8_0 | +1,0 % | +0,7 % | +0,7 % |

Throughput del runtime (M5 Max ralentizado a M2 Pro, 5 GB/s SSD, cuatro respuestas cortas):

| Modo | tokens/s | KL vs Q8_0 |
|---|---|---|
| `--fast=11111` | 49 | 0,089 |
| `--fast` (43222) | 39 | 0,064 |
| `--fast=44444` | 33 | 0,054 |
| exacto | 19 | 0,042 |

El autor marca que no se ha medido en un Mac de 16 GB real; los rangos simulados son 24-34 tokens/s (exacto) y 32-52 tokens/s (`--fast`) con 12 GB asignados, 21-23 / 24-42 con 10 GB y 17-19 (exacto) con 9 GB. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Repositorio total: 45,1 GB en disco (22,4 GB parte principal + 21,8 GB tabla n-gram/PLE).
- RAM/VRAM: reparto de ~10 GB por defecto (`--max-memory 10G`) en Macs de 16 GB; aproximadamente el 23 % de los expertos permanecen en memoria y el resto se lee desde SSD. Se puede subir a 12 GB con `sudo sysctl iogpu.wired_limit_mb=13312` (requiere reinicio del sistema para revertir).
- Solo Apple Silicon: M1/M2 y posteriores con macOS 26.4+; el autor indica compilacion con soporte GPU Apple8.
- No disponible para GPU NVIDIA/AMD en la informacion proporcionada (solo se documenta ruta Apple Silicon via Splash/llama.cpp).
- Motor de ejecucion: build modificado de Splash 1.9.2 (Apache-2.0) con parche del PR #767; formato GGUF `qwen4exp` compatible con llama.cpp.
- Rendimiento dependiente del SSD: el propio autor señala que "los numeros reales dependen mayormente del SSD" (3,1-5 GB/s en pruebas simuladas).
- No cabe en GPU consumer con menos de 16 GB dedicados en el modo actual: requiere lectura parcial desde SSD.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este GGUF (AntonBaron) | GGUF MoE recuantizado | 45,1 GB repo; ~23 % expertos en memoria | 32K (ampliable a 65.536) | Apache-2.0 | Sin calibracion; KL vs Q8_0 0,042-0,089 |
| unsloth Qwen4-35B-A3B-GGUF (Q8_0) | GGUF Q8_0 | no disponible en la card | no disponible | Apache-2.0 (base) | Origen de los tensores no-expertos |
| unsloth UD-Q4_K_XL | GGUF con imatrix | 24,7 GB | no disponible | Apache-2.0 (base) | KL vs Q8_0: 0,059 ru, 0,023 code |
| H128-M2 (misma receta, rotacion Hadamard) | GGUF rotado | no disponible | no disponible | Apache-2.0 (base) | Sin mejoras medibles sobre esta version |

## Limitaciones y advertencias

- Solo texto: el autor indica explicitamente que esta build no soporta vision, audio ni otras modalidades.
- Solo Apple Silicon: no hay ruta documentada para NVIDIA/AMD en la informacion disponible.
- Modo `--fast`: introduce degradacion medible (KL ~0,064 frente a 0,042 exacto). No debe usarse cuando la precision sea critica.
- Rendimiento dependiente del SSD: la lectura de expertos desde disco limita el throughput; discos lentos degradan notablemente la velocidad.
- Memoria: en 16 GB puede no arrancar si hay otros programas abiertos; el autor sugiere cerrar aplicaciones o bajar a `--max-memory 9G`.
- Streaming desde SSD: si se usa `--context 65536`, se reduce el numero de expertos en memoria (~100 de los 3000), afectando velocidad.
- Idiomas: la model card no documenta la lista de idiomas soportados; las pruebas del autor cubren ruso, ingles y codigo, no espanol.
- Calidad: no hay datos de benchmarks de tareas (razonamiento, codigo, matematicas) para esta cuantizacion concreta; los datos disponibles son solo de perplejidad/KL.
- Recomendacion de uso: los modos `--fast` con digitos bajos (1) pueden producir respuestas menos fieles; el propio autor advierte que "mas es mas preciso y mas lento".
- Licencia: Apache-2.0 en la model card, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B si se usa comercialmente.
- El modelo no ha sido medido en un Mac de 16 GB real, segun el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/AntonBaron/Qwen4-35B-A3B-16GB-Mac-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Splash: https://github.com/incoai/splash
- PR de soporte Apple8 (Splash #767): https://github.com/incoai/splash/pull/767
- Instalador referenciado: https://huggingface.co/AntonBaron/Qwen4-35B-A3B-16GB-Mac-GGUF/resolve/main/app/install.sh
