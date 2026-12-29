# aiBridge2027/AIB-DictaLM-3.0-1.7B-Instruct-GGUF

## Resumen

AIB-DictaLM-3.0-1.7B-Instruct-GGUF es una cuantizacion Q4_K_M en formato GGUF del modelo instructivo hebreo DictaLM 3.0 de 1.7B parametros, publicado originalmente por Dicta (dicta-il). El repositorio, alojado bajo la cuenta aiBridge2027, mantiene una copia sin modificar de la cuantizacion realizada por EMD123 para que el asistente offline AIB de AI Bridge siga disponible. El archivo resultante ocupa 1,1 GB y es compatible con llama.cpp y wllama, lo que permite su ejecucion en navegador mediante WebGPU o CPU.

El modelo resuelve tareas de generacion de texto y conversacion en hebreo (codigo de idioma `he`) con instrucciones, y es relevante porque demuestra el despliegue de un LLM en local, sin servidor y sin salida de datos del dispositivo, una arquitectura practica para privacidad y uso sin conectividad. Cuenta con 1.720.574.976 parametros y licencia Apache-2.0, lo que facilita su integracion en productos derivados.

Al tratarse de un artefacto derivado y cuantizado, la mayor parte de los datos tecnicos del modelo (arquitectura, contexto, entrenamiento, benchmarks) corresponden al modelo base `dicta-il/DictaLM-3.0-1.7B-Instruct`, que no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 1,7B; no detallada en la informacion) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / wllama) |

Metadatos adicionales del repositorio: tamano de 1,1 GB, SHA-256 del archivo `68998faec0aee53a93ba116dd0a89e9857092a3e693578aff52502148a3d6707`, modelo base `dicta-il/DictaLM-3.0-1.7B-Instruct`, creado y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura, el proceso de entrenamiento, el volumen de tokens ni las tecnicas de alineacion (RLHF, DPO u otras) del modelo base DictaLM 3.0. Los datos disponibles indican unicamente que se trata de un modelo instructivo de 1,7B parametros del que deriva esta cuantizacion.

Esta publicacion es una cuantizacion Q4_K_M en GGUF, copia sin cambios de `EMD123/DictaLM-3.0-1.7B-Instruct-Q4_K_M-GGUF`, preparada para ejecucion con llama.cpp y wllama (WebGPU o CPU). No incorpora cambios de pesos ni afinado adicional respecto al archivo original cuantizado.

## Capacidades

- Generacion de texto y conversacion con instrucciones en hebreo (etiqueta de modelo instruct: `Instruct`).
- Ejecucion local en navegador mediante wllama con WebGPU o CPU, sin servidor y sin envio de datos fuera del dispositivo.
- Compatible con llama.cpp y con endpoints compatibles (`endpoints_compatible`).
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.
- Capacidad multilingue: solo hebreo (`he`) segun los metadatos.

## Casos de uso

- Asistente personal offline en el navegador: AIB, el asistente gratuito de AI Bridge, usa este archivo GGUF para responder en hebreo con WebGPU o CPU sin conexion a servidor, garantizando que ningun dato abandone el dispositivo.
- Procesamiento de documentos confidenciales en local: al ejecutarse completamente en el navegador o en equipo local con llama.cpp, es adecuado para resumir o redactar texto en hebreo sobre informacion sensible que no puede salir de la organizacion.
- Atencion al cliente en hebreo en entornos sin conectividad o conrequisitos de privacidad: puede desplegarse como asistente embebido que responde conversaciones en hebreo con inferencia local y latencia dependiente del hardware.
- Generacion y asistencia de redaccion en hebreo en aplicaciones web: la variante GGUF ligera (1,1 GB) puede integrarse en herramientas web progresivas mediante wllama sin infraestructura de backend GPU.
- Educacion y practica de idioma: el modelo instructivo en hebreo puede servir como tutor conversacional en entornos educativos locales, sin costes de API ni dependencia de servicios en la nube.
- Sistemas air-gapped: en redes aisladas o con normativa estricta de proteccion de datos, la ejecucion con llama.cpp sobre CPU/GPU domestica permite incorporar un asistente en hebreo sin conexion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 1,1 GB; con overhead de contexto y runtime de llama.cpp, se puede ejecutar en torno a 2-3 GB de memoria, aunque la cifra exacta no esta disponible en la informacion.
- GPU recomendadas: no disponibles. Al ser GGUF Q4_K_M de 1,7B, cabe en cualquier GPU de consumo actual con al menos 2-4 GB de VRAM, y tambien puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: si, cabe en la mayoria de GPUs de consumo y en navegadores con WebGPU, segun la model card (wllama, WebGPU o CPU).
- Opciones de despliegue: llama.cpp, wllama (WebGPU/CPU) y endpoints compatibles; el modelo original admitiria otras herramientas GGUF, no detalladas aqui.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AIB-DictaLM-3.0-1.7B-Instruct-GGUF | 1,7B | no disponible | GGUF Q4_K_M (1,1 GB) | Hebreo | Apache-2.0 | Repo de cuantizacion (0 descargas, 0 likes en los datos) |
| dicta-il/DictaLM-3.0-1.7B-Instruct (base) | 1,7B | no disponible | no disponible | Hebreo | Apache-2.0 | Hugging Face |
| EMD123/DictaLM-3.0-1.7B-Instruct-Q4_K_M-GGUF | 1,7B | no disponible | GGUF Q4_K_M | Hebreo | Apache-2.0 (segun la model card) | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada; la comparativa es, por tanto, solo de caracteristicas basicas.

## Limitaciones y advertencias

- Modelo orientado exclusivamente al hebreo (`he`); el rendimiento en castellano u otros idiomas no esta documentado y no puede asumirse.
- No se publican benchmarks ni evaluaciones de calidad en la informacion disponible, por lo que no hay evidencia cuantitativa de su rendimiento.
- Riesgo de alucinacion inherente a un LLM de 1,7B viceversa: no hay estudios publicados en la informacion que cuantifiquen su tasa de alucinacion.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; el impacto en calidad no esta medido en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que complica dimensionar aplicaciones que requieran ventanas extensas.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevantes, pero conviene conservar la atribucion a Dicta y el aviso de licencia.
- Este repositorio es una copia de una cuantizacion de terceros (EMD123) para mantener disponible un producto (AIB); no es mantenido por Dicta y cuenta con 0 descargas y 0 likes, por lo que no dispone de validacion comunitaria visible.
- La model card original menciona etiquetas think; no se detalla en la informacion proporcionada si la cuantizacion conserva un modo de razonamiento explicito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aiBridge2027/AIB-DictaLM-3.0-1.7B-Instruct-GGUF
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-1.7B-Instruct
- Cuantizacion original: https://huggingface.co/EMD123/DictaLM-3.0-1.7B-Instruct-Q4_K_M-GGUF
- Dicta: https://dicta.org.il
- Asistente AIB de AI Bridge: https://aibridge.co.il/free-agent/
