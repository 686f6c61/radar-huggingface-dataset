# loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom` es un paquete de despliegue en formato `.loom` (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `DeepSeek-R1-Distill-Llama-8B-UD-Q4_K_XL.gguf` de Unsloth, que a su vez es una destilacion de DeepSeek-R1 sobre Llama-8B. No es un modelo nuevo: es una reempaquetado generado con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) para ejecutarse en el runtime Loom de AMD, orientado a GPUs Strix Halo via ROCm.

El modelo subyacente es un transformer denso de 8.000 millones de parametros con licencia MIT, pensado para razonamiento paso a paso y generacion de codigo y matematicas. La aportacion de este repositorio es la portabilidad del GGUF cuantizado UD-Q4_K_XL a un runtime alternativo a llama.cpp, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`).

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 8B en hardware AMD integrado (Strix Halo) con un rendimiento de decodificacion cercano al de llama.cpp ROCm, aunque con una penalizacion notable en prefill para contextos largos y con el caveat de que el runtime es una version draft no publicada aun en hrx-loom 0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama-8B, destilado de DeepSeek-R1) |
| Parametros totales | 8.000 millones (aproximado, segun el nombre del checkpoint) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en `.loom` (programas `.loom` + `model.json`) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Runtime | Loom (hrx-loom / loom-serve), ROCm, AMD Strix Halo |

## Arquitectura y entrenamiento

El modelo base es `DeepSeek-R1-Distill-Llama-8B`, una destilacion de DeepSeek-R1 sobre la arquitectura Llama-8B. Se trata de un transformer denso con atencion estandar, sin mezcla de expertos ni mecanismos de estado (SSM). El proceso de destilacion transfiere las capacidades de razonamiento de DeepSeek-R1 (generacion de cadenas de pensamiento mediante etiquetas think) a un modelo de 8B, lo que permite obtener respuestas razonadas en un tamano manejable para hardware de consumo.

La cuantizacion UD-Q4_K_XL es una cuantizacion dinamica de 4 bits desarrollada por Unsloth que ajusta la precision por capa para reducir la perdida de calidad respecto a una cuantizacion Q4_K_M estandar. El paquete `.loom` no modifica los pesos: empaqueta el GGUF original junto con programas `.loom` generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la destilacion.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante cadenas de pensamiento (etiquetas think).
- Resolucion de problemas matematicos y de logica, heredados de la destilacion de DeepSeek-R1.
- Generacion y explicacion de codigo en lenguajes habituales.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Contexto de hasta 40.960 tokens por peticion.
- Tool calling / function calling: no aplicable segun la tarjeta del paquete.
- Modo de razonamiento / thinking: no determinado.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos o de analisis: el modelo puede resolver problemas paso a paso con cadenas de pensamiento, adecuado para un modelo de 8B cuantizado a 4 bits que cabe en GPU integrada.
- Generacion de codigo en local para desarrolladores con hardware AMD: al ejecutarse sobre Strix Halo con ROCm, permite autocompletado y explicacion de codigo sin depender de la nube.
- Prototipado de agentes de razonamiento en un solo paso: aunque no soporta tool calling, puede usarse como motor de cadena de pensamiento en pipelines donde el orquestador externo gestiona las herramientas.
- Analisis de documentos de hasta 40k tokens: el contexto de 40.960 tokens permite resumir o responder preguntas sobre documentos largos, si bien el prefill a 32k cae a 110 tok/s en Loom, por lo que conviene reservarlo para tareas donde la latencia de prefill no sea critica.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye benchmark frente a llama.cpp ROCm, util para equipos que comparan motores de inferencia en Strix Halo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del modelo base facilita su uso comercial y su redistribucion en productos derivados.
- Servicio local de chat con API OpenAI-compatible: mediante `loom-serve` o Lemonade, se puede exponer un endpoint local para aplicaciones internas con una sola peticion concurrente.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D04, limite de 85 W), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 38,0 | -12 % |
| Decode tok/s, contexto 2k | 40,4 | -1 % |
| Decode tok/s, contexto 32k | 23,9 | -1 % |
| Prefill tok/s, documento 1k | 762,1 | -38 % |
| Prefill tok/s, documento 2k | 713,8 | -42 % |
| Prefill tok/s, documento 8k | 359,1 | -68 % |
| Prefill tok/s, documento 16k | 203,8 | -79 % |
| Prefill tok/s, documento 32k | 110,0 | -86 % |
| 4 streams, decode agregado | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (mediana de muestras por sesion: 4 muestras para decode_2k, una muestra para el resto). Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion realizada el 2026-12-20. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF de 8B en Q4_K_XL ocupa aproximadamente 4,5-5 GB de pesos, mas overhead del pool de memoria del runtime.
- GPU objetivo: AMD Strix Halo (GPU integrada de la serie Ryzen AI Max) via ROCm. Los benchmarks se midieron en runners DevLab Dispatch Strix Halo a 85 W.
- GPU recomendadas: no se han documentado otras GPU en la informacion disponible; el runtime Loom apunta a `amdgpu://`.
- Cabe en GPU de consumo: si, en GPUs con al menos 6-8 GB de VRAM efectiva; no se especifican modelos Nvidia en la documentacion.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port), Lemonade (`lemonade pull loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom`), y `loom-fetch` para descarga.
- Latencia y throughput: decode de 38,0 tok/s en prompt corto, 40,4 tok/s a 2k y 23,9 tok/s a 32k; prefill de 762,1 tok/s a 1k y 110,0 tok/s a 32k.
- Requisito de build: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete aun; es necesario compilar `loom-serve` desde el commit de loom-port indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B (Unsloth GGUF) | 8B | 40.960 (en este paquete) | MIT | GGUF | Modelo base sin empaquetar; se ejecuta con llama.cpp, Ollama, vLLM |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | MIT | safetensors, GGUF | Alternativa de la misma familia de destilaciones, sobre Qwen |
| Llama-3.1-8B-Instruct | 8B | 128k (segun documentacion de Meta) | Llama 3.1 Community License | safetensors, GGUF | Modelo generalista sin destilacion de razonamiento |

La comparativa se limita a modelos de la misma categoria (8B densos). No se dispone de datos de benchmarks de calidad para comparar el rendimiento real de este paquete frente a las alternativas.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d` y no son servibles por hrx-loom 0.3.0 ni por Lemonade sin compilar `loom-serve` desde ese commit.
- Penalizacion severa en prefill para contextos largos: entre -68 % y -86 % frente a llama.cpp a partir de 8k tokens, lo que desaconseja su uso en tareas con documentos largos si la latencia importa.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4096 tokens de salida por preset.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay verificacion publicada de que los kernels generados reproduzcan la salida de llama.cpp.
- Tool calling no soportado; modo de razonamiento y muestreo no determinados.
- Riesgo de alucinacion inherente a modelos de 8B destilados, especialmente en tareas factuales y con contextos muy largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo base esta orientado principalmente a ingles y chino.
- Licencia MIT: permisiva para uso comercial, pero el modelo base conserva la licencia de Llama-8B en su origen, por lo que conviene verificar la cadena de licencias antes de un despliegue comercial.
- El tamano del repo figura como 0.0 GB en los metadatos, lo que sugiere que los pesos pueden no estar subidos o estar referenciados externamente; verificar antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Llama-8B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50656572184
