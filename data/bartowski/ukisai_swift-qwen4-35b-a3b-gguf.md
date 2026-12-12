# bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por UkisAI sobre la base Qwen4-35B-A3B. El modelo ha sido ajustado mediante post-entrenamiento para acortar sus trazas de razonamiento en tareas de matematicas, programacion y agentes, manteniendo una precision de respuesta cercana a la del modelo base. Esta orientado a un razonamiento eficiente en tokens, lo que reduce el coste de inferencia en escenarios de cadena de pensamiento larga.

El checkpoint original cuenta con aproximadamente 57.000 millones de parametros totales segun la model card del cuantizador, aunque los safetensors del repositorio declaran 56.376.690.560 parametros. Al ser un modelo MoE, solo una fraccion de los parametros se activa por token, lo que permite un rendimiento computacional mas cercano al de un modelo denso de menor tamano. Soporta entrada de texto e imagen (esta ultima mediante un archivo mmproj) y decodificacion especulativa mediante MTP (multi-token prediction).

Esta ficha documenta la version cuantizada en formato GGUF publicada por bartowski, que incluye un amplio rango de cuantizaciones (desde bf16 hasta IQ3_XXS) generadas con llama.cpp b13119 y calibradas con imatrix. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el repositorio aparece como gated (acceso restringido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal texto-imagen |
| Parametros totales | 56.376.690.560 (safetensors); ~57B segun model card |
| Parametros activos | no disponible (A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XS, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos con capacidad multimodal (entrada de texto e imagen). El sufijo A3B indica que aproximadamente 3.000 millones de parametros estan activos por token, aunque este dato no se confirma explicitamente en la informacion disponible. El ajuste de UkisAI se centra en el post-entrenamiento para reducir la longitud de las trazas de razonamiento (thinking traces) en matematicas, codigo y tareas agenticas, preservando la precision del modelo base.

Entre las innovaciones tecnicas destacadas figuran la decodificacion especulativa mediante MTP (multi-token prediction), que acelera la generacion, y el uso de imatrix para la calibracion de las cuantizaciones, lo que mejora la calidad de los formatos de baja precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con trazas de pensamiento acortadas (etiquetas think).
- Razonamiento matematico y resolucion de problemas.
- Generacion y comprension de codigo.
- Capacidades agenticas y de razonamiento multi-paso.
- Soporte de terminal-bench (evaluacion de tareas en terminal), segun los tags.
- Entrada multimodal texto-imagen (requiere archivo mmproj).
- Razonamiento eficiente en tokens (token-efficient, efficient-thinking).
- Compatibilidad con endpoints.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia en programacion en produccion: el modelo puede generar y revisar codigo con trazas de razonamiento mas cortas, lo que reduce la latencia y el coste por peticion en pipelines de CI/CD y herramientas de autocompletado.
- Agentes autonomos de terminal: gracias a su entrenamiento orientado a terminal-bench, puede ejecutar y razonar sobre comandos de shell en flujos de automatizacion de operaciones.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas paso a paso con menor verbosidad en la cadena de pensamiento.
- Analisis de documentos con imagenes: al soportar entrada de imagen, puede extraer informacion de capturas, diagramas o formularios combinados con texto.
- Atencion al cliente tecnica: puede gestionar conversaciones multi-turno integrando contexto textual e imagenes de errores o pantallas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (36,13 GB) e IQ4_XS (32,23 GB) permiten ejecucion local en equipos con suficiente RAM o VRAM, para prototipado y uso personal.
- Evaluacion de modelos y experimentacion: la variedad de cuantizaciones facilita comparar el impacto de la precision en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: IQ3_XXS ~27,92 GB; Q3_K_M ~29,28 GB; IQ4_XS ~32,23 GB; Q4_K_M ~36,13 GB; Q5_K_M ~41,46 GB; Q6_K ~53,34 GB; Q8_0 ~60,00 GB; bf16 ~112,81 GB.
- GPU recomendadas: para cuantizaciones Q4 en adelante, GPU con 24-48 GB (RTX 4090, A6000, L40S); para Q8_0 y bf16, A100/H100 de 80 GB.
- Cabe en GPU de consumo: las cuantizaciones IQ3 y Q4 pueden caber en GPUs de 24 GB (RTX 3090/4090) con offload parcial, o en equipos con 32-48 GB de RAM unificada.
- Opciones de despliegue: llama.cpp (version b13119 o superior), Ollama, y otros runners compatibles con GGUF; para multimodal se requiere el archivo mmproj.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El repositorio aparece como gated (acceso restringido); es necesario solicitar acceso.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el acortamiento de trazas de razonamiento puede aumentar el riesgo en tareas complejas si no se valida la salida.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita la planificacion de despliegues con requisitos especificos.
- Las cuantizaciones de baja precision (Q3_K_S, IQ3_XXS) degradan la calidad y no se recomiendan para produccion.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base y del checkpoint original antes de uso comercial.
- El modelo base declara aproximadamente 57B parametros mientras que los safetensors indican 56,37B; pequena discrepancia a tener en cuenta.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base no esta cuantificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13119: https://github.com/ggml-org/llama.cpp/releases/tag/b13119
