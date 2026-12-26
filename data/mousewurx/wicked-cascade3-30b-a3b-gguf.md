# MouseWurX/Wicked-Cascade3-30B-A3B-GGUF

## Resumen

Wicked-Cascade3-30B-A3B-GGUF es una cuantización GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, orientado a generación de código y flujos agénticos. El trabajo lo publica MouseWurX y emplea una metodología propia denominada WickTrim, basada en calibración con imatrix y precisión mixta (MXFP4, Q2_0, IQ4_NL, Q5_0), cuyo objetivo es reducir el error de cuantización frente a las conversiones estándar de llama.cpp a igualdad de tamaño en disco.

El modelo base tiene 31.577.940.288 parámetros totales en una arquitectura MoE de tipo Nemotron-H (hybrid), con aproximadamente 3.000 millones de parámetros activos por token según la denominación A3B. Esta ficha se centra en el artefacto GGUF publicado el 21 de diciembre de 2026, con el repositorio actualizado el 26 de diciembre de 2026 y 14.033 descargas registradas. El interés práctico reside en que permite ejecutar un modelo MoE de 30B en GPUs de consumo de 16 GB o menos mediante archivos de 14,3 a 22,6 GB.

El autor declara que los archivos son solo de texto, que se ejecutan con llama.cpp (y aplicaciones basadas en él) siempre que soporte el modelo y los tipos Q2_0 y MXFP4, y que no se trata de una versión oficial de NVIDIA. La licencia del artefacto es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo Nemotron-H (familia Nemotron-Labs-Cascade-3), según etiquetas nemotron_h y moe |
| Parametros totales | 31.577.940.288 |
| Parametros activos | ~3B por la denominación A3B (cifra exacta no disponible) |
| Longitud de contexto | No disponible en la publicación; el ejemplo de llama-server usa `-c 32768`, configurable por el usuario |
| Tipos de cuantizacion | MXFP4, Q2_0, IQ4_NL, Q5_0 y precisión mixta (mixed-precision); archivos de 14,3 / 15,2 / 16,0 / 17,0 / 18,0 / 18,9 / 22,6 GB |
| Idiomas soportados | No disponible (solo se indica que los archivos manejan texto) |
| Licencia | OpenMDW-1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (repo de 151,9 GB con múltiples variantes) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base, Nemotron-Labs-Cascade-3-30B-A3B, emplea una topología de mezcla de expertos (MoE) de 31,58 mil millones de parámetros totales y aproximadamente 3 mil millones activos, etiquetada como Nemotron-H, lo que apunta a una arquitectura híbrida propia de NVIDIA dentro de su familia Nemotron. Las etiquetas del repositorio confirman el uso de MoE y de la línea nemotron_h, pero la model card del usuario no describe capas, número de expertos, cabeza de atención ni política de enrutamiento; esos detalles no están disponibles en la información proporcionada.

Las consideraciones de entrenamiento del modelo base (volumen de tokens, composición del dataset, RLHF o DPO) tampoco aparecen en la información disponible. La contribución técnica del artefacto GGUF es la cuantización WickTrim, un proceso de calibración con imatrix y asignación de precisión mixta (combinando MXFP4 y Q2_0) que, según las mediciones del autor sobre texto de Wikipedia y código, reduce el error frente a las cuantizaciones estándar de llama.cpp a igualdad de tamaño: 0,125 frente a 0,572 en el archivo de 14,3 GB, y 0,032 frente a 0,032 en el de 22,6 GB (equivalencia en Wikipedia, 9 % menos de error en código). El error se define como la divergencia del siguiente token respecto al modelo completo.

## Capacidades

- Generación de texto en modo conversacional (etiqueta conversational).
- Programación asistida y "agentic coding", según las etiquetas del repositorio.
- Razonamiento agéntico multietapa, orientado a tareas de código y flujos de agentes.
- Tool calling y function calling: no se documenta en la model card, aunque el modelo base está orientado a agentes.
- Capacidades multilingües: no disponible.
- Visión, audio o multimodalidad: no disponible; el autor indica explícitamente que los archivos manejan solo texto.
- Modo de razonamiento visible: no documentado en la información disponible.

## Casos de uso

- Autocompletado y generación de código en editor local: con archivos de 14,3 a 18 GB y cuantización MXFP4 o IQ4_NL se puede ejecutar en una RTX 4090 o RTX 4080 de 16 GB, manteniendo latencias de interacción si se limita la ventana a 32K o menos.
- Asistente de programación vía llama-server: exponer la API OpenAI-compatible de llama.cpp y conectarla a extensiones tipo Continue o Cline para tareas de edición y refactorización.
- Agentes de ejecución de herramientas en pipeline de CI: el modelo base es un modelo de código y agentes, por lo que puede encadenarse a llamadas de herramientas para tareas de corrección de parches o análisis de diffs.
- Despliegue on-premise con soberanía de datos: al ser GGUF y ejecutarse con llama.cpp, se puede aislar en un contenedor sin GPU de datacenter, manteniendo los repositorios de código dentro de la infraestructura propia.
- Evaluación y experimentación de cuantizaciones: si se está comparando precisión de cuantizaciones, los archivos de este repositorio ofrecen una referencia medida frente a los de Xylolabs, mradermacher, FiskQ o netprojects.
- Prototipado de razonadores MoE en estación de trabajo: permite medir comportamiento de un MoE de 31,6B con ~3B activos en hardware de consumo antes de invertir en despliegue sobre A100/H100.
- Bases de documentación técnica y generación de pruebas unitarias: uso de contexto de hasta 32K tokens para leer módulos completos y proponer tests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni datos equivalentes en la model card). El único dato cuantitativo publicado es el error de cuantización frente al modelo completo, medido como divergencia del siguiente token:

| Archivo | Tamano | Error Wikipedia | Error codigo | Error llama.cpp estandar |
|---|---|---|---|---|
| 14.3GB-MXFP4 | 14,3 GB | 0,125 | 0,054 | 0,572 / 0,246 |
| 15.2GB-MXFP4 | 15,2 GB | 0,113 | 0,048 | no disponible |
| 16.0GB-MXFP4 | 16,0 GB | 0,098 | 0,042 | no disponible |
| 17.0GB-MXFP4 | 17,0 GB | 0,078 | 0,032 | no disponible |
| 18.0GB-MXFP4 | 18,0 GB | 0,053 | 0,024 | 0,075 / 0,028 |
| 18.9GB-IQ4_NL | 18,9 GB | 0,037 | 0,015 | 0,040 / 0,016 |
| 22.6GB-Q5_0 | 22,6 GB | 0,032 | 0,012 | 0,032 / 0,013 |

## Requisitos de hardware

- VRAM estimada: el archivo más pequeño (14,3 GB) cabe al límite en 16 GB; el archivo de 18,9 GB encaja con espacio para KV cache en GPUs de 24 GB; el archivo de 22,6 GB requiere 24 GB y ventanas reducidas o descarga parcial de capas.
- GPUs recomendadas: RTX 4090 / RTX 4080 Super (24 y 16 GB) para archivos de 14,3 a 18,9 GB; A100 40 GB o H100 para archivos de 22,6 GB con contexto amplio; GPUs de 16 GB como RTX 4060 Ti 16 GB o RTX 5080 16 GB permiten el archivo de 14,3 GB con `-c` reducido.
- Configuración de referencia: `llama-server -m Wicked-Cascade3-30B-A3B-14.3GB-MXFP4.gguf --jinja -ngl 99 -c 32768`, con la recomendación del autor de reducir `-c` si falta memoria.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en él que soporten el modelo y los tipos Q2_0 y MXFP4; el tag endpoints_compatible sugiere compatibilidad con endpoints estándar.
- Latencia y throughput: no disponibles en la información proporcionada.
- Al ser MoE con ~3B activos, la carga será mayoritariamente de memoria: se recomienda `-ngl` alto (99 en el ejemplo) y verificar soporte real de Q2_0 y MXFP4 en la versión de llama.cpp antes de desplegar.

## Comparativa con modelos similares

Comparación con otras cuantizaciones GGUF del mismo modelo base, con los datos de error publicados por el autor:

| Archivo | Origen | Tamano | Error Wikipedia | Error codigo |
|---|---|---|---|---|
| Wicked 18.9GB-IQ4_NL | MouseWurX | 18,9 GB | 0,037 | 0,015 |
| IQ4_NL_M | Xylolabs | 18,9 GB | 0,040 | 0,017 |
| Wicked 18.0GB-MXFP4 | MouseWurX | 18,0 GB | 0,053 | 0,024 |
| IQ4_XS | Xylolabs | 17,9 GB | 0,081 | 0,035 |
| i1 IQ4_XS | mradermacher | 18,0 GB | 0,118 | 0,054 |
| Wicked 17.0GB-MXFP4 | MouseWurX | 17,0 GB | 0,078 | 0,032 |
| Q3_M | Xylolabs | 17,0 GB | 0,105 | 0,045 |
| MXFP4 | FiskQ (0xref) | 17,1 GB | 0,099 | 0,054 |
| Wicked 16.0GB-MXFP4 | MouseWurX | 16,0 GB | 0,098 | 0,042 |
| LayerFit Q2_0_L | netprojects | 16,0 GB | no disponible | no disponible |

Los datos de Unsloth e ISTA DASLab para este modelo no están disponibles según el autor. El prompt del usuario indica que no hay un archivo GSQ-RCO público de referencia con el que comparar.

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA; NVIDIA no respalda este artefacto.
- Solo maneja texto; no se documentan capacidades multimodales.
- Rendimiento real del modelo base: no hay benchmarks publicados en la información disponible, por lo que conviene validar calidad en tareas propias antes de usarlo en producción.
- La función de error del autor mide divergencia de siguiente token sobre Wikipedia y código, no calidad aguas abajo en tareas como HumanEval; puede no correlacionarse con exactitud en tareas complejas.
- Requiere una versión de llama.cpp que soporte el modelo Nemotron-H y los tipos Q2_0 y MXFP4; en versiones sin soporte no cargará o fallará.
- Licencia OpenMDW-1.1: antes de uso comercial conviene revisar los términos en el enlace oficial y las condiciones del modelo base.
- Idiomas soportados no declarados; el comportamiento en castellano o en idiomas distintos del inglés no está verificado.
- Sesgos y riesgo de alucinación del modelo base no documentados en la información disponible; se recomienda supervisión humana en flujos agénticos.
- Ventana de contexto oficial no declarada en el repositorio; el ejemplo usa 32K y se debe ajustar al hardware.
- Archivos pequeños (14,3 GB) implican mayor error (0,125 en Wikipedia); la elección de variante debe alinearse con la tolerancia a desviación de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Wicked-Cascade3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Paper técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Cuantización Xylolabs: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Cuantización mradermacher: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- Cuantización FiskQ: https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF
- Cuantización netprojects: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
