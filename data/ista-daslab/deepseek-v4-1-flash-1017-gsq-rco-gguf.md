# ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF no uniformes de **DeepSeek-V4.1-Flash-1017**, un modelo de mezcla de expertos (MoE) disperso de 763,2 mil millones de parámetros desarrollado por DeepSeek. La cuantización ha sido producida por el laboratorio DASLab del Institute of Science and Technology Austria (ISTA) mediante dos técnicas propias: GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization), que asignan un tipo de cuantización distinto a cada tensor en función de su sensibilidad, sujeto a un presupuesto de tamaño total.

El modelo base emplea 384 expertos enrutados por capa (6 activos por token) y una ventana de contexto de 1 millón de tokens. La particularidad de esta ficha es que se distribuyen tres builds (IQ1_M a 1,75 bpw, IQ2_XXS a 2,00 bpw e IQ2_XS a 2,25 bpw) que comprimen el backbone de 551,9B parámetros a entre 120 y 155 GB, mientras que las dos tablas de búsqueda Engram (196,6B parámetros) se almacenan aparte en un único fichero compartido a IQ4_NL.

La relevancia práctica es alta: con la herramienta Strata, cada build puede ejecutarse en una única GPU con 12 GB de VRAM, lo que hace viable en hardware de consumo un modelo que en precisión completa requeriría infraestructura de centro de datos. La licencia MIT facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (384 expertos enrutados por capa, 6 activos por token) con tablas Engram |
| Parámetros totales | 763,2B (551,9B en backbone + 196,6B en tablas Engram) |
| Parámetros activos | 6 de 384 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | IQ1_M (1,75 bpw), IQ2_XXS (2,00 bpw), IQ2_XS (2,25 bpw); Engram a IQ4_NL (4,50 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards de backbone + 1 shard Engram enlazado) |

## Arquitectura y entrenamiento

DeepSeek-V4.1-Flash-1017 es un modelo de mezcla de expertos disperso con 763,2B parámetros totales. Cada capa contiene 384 expertos enrutados, de los cuales se activan 6 por token. El modelo incorpora además dos tablas de búsqueda Engram (196,6B parámetros) que no son pesos de matmul y que se mantienen a tipo fijo en todas las builds. La ventana de contexto es de 1M tokens.

El entrenamiento del modelo base no está detallado en la información disponible. Lo que sí se documenta es el proceso de cuantización posterior: GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total, reformulando la restricción como una variedad riemanniana suave en el espacio de logits que permite optimización basada en gradientes directamente sobre la pérdida de la tarea. El resultado es una asignación de precisión por tensor (no por experto, algo que GGUF no puede expresar) que concentra la mayor parte de la libertad de presupuesto en los expertos enrutados, que dominan el recuento de parámetros.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento y resolución de problemas matemáticos (evaluado en AIME25).
- Razonamiento científico y de conocimiento avanzado (evaluado en GPQA-Diamond).
- Generación de código (evaluado en LiveCodeBench v6).
- Capacidad multimodal de imagen, según la nota de actualización que indica que los ficheros cargan en llama.cpp b11870 o superior "including images".
- Soporte de contexto largo de hasta 1M tokens.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Ejecución local en GPU de consumo**: con Strata, cualquiera de las tres builds funciona en una única GPU con 12 GB de VRAM, lo que permite desplegar un modelo de 763B en un equipo personal o en una estación de trabajo con una RTX 4090 o similar.
- **Análisis de documentos extensos**: la ventana de 1M tokens permite procesar libros completos, expedientes legales o bases de código enteras en una sola pasada sin fragmentación ni pérdida de contexto entre fragmentos.
- **Asistente de código en pipelines de CI/CD**: el rendimiento en LiveCodeBench v6 lo hace adecuado para revisión automática de código, generación de tests y corrección de errores en integración continua.
- **Razonamiento matemático y científico**: los resultados en AIME25 y GPQA-Diamond lo sitúan como candidato para tutoría matemática, verificación de demostraciones y respuesta a preguntas de nivel universitario en ciencias.
- **Investigación sobre cuantización**: el repositorio sirve como caso de estudio reproducible de GSQ y RCO, con código disponible en GitHub, para investigadores que quieran comparar cuantización no uniforme frente a uniforme a 2 bits.
- **Despliegue en entornos con presupuesto de VRAM ajustado**: la build IQ1_M (231,32 GB totales) es la opción más ligera para servidores con memoria limitada, mientras que IQ2_XXS se recomienda por ser la más cercana al modelo base.
- **Prototipado de agentes conversacionales multi-turno**: el pipeline text-generation y el formato GGUF permiten integrarlo en llama.cpp y en servidores compatibles para experimentar con diálogos largos.

