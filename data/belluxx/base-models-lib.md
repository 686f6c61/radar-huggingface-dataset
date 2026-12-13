# Belluxx/base-models-lib

## Resumen

`Belluxx/base-models-lib` no es un modelo individual, sino una biblioteca de conversiones a formato GGUF de modelos base (preentrenados, sin ajuste de instrucciones) de terceros. La mantiene el usuario Belluxx en Hugging Face y su proposito es cubrir un hueco del ecosistema: los modelos base rara vez se distribuyen en GGUF porque la demanda fuera del ambito de investigacion es baja, mientras que las versiones instruct dominan los repositorios de cuantizaciones.

El repositorio agrupa decenas de familias (Yi, OLMo, Gemma, Llama, Qwen, Mistral, Granite, Falcon, Nemotron, GLM, entre otras) organizadas por empresa, familia y generacion, y ofrece cada modelo en dos precisiones: bf16 y Q8_0. Todas las conversiones se generaron con la misma version de llama.cpp (commit `4f96610`), lo que garantiza consistencia en el formato y facilita la reproducibilidad de los resultados.

La relevancia practica del repositorio es doble: por un lado, permite a investigadores ejecutar modelos base en local con llama.cpp, Ollama u otros motores compatibles sin tener que convertir pesos ellos mismos; por otro lado, la ficha de Hugging Face declara 34.388.917.248 parametros en safetensors, dato que corresponde al modelo base principal referenciado, Yi-1.5-34B, y no al conjunto completo del repositorio, cuyo tamano agregado es de 4.613,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo: transformer denso y MoE segun la familia) |
| Parametros totales | 34.388.917.248 (dato de safetensors, correspondiente a Yi-1.5-34B); el repositorio agrega modelos de 270M a 36B |
| Parametros activos | no disponible (algunos modelos incluidos son MoE, como Qwen3-30B-A3B o ERNIE-4.5-21B-A3B) |
| Longitud de contexto | no disponible de forma global; por modelo, entre 2K y 4K en las entradas documentadas de la tabla (Yi-1.5: 4K; OLMo-1: 2K; OLMo-2: 4K) |
| Tipos de cuantizacion | bf16 y Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | `other`, con licencia por modelo (`per-model`); cada carpeta incluye la licencia del modelo original |
| Formato de pesos | GGUF (bf16 y Q8_0); safetensors declarado en metadatos |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un trabajo de conversion y empaquetado. Cada entrada conserva la arquitectura del modelo original, por lo que conviven transformers densos (Llama, Gemma, Qwen, Mistral, Yi, Granite, Falcon, OLMo), arquitecturas hibridas (Falcon-H1, Falcon-Mamba, RWKV v6-Finch) y variantes MoE (DeepSeek-V2-Lite, DeepSeek-MoE-16B, Qwen3-30B-A3B, Moonlight-16B-A3B, ERNIE-4.5-21B-A3B, Nemotron Nano 30B-A3B). Al tratarse de modelos base, no han pasado por RLHF ni DPO en la mayoria de los casos; son pesos preentrenados sobre corpus web, codigo y datos multilingues, con el volumen de tokens definido por cada autor original.

La innovacion tecnica del repositorio es la homogeneidad del pipeline: todas las conversiones usan el mismo commit de llama.cpp (`4f96610`), lo que reduce la variabilidad entre artefactos y simplifica la comparacion entre modelos. La estructura de rutas `empresa/familia/generacion/Modelo/` y la inclusion de la licencia original en cada carpeta son decisiones de ingenieria orientadas a la trazabilidad y al cumplimiento normativo en entornos de investigacion.

## Capacidades

- Generacion de texto autoregresiva sin ajuste de instrucciones: los modelos completan prompts, no siguen ordenes conversacionales de forma fiable.
- Razonamiento y conocimiento general en los modelos de mayor tamano (Yi-1.5-34B, OLMo-2-0325-32B, Seed-OSS-36B-Base, GLM-4-32B-Base).
- Generacion de codigo en las variantes especificas: DeepSeek-Coder-V2-Lite-Base, Qwen2.5-Coder-7B/14B/32B.
- Capacidades matematicas y de razonamiento segun el modelo base subyacente; no hay evaluacion agregada en la informacion disponible.
- Soporte de tool calling: no disponible de forma nativa en modelos base; requiere ajuste posterior.
- Soporte de agentes y razonamiento multi-paso: no disponible sin post-entrenamiento.
- Capacidades multilingues: dependen del modelo; no se documenta un listado agregado de idiomas.
- Modelos MoE con activacion dispersa disponibles (Qwen3-30B-A3B-Base, ERNIE-4.5-21B-A3B-Base-PT, Moonlight-16B-A3B) para experimentacion con eficiencia de inferencia.
- Arquitecturas no transformer incluidas (Falcon-Mamba-7B, Falcon-H1, RWKV v6-Finch-7B) para investigacion comparativa.

## Casos de uso

