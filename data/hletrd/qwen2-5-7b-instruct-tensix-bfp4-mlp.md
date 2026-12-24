# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen
Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una version cuantizada del modelo Qwen/Qwen2.5-7B-Instruct, empaquetada en tiles de precision especificos para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El proyecto lo publica en el perfil hletrd, con herramientas y documentacion asociadas a Xylolabs, y no tiene relacion oficial con Tenstorrent Inc.

La cuantizacion emplea formato de bloque en coma flotante: los pesos del bloque MLP se almacenan en `bfloat4_b`, la atencion en `bfloat8_b` y el resto en `bf16`. Existe tambien una variante BFP8 con atencion y MLP en `bfloat8_b`. El modelo conserva la licencia Apache 2.0 del modelo base y el pipeline de `text-generation`, con etiqueta de idioma `en`.

Es relevante porque permite ejecutar un modelo de 7B parametros en hardware de inferencia no GPU con un empaquetado nativo para `tt-metal`/`ttnn`, reduciendo el tamano descargado a 6,269 GB (BFP4) o 9,121 GB (BFP8) frente al original en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-7B-Instruct cuantizado con block floating point (Tensix tiles) |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct; recuento no verificado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP) + `bfloat8_b` (atencion) + `bf16` (resto); variante BFP8 con MLP y atencion en `bfloat8_b` |
| Idiomas soportados | Ingles (etiqueta `language: [en]`; la evaluacion KL incluye texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento
Se trata de una cuantizacion post-entrenamiento del transformer decoder-only Qwen2.5-7B-Instruct, orientada al runtime `ttnn`/`tt-metal`. El empaquetado separa precisiones por modulo: el MLP usa `bfloat4_b`, la atencion `bfloat8_b` y el resto de tensores permanece en `bf16`. La variante BFP8 sube el MLP a `bfloat8_b`. El tamaño empaquetado es de 6,269 GB en BFP4 y 9,121 GB en BFP8.

La evaluacion reportada mide divergencia KL frente a BF16 sobre 16.104 posiciones en WikiText-2 (test) y Wikipedia en coreano: 0,0470 en BFP4 y 0,00158 en BFP8. En la comparacion greedy de 32 tokens con transformers se obtiene una coincidencia de `31+1/32` en BFP4 (1, 2 y 4 chips) y `32/32` en BFP8, con un PCC minimo por capa de 0,999813. No se detalla que datos de entrenamiento o ajuste se usaron para la cuantizacion en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones multi-turno.
- Generacion de codigo y matematicas si se conservan las capacidades del modelo base (no verificadas en la informacion proporcionada).
- Soporte de tool calling / function calling y uso como agente multi-paso (dependiente del runtime `tensix-runner`, no documentado en la ficha).
- Ejecucion en NPU Tensix mediante `tt-metal`/`ttnn`, con variantes BFP4 y BFP8.

## Casos de uso
- Inferencia en servidores Tenstorrent Blackhole: desplegar el modelo en una TT-QuietBox 2 usando `bfp4-packed/` para maximizar tokens por segundo (hasta 102,11 tok/s sostenidos con 4 chips).
- Entornos con limite de memoria de peso: el paquete BFP4 ocupa 6,269 GB y reduce la huella respecto al bf16 del modelo base.
- Evaluacion comparativa de precisiones: comparar BFP4 y BFP8 midiendo KL y PCC en tareas de generacion.
- Prototipado de asistentes en ingles: usar la variante BFP8 (KL 0,00158) cuando la fidelidad frente a BF16 sea prioritaria.
- Integracion en pipelines con `tensix-runner` para generacion de texto batch 1 y deploys de baja latencia en hardware Tensix.
- Investigacion sobre cuantizacion block floating point en NPU: reutilizar el paquete como caso de estudio reproducible con los scripts de `tensix-bfp-gptq`.

## Benchmarks y rendimiento
La informacion proporcionada incluye metricas de KL y coincidencia greedy, y rendimiento en NPU Blackhole (TT-QuietBox 2), no benchmarks clasicos de calidad (MMLU, HumanEval, GSM8K).

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| KL medio vs BF16 | 0,0470 | 0,00158 |
| Prefill pp512 1 chip (tok/s) | 4.277,98 | 3.901,02 |
| Prefill pp512 2 chips (tok/s) | 6.781,93 | 6.129,51 |
| Prefill pp512 4 chips (tok/s) | 9.213,78 | 7.534,28 |
| Decode tg128 1 chip (tok/s) | 57,32 | 44,58 |
| Decode tg128 4 chips (tok/s) | 99,10 | 86,60 |
| Sustained tg 1 chip (tok/s) | 57,98 | 44,11 |
| Consumo 1 chip (W) | 75,6 | 68,0 |
| Energia 1 chip (J/tok) | 1,305 | 1,542 |

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU.
- Configuracion medida: Blackhole p300c, 180 W TDP, 1, 2 o 4 chips; batch 1, decode trazado plano (MTP off).
- Tamano de paquete: 6,269 GB (BFP4) y 9,121 GB (BFP8).
- Software requerido: `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0 (fuentes de diciembre de 2026).
- No se proporcionan requisitos de VRAM para GPU; la cuantizacion esta empaquetada en formato Tensix y no es directamente ejecutable en GPU con el tooling descrito.
- Despliegue: `hf download` del paquete y ejecucion con `tensix-runner`; opcionalmente desempaquetado a BF16 con `tensix-bfp-gptq`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| this model (BFP4/BFP8 Tensix) | 7B (base) | no disponible | KL 0,0470 / 0,00158; decode hasta 102,11 tok/s en 4 chips | Apache 2.0 | safetensors Tensix en HF |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible | referencia BF16 del modelo base | Apache 2.0 | safetensors en HF |
| Otras cuantizaciones del mismo modelo base | 7B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | no disponible |

## Limitaciones y advertencias
- La evaluacion de precision se limita a KL y coincidencia greedy; no hay datos de MMLU, HumanEval u otros benchmarks de calidad en la informacion disponible.
- Etiqueta de idioma `en`; el texto de evaluacion incluye coreano, pero no se documenta soporte multilingue.
- Requiere hardware Tenstorrent Tensix y un stack software concreto (`tensix-runner`, `tensix-kernels`, TT-NN 0.83.0); no es un paquete utilizable con transformers estandar sin desempaquetado.
- La etiqueta de pipeline es `text-generation`; capacidades de tool calling, agentes o code generation no estan verificadas en la ficha.
- Proyecto comunitario no afiliado a Tenstorrent; posibles cambios incompatibles en los kernels y en el formato empaquetado.
- Licencia Apache 2.0, igual que el modelo base; las modificaciones se indican en `NOTICE`.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Repositorio: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
