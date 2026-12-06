# magnitudedev/Ergo-GGUF

## Resumen

Ergo-GGUF es la distribución cuantizada del modelo Amazon Ergo, un transformer de mezcla de expertos (MoE) desarrollado por Amazon (bajo el identificador Amazon-FMR) y empaquetado por Magnitude para su ejecución local en estaciones de trabajo y equipos de consumo. Con 1,106 billones de parámetros totales y 54,9 mil millones activos por token, Ergo emplea 64 capas y 256 expertos enrutados con top-8, lo que lo sitúa en la categoría de modelos de escala frontera pero con un coste de cómputo por token propio de un modelo de decenas de miles de millones.

El problema que aborda esta distribución es el de hacer viable la inferencia local de un modelo de más de un billón de parámetros: Magnitude ofrece tres niveles de precisión (IQ2_XXS de 303,5 GB, IQ2_S de 384,1 GB y MXFP4 de 599,8 GB) que permiten transmitir los expertos enrutados desde NVMe a velocidades de 2,1 a 2,4 veces superiores al empaquetado de 4 bits, manteniendo una concordancia con BF16 del 99,85 % y 99,94 % respectivamente según la métrica EAR@10 del autor.

La relevancia actual radica en su combinación de cuantización de 2 bits con rotación Hadamard por bloques de 256 (RHT256), que evita el colapso de valores atípicos típico de la cuantización agresiva, junto con un borrador de decodificación especulativa dedicado (Ergo-DSpark en BF16, 6,48 GB). No obstante, el formato está diseñado específicamente para el runtime Magnitude y no es compatible con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados, top-8) |
| Parametros totales | 1.106.268.159.744 (1,106 B) |
| Parametros activos | 54,9 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (2,06 bpw), IQ2_S (2,65 bpw), MXFP4 (4,25 bpw); proyecciones no enrutadas y embeddings en MXFP8; drafter DSpark en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | GGUF (7-13 shards según variante) + GGUF BF16 para el drafter |

## Arquitectura y entrenamiento

Ergo es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y enrutamiento top-8, con 1,106 billones de parámetros totales de los que 54,9 mil millones se activan por token. La distribución de Magnitude conserva las proyecciones 2D no enrutadas y los embeddings en MXFP8 (códigos F8_E4M3 en los tensores de peso con escalas UE8M0 en tensores separados), mientras que los expertos enrutados se almacenan en IQ2_XXS o IQ2_S dentro de la base de entrada RHT256 (rotación Hadamard aleatorizada por bloques de 256, con metadatos `magnitude.input_basis.*`). La variante MXFP4 es un reempaquetado sin pérdida de los expertos MXFP4 publicados por Amazon.

La innovación técnica principal es la aplicación de RHT256 a los expertos enrutados para eliminar el colapso de valores atípicos que sufre la cuantización ingenua a 2 bits, combinada con un borrador de decodificación especulativa independiente (Ergo-DSpark, BF16, 6,48 GB) que se empareja automáticamente con las tres variantes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en la model card).
- Razonamiento y generación de código en precisiones IQ2_S y MXFP4, con concordancia BF16 del 99,94 % y referencia sin pérdida respectivamente.
- Decodificación especulativa mediante el drafter DSpark, que acelera la generación token a token.
- Compatibilidad con endpoints OpenAI y Anthropic a través del servidor local de Magnitude (puerto 10100), lo que habilita tool calling y flujos de agente en las herramientas conectadas (Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi, Cline).
- Ejecución local con streaming de expertos desde NVMe, pensada para estaciones de trabajo con 48 GB de RAM en Mac y GPUs de 32-64 GB.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en editores y agentes de programación (Claude Code, Cline, Codex) mediante los endpoints compatibles OpenAI y Anthropic que expone Magnitude, aprovechando la variante IQ2_S para preservar calidad en código con 216 GB menos de disco que MXFP4.
- Estaciones de trabajo con GPU de 32-64 GB: la variante IQ2_XXS (303,5 GB) permite ejecutar un modelo de escala frontera transmitiendo expertos desde NVMe con una velocidad 2,1-2,4 veces superior a MXFP4, adecuada para prototipado e investigación local.
- Servidores headless y contenedores: la CLI de Magnitude y su imagen Docker permiten desplegar Ergo como servicio de inferencia con API compatible, útil para equipos que quieren un endpoint interno de generación de texto sin depender de la nube.
- Conversación multi-turno en inglés: el modelo está etiquetado como conversacional y su drafter especulativo reduce la latencia percibida en chat interactivo.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir el impacto de IQ2_XXS frente a IQ2_S y MXFP4 sobre las mismas tareas, dado que las tres variantes parten del mismo modelo base y comparten el drafter.
- Agentes multi-paso con herramientas: la compatibilidad con conexiones de agentes (OpenCode, Hermes, OpenClaw) permite orquestar flujos que combinan razonamiento y llamadas a funciones sobre el servidor local.
- Reproducción de investigación sobre MoE a gran escala: el empaquetado documenta explícitamente la base de entrada RHT256 y los tensores de escala MXFP8, lo que facilita estudiar técnicas de cuantización extrema en modelos de más de un billón de parámetros.

