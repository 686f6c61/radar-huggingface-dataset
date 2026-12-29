# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una version cuantizada en NVFP4 del modelo Mistral 5 Nano Preview (familia NemoChonk), un modelo de mezcla de expertos (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos. Lo publica el usuario hletrd a partir del checkpoint base hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, que a su vez deriva del Mistral 5 Nano Preview desarrollado por Mistral AI junto a NVIDIA en el marco de la Nemotron Coalition.

El modelo acepta texto e imagenes y devuelve texto, con una ventana de contexto de 1 millon de tokens, lo que lo situa en la categoria de modelos fronterizos de bajo coste de inferencia: con solo 6,7B de parametros activos por token puede servirse en una sola GPU (H100, H200 o DGX Spark de 128 GB) mientras conserva capacidades de razonamiento, codigo y agentes. La variante publicada por hletrd anade dos rasgos relevantes: la cuantizacion NVFP4 (pesos de 4 bits en formato compressed-tensors) y un ajuste del tipo abliterated/uncensored que elimina los rechazos del modelo base.

Es relevante ahora porque demuestra que un MoE de ~95B puede comprimirse a 65,6 GB manteniendo una divergencia KL media de solo 0,0034 (W4A16) frente al checkpoint de referencia sin censura, con 0/24 rechazos en HarmBench, y porque su despliegue en vLLM es directo sin pasar banderas de cuantizacion adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; inferida de la familia NemoChonk/Mistral 5 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) con formato compressed-tensors; checkpoint de referencia en MXFP4 + BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas segun la ficha del modelo base; listado explicito no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (identificador: license:other, license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | Formato NVFP4 / compressed-tensors (65,62 GB de pesos); el modelo base en MXFP4 + BF16 |

Otros datos de la ficha: pipeline image-text-to-text, tokenizador n4-v6 con vocabulario de ~262k, modalidades de entrada texto e imagen con salida de texto, y esfuerzo de razonamiento configurable en tres niveles (low, high y max, por defecto high).

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos de 95,2B de parametros totales y 6,7B activos por token, entrenado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition (primer modelo preentrenado conjuntamente por ambos segun la ficha upstream). El checkpoint original se distribuye en precision MXFP4 para los pesos con BF16 en las capas no cuantizadas, y esta variante de hletrd aplica una cuantizacion adicional a NVFP4 en dos configuraciones: W4A16 (pesos de 4 bits, activaciones de 16 bits) y W4A4 (pesos y activaciones de 4 bits), empaquetadas en el formato compressed-tensors que consume vLLM.

Sobre el proceso de ajuste, la variante Uncensored ha sido modificada mediante tecnicas tipo abliteration, de modo que se elimina el comportamiento de rechazo del modelo base: la evaluacion reportada indica 0 encontron 24 rechazos en HarmBench y 0 de 12 en prompts seguros de XSTest para la configuracion W4A4. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El despliegue recomienda el backend MoE humming de la build Mistral5-NemoChonk-Preview de vLLM.

## Capacidades

- Generacion de texto y razonamiento multi-paso con esfuerzo configurable en tres niveles (low, high, max).
- Entrada multimodal: imagenes y texto en la entrada, texto en la salida (pipeline image-text-to-text).
- Generacion y comprension de codigo, con benchmarks de codigo en la comparativa Artificial Analysis (FrontierCode 2.0-AA).
- Flujos agente y uso de herramientas: la ficha del modelo base incluye recomendaciones explicitas para descomponer tareas, definir herramientas y encadenar pasos.
- Contexto muy largo de 1M tokens, adecuado para documentos extensos y sesiones agenticas prolongadas.
- Multilingue en aproximadamente 50 idiomas.
- Sin comportamiento de rechazo en los prompts evaluados (0/24 en HarmBench, 0/12 en XSTest) gracias al ajuste abliterated.
- Muestreo recomendado por el autor: temperature=1.0, top_p=1.0 y min_p=0.005.

## Casos de uso

- Atencion al cliente y copilotos de alta volumen: con 6,7B de parametros activos por token y un contexto de 1M tokens, el modelo puede mantener conversaciones y expedientes completos con coste de inferencia bajo en despliegues vLLM de una sola GPU.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o expedientes de cientos de miles de tokens sin troceado agresivo, aprovechando la ventana de 1M tokens.
- Vision aplicada a documentos: al aceptar texto e imagen, sirve para extraccion de datos de facturas, formularios o capturas, combinada con el contexto largo para gestionar lotes.
- Generacion de codigo y asistentes de desarrollo: el modelo puede integrarse en pipelines de CI/CD o IDE mediante peticiones con esfuerzo de razonamiento bajo para autocompletado y max para revisiones complejas.
- Automatizacion agentica multi-paso: con instrucciones de sistema claras y un catalogo de herramientas definido, puede encadenar llamadas y mantener estado durante sesiones largas gracias al contexto de 1M tokens.
- Investigacion sobre cuantizacion y alineacion: la pareja de checkpoints (base uncensored y esta variante NVFP4) permite comparar la degradacion de latencia y de calidad entre W4A16 y W4A4 en condiciones controladas.
- Traduccion y localizacion a aproximadamente 50 idiomas en entornos de produccion con restricciones de presupuesto de GPU.

## Benchmarks y rendimiento

Degradacion de cuantizacion frente al checkpoint de referencia sin censura (MXFP4 + BF16), medido en una H200 por el autor:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | KL media | Wiki Top-1 | Chat Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 65,62 GB | 0,0036 | 0,0025 | 0,0040 | 0,0034 | 97,0% | 97,8% | 97,5% |
| W4A4_NVFP4 | 65,62 GB | 0,0266 | 0,0184 | 0,0368 | 0,0273 | 92,2% | 94,5% | 92,3% |

Resultados de seguridad del comportamiento (ajuste uncensored): 0/24 rechazos en HarmBench y 0/12 en prompts seguros de XSTest para la configuracion W4A4.

Benchmarks del modelo base (Mistral 5 Nano Preview en modo Max) segun Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B/6,7B | Inkling 2 Small 594B/17B | Qwen4 35B A3B (xhigh) 35B/3B | Qwen3.8-Flash-Next 125B/6B |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | dato truncado en la informacion disponible | no disponible | no disponible | no disponible |

El autor remite a BENCHMARKS.md del repositorio para resultados de capacidad frente al modelo base, perplejidad y comprobaciones de prompts, que no se incluyen en la informacion disponible.

## Requisitos de hardware

- Pesos: 65,62 GB en disco y en memoria de GPU para NVFP4; la cache para un contexto de 32K ocupa 0,3 GB segun el autor.
- GPU recomendadas: una NVIDIA H200, una B200 o un DGX Spark de 128 GB para el checkpoint NVFP4; la ficha upstream indica una H100 o una H200 en la version FP8 original.
- Cabe en GPU de consumo: no disponible segun la informacion proporcionada; 65,6 GB de pesos exceden la VRAM de las GPU de consumo habituales.
- Despliegue: vLLM con la build Mistral5-NemoChonk-Preview. Comando de ejemplo del autor: `vllm serve hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 --tokenizer-mode mistral --gpu-memory-utilization 0.8 --moe-backend humming`. No requiere bandera de cuantizacion: los ajustes se leen de params.json.
- Precisión y backend: formato NVFP4 handled por vLLM; backend MoE humming recomendado por el autor.
- Latencia y throughput: no disponibles cifras explicitas; la ficha solo subraya que 6,7B de parametros activos abaratan la inferencia a alto volumen y que high/max de esfuerzo de razonamiento aumentan el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 65,6 GB |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored (base sin cuantizar) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | no disponible |

En rendimiento, segun el Intelligence Index de Artificial Analysis ya tabulado, Mistral 5 Nano Preview (Max) obtiene 35,7 frente a 30,7 de Inkling 2 Small, 24,7 de Qwen4 35B A3B y 28,2 de Qwen3.8-Flash-Next; destaca especialmente en AutomationBench-AA (70,2 frente a 55,9 como maximo de las alternativas) y queda por detras en GDP.pdf. Los datos de licencia y contexto de las alternativas no estan en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no hay informacion proporcionada sobre sesgos evaluados; el ajuste abliterated elimina rechazos, por lo que es esperable que el modelo responda a peticiones daninas o sensibles que el modelo base rechazaria. La ficha upstream excluye el uso en diagnostico medico, asesoria legal u otras decisiones de alto riesgo sin revision humana.
- Alucinacion: riesgo estandar de un modelo de lenguaje; no se aportan tasas de alucinacion en la informacion disponible.
- Cuantizacion: la variante W4A4 degrada mas que W4A16 (KL media 0,0273 frente a 0,0034 y Top-1 entre 92,2% y 94,5% frente a 97,0%-97,8%); para tareas de precision conviene usar W4A16 o el checkpoint sin cuantizar.
- Licencia: Mistral 5 Ecosystem Open-Weight License con identificador license:other; no es una licencia permisiva estandar, hay que revisar LICENSE.md y NOTICE antes de uso comercial.
- Idiomas: se citan aproximadamente 50 idiomas soportados, pero no hay listado explicito ni evaluaciones por idioma en la informacion disponible.
- Implementacion: el despliegue NVFP4 depende de la build specifica Mistral5-NemoChonk-Preview de vLLM y del backend humming; no se mencionan soportes para llama.cpp, Ollama u otros motores.
- Fecha y madurez: es un modelo Preview con pocas descargas (28) y likes (3), y el modelo base tambien se marca como preview, por lo que la estabilidad en produccion no esta acreditada.
- Hardware: no cabe en GPU de consumo comun; requiere H200/B200/DGX Spark de 128 GB o H100 en la version FP8.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio de vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Grafico de degradacion KL: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de concordancia Top-1: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Avisos: NOTICE en el repositorio de Hugging Face
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
