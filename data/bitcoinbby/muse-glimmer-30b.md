# bitcoinbby/Muse-Glimmer-30B

## Resumen

Muse Glimmer es un modelo de lenguaje causal de aproximadamente 30.000 millones de parametros (29,6B, incluyendo el codificador de percepcion), desarrollado por Meta Superintelligence Lab y publicado bajo licencia Apache 2.0. Se presenta como un modelo multimodal de tipo image-text-to-text, destilado a partir de Muse Spark y disenado especificamente para tareas agenticas autonomias ejecutables en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red.

El modelo combina un transformer causal denso con un codificador de percepcion ViT-G/14 de unos 1,8B de parametros, lo que le permite aceptar entradas intercaladas de texto e imagen y producir salida textual. Su ventana de contexto supera los 131.072 tokens, emplea un patron de atencion hibrido (tres capas locales y una global) con ventana deslizante de 2.048 tokens y atencion con compuertas, y esta optimizado para despliegue local mediante cuantizacion a 4 bits que reduce el modelo a menos de 20 GB.

La relevancia actual del modelo reside en su enfoque en agentes locales: uso fiable de herramientas, razonamiento multi-paso, recuperacion ante fallos de herramientas y compatibilidad con distintos scaffolds de orquestacion (OpenClaw, Hermes Agent). Ademas, incorpora decodificacion especulativa mediante un modelo borrador basado en DFlash que predice bloques de 16 tokens, con incrementos de velocidad medidos de hasta 3,1x en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (32GB VRAM), K-Quant-17GB (24GB VRAM); pesos comprimidos a ~4 bits |
| Idiomas soportados | Mas de 100 idiomas (segun model card); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura del modelo de lenguaje es un transformer causal denso de 52 capas con dimension oculta de 6.656, 32 cabezas de atencion de consulta y 2 de clave-valor (ratio GQA de 16:1), dimension de cabeza 128 y FFN de tipo SwiGLU con dimension intermedia de 19.968. El patron de atencion es hibrido y repetitivo [Local, Local, Local, Global] con ventana deslizante de 2.048 tokens y atencion con compuertas. La codificacion posicional emplea RoPE con theta de 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 entradas (200.000 tokens BPE mas 2.048 tokens especiales).

El codificador de percepcion es un ViT-G/14 de aproximadamente 1,8B de parametros, 50 capas, ancho 1.536 y tamano de parche 14, con un maximo de 4.096 tokens visuales por imagen. Los datos de entrenamiento son contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 4 de enero de 2026. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion destacable, el modelo incluye un borrador de decodificacion especulativa basado en DFlash, un modelo de difusion de bloques que predice bloques de 16 tokens en un solo paso hacia delante y que el modelo principal verifica en paralelo.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, manteniendo planes coherentes en flujos de trabajo extendidos.
- Comprension multimodal de entrada: acepta texto e imagenes intercaladas (capturas de pantalla, graficos, documentos) y produce salida textual.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos prolongados.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds de orquestacion de agentes como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable, con distintos niveles de intensidad para equilibrar calidad y velocidad.
- Capacidades multilingues entrenadas sobre mas de 100 idiomas.
- Ejecucion local sin infraestructura en la nube ni acceso a red.

## Casos de uso

- Agentes de escritorio locales: el modelo puede interpretar capturas de pantalla y documentos mediante su codificador de percepcion y ejecutar acciones encadenadas con herramientas, todo dentro de un equipo de 24-32 GB de VRAM.
- Automatizacion de tareas de desarrollo (SWE-Bench): escritura y depuracion de codigo dentro de scaffolds de agentes, con capacidad de reintentar cuando una herramienta falla.
- Busqueda profunda y sintesis documental (DeepSearch QA): razonamiento multi-paso sobre contexto de 131.072+ tokens para recorrer y resumir grandes volumenes de informacion.
- Orquestacion de herramientas MCP (MCP-Atlas): invocacion de funciones con esquemas precisos en flujos de trabajo extendidos, adecuada para integraciones de servidores MCP.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso y posible entrada de imagenes adjuntas por parte del usuario.
- Asistentes offline y entornos aislados: despliegue en equipos sin conectividad de red gracias a la ejecucion local y a la licencia permisiva.
- Analisis de documentos y graficos: extraccion de informacion de informes con tablas y figuras mediante el encoder visual y razonamiento posterior.

## Benchmarks y rendimiento

La model card menciona evaluaciones en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no publica los valores numericos obtenidos. Los unicos datos cuantitativos disponibles son de velocidad y degradacion por cuantizacion.

| Metrica | Resultado |
|---|---|
| Degradacion K-Quant-Dynamic (32GB VRAM) | 0,2% (media de 15 benchmarks) |
| Degradacion K-Quant-17GB (24GB VRAM) | 1,0% (media de 15 benchmarks) |
| RTX 5090, sin especulacion | 74,9 tok/s |
| RTX 5090, con DFlash | 233,4 tok/s (3,1x) |
| Apple M4 Max, sin especulacion | 23,7 tok/s |
| Apple M4 Max, con DFlash | 37,8 tok/s (1,5x) |
| Apple M5 Max, sin especulacion | 26,6 tok/s |
| Apple M5 Max, con DFlash | 50,2 tok/s (1,8x) |

No se han publicado resultados numericos de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM para precision completa: aproximadamente 64 GB.
- VRAM con K-Quant-Dynamic: 32 GB.
- VRAM con K-Quant-17GB: 24 GB, dejando margen para cache KV, codificador de percepcion y borrador especulativo.
- GPU recomendadas: Nvidia RTX 5090 (medida oficial), configuraciones de 24-32 GB; Apple Silicon M4 Max y M5 Max soportados.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o 32 GB con cuantizacion de 4 bits.
- Opciones de despliegue: libreria transformers; la model card no detalla soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: hasta 233,4 tok/s en RTX 5090 con especulacion DFlash y batch size 1 en modo greedy.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks de calidad en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con modelos de tamano o tarea similares.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B | 131.072+ | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse con datos de productos y servicios de Meta, pueden persistir sesgos derivados de esas fuentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la recuperacion ante fallos de herramientas no elimina errores factuales.
- El corte de conocimiento es el 4 de enero de 2026, por lo que no dispone de informacion posterior.
- Aunque se afirma soporte de mas de 100 idiomas, no se detalla la calidad por idioma ni la lista concreta.
- La cuantizacion a 4 bits introduce una degradacion medida de hasta el 1,0% en la media de 15 benchmarks, lo que puede afectar a tareas sensibles a la precision.
- Los requisitos de 24-32 GB de VRAM limitan el despliegue a hardware de gama alta de consumo o profesional.
- No se especifican en la informacion disponible los terminos adicionales de uso aceptable mas alla de la licencia Apache 2.0.
- No se detallan en la model card los datos de entrenamiento en cuanto a volumen de tokens ni el proceso de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/bitcoinbby/Muse-Glimmer-30B
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Referencia adicional citada en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
