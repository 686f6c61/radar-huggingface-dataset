# IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored es una cuantizacion mixta de precision del checkpoint preview `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token, publicado por el usuario IndrasMirror. El modelo base pertenece a la familia Mistral 5 y esta disenado para ejecutarse en hardware de consumo (GPU RTX 40 series) con una ventana de contexto de 512K tokens.

La relevancia de esta ficha radica en dos aspectos: por un lado, demuestra que un MoE de 95B puede decodificar a 130-150 tok/s en un PC gaming con una RTX 4090 mas una RTX 3060 de 12 GB, gracias a una cuantizacion selectiva de expertos en formato EXL3 trellis (1,5 a 4 bits) combinada con MXFP4 y MXFP8; por otro, incorpora un sidecar de "uncensoring" aplicado en tiempo de ejecucion que elimina los rechazos del modelo original sin modificar los pesos. El repositorio ocupa 44,6 GB y requiere el motor Xolotl, no siendo compatible con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con MTP drafter y vision encoder |
| Parametros totales | 95B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 7B (A7B en la nomenclatura) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | EXL3 trellis (1,5 a 4 bits) para 9.617 de 14.848 expertos enrutados; MXFP4 para los 5.231 restantes; MXFP8 para atencion, expertos compartidos y head; ~3,0 bpw de media |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | `.xolotl` (formato propietario del motor Xolotl), mas sidecar `.abl2` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 14.848 expertos enrutados, de los cuales 9.617 han sido cuantizados a formatos EXL3 trellis entre 1,5 y 4 bits, mientras que los 5.231 restantes se mantienen en el MXFP4 original bit a bit. La eleccion del formato por experto se realiza midiendo la perdida de calidad de cada uno. La atencion, los expertos compartidos, la head, el encoder de vision y el MTP drafter permanecen en MXFP8. Esta estrategia de precision mixta permite reducir el peso a 44,6 GB manteniendo una divergencia KL de 0,018 frente al MXFP4 original sobre 841 posiciones de texto generado por el propio modelo, con un 98,0 % de coincidencia en el token top-1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El modelo incluye un MTP (Multi-Token Prediction) drafter para decodificacion especulativa, lo que explica las velocidades de decodificacion reportadas. El "uncensoring" se aplica en tiempo de ejecucion mediante el sidecar `abl/n-6-36.abl2`; si se omite, se obtiene el modelo stock sin modificar. Segun la model card, con el sidecar activo el modelo rechaza 0 de 30 prompts de prueba (frente a 30 de 30 del original) y 0 de 12 prompts inocuos.

## Capacidades

