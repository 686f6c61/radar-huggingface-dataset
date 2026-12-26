# Jacksonfk/Agendory-4B-ptBR-NVFP4-Basalt

## Resumen

Agendory-4B-ptBR-NVFP4-Basalt es una cuantizacion experimental en 4 bits (formato `.basalt`, 3,5 GB) del modelo Agendory-4B-ptBR, un modelo afinado para atencion al cliente y agendamiento de citas por mensaje en portugues de Brasil. Lo publica el usuario Jacksonfk y deriva de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, el modelo base de 4.000 millones de parametros de NVIDIA bajo licencia OpenMDW-1.1.

El modelo esta orientado a una tarea muy concreta: mantener conversaciones con clientes y ejecutar llamadas a herramientas (tool calling) para consultar y modificar agendas. Su relevancia practica reside en el despliegue: segun el autor, con dos iteraciones de razonamiento resolvio 132 de 150 conversaciones ficticias (IC 95 %: 82-92 %) y alcanzo 260 tokens/s por conversacion en una RTX 5090 usando 5,7 GB de memoria con cuatro conversaciones de hasta 7.168 tokens.

La ficha debe leerse con cautela: el archivo no funciona con el Basalt oficial a fecha de publicacion (diciembre de 2026), requiere el commit `6f4b55b5f` de una propuesta abierta y solo esta probado en GPU Blackwell. No hay datos publicados de benchmarks estandar ni de validacion con usuarios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory 2.0 (transformer, modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.000 millones (segun la denominacion 4B del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 7.168 tokens en la configuracion de ejecucion recomendada (`--max-context 7168`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4, 4 bits, formato `.basalt` (3,5 GB) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | OpenMDW-1.1 (licencia de NVIDIA; version modificada bajo la misma licencia) |
| Formato de pesos | `.basalt` (requiere el servidor Basalt compilado con la propuesta PR #4612) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, de 4.000 millones de parametros en precision BF16. Sobre el se ha realizado un ajuste especifico para la tarea de agendamiento en portugues de Brasil, y posteriormente una cuantizacion a 4 bits en formato NVFP4 empaquetada como archivo `.basalt`. La informacion disponible no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Los datos de terceros citados en el entrenamiento son `FMendonca/conversas-suporte-delivery-ptbr` (CC BY 4.0, adaptados) y `Polygl0t/gigaverbo-v3-sft` (Apache-2.0). El autor indica que el modelo soporta un modo de razonamiento que puede desactivarse por peticion con `"chat_template_kwargs": {"enable_thinking": false}`, recomendado en produccion. La ejecucion utiliza un parametro `--loops` (en la prueba, 2 vueltas) que incrementa la calidad a costa de latencia.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil, orientada a atencion al cliente y agendamiento.
- Tool calling / function calling para consultar y modificar agendas.
- Razonamiento multi-paso (modo "thinking", desactivable por peticion).
- Gestion de conversaciones multi-turno con hasta 7.168 tokens de contexto en la configuracion recomendada.
- Ejecucion con cuatro conversaciones concurrentes (`--max-running 4`).
- No se indican capacidades de vision, audio ni otros idiomas distintos del portugues.

## Casos de uso

- Gestion de citas por mensajeria: el modelo interpreta la peticion del cliente, consulta la disponibilidad con tool calling y confirma o propone una hora, gracias a su ventana de 7.168 tokens que permite mantener el historial de la conversacion.
- Atencion al cliente en comercios locales (peluquerias, clinicas, restaurantes): responde en portugues de Brasil y ejecuta funciones de calendario; el autor lo disena para el idioma y el flujo concretos de agendamiento.
- Automatizacion de recordatorios y reprogramaciones: puede recibir un mensaje entrante, identificar la cita afectada mediante llamadas a herramientas y proponer alternativas.
- Procesamiento por lotes de conversaciones historicas: con 260 tokens/s y 7.168 tokens de contexto, sirve para clasificar o resumir conversaciones de soporte almacenadas, siempre que los datos se revisen antes de escribir en la agenda.
- Despliegue en un unico servidor con una RTX 5090 compartida: el consumo de 5,7 GB con cuatro conversaciones simultaneas permite alojar el modelo junto a otro servicio en la misma GPU.
- Integracion en agentes de mensajeria con orquestador externo: el soporte de tool calling permite exponer las funciones de agenda a un framework de agentes y dejar la ejecucion de acciones sensibles (escritura de citas) bajo validacion del sistema.
- Pruebas de investigacion sobre cuantizacion NVFP4 en Blackwell: el archivo sirve como referencia experimental para evaluar el backend Basalt con Dory 2.0 antes de que la propuesta se integre en el proyecto principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor reporta la siguiente prueba propia:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Conversaciones resueltas | 132 de 150 (IC 95 %: 82-92 %) | Conversaciones ficticias, 2 vueltas (`--loops 2`) |
| Throughput | 260 tokens/s | RTX 5090 compartida con otro modelo, 1 conversacion simultanea |
| Memoria usada | 5,7 GB | 4 conversaciones de hasta 7.168 tokens |
| Concurrencia | 4 conversaciones | `--max-running 4` |

## Requisitos de hardware

- GPU obligatoria de generacion NVIDIA Blackwell (requisito explicito del formato `.basalt`); no funciona en GPU anteriores ni en CPU segun la informacion disponible.
- VRAM estimada: 5,7 GB segun la prueba del autor con cuatro conversaciones de hasta 7.168 tokens; el archivo ocupa 3,5 GB en disco.
- GPU recomendada: RTX 5090 (prueba reportada). Compatibilidad con otras tarjetas Blackwell no indicada.
- No cabe en GPUs consumer de generaciones anteriores (Ampere, Ada) por la restriccion del formato NVFP4/Basalt.
- Opciones de despliegue: unicamente el servidor Basalt compilado con el commit `6f4b55b5f` de la propuesta PR #4612. No se indica soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 260 tokens/s con una conversacion simultanea en RTX 5090 compartida.
- Comando de despliegue indicado por el autor: `basalt serve Agendory-4B-ptBR-v2-NVFP4.basalt --loops 2 --max-running 4 --max-context 7168`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agendory-4B-ptBR-NVFP4-Basalt | 4.000 M | 7.168 (en la configuracion recomendada) | NVFP4 4 bits (`.basalt`) | OpenMDW-1.1 | Hugging Face; requiere Basalt con PR #4612 |
| Jacksonfk/Agendory-4B-ptBR | 4.000 M | No disponible | No disponible | OpenMDW-1.1 (segun modelo base) | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4.000 M | No disponible | BF16 sin cuantizar | OpenMDW-1.1 | Hugging Face (LICENSE y README-NVIDIA incluidos) |
| Otros modelos de tool calling en portugues de 3-4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Archivo experimental: el Basalt oficial no ejecuta Dory 2.0 a fecha de 26/12/2026 y el soporte depende de la propuesta abierta PR #4612; el commit `6f4b55b5f` puede dejar de funcionar en versiones futuras.
- Requiere GPU Blackwell; la portabilidad a otro hardware es inexistente en la informacion disponible.
- No apto para orientacion medica, segun el propio autor.
- No ha sido probado con personas reales; las pruebas se hicieron con conversaciones ficticias.
- Riesgo de alucinacion en datos: a veces consulta la agenda con un telefono o CPF de relleno, por lo que el autor recomienda verificar esos datos en la aplicacion antes de grabar.
- Uso limitado al portugues de Brasil y al dominio de agendamiento; el rendimiento fuera de ese dominio no esta documentado.
- Contexto maximo operativo de 7.168 tokens en la configuracion recomendada; no se especifica el maximo nativo.
- Licencia OpenMDW-1.1: es una licencia de NVIDIA con terminos propios; debe revisarse antes de uso comercial. Los datos de entrenamiento de terceros tienen licencias CC BY 4.0 y Apache-2.0, que pueden imponer obligaciones de atribucion.
- Proyecto independiente sin vinculo con NVIDIA ni con WhatsApp; las marcas no implican respaldo.
- Riesgo de alucinacion general propio de un modelo de 4.000 millones cuantizado a 4 bits; no se han publicado evaluaciones estandar de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacksonfk/Agendory-4B-ptBR-NVFP4-Basalt
- Modelo base (pagina principal de Agendory): https://huggingface.co/Jacksonfk/Agendory-4B-ptBR
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Propuesta de soporte Dory 2.0 en Basalt: https://github.com/jesdga95/basalt/pull/4612
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset de terceros: https://huggingface.co/datasets/FMendonca/conversas-suporte-delivery-ptbr
- Dataset de terceros: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