## Benchmarks y rendimiento

| Metrica | IQ2_XXS | IQ2_S | MXFP4 |
|---|---|---|---|
| Tamano | 303,5 GB (7 shards) | 384,1 GB (8 shards) | 599,8 GB (13 shards) |
| Bits por peso efectivos | 2,06 | 2,65 | 4,25 |
| Aceleracion NVMe en M4 Pro vs MXFP4 | 2,1x - 2,4x | 1,6x - 1,7x | 1,0x (referencia) |
| Concordancia con BF16 (EAR@10) | 99,85 % | 99,94 % | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son los de concordancia con BF16 y velocidad de streaming NVMe reportados por el autor del empaquetado.

## Requisitos de hardware

- VRAM/RAM: el modelo no cabe completo en memoria en ningún caso práctico; el streaming de expertos desde NVMe es el modo de funcionamiento previsto (uso de SSD del 93-94 %).
- Macs con 48 GB de RAM unificada: escenario objetivo citado por el autor, con las tres variantes.
- GPUs de 32-64 GB: escenario objetivo citado para estaciones de trabajo con GPU.
- Disco: 303,5 GB (IQ2_XXS), 384,1 GB (IQ2_S) o 599,8 GB (MXFP4), más 6,48 GB del drafter DSpark en BF16.
- Despliegue: exclusivamente mediante el runtime Magnitude (aplicación de escritorio, CLI `magnitude serve` o Docker). llama.cpp estándar no soporta los tensores de escala MXFP8 separados ni la rotación RHT256 en línea.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo; solo aceleraciones relativas frente a MXFP4 en un M4 Pro.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de más de un billón de parámetros con distribución GGUF para ejecución local), por lo que no es posible establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia sin inventar datos.

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Compatibilidad: no funciona con llama.cpp estándar ni con Ollama; requiere el runtime Magnitude, lo que limita la portabilidad y crea dependencia de un proveedor.
- Licencia: amazon-ergo-open-weight-license, una licencia de pesos abiertos con condiciones específicas; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Cuantización agresiva: IQ2_XXS pierde un 0,15 % de concordancia con BF16 frente a IQ2_S, lo que puede afectar a tareas sensibles a la precisión como código o matemáticas.
- Requisitos de disco y E/S: entre 303 y 600 GB de almacenamiento y un SSD NVMe rápido son imprescindibles; el rendimiento depende críticamente de la velocidad del almacenamiento.
- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con contextos largos.
- Fecha de creación del repositorio (2026-12-02) y número de likes (1): metadatos que conviene verificar antes de adoptar el modelo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/magnitudedev/Ergo-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Web de Magnitude: https://magnitude.dev
- Descarga de Magnitude: https://magnitude.dev/download
- Documentación: https://docs.magnitude.dev
- Instalación solo CLI: https://docs.magnitude.dev/installation/cli-only
- Instalación con Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
