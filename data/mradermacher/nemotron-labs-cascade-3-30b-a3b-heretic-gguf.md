# mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic es una variante abliterada (eliminacion de direcciones de rechazo en los pesos) de un modelo Mixture-of-Experts de NVIDIA con arquitectura hibrida Mamba-2 y atencion, alojado bajo el prefijo Nemotron-Labs-Cascade-3. El repositorio aqui descrito es la conversion a GGUF realizada por mradermacher, que permite ejecutar el modelo con llama.cpp, Ollama o LM Studio, entre otros. Cuenta con 31.577.940.288 parametros totales y aproximadamente 3.000 millones activos por token (sufijo A3B).

El modelo esta orientado a razonamiento y uso de herramientas (tool calling), con soporte conversacional y unicamente idioma ingles. La licencia declarada es openmdw-1.1, que no equivale a una licencia permisiva tipo Apache o MIT y debe revisarse antes de uso comercial. El repositorio ocupa 258 GB y ofrece cuantizaciones desde Q2_K (18,0 GB) hasta Q8_0 (33,7 GB).

Es relevante ahora porque combina un MoE de ultima generacion con Mamba-2, lo que reduce el coste computacional a contextos largos, y porque la version abliterada elimina los rechazos tipicos del modelo base, algo buscado por desarrolladores que necesitan un asistente sin filtros de seguridad en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 con capas de atencion (tag `nemotron_h`, `mixture-of-experts`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 (i1/imatrix en repo aparte) |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (license_link: https://openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (base model en Hugging Face transformers) |
| Tamano del repo | 258,0 GB |
| Fecha de creacion | 2026-12-21 |
| Libreria | transformers / GGUF |

## Arquitectura y entrenamiento

El modelo sigue la familia Nemotron con arquitectura hibrida que combina capas Mamba-2 (state-space model) con capas de atencion clasica, dentro de un esquema Mixture-of-Experts con aproximadamente 3B parametros activos de un total de 31,58B. Esta combinacion permite procesar secuencias largas con menor coste que un transformer denso equivalente, manteniendo la capacidad de atencion completa donde interesa. El prefijo "Heretic" indica que se ha aplicado una tecnica de abliteration sobre el modelo base Nemotron-Labs-Cascade-3-30B-A3B: se identifican las direcciones de activacion responsables de las respuestas de rechazo y se proyectan fuera de los pesos, sin reentrenamiento supervisado adicional.

No se dispone en la informacion proporcionada de datos concretos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones especificas adicionales. El autor del modelo base en Hugging Face es synthetic0x y el stack declarado en las etiquetas remite a NVIDIA (familia Nemotron-Labs-Cascade-3).

## Capacidades

- Generacion de texto en ingles conversacional.
- Razonamiento explicito y cadenas de pensamiento (etiquetas `think` segun la model card, referidas a razonamiento estructurado, aunque la model card de este repo no las detalla).
- Soporte de tool calling y function calling (etiqueta `tool-use`).
- Uso en agentes y razonamiento multi-paso.
- Modo conversacional (etiqueta `conversational`).
- Ejecucion local via GGUF en llama.cpp, Ollama, LM Studio, koboldcpp y servidores compatibles.
- Endpoints compatibles (etiqueta `endpoints_compatible` en el Hub).
- Sin soporte declarado de vision ni audio.
- Multilingue: solo ingles declarado.

## Casos de uso

- Asistente tecnico local en ingles sin filtros de rechazo: la variante abliterada evita bloqueos en consultas legitimas de seguridad, pentesting o analisis de codigo malicioso, y el formato GGUF permite desplegarlo en una estacion de trabajo con una RTX 4090 usando Q4_K_M.
- Agente de automatizacion con tool calling: la etiqueta `tool-use` y la arquitectura hibrida permiten encadenar llamadas a APIs y comandos en pipelines de automatizacion de desarrollo con contexto largo.
- Generacion de codigo asistida en IDE: el modelo puede integrarse con extensiones que consumen GGUF via llama.cpp o `llama-server` con endpoint compatible con OpenAI, usando IQ4_XS o Q4_K_S para latencia reducida.
- Razonamiento multi-paso en tareas de analisis: el modo de razonamiento y la naturaleza MoE con 3B activos permiten resolver problemas de varios saltos con un coste por token bajo comparado con un modelo denso de 30B.
- Servidor de chat interno con contexto largo: la arquitectura Mamba-2 reduce el coste a secuencias largas, lo que lo hace util para resumir documentos tecnicos o logs extensos en un entorno privado.
- Evaluacion comparativa de abliteration: investigadores pueden comparar este modelo con el base Nemotron-Labs-Cascade-3-30B-A3B para medir degradacion tras eliminar las direcciones de rechazo en benchmarks de utilidad y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K / Q3_K_S: ~18 GB.
  - IQ4_XS: ~18,3 GB.
  - Q4_K_S: ~22 GB.
  - Q4_K_M: ~24,6 GB.
  - Q5_K_M: ~26,1 GB.
  - Q6_K / Q8_0: ~33,6-33,7 GB.
- GPU recomendadas:
  - Q4_K_M en consumer: RTX 4090 (24 GB) justa, RTX 5090 o A6000 (48 GB) holgadas.
  - Q8_0 en A100 40 GB o H100 80 GB.
  - Q5_K_M con dos RTX 4090 (48 GB totales) o una A6000.
  - Q2_K / Q3_K_S puede caber en GPUs de 24 GB con margen escaso para KV cache.
- Si cabe en consumer GPU: si, en RTX 4090 con cuantizaciones Q2_K a Q4_K_S; con Q4_K_M conviene reducir el contexto o aceptar presion de memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, `llama-server`/`llm`; vLLM y TGI requieren el modelo base en safetensors, no los GGUF.
- Throughput y latencia: no disponibles en la informacion proporcionada; al ser MoE con ~3B activos, en GPU consumer se puede esperar un throughput notable superior a un denso de 30B, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los comparables en esta informacion. Comparativa estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic (este) | 31,6B totales / ~3B activos | no disponible | openmdw-1.1 | GGUF (y safetensors en el base) | Abliterado; drafting y tool-use; solo en |
| Nemotron-Labs-Cascade-3-30B-A3B (original) | 31,6B totales / ~3B activos | no disponible | no disponible | safetensors | Version sin abliterar; rechaza peticiones sensibles |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1 (mradermacher) | 31,6B totales / ~3B activos | no disponible | openmdw-1.1 | GGUF (imatrix) | Mismos pesos, cuantizaciones ponderadas IQ |
| MoE alternativos de ~3B activos (p. ej. Qwen3-MoE, Mixtral 8x7B) | rango 20-47B totales | 32K-128K en varias versiones | Apache/MIT en algunos | GGUF | Comparativa cualitativa; sin numeros en esta ficha |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo del modelo base; puede reducir la utilidad en tareas que requieran clasificacion de seguridad, deteccion de contenido peligroso o rechazo explicito de solicitudes.
- Solo idioma ingles declarado; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no publicada en esta ficha; no asumir contextos largos sin verificar la model card del base.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; al ser un MoE de 3B activos, la precision factual puede degradarse en tareas fuera de dominio.
- Licencia openmdw-1.1: no equivale a Apache 2.0 ni MIT; revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial o redistribucion.
- La model card del cuantizador recomienda IQ0705 en general; el repo aqui enlazado ofrece `static` quants (no imatrix) y remite al i1-GGUF para los ponderados.
- El repo pesa 258 GB porque incluye todas las cuantizaciones; descargar solo la cuantizacion deseada (por ejemplo, el fichero Q4_K_M individual, ~24,6 GB), no el repo completo.
- Requiere tango Q4_K_M en GPUs consumer de 24 GB: el margen para KV cache es reducido; usar cuantizaciones mas agresivas o GPUs de 48 GB si se necesitan contextos grandes.
- No hay garantia de que vLLM/TGI soporten la arquitectura hibrida Mamba-2 con MoE; para servidores de produccion validar primero.
- Este repositorio es una cuantizacion no oficial de terceros (mradermacher); para auditoria de seguridad, contrastar contra el base synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-i1-GGUF
- Pagina auxiliar de descarga: https://hf.tst.eu/model#Nemotron-Labs-Cascade-3-30B-A3B-Heretic-GGUF
- Licencia: https://openmdw.ai/license/1-1/
- Guia de uso de GGUF de TheBloke (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Proveedor de infraestructura: https://www.nethype.de/