## Benchmarks y rendimiento

La model card incluye una gráfica comparativa ("Base model vs GSQ-RCO quants on AIME25, GPQA-Diamond and LiveCodeBench v6"), pero los valores numéricos concretos no están presentes en la información textual proporcionada. Por tanto, no se reproducen cifras.

| Benchmark | Base model | IQ1_M | IQ2_XXS | IQ2_XS |
|---|---|---|---|---|
| AIME25 | no disponible | no disponible | no disponible | no disponible |
| GPQA-Diamond | no disponible | no disponible | no disponible | no disponible |
| LiveCodeBench v6 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: según la model card, cada build puede ejecutarse en una única GPU con 12 GB de VRAM usando Strata. Los tamaños en disco de cada build son: IQ1_M 231,32 GB, IQ2_XXS 248,84 GB e IQ2_XS 265,83 GB (backbone + Engram).
- **GPU recomendadas**: no se especifican modelos concretos en la información disponible; la única referencia es la ejecución en una GPU de 12 GB con Strata.
- **Cabe en GPU de consumo**: sí, según la afirmación de 12 GB de VRAM; no se detallan modelos concretos.
- **Opciones de despliegue**: llama.cpp (versión b11870 o superior), que carga el fichero Engram como shard 6 mediante un enlace simbólico; Strata para la ejecución en GPU única.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa natural sería frente al modelo base sin cuantizar (deepseek-ai/DeepSeek-V4.1-Flash-1017) y frente a cuantizaciones GGUF uniformes del mismo modelo, pero no se aportan cifras de rendimiento ni de tamaño para esas alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | 763,2B | 1M | no disponible | no disponible |
| Este repo (GSQ-RCO GGUF) | 763,2B (551,9B backbone + 196,6B Engram) | 1M | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Cuantización extrema**: las builds operan a 1,75-2,25 bits por peso en el backbone, muy por debajo de la precisión completa; aunque GSQ y RCO reducen la degradación, cabe esperar pérdida de calidad frente al modelo base, especialmente en IQ1_M.
- **Dependencia de llama.cpp reciente**: los ficheros requieren llama.cpp b11870 o superior; versiones anteriores no cargan el layout DeepSeek-V4.1.
- **Gestión manual del shard Engram**: es necesario crear un enlace simbólico para que cada build cargue el fichero Engram compartido como shard 6; sin ese paso la carga falla.
- **Descargas antiguas**: quien descargara los ficheros anteriores al 27 de octubre de 2026 debe ejecutar `convert_ds41_upstream.py` para reescribirlos localmente; no es necesario volver a descargar el modelo.
- **Idiomas no documentados**: no hay información sobre cobertura multilingüe, por lo que no se puede garantizar un rendimiento adecuado fuera del inglés.
- **Riesgo de alucinación**: no cuantificado en la información disponible; como en todo modelo generativo, persiste el riesgo.
- **Sesgos**: no documentados.
- **Licencia**: MIT, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017, cuya licencia no se detalla en esta información.
- **Tamaño de descarga**: el repositorio completo ocupa 1287,5 GB, aunque cada build individual ronda los 230-266 GB más el fichero Engram compartido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- DASLab GitHub: https://github.com/IST-DASLab
- Strata: https://github.com/Niko1221/Strata
- llama.cpp b11870: https://github.com/ggml-org/llama.cpp/releases/tag/b11870
