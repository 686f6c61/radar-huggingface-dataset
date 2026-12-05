# kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-W4A16-AWQ

## Resumen

Kataguru-Sceptic-35B-A3B-Basque-v3.2-W4A16-AWQ es la version cuantizada en INT4 (W4A16, esquema AWQ) del modelo insignia de Datasein Oy, empresa finlandesa liderada por Jari Katajisto. Se trata de un modelo de mezcla de expertos (MoE) de 35.951.822.704 parametros totales con 3B parametros activos por token, construido sobre la base Kataguru-Sceptic-35B-A3B-v3.1, y especializado en programacion industrial (PLC/CNC), ingenieria de sistemas y capacidades multilingues con enfasis en euskera (eu), fines (fi) e ingles (en).

El modelo destaca por una arquitectura MoE de 256 expertos por capa en 40 capas, donde 254 expertos permanecen congelados del nucleo original y se anaden 2 expertos nativos de euskera. Esta cuantizacion W4A16-AWQ reduce el peso a aproximadamente 19,3 GiB, lo que permite desplegarlo en una unica GPU de 24 GB, manteniendo el pipeline multimodal image-text-to-text con un codificador de vision ViT de 27 capas.

Su relevancia actual reside en combinar un rendimiento competitivo en razonamiento cientifico (GPQA Diamond 70,20 %), codigo (LiveCodeBench v6 39,43 %), tool calling (BFCL V4 AST 83,67 %) y automatizacion industrial (PLC/CNC 96,67 %) en un unico modelo desplegable en hardware de consumo, con licencia Apache 2.0 y soporte nativo de euskera, un idioma con escasa representacion en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, 40 capas, 256 expertos por capa (254 congelados + 2 nativos de euskera), top-8 por token |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 AWQ (INT4 pesos, activaciones FP16), Marlin, compressed-tensors; el suite incluye BF16, NVFP4 y GGUF |
| Idiomas soportados | en, eu, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, compressed-tensors/AWQ) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 40 capas y 256 expertos por capa. Los expertos #0 a #253 son el nucleo congelado heredado de Kataguru-Sceptic-35B-A3B-v3.1, mientras que los expertos #254 y #255 son expertos nativos de euskera anadidos en la version v3.2. En cada paso de token se activan los 8 expertos principales (top-8), de modo que los expertos de euskera coactivan junto al nucleo congelado, preservando las capacidades originales sin reentrenar el nucleo. El modelo incorpora ademas un codificador de vision ViT de 27 capas para entrada de imagenes.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO en la informacion proporcionada. La model card menciona un motor de agentes con AST de tool calling y un "sistema operativo multi-modo" que permite alternar roles por peticion sin reiniciar el servidor, pero no detalla el proceso de alineamiento. La cuantizacion W4A16-AWQ aplica cuantizacion de pesos a 4 bits con activaciones en 16 bits, compatible con vLLM y el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento cientifico de nivel graduado (STEM, matematicas).
- Programacion industrial: IEC 61131-3 con Structured Text para Beckhoff TwinCAT 3 y Siemens SCL/S7-1500, incluyendo maquinas de estado, control de movimiento y PID.
- Generacion y auditoria de G-code CNC para Fanuc, Siemens Sinumerik 840D y Heidenhain, con compensacion de radio de herramienta, offsets de trabajo y ciclos fijos.
- Programacion de sistemas y embebidos en C++20, Rust, C, Python 3.12, C#/.NET, SQL y Bash/Linux.
- Tool calling y function calling con cadenas AST multi-paso (menciona 0 errores de sintaxis en BFCL V4).
- Capacidades agenticas y razonamiento multi-paso, orientadas a flujos RAG y automatizacion.
- Vision multimodal: lectura de diagramas P&ID, esquemas electricos, pantallas HMI de error y graficos de ingenieria mediante el codificador ViT de 27 capas.
- Capacidades multilingues en ingles, euskera y fines.
- Modo "uncensored" segun las etiquetas del autor.
- Diagnostico de protocolos industriales: OPC UA, Modbus TCP/RTU, EtherCAT, PROFINET, CANopen.
- Conocimiento de normas de seguridad funcional: ISO 13849-1 (PLa-PLe), IEC 62061 / IEC 61508 (SIL 1-3), STO e interbloqueos de parada de emergencia.

## Casos de uso

