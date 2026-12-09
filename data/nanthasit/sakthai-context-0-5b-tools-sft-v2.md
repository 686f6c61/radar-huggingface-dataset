# Nanthasit/sakthai-context-0.5b-tools-sft-v2

## Resumen

SakThai Context 0.5B Tools SFT v2 es un adaptador LoRA publicado por Nanthasit (House of Sak) sobre el modelo Nanthasit/sakthai-context-0.5b-tools, que a su vez deriva de Qwen2.5-0.5B-Instruct. Su proposito es el function calling estructurado y la invocacion de herramientas en formato JSON sobre hardware de baja capacidad: Raspberry Pi 5, dispositivos moviles y equipos de CPU sin GPU dedicada. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto con el modelo base.

El entrenamiento se realizo con SFTTrainer de TRL, orientado a mejorar la precision en la generacion de llamadas a herramientas y en el cumplimiento del esquema JSON declarado en el template de chat. La familia SakThai se presenta como una linea de modelos de contexto y tool calling para el borde, con soporte declarado de ingles y tailandes.

Su relevancia actual reside en la combinacion de tres factores: un tamano de 0,5 mil millones de parametros que permite inferencia en CPU, una licencia Apache-2.0 sin restricciones comerciales y una especializacion explicita en agentes con herramientas. Es un modelo de nicho, con 30 descargas y sin resultados de benchmarks publicados en la informacion disponible, por lo que debe evaluarse empiricamente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | No especificados por el autor; al ser un adaptador PEFT, la cuantizacion aplica al modelo base (posibles GGUF, AWQ, GPTQ si se fusiona y convierte, no documentado) |
| Idiomas soportados | Ingles y tailandes (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y atencion con RoPE. El adaptador LoRA introduce matrices de bajo rango en las proyecciones del modelo base, de modo que en inferencia puede fusionarse con los pesos originales o mantenerse separado mediante PEFT. El repositorio tiene un tamano declarado de 0,0 GB, coherente con un adaptador de pequenas dimensiones.

El entrenamiento emplea SFTTrainer de TRL sobre un dataset de instrucciones de tool calling no documentado publicamente: no se indica el numero de ejemplos, la composicion del corpus, la presencia de datos en tailandes frente a ingles, ni si hubo etapas posteriores de DPO o RLHF. Tampoco se detalla la configuracion del LoRA (rango, alpha, modulos objetivo) ni los hiperparametros de entrenamiento. La model card unicamente declara el objetivo: precision en function calling e invocacion JSON en entornos de bajos recursos, con el template de chat de Qwen2.5 aplicado mediante `apply_chat_template` con el parametro `tools`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y tailandes.
- Function calling estructurado: genera invocaciones JSON a partir de un esquema de herramientas declarado en el template de chat.
- Soporte de tool calling mediante el mecanismo nativo de Qwen2.5 (`tools=` en `apply_chat_template`).
- Razonamiento de un solo paso orientado a seleccionar herramienta y argumentos; no se documenta razonamiento multi-paso explicito ni modo thinking.
- Integracion con PEFT y Transformers para carga directa del adaptador.
- Capacidad de ejecucion en CPU y dispositivos de borde, incluida Raspberry Pi 5.
- No se documentan capacidades de vision, audio, codigo especializado ni matematicas avanzadas.

## Casos de uso

- Asistente de voz o chat en Raspberry Pi 5: el modelo cabe en memoria de un SoC ARM y puede resolver intents que requieren llamar a APIs locales (clima, domotica, calendario) generando el JSON de invocacion sin salir del dispositivo.
- Automatizacion de hogar en dispositivos empotrados: interpretar ordenes en lenguaje natural y traducirlas a llamadas estructuradas a un broker MQTT o a una API REST local, con latencia aceptable en CPU.
- Agente de atencion al cliente de bajo coste: gestionar turnos breves con un conjunto cerrado de herramientas (consulta de pedido, cambio de direccion, estado de envio) en despliegues sin GPU.
- Enrutamiento de intenciones en pipelines de agentes: usar el modelo como clasificador-generador de llamadas a herramientas antes de delegar en un modelo mayor, reduciendo coste por peticion.
- Prototipado rapido de agentes con herramientas: validar esquemas JSON y flujos de function calling en local antes de migrar a un modelo de mayor tamano con el mismo template de Qwen2.5.
- Aplicaciones moviles offline en tailandes e ingles: asistentes embebidos que no pueden depender de conectividad ni de inferencia en la nube, con licencia Apache-2.0 que permite distribucion comercial.
- Educacion y demostraciones de tool calling: ejemplo ligero para ensenar el formato de invocacion de herramientas y el uso de PEFT en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16 el modelo base de 0,5B ocupa aproximadamente 1 GB de pesos; en float32, unos 2 GB. El adaptador LoRA anade una cantidad marginal. La VRAM total con cache KV y overhead de runtime se situa tipicamente entre 1,5 y 3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo no aprovecha GPU de gama alta por su tamano.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada.
- CPU y borde: viable en Raspberry Pi 5, moviles y equipos x86 sin GPU, segun declara el autor; el rendimiento exacto en tokens por segundo no esta documentado.
- Opciones de despliegue: Transformers con PEFT (`AutoPeftModelForCausalLM`), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor), y ONNX Runtime para despliegue en borde.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v2 | 0,5B (adaptador LoRA) | No disponible | Tool calling en borde, EN/TH | Apache-2.0 | Hugging Face, 30 descargas |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens (segun documentacion de Qwen) | Instrucciones generales, multilingue | Apache-2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens (segun documentacion de Qwen) | Instrucciones generales, tool calling nativo | Apache-2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128 000 tokens (segun documentacion de Meta) | Instrucciones generales, licencia con restricciones | Llama 3.2 Community License | Hugging Face |

La comparativa con Qwen2.5-0.5B-Instruct es la mas directa, ya que el adaptador deriva de ella: la diferencia es la especializacion en tool calling y el soporte declarado de tailandes, a costa de un ecosistema mucho menor y de la ausencia de evaluaciones publicas.

## Limitaciones y advertencias

- No hay benchmarks publicados: la mejora frente al modelo base en precision de function calling no esta cuantificada.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento; es probable que falle en esquemas de herramientas complejos, argumentos anidados o cadenas de varias llamadas.
- Riesgo de alucinacion en argumentos JSON: puede inventar nombres de herramientas, parametros no declarados o valores fuera de esquema; se recomienda validacion estricta contra el JSON Schema en produccion.
- Cobertura linguistica limitada a ingles y tailandes; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- La longitud de contexto efectiva del adaptador no esta documentada; no debe asumirse el contexto completo del modelo base.
- El autor no detalla el dataset de entrenamiento, por lo que no pueden evaluarse sesgos ni contaminacion de datos.
- Es un adaptador PEFT: requiere el modelo base Nanthasit/sakthai-context-0.5b-tools para funcionar; no es un checkpoint autonomo.
- Proyecto de un unico autor con muy baja adopcion (30 descargas, 0 likes); no hay garantia de mantenimiento ni soporte.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v2
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Libreria TRL: https://github.com/huggingface/trl
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Modelo de referencia Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
