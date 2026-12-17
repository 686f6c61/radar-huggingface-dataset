# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-Basalt

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-Basalt es un paquete de inferencia en formato `.basalt` (version 2) publicado por johnlockejrr, derivado del fine-tune ThinkingCap de BottleCap AI sobre Qwen/Qwen3.8-Flash-Next. Se distribuye como un unico fichero autocontenido de aproximadamente 91 GB (~90,9 GiB) en cuantizacion UD-IQ4_XS que integra pesos, tokenizador, protocolo de chat, proyector de vision, borrador MTP para decodificacion especulativa y tabla de hiper-conexiones en int8. El modelo subyacente es un Mixture-of-Experts (MoE) con capacidades de vision-lenguaje y modo de razonamiento extendido.

Su relevancia practica reside en dos factores: por un lado, ThinkingCap reduce el numero de tokens de pensamiento en torno a un 38,5% de media respecto al modelo base manteniendo una precision casi identica; por otro, el formato `.basalt` esta disenado para ejecutar modelos MoE grandes en GPUs NVIDIA Blackwell (sm_120) mediante descarga de expertos a RAM del sistema o memoria unificada, lo que permite servir un modelo de este tamano en una sola tarjeta Blackwell o en un DGX Spark GB10. El motor Basalt expone una API compatible con OpenAI y Anthropic.

La ficha describe tanto las caracteristicas del modelo de origen (ThinkingCap sobre Qwen3.8-Flash-Next) como las particularidades del empaquetado Basalt, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con proyector de vision y capa MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (`--max-context`; valor por defecto 8.192) |
| Tipos de cuantizacion | UD-IQ4_XS (estilo Unsloth); KV cache opcional en int8 (`--kv int8`) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (`license: other`) |
| Formato de pesos | `.basalt` (formato version 2, fichero unico autocontenido) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Tamano del fichero | ~91 GB (~90,9 GiB) |
| Tamano del repositorio | 97,6 GB |
| SHA-256 | `a1e7035cb3de17bd53580996a9c6639666a2ce4bd3b02cf21a86521c8628f9e0` |
| Modelo base | bottlecapai/ThinkingCap-Qwen3.8-Flash-Next |
| Relacion con el base | cuantizado |
| Libreria | basalt (motor de inferencia local para NVIDIA Blackwell, sm_120) |
| Version minima del motor | Basalt 0.2.0 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen (Qwen3.8-Flash-Next) adaptado por BottleCap AI como fine-tune orientado a reducir el coste de razonamiento. ThinkingCap genera aproximadamente un 38,5% menos de tokens de pensamiento que el modelo base en promedio macro, con una precision de ~88,8% frente a ~89,8% del base en evaluaciones BF16 con vLLM y `reasoning_effort: xhigh`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El paquete Basalt anade componentes propios del motor: un borrador MTP (multi-token prediction) con su vocabulario para decodificacion especulativa (ventana por defecto 8, desactivable con `--spec 0`), un proyector de vision para entrada de imagen y video, y una tabla de hiper-conexiones cuantizada en int8. La conversion se realizo desde el GGUF IQ4_XS de BottleCap con `tools/convert/convert.py`, usando `--sections-from` el paquete oficial jesdga/Qwen3.8-Flash-Next-Basalt como donante de secciones (MTP y vision) y `--compat-bf16`. Los bloques de expertos y densos del GGUF se conservan tal cual; no se requiere PyTorch en esta ruta de conversion. La decodificacion especulativa verifica los tokens borrador, por lo que la salida en modo greedy coincide con la decodificacion convencional.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento activado por defecto (`reasoning_effort: xhigh` en la plantilla de chat), con etiquetas think.
- Reduccion del consumo de tokens de razonamiento (~38,5% menos que el modelo base) manteniendo precision.
- Vision-lenguaje: entrada de imagen y texto (`image-text-to-text`), con proyector de vision incluido en el paquete.
- Procesamiento de video, siempre que FFmpeg este instalado en la maquina.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Servicio concurrente: multiples peticiones simultaneas cuando hay margen de KV cache.
- API compatible con OpenAI y Anthropic a traves del motor Basalt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento con presupuesto de tokens ajustado: en tareas de analisis o clasificacion donde el coste por token importa, ThinkingCap reduce los tokens de pensamiento un 38,5% de media respecto al base, lo que abarata despliegues con alto volumen de peticiones.
- Analisis de imagenes y documentos escaneados: el proyector de vision integrado permite describir, extraer informacion o responder preguntas sobre imagenes dentro del mismo fichero de pesos.
- Revision de video en local: con FFmpeg instalado, el modelo procesa entradas de video para tareas de resumen o deteccion de eventos, sin salir de la maquina.
- Inferencia local en estacion de trabajo Blackwell: el formato `.basalt` descarga a RAM del sistema los expertos que no caben en VRAM, permitiendo ejecutar un MoE de ~91 GB en una sola tarjeta Blackwell o en un DGX Spark GB10 con memoria unificada.
- Servicio de chat compatible con OpenAI/Anthropic: el motor Basalt expone endpoints compatibles, lo que permite sustituir un backend en la nube por este modelo local sin reescribir el cliente.
- Contexto largo para analisis de codigo o documentos extensos: la ventana configurable llega hasta 262.144 tokens, util para resumir repositorios o contratos largos, siempre que el KV cache (reducido con `--kv int8`) y los pesos quepan en memoria.
- Decodificacion especulativa en produccion: el borrador MTP con ventana configurable (`--spec N`) acelera la generacion manteniendo la fidelidad del modo greedy, adecuado para cargas interactivas con latencia sensible.