- Programacion de PLC en produccion: el modelo genera y audita bloques de Structured Text para TwinCAT 3 y SCL de Siemens, incluyendo maquinas de estado CASE, control de movimiento MC_MoveAbsolute y PID_Compact, lo que acelera el desarrollo de logica de automatizacion y reduce errores en el codigo de control.
- Auditoria de G-code CNC: dado un programa de mecanizado, el modelo verifica compensaciones de radio (G41/G42), offsets G54-G59 y ciclos fijos, detectando trayectorias con riesgo de colision o cargas de husillo fuera de rango antes de enviar el programa a maquina.
- Diagnostico de redes industriales: con soporte de OPC UA, EtherCAT, PROFINET y Modbus, el modelo ayuda a interpretar trazas de telemetria y a redactar procedimientos de troubleshooting para fallos de comunicacion en planta.
- Asistencia en seguridad funcional: el modelo puede revisar disenos de interbloqueos de parada de emergencia y verificar el cumplimiento de categorias ISO 13849-1 e IEC 62061, generando documentacion tecnica de apoyo.
- Ingenieria de sistemas embebidos: genera codigo en Rust, C++20 y C para RTOS con enfasis en concurrencia y seguridad de memoria, adecuado para firmware industrial y utilidades de red.
- Agente RAG sobre documentacion tecnica: con tool calling AST y vision, el modelo puede consultar manuales, leer esquemas electricos y responder preguntas de mantenimiento en euskera o fines, integrado en un pipeline RAG.
- Atencion tecnica multilingue en euskera: al incorporar expertos nativos de euskera, puede redactar y traducir documentacion tecnica y conversaciones de soporte en euskera, un idioma poco cubierto por modelos abiertos.
- Despliegue en estaciones de trabajo con GPU de 24 GB: gracias a la cuantizacion W4A16-AWQ (~19,3 GiB), el modelo cabe en una unica RTX 4090 o A10G, lo que permite inferencia local en entornos de planta sin depender de la nube.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y corresponden al modelo base v3.1 y a la version v3.2. No se aportan resultados especificos de la variante cuantizada AWQ.

| Benchmark | Resultado |
|---|---|
| Media de 15 benchmarks | 70,26 % |
| GPQA Diamond | 70,20 % |
| LiveCodeBench v6 | 39,43 % |
| LiveCodeBench v6 (Easy) | 90,70 % |
| BFCL V4 AST | 83,67 % |
| Industrial PLC/CNC | 96,67 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,3 GiB para los pesos en W4A16-AWQ; con cache KV y overhead de inferencia se recomienda una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB), A10G (24 GB), L4 (24 GB), A100 40/80 GB y H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB; el suite ofrece tambien GGUF para GPUs de 16 GB y NVFP4 para Blackwell.
- Opciones de despliegue: vLLM (soporte nativo AWQ/Marlin y compressed-tensors), llama.cpp/Ollama mediante la variante GGUF, y TGI segun compatibilidad con el formato AWQ.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un MoE con 3B parametros activos, el coste por token es inferior al de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kataguru-Sceptic-35B-A3B-Basque-v3.2-W4A16-AWQ | 35,95B | 3B | no disponible | Apache 2.0 | MoE multimodal, euskera nativo, PLC/CNC |
| Qwen3-30B-A3B (referencia de familia) | ~30B | ~3B | no disponible | Apache 2.0 | MoE sin especializacion industrial ni euskera |
| Mixtral 8x7B | 46,7B | ~12,9B | no disponible | Apache 2.0 | MoE denso en activacion, sin vision ni euskera |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y especializacion.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo industrial y normativa de seguridad: las salidas deben revisarse por ingenieros cualificados antes de usarse en produccion o en sistemas con requisitos de seguridad funcional.
- El modelo se presenta como "uncensored", lo que puede implicar menor filtrado de contenido y requiere politicas de uso adecuadas en entornos corporativos.
- Cobertura limitada a tres idiomas (en, eu, fi); el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Los benchmarks reportados provienen del autor y no han sido verificados de forma independiente; los resultados de la variante cuantizada AWQ pueden diferir de los del modelo BF16.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda posibles sesgos del corpus de entrenamiento, no documentados en la informacion proporcionada.
- El modelo base es la version v3.1; los expertos de euskera se anaden en v3.2, por lo que el comportamiento en euskera puede estar menos validado que el nucleo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-W4A16-AWQ
- Modelo base: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-v3.1
- Pesos BF16: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2
- Variante NVFP4: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Kataguru-Sceptic-35B-A3B-Basque-v3.2-GGUF
- Ejemplos de uso: https://huggingface.co/spaces/kataguru/Kataguru-Sceptic-35B-Usage-Examples
- Guia del autor: https://huggingface.co/spaces/kataguru/Kataguru-Sovereign-AI-Guide
- Perfil del autor: https://huggingface.co/kataguru
