# loom-draft/bartowski-Meta-Llama-3.1-8B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF`, concretamente la cuantizacion Q4_K_M. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port`, orientada al runtime Loom de ROCm (proyecto `hrx-system`), con soporte especifico para GPU AMD Strix Halo.

El modelo subyacente es Meta Llama 3.1 8B Instruct, un transformer denso de 8.030 millones de parametros con 131.072 tokens de contexto nativo, ajustado con instrucciones y orientado a chat, razonamiento, codigo y uso de herramientas. La relevancia de este paquete concreto es de infraestructura: permite servir ese GGUF mediante el servidor `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD, y publica mediciones comparativas frente a llama.cpp ROCm en un runner Strix Halo a 85 W.

Conviene tratarlo como un artefacto experimental: la propia model card lo etiqueta como "draft runtime", indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) de Llama 3.1; empaquetado como programa Loom sobre GGUF |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en el modelo base; 40.960 tokens por peticion en este paquete Loom |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible en la informacion del repositorio (el modelo base declara 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | MIT (etiqueta del repositorio; el modelo base Llama 3.1 usa Llama 3.1 Community License) |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,0 GB reportados |
| Pipeline | no disponible |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El modelo subyacente, Meta Llama 3.1 8B Instruct, es un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, entrenado por Meta con un corpus de mas de 15 billones de tokens y posteriormente alineado mediante ajuste supervisado y optimizacion de preferencias (RLHF/DPO). Su ventana nativa es de 131.072 tokens, con soporte oficial de tool calling y de ocho idiomas.

Lo que anade este repositorio es la capa de ejecucion: `loom-port` (commit `85a695125d`) traduce el GGUF Q4_K_M a programas `.loom` y una tarjeta `model.json`, generados sin intervencion de un LLM en el bucle, contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El paquete fija un preset de memoria con `--pool_backing=fixed` y permite espera activa de finalizacion de GPU con `completion_spin_ns=4294967295`, ajuste con el que se midieron los numeros de rendimiento. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (plantilla de Llama 3.1 Instruct).
- Razonamiento, matematicas y generacion de codigo heredados del modelo base.
- Soporte de tool calling y function calling en el modelo base; en este paquete Loom figura como "not determined".
- Capacidad multilingue del modelo base (8 idiomas oficiales); no verificada en el paquete.
- API HTTP compatible con OpenAI para integracion directa con clientes existentes.
- Contexto de 40.960 tokens por peticion en la configuracion servida.
- Sin modo thinking, sin vision, sin audio y sin decodificacion especulativa (marcados como no aplicables).
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: desplegar `loom-serve` con el preset del paquete y exponer `/v1/chat/completions` para un asistente de uso personal o de equipo pequeno, aprovechando que el modelo cabe en memoria unificada.
- Evaluacion de rendimiento de runtimes: usar los benchmarks publicados (decode 38,0 tok/s en prompt corto, 41,6 tok/s a 2k de contexto, 24,2 tok/s a 32k) como linea base para comparar Loom frente a llama.cpp ROCm en el mismo hardware.
- Procesamiento de documentos largos: con 40.960 tokens por peticion se pueden resumir o extraer datos de informes extensos en una sola pasada, aunque el prefill cae a 110,7 tok/s en 32k, por lo que conviene reservarlo a tareas por lotes.
- Asistente de codigo en estacion de trabajo: el modelo base rinde bien en generacion y explicacion de codigo; integrarlo tras la API OpenAI permite conectarlo a editores o scripts de CI sin adaptadores propios.
- Prototipado de agentes con herramientas: el modelo base soporta function calling, de modo que se puede construir un bucle de agente sencillo; hay que validar el soporte real de tool calling en el runtime Loom, ya que la tarjeta lo deja como no determinado.
- Banco de pruebas de cuantizacion Q4_K_M: comparar la calidad de salida de esta cuantizacion frente a otras (Q5_K_M, Q8_0) en tareas de chat para decidir el compromiso memoria/calidad antes de pasar a produccion.
- Educacion e investigacion en inferencia en AMD: el paquete sirve como ejemplo reproducible de generacion de programas Loom y de metodologia de benchmark (mediana de 3 sesiones, mismo runner y mismos prompts).

## Benchmarks y rendimiento

Rendimiento del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W (medido el 2026-12-19):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 38,0 | -14 % |
| Decode tok/s, contexto 2k | 41,6 | +0 % |
| Decode tok/s, contexto 32k | 24,2 | -1 % |
| Prefill tok/s, documento 1k | 790,5 | -37 % |
| Prefill tok/s, documento 2k | 726,4 | -42 % |
| Prefill tok/s, documento 8k | 371,3 | -67 % |
| Prefill tok/s, documento 16k | 206,1 | -79 % |
| Prefill tok/s, documento 32k | 110,7 | -86 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones, mismos prompts y mismo runner; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa. Un margen dentro de +-3 % se considera empate. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF Q4_K_M de un 8B ocupa del orden de 4,9 GB de pesos; el paquete reserva un pool de memoria fijo, por lo que el consumo real es algo mayor. No se publica la cifra exacta.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), en runners DevLab a 85 W.
- Compatibilidad con GPU NVIDIA o consumer discreta: no disponible; el paquete esta generado contra ROCm/hrx-system y no hay evidencia de soporte en otras plataformas.
- Despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`, con la salvedad de que esa version publicada no sirve aun estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel), o Lemonade mediante `lemonade pull`.
- Alternativa de despliegue: el GGUF original puede servirse con llama.cpp ROCm, con rendimiento de prefill claramente superior segun la tabla anterior.
- Latencia y throughput: 38,0 tok/s de decode en prompt corto, 41,6 tok/s a 2k, 24,2 tok/s a 32k; prefill de 790,5 tok/s (1k) a 110,7 tok/s (32k).
- Concurrencia: una sola peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Llama 3.1 8B Instruct Q4_K_M, Loom) | 8B denso | 40.960 por peticion (131.072 nativo) | MIT en el repo; base con Llama 3.1 Community License | Hugging Face, runtime Loom en estado draft | Solo AMD/ROCm; puertas de correccion sin evidencia |
| Llama 3.1 8B Instruct GGUF (bartowski) | 8B denso | 131.072 | Llama 3.1 Community License | Amplia, via llama.cpp, Ollama, vLLM, TGI | Referencia de calidad; prefill hasta 86 % mas rapido en las pruebas |
| Mistral 7B Instruct | 7,3B denso | 32.768 | Apache 2.0 | Amplia | Menor contexto y sin el mismo soporte de tool calling nativo |
| Qwen2.5 7B Instruct | 7,6B denso | 131.072 | Apache 2.0 | Amplia | Contexto equivalente y licencia mas permisiva para uso comercial |

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence": no hay verificacion publicada de que los kernels generados coincidan con la implementacion de referencia.
- Rendimiento de prefill muy inferior a llama.cpp ROCm, con margenes de -37 % a -86 % segun la longitud del documento; penaliza tareas con prompts largos.
- Concurrencia de una sola peticion, lo que limita su uso en produccion con varios usuarios.
- Soporte de tool calling y de muestreo marcado como "not determined" en la tarjeta.
- Licencia: el repositorio declara MIT, pero el modelo base Llama 3.1 se distribuye bajo Llama 3.1 Community License, con condiciones propias para uso comercial y requisitos de atribucion; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Riesgo de alucinacion propio de un modelo de 8B, especialmente en contextos largos y tareas factuales.
- Sesgos conocidos del modelo base Llama 3.1 (sesgos de genero, idioma y dominio en los datos de entrenamiento); no hay evaluaciones de sesgo especificas de este paquete.
- El paquete esta orientado a AMD Strix Halo; no hay evidencia de funcionamiento en otras GPU.
- Los resultados de rendimiento provienen de runners DevLab que cambian entre sesiones, por lo que la reproducibilidad exacta no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Meta-Llama-3.1-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Runtime ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50521888371
- Model card de Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
