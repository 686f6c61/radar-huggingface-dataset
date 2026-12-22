# ggufvault/VoxCPM2-GGUF

## Resumen

VoxCPM2-GGUF es la version cuantizada en formato GGUF del modelo openbmb/VoxCPM2, un modelo multimodal de sintesis de voz (text-to-speech) con capacidades de clonacion de voz y diseno de voz, desarrollado originalmente por OpenBMB. Esta conversion, realizada por ggufvault mediante llama.cpp, distribuye pesos en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) para facilitar el despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta.

El modelo base emplea una arquitectura de difusion aplicada a audio, con 2.29 mil millones de parametros segun la model card del cuantizador (los metadatos del Hub reportan 1.471.744.128 parametros de pesos completos, discrepancia que conviene verificar contra el modelo original). Soporta ocho idiomas (chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial.

Su relevancia actual radica en que permite ejecutar TTS multilingue con clonacion y diseno de voz en hardware de consumo, algo historicamente reservado a infraestructura en la nube. El repositorio acumula 1.380 descargas y ocupa 4,9 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion aplicada a audio (modelo base VoxCPM2); conversion GGUF para llama.cpp |
| Parametros totales | 2,29B (segun model card); 1.471.744.128 en metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada en los ejemplos de ejecucion) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | zh, en, ar, my, da, nl, fi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base VoxCPM2 utiliza un enfoque de difusion para la generacion de audio, orientado a sintesis de voz (TTS) con soporte de clonacion de voz y diseno de voz. La conversion a GGUF se ha realizado con llama.cpp aplicando cuantizacion estatica K-Quant en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M). La calibracion se hizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion).

La plantilla de chat embebida es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`, compatible con `--jinja`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en ocho idiomas: chino, ingles, arabe, birmano, danes, neerlandes, finlandes y frances.
- Clonacion de voz a partir de muestras de referencia.
- Diseno de voz (voice design), es decir, generacion de voces sinteticas con caracteristicas configurables.
- Generacion de audio mediante difusion.
- Soporte de plantilla de chat ChatML y modo conversacional.
- Compatibilidad con endpoints OpenAI mediante llama-server.
- No se documentan capacidades de vision, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo puede sintetizar texto en ocho idiomas con voces clonadas o disenadas, adecuado para producir contenido narrado de forma local sin depender de APIs de pago.
- Asistentes de voz en aplicaciones de escritorio: integrado via Ollama o llama.cpp, permite dotar de salida de voz a asistentes locales manteniendo los datos en el dispositivo.
- Doblaje y localizacion de contenido: la clonacion de voz facilita mantener la identidad vocal de un hablante al generar versiones en otros idiomas soportados.
- Prototipado de interfaces conversacionales: con la plantilla ChatML y el servidor compatible con OpenAI, se puede conectar a frameworks de agentes conversacionales para pruebas de concepto.
- Generacion de voces para videojuegos y multimedia: el diseno de voz permite crear personajes con timbres consistentes sin grabar actores.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o sistemas de asistencia en los idiomas soportados, ejecutable en equipos modestos gracias a las cuantizaciones Q4_K_M y Q5_K_M.
- Investigacion en TTS: punto de partida cuantizado para experimentar con difusion aplicada a audio en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun cuantizacion: Q8_0 unos 2,2 GB; Q6_K unos 1,9 GB; Q5_K_M unos 1,7 GB; Q4_K_M unos 1,5 GB.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M con offload completo (`-ngl 99`).
- GPU de datacenter (A100, H100) no son necesarias; el modelo esta pensado para despliegue local.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/VoxCPM2-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI.
- Se recomienda activar Flash Attention (`-fa auto`) y `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| VoxCPM2-GGUF | 2,29B (model card) | 8.192 | 8 | Apache 2.0 | GGUF | Cuantizacion de openbmb/VoxCPM2; TTS con clonacion y diseno de voz |
| openbmb/VoxCPM2 | no disponible | no disponible | 8 | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| ggufvault/VoxCPM2-i1-GGUF | 2,29B | no disponible | 8 | Apache 2.0 | GGUF (iQuants) | Variante con cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la informacion proporcionada para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: la model card indica 2,29B mientras que los metadatos del Hub reportan 1.471.744.128; conviene verificar contra el modelo base antes de dimensionar infraestructura.
- La cuantizacion introduce perdida de precision respecto al modelo base; Q4_K_M prioriza velocidad y memoria sobre fidelidad.
- No hay benchmarks publicados que respalden la calidad de la sintesis ni la retencion de calidad tras la cuantizacion.
- La calibracion se realizo con un corpus orientado a chat, codigo y matematicas, no especificamente a audio o voz, lo que podria afectar la fidelidad de las capas relacionadas con audio.
- Riesgo de alucinacion y artefactos en la sintesis de voz no cuantificado en la informacion disponible.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, deepfakes); la licencia Apache 2.0 no restringe tecnicamente estos usos, por lo que la responsabilidad recae en el desplegador.
- El pipeline declarado en el Hub es `text-generation`, lo que puede generar confusion al integrarlo en herramientas que esperan un modelo de texto puro en lugar de un modelo de audio.
- Cobertura idiomatica limitada a ocho idiomas; el resto no estan soportados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Variante iQuant: https://huggingface.co/ggufvault/VoxCPM2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