- Generacion de texto en modo conversacion y prosa, con velocidades de decodificacion de 133-156 tok/s en configuracion 4090 + 3060.
- Razonamiento multi-paso y modo "thinking" (la model card menciona etiquetas think en el texto generado del modelo).
- Generacion de codigo y llamadas a herramientas (tool calls), segun la evaluacion de calidad sobre posiciones que incluyen "thinking, answers, tool calls".
- Capacidades de vision mediante el encoder de vision incluido en el archivo de pesos.
- Contexto largo de hasta 512K tokens con KV cache en int8.
- Decodificacion especulativa mediante MTP drafting.
- Comportamiento "uncensored" opcional via sidecar en tiempo de ejecucion.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo local: con 512K tokens de ventana y 150 tok/s de decodificacion, el modelo puede mantener conversaciones multi-turno sobre documentos extensos (por ejemplo, 73.851 tokens de prompt leidos a 6.165 tok/s) sin salir de un PC con RTX 4090.
- Generacion de codigo asistida en IDE: el soporte de tool calls y la velocidad de decodificacion (142 tok/s en conversacion con contexto corto) permiten integrarlo en flujos de autocompletado y refactorizacion local, evitando enviar codigo propietario a APIs externas.
- Analisis de repositorios completos: la ventana de 512K tokens permite cargar arboles de codigo y documentacion extensa para tareas de resumen, busqueda semantica o generacion de tests sobre el conjunto.
- Procesamiento de documentos con vision: el encoder de vision incluido permite extraer informacion de capturas, diagramas o PDFs renderizados dentro del mismo pipeline de texto, sin un modelo OCR separado.
- Investigacion sobre cuantizacion de MoE: el repositorio documenta la seleccion por experto de formatos EXL3 y las metricas de divergencia KL, sirviendo como referencia reproducible para estudiar precision mixta en modelos de 95B.
- Evaluacion de seguridad y alineacion: la comparativa entre el modelo stock y la variante con sidecar (30/30 rechazos frente a 0/30) permite estudiar el efecto de intervenciones en tiempo de ejecucion sobre el comportamiento de rechazo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware local con 64 GB de RAM de sistema y ~35 GB para expertos, es adecuado para organizaciones que no pueden usar APIs en la nube.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son de velocidad y fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Divergencia KL frente a MXFP4 original (841 posiciones) | 0,018 |
| Coincidencia token top-1 | 98,0 % |
| Rechazos con sidecar (30 prompts) | 0/30 (original: 30/30) |
| Rechazos con sidecar en prompts inocuos (12) | 0/12 |
| Decode 4090 + 3060, prompt 6.994 tok | 133 tok/s |
| Decode 4090 + 3060, prompt 18.812 tok | 152 tok/s |
| Decode 4090 + 3060, prompt 73.851 tok | 150 tok/s |
| Decode 4090 sola, prompt 6.994 tok | 76 tok/s |
| Decode 4090 sola, prompt 18.763 tok | 99 tok/s |
| Decode 4090 sola, prompt 73.885 tok | 106 tok/s |
| Decode 4090 sola, contexto 15K sin sidecar | 142 tok/s (conversacion), 156 tok/s (prosa) |
| Decode MXFP4 original en 4090 sola | 97 tok/s (conversacion), 102 tok/s (prosa) |
| Lectura de prompt 4090 + 3060 | 4.794 a 6.165 tok/s |
| Lectura de prompt 4090 sola | 4.623 a 6.163 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el archivo de pesos ocupa 44,6 GB; la model card indica que se necesitan aproximadamente 35 GB de RAM para los expertos en una 4090 + 3060 o en una 4090 sola, con 64 GB de RAM de sistema como minimo sensato.
- GPU recomendadas: RTX 4090 (obligatoria como tarjeta principal, serie 40 en adelante) combinada con una RTX 3060 de 12 GB; cualquier reparto de tarjetas funciona siempre que la principal sea RTX 40 series.
- Cabe en GPU de consumo: si, en configuraciones RTX 4090 + RTX 3060 12 GB o RTX 4090 sola con 64 GB de RAM de sistema.
- Opciones de despliegue: exclusivamente el motor Xolotl (`xolotl-ada`), con codigo en `github.com/Indras-Mirror/Xolotl`, rama `src/ada`. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 133-152 tok/s en 4090 + 3060; 76-106 tok/s en 4090 sola con contexto largo; 142-156 tok/s en 4090 sola con contexto de 15K; lectura de prompt entre 4.623 y 6.165 tok/s. Tiempo de siguiente turno (~300-350 tokens nuevos): 0,7-0,9 s en 4090 + 3060 y 0,9-1,5 s en 4090 sola.
- Requiere configuracion de KV cache en int8 y MTP drafting para alcanzar las cifras reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored (este) | 95B totales / 7B activos | 512K | `.xolotl` / Xolotl | mistral-5-ecosystem-open-weight-license | Hugging Face (60 descargas, 1 like) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base MXFP4) | 95B totales / 7B activos | 512K | MXFP4 / Xolotl | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otros MoE de ~95B con ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para establecer comparativas de rendimiento frente a alternativas de la misma categoria; la unica comparativa documentada es la divergencia KL (0,018) y la coincidencia top-1 (98,0 %) frente al MXFP4 original del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion de un checkpoint **preview**, no de una version estable; el comportamiento puede cambiar en versiones posteriores del modelo base.
- La licencia `mistral-5-ecosystem-open-weight-license` exige licencia comercial a negocios de Model-as-a-Service y a empresas con ingresos superiores a 1.000 millones de dolares; revisar `LICENSE.md` antes de desplegar en produccion.
- El formato `.xolotl` y el sidecar `.abl2` solo funcionan con el motor Xolotl; no hay soporte para llama.cpp, Ollama, LM Studio ni, segun la informacion disponible, vLLM o TGI.
- La variante "uncensored" elimina los rechazos del modelo original (0/30 frente a 30/30); esto implica riesgos de contenido inapropiado o danino en produccion y requiere filtros adicionales si se expone a usuarios finales.
- La velocidad de decodificacion depende del texto: la aceptacion de borradores del MTP drafter varia segun el contenido.
- La cuantizacion introduce una divergencia KL de 0,018 frente al original; aunque baja, no es cero y puede afectar tareas sensibles.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; debe asumirse el riesgo tipico de los modelos de lenguaje de 95B sin datos de benchmarks.
- Requiere una GPU RTX 40 series como tarjeta principal; no funciona en series anteriores.
- El repositorio tiene muy poca traccion (60 descargas, 1 like) y fue creado en diciembre de 2026; el ecosistema de herramientas Xolotl es joven y poco contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Codigo de ejecucion Xolotl: https://github.com/Indras-Mirror/Xolotl/tree/main/src/ada
- Basalt (runtime Mistral 5 base): https://github.com/jesdga95/basalt
- Basalt-Ada (fork RTX 40): https://github.com/KurrynDev13/Basalt-Ada
- ExLlamaV3 (formato EXL3 trellis): https://github.com/turboderp-org/exllamav3
- Licencia: `LICENSE.md` dentro del repositorio de Hugging Face