- Investigacion en modelos base: el repositorio permite descargar en GGUF modelos preentrenados de distintas familias y ejecutarlos con llama.cpp para estudiar comportamiento zero-shot, perplejidad y capacidades emergentes sin escribir scripts de conversion.
- Evaluacion comparativa de arquitecturas: al compartir pipeline de conversion, se pueden comparar densos frente a MoE (Qwen3-30B-A3B frente a Qwen3-32B) y transformers frente a SSM/hibridos (Falcon-Mamba frente a Falcon3) con menor sesgo de herramienta.
- Fine-tuning sobre modelos base: partir de un base en Q8_0 o bf16 para ajuste supervisado o LoRA en tareas de dominio especifico (legal, medico, industrial) donde se prefiere control total del post-entrenamiento.
- Despliegue en hardware de consumo: las variantes Q8_0 de modelos de 1B a 9B (OLMo-2-0425-1B, Gemma-3-4B-pt, Qwen3-8B-Base) caben en GPU consumer y permiten experimentar en local con Ollama o llama.cpp.
- Reproducibilidad de experimentos academicos: la fijacion del commit de llama.cpp y la organizacion por familia facilitan citar artefactos concretos en publicaciones.
- Generacion de codigo en pipelines internos: Qwen2.5-Coder-32B o DeepSeek-Coder-V2-Lite-Base en Q8_0 sirven como base para autocompletado o generacion en entornos controlados, con la salvedad de que al ser base requieren prompts de continuacion bien disenados.
- Analisis de licencias y cumplimiento: la inclusion de la licencia original en cada carpeta permite auditar rapidamente que modelos son Apache-2.0, cuales tienen licencias custom (Gemma, Llama) y cuales son de uso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo. Ejemplos documentados en la tabla del repositorio: Yi-1.5-34B en bf16 ocupa 68,8 GB y en Q8_0 36,5 GB; Yi-1.5-9B en bf16 17,7 GB y en Q8_0 9,4 GB; OLMo-2-0425-1B en bf16 3,0 GB y en Q8_0 1,6 GB.
- GPU recomendadas: A100 80 GB o H100 para modelos de 30B+ en bf16; A100 40 GB o RTX 4090 24 GB para modelos de 30B+ en Q8_0 con offload parcial; RTX 4090, RTX 3090 o RTX 4080 para modelos de 7B a 14B en Q8_0.
- Cabe en GPU consumer: si, los modelos de hasta ~13B en Q8_0 (por ejemplo OLMo-2-1124-13B Q8_0, 14,6 GB) y todos los de menos de 9B en bf16 o Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de llama.cpp. vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos safetensors originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Belluxx/base-models-lib | 270M a 36B (agregado) | 2K-4K por modelo | GGUF bf16 y Q8_0 | per-model | Biblioteca de conversiones, no un modelo unico |
| TheBloke (repositorios historicos) | Multiples | Multiples | GGUF | por modelo | Enfocado en instruct; los base son escasos |
| bartowski (GGUF) | Multiples | Multiples | GGUF con amplia gama de quant types | por modelo | Mayor variedad de cuantizaciones (Q4_K_M, Q5_K_M, etc.) |
| lmstudio-community (GGUF) | Multiples | Multiples | GGUF | por modelo | Orientado a instruct y a la app LM Studio |

La diferencia principal frente a estos repositorios es la especializacion en modelos base y la homogeneidad del pipeline de conversion, no la variedad de cuantizaciones (aqui solo bf16 y Q8_0).

## Limitaciones y advertencias

- Los modelos base no siguen instrucciones: no deben usarse directamente en produccion conversacional sin post-entrenamiento.
- Riesgo de alucinacion y de completar prompts de forma no deseada, especialmente en modelos de menor tamano.
- La licencia es `per-model`: cada carpeta incluye la licencia original, pero el uso comercial exige revisar caso por caso (Gemma y Llama tienen terminos propios; otros son Apache-2.0).
- El tamano del repositorio (4.613,1 GB) implica costes de almacenamiento y ancho de banda elevados; conviene descargar solo los archivos necesarios.
- Solo se ofrecen dos precisiones (bf16 y Q8_0); no hay cuantizaciones de 4 o 5 bits, lo que limita el despliegue en GPUs con poca VRAM.
- Los contextos documentados en la tabla son cortos (2K-4K) para los modelos listados; no se garantiza cobertura de contextos mayores en el resto del repositorio.
- No hay informacion agregada sobre idiomas, sesgos ni evaluaciones de seguridad.
- La fecha de creacion del repositorio (2026-12-06) y la de actualizacion (2026-12-12) son posteriores a la mayoria de los modelos base incluidos, lo que sugiere conversiones recientes de pesos mas antiguos; conviene verificar la version exacta de cada modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Belluxx/base-models-lib
- Licencia del repositorio: https://huggingface.co/Belluxx/base-models-lib/blob/main/README.md
- Yi-1.5-34B (modelo base principal): https://huggingface.co/01-ai/Yi-1.5-34B
- Yi-1.5-9B: https://huggingface.co/01-ai/Yi-1.5-9B
- OLMo-2-0325-32B: https://huggingface.co/allenai/OLMo-2-0325-32B
- Qwen2.5-Coder-32B: https://huggingface.co/Qwen/Qwen2.5-Coder-32B
- llama.cpp (motor de conversion, commit `4f96610`): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
