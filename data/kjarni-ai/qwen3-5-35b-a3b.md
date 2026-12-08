# kjarni-ai/Qwen3.5-35B-A3B

## Resumen

Qwen3.5-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Qwen (Alibaba Cloud), disenado para tareas de chat, razonamiento, generacion de codigo y uso de herramientas. Cuenta con 35.951.822.704 parametros totales, de los cuales aproximadamente 3.000 millones se activan por token, lo que le permite ofrecer una latencia propia de un modelo mucho mas pequeno que su tamano nominal. Esta ficha concreta es un espejo de los pesos originales publicado por kjarni-ai, sin modificaciones en safetensors, configuracion, tokenizer ni plantilla de chat.

El repositorio incluye tanto los pesos completos en safetensors (71,9 GB) como una cuantizacion Q4_K_M en GGUF (22,0 GB), esta ultima procedente de Unsloth y copiada sin cambios. El modelo esta pensado para ejecutarse localmente mediante la libreria nativa Kjarni, que no requiere runtime de Python, servidor ni servicio en la nube. La licencia es Apache 2.0, igual que la del modelo original.

La relevancia de esta ficha radica en que permite desplegar un MoE de 35B con ventana de contexto de 262.144 tokens en hardware de gama alta de consumo, gracias a la cuantizacion de 4 bits y a la arquitectura hibrida de atencion que reduce el coste de contextos largos. No obstante, conviene senalar que Kjarni solo ejecuta la parte de texto del modelo; las capacidades de vision y video del original no estan disponibles en esta integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet linear attention + full attention, proporcion 3:1) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | 201 idiomas y dialectos (segun Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE). Sus capas combinan Gated DeltaNet linear attention con atencion completa en una proporcion de tres a uno, lo que abarata el coste computacional en contextos largos y permite sostener la ventana de 262.144 tokens sin el crecimiento cuadratico tipico de la atencion completa. Con 35.951.822.704 parametros totales y unos 3.000 millones activos por token, el modelo mantiene la capacidad de un 35B pero con el coste de inferencia de un modelo mucho menor.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la ficha original de Qwen para esos datos. Esta ficha de kjarni-ai no modifica los pesos, la configuracion, el tokenizer ni la plantilla de chat respecto al original en la revision `2508b2437e382c605eb0fc52b83f5545960f6b4a`. La cuantizacion Q4_K_M procede de Unsloth en la revision `bc014a17be43adabd7066b7a86075ff935c6a4e2`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento paso a paso mediante modo de pensamiento (etiquetas think), desactivado por defecto en Kjarni y activable con `--think`.
- Generacion de codigo y resolucion de problemas de programacion.
- Uso de herramientas y function calling (el modelo original esta entrenado para tool use).
- Razonamiento multi-paso y flujos de agente.
- Soporte multilingue amplio: 201 idiomas y dialectos segun Qwen.
- Capacidades de vision y video en el modelo original, no disponibles en la integracion de Kjarni.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones prolongadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a su ventana de 262.144 tokens, manteniendo coherencia en sesiones extensas sin truncar el contexto.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o sugerencias de parches, con la ventaja de ejecutarse localmente sin enviar codigo a la nube.
- Asistente de documentacion tecnica: con contexto largo puede procesar manuales completos, repositorios o especificaciones y responder preguntas citando secciones concretas.
- Razonamiento sobre bases de codigo: el modo de pensamiento permite descomponer tareas de depuracion o refactorizacion en pasos, util para agentes que iteran sobre un problema.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con Kjarni de forma local (sin Python ni servidor), encaja en infraestructuras donde los datos no pueden salir del perimetro.
- Traduccion y procesamiento multilingue: con 201 idiomas, sirve para localizacion de contenido o resumen de documentos en multiples lenguas.
- Prototipado rapido en multiples lenguajes: la libreria Kjarni ofrece bindings en Python, Rust, C#, C++ y Go, lo que facilita integrar el modelo en stacks heterogeneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha original de Qwen para datos de rendimiento y ajustes recomendados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB con cuantizacion Q4_K_M; los pesos completos en safetensors ocupan 71,9 GB.
- GPU recomendadas: se necesita una GPU con mas de 22 GB de VRAM para la version de 4 bits, como A100, H100, RTX 4090 (24 GB) o RTX 3090 (24 GB); para pesos completos se requiere hardware de mayor capacidad (A100 80 GB o multiples GPU).
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con la cuantizacion Q4_K_M, dejando margen de memoria para el contexto.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go); el repositorio incluye GGUF compatible con el ecosistema GGUF, aunque la model card solo documenta el uso via Kjarni.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo declara que responde mas rapido de lo que sugiere su tamano gracias a los aproximadamente 3.000 millones de parametros activos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (esta ficha) | 35,95 B | ~3 B | 262.144 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-35B-A3B (original) | 35,95 B | ~3 B | 262.144 | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-35B-A3B-GGUF | 35,95 B | ~3 B | 262.144 | Apache 2.0 | Hugging Face (GGUF) |

Las tres entradas corresponden al mismo modelo base; la diferencia estriba en el formato de pesos y en la integracion. No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; se recomienda consultar la ficha original de Qwen.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas en esta ficha.
- Limitaciones de contexto o idioma: aunque el modelo soporta 262.144 tokens y 201 idiomas, el rendimiento en contextos muy largos o idiomas de bajos recursos puede degradarse; no hay datos disponibles al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; la model card indica que Kjarni y este alojamiento no estan afiliados ni respaldados por Qwen ni Alibaba Cloud.
- Caveat para produccion: Kjarni solo ejecuta la parte de texto; las capacidades de vision y video del original no estan disponibles. El modo de pensamiento esta desactivado por defecto y debe activarse explicitamente.
- Dependencia de la libreria Kjarni: el despliegue documentado requiere esta libreria nativa; no se detallan integraciones con vLLM, llama.cpp u otros servidores de inferencia.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/kjarni-ai/Qwen3.5-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Instalacion de Kjarni (script): https://kjarni.ai/install.sh
- Instalacion de Kjarni (Windows): https://kjarni.ai/install.ps1
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