## Benchmarks y rendimiento

Los datos disponibles provienen de las tarjetas de BottleCap (BF16 con vLLM y GGUF con llama.cpp), no de mediciones de Basalt sobre este paquete concreto.

Comparativa ThinkingCap frente a Flash-Next original (BF16, vLLM, `xhigh`):

| Metrica | ThinkingCap | Flash-Next base |
|---|---|---|
| Tokens de pensamiento (media macro) | ~38,5% menos | referencia |
| Precision | ~88,8% | ~89,8% |

Cuantizacion IQ4_XS GGUF frente a BF16 (llama.cpp, tarjeta de BottleCap):

| Cuantizacion | AIME 2026 | Delta vs BF16 | RealWorldQA | Delta vs BF16 |
|---|---|---|---|---|
| BF16 (vLLM) | 97,19% | — | 84,67% | — |
| IQ4_XS | 97,50% | +0,31 pp | 84,51% | −0,16 pp |

Calidad del paquete oficial stock Flash-Next Basalt UD-IQ4_XS (tarjeta de jesdga, no ThinkingCap): fichero de 90,9 GiB, PPL 3,231, KLD 0,0818, top-1 90,52% frente a referencia BF16. Este paquete ThinkingCap no ha sido re-evaluado en Basalt.

## Requisitos de hardware

- VRAM estimada: el fichero pesa ~91 GB (~90,9 GiB); en una tarjeta Blackwell con menos memoria que esa cifra, los expertos que no caben se descargan a RAM del sistema.
- GPU objetivo: NVIDIA Blackwell (sm_120), incluido el DGX Spark GB10 con ~128 GiB de memoria unificada. En hosts multi-GPU se puede habilitar un nivel de expertos entre pares.
- En DGX Spark (~128 GiB unificados) el autor recomienda mantener el contexto moderado para que pesos y KV cache quepan simultaneamente.
- Modelo no apto para GPU de consumo (RTX 4090, etc.) por el tamano del paquete.
- Despliegue: motor Basalt 0.2.0 o superior, con API compatible OpenAI y Anthropic. El paquete es especifico de Basalt; no se distribuye en GGUF ni safetensors en este repositorio.
- Comandos de ejecucion: `bin/basalt serve models/ThinkingCap-Qwen3.8-Flash-Next-UD-IQ4_XS.basalt --kv int8`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-Basalt (este) | no disponible (MoE) | hasta 262.144 tokens | UD-IQ4_XS, `.basalt` | qwen-community-license-1.0 | Fine-tune con ~38,5% menos tokens de pensamiento; vision y MTP incluidos |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | BF16 / GGUF | qwen-community-license-1.0 | Modelo de origen; requiere vLLM o llama.cpp |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | BF16 y GGUF (via unsloth) | qwen-community-license-1.0 | Modelo base; mas tokens de pensamiento, precision ~89,8% |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | no disponible | UD-IQ4_XS, `.basalt` | no disponible | Paquete Basalt del modelo stock, sin el fine-tune ThinkingCap |

## Limitaciones y advertencias

- La decodificacion greedy puede entrar en bucles; el autor recomienda mantener temperatura 1.0 (valores por defecto: temperature 1.0, top-p 0.95, top-k 20, min_p 0.0).
- El paquete esta ligado al motor Basalt y a GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores ni a arquitecturas anteriores sin reconversion.
- El contexto por defecto es 8.192 tokens; usar ventanas cercanas a 262.144 exige comprobar que pesos y KV cache caben en memoria.
- Los benchmarks publicados corresponden a BF16/GGUF del modelo de origen, no a mediciones de este paquete Basalt concreto.
- Licencia qwen-community-license-1.0 con posibles restricciones de uso comercial; conviene revisar el texto completo antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los habituales de los modelos de lenguaje de gran escala.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingue sin evaluacion propia.
- El video requiere FFmpeg instalado en la maquina.
- El repositorio ocupa 97,6 GB; la descarga y el almacenamiento deben planificarse en consecuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-Basalt
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- GGUF de ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de Qwen3.8-Flash-Next (unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Paquete Basalt oficial (jesdga): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Blog de BottleCap sobre ThinkingCap: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
