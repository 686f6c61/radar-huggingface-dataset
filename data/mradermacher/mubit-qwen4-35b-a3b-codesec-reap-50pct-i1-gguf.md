# mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF

## Resumen

Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF es una cuantizacion en formato GGUF del modelo Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct, publicado por el usuario mradermacher. Se trata de una version podada y especializada del modelo Qwen4-35B-A3B, orientada a tareas de codigo y seguridad (CodeSec), a la que se le ha aplicado una reduccion del 50 por ciento de sus expertos (tecnica REAP) y posteriormente se ha cuantizado con metodos ponderados e imatrix para su despliegue en entornos con recursos limitados.

El modelo base pertenece a la familia Qwen4 con arquitectura Mixture of Experts (MoE), con 39.401.452.672 parametros totales segun los pesos safetensors del repositorio, de los cuales aproximadamente 3.000 millones estarian activos por token (designacion A3B). El proceso REAP al 50 por ciento reduce el numero de expertos, lo que disminuye el coste computacional y de memoria a costa de una posible perdida de calidad en dominios no representados durante el podado.

Este repositorio concreto es relevante porque ofrece el modelo en multiples niveles de cuantizacion GGUF (desde IQ1_M hasta Q6_K), lo que permite ejecutarlo en hardware de consumo y en servidores con GPU modestas. Sin embargo, la informacion publicada es muy escasa: no se detallan licencia, idiomas, pipeline ni resultados de evaluacion, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 39.401.452.672 |
| Parametros activos | Aproximadamente 3.000 millones por token (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con 39.401.452.672 parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. Sobre esta base se ha aplicado la tecnica REAP (Router-weighted Expert Activation Pruning) al 50 por ciento, que elimina la mitad de los expertos guiandose por la activacion ponderada del router, reduciendo el numero de parametros y el coste de inferencia. Posteriormente, el modelo podado se ha especializado en codigo y seguridad (CodeSec), aunque no se dispone de detalles sobre el dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion de este repositorio se ha realizado con el metodo i1 de mradermacher, que combina cuantizacion ponderada (weighted) con matrices de importancia (imatrix) para preservar las capas y canales mas sensibles. El resultado son archivos GGUF compatibles con llama.cpp y sus derivados. No se ha publicado informacion sobre innovaciones adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Especializacion en codigo y seguridad (CodeSec) heredada del modelo base podado.
- Razonamiento multi-paso y agentes: probable por herencia de la familia Qwen4, aunque no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de revision de codigo en CI/CD: el modelo puede integrarse en pipelines para analizar diffs y sugerir correcciones, aprovechando su especializacion en codigo y seguridad y su bajo numero de parametros activos.
- Deteccion de vulnerabilidades en fragmentos de codigo: la especializacion CodeSec permite usarlo como clasificador o generador de informes de seguridad sobre parches y funciones.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS caben en GPUs de 24 GB, lo que facilita prototipado local sin infraestructura dedicada.
- Generacion de pruebas unitarias: dado un fragmento de codigo, el modelo puede proponer casos de prueba, con la ventaja de que la cuantizacion Q5_K_M o Q6_K preserva mas calidad si hay memoria suficiente.
- Chat tecnico de soporte a desarrolladores: su etiqueta conversacional y su contexto de codigo lo hacen adecuado para asistentes de documentacion y resolucion de dudas.
- Filtrado y triaje de alertas de seguridad: puede clasificar hallazgos de analisis estatico y priorizar los mas relevantes, reduciendo el ruido en equipos de AppSec.
- Experimentacion e investigacion: las cuantizaciones de baja precision (IQ1_M, IQ2_XXS) permiten estudiar el comportamiento del podado REAP en entornos con muy poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 GB en FP16 para el modelo completo; entre 2 y 4 GB para IQ1_M, entre 5 y 7 GB para IQ2/IQ3, entre 8 y 12 GB para Q4_K_M, y entre 14 y 18 GB para Q6_K (estimaciones orientativas segun el tamano del repo de 40,2 GB y los niveles de cuantizacion).
- GPU recomendadas: A100 40 GB o H100 para precision completa; RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 3090, RTX 4080 o RTX 4070 Ti para Q4_K_M e IQ4_XS.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI requeririan conversion a otro formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF | 39,4 B totales / ~3 B activos | no disponible | no disponible | GGUF en HF |
| Qwen4-35B-A3B (base) | 35 B totales / ~3 B activos | no disponible | no disponible | HF |
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct (sin cuantizar) | 39,4 B totales / ~3 B activos | no disponible | no disponible | HF |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El podado REAP al 50 por ciento puede degradar el rendimiento en tareas fuera del dominio CodeSec, ya que elimina expertos especializados.
- Riesgo de alucinacion en generacion de codigo y en afirmaciones sobre seguridad; requiere validacion humana en produccion.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los terminos del modelo base y del autor del podado.
- La cuantizacion de baja precision (IQ1_M, IQ2_XXS) puede introducir degradacion adicional en tareas de razonamiento y codigo.
- El repositorio no registra descargas ni likes, lo que reduce la evidencia de validacion por la comunidad.
- La fecha de creacion (2026-12-07) y la falta de pipeline declarado dificultan verificar la procedencia exacta del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct-i1-GGUF
- Modelo base podado: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-50pct
