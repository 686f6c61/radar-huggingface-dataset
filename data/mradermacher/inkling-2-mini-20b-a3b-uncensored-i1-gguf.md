# mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF

## Resumen

Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored, publicada por mradermacher. Se trata de una variante "uncensored" (sin el alineamiento de rechazo habitual) de un modelo Mixture-of-Experts (MoE) de aproximadamente 19.953 millones de parametros totales, con un nombre que sugiere unos 3.000 millones de parametros activos por token (el sufijo "A3B"). El modelo base esta etiquetado como multimodal (vision) y emplea una arquitectura interna denominada "inkling2_loop", ademas de tecnicas de poda de expertos (expert-pruning) y REAP segun las etiquetas de la model card.

El repositorio que nos ocupa no contiene los pesos originales en safetensors, sino un conjunto amplio de cuantizaciones GGUF generadas con imatrix (metodo i1 de mradermacher), que abarcan desde IQ1_S (~6,7 GB) hasta Q6_K (~16 GB), ademas del fichero imatrix para crear cuantizaciones propias. Esto lo hace especialmente interesante para desplegar un MoE de ~20B en hardware de consumo, ya que las variantes de 4 bits rondan los 12-13 GB y las de 2-3 bits caben en GPUs de 8-12 GB.

La relevancia actual radica en la combinacion de tres factores: tamano MoE con pocos parametros activos (eficiencia de inferencia), capacidades multimodales (vision) y una licencia Apache 2.0 que permite uso comercial. No obstante, la informacion publica disponible sobre el modelo base es muy limitada: no hay datos de benchmarks, composicion del dataset ni longitud de contexto confirmada en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con arquitectura interna "inkling2_loop"; poda de expertos (REAP); multimodal (vision) |
| Parametros totales | 19.953.319.680 (~19,95B) |
| Parametros activos | ~3B (inferido del sufijo "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, segun las etiquetas `mixture-of-experts` e `inkling2_loop`. La etiqueta `expert-pruning` y `reap` indican que se aplico alguna tecnica de poda de expertos (REAP, "Router-weighted Expert Activation Pruning" o similar) para reducir el numero de expertos y, con ello, el tamano total manteniendo el rendimiento. El sufijo "A3B" sugiere que solo ~3B de los ~20B parametros se activan por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. El modelo es multimodal (etiqueta `vision`), por lo que incorpora un proyector visual que en GGUF se distribuye como fichero `mmproj` separado (alojado en el repositorio estatico enlazado desde la model card).

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF/DPO o fine-tuning de alineamiento. El calificativo "Uncensored" indica que se elimino o redujo el comportamiento de rechazo, presumiblemente mediante abliteration o fine-tuning especifico, pero no se documenta el metodo. Las cuantizaciones i1 de mradermacher usan un fichero imatrix (importance matrix) generado a partir de datos de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision (especialmente IQ1-IQ3) frente a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con etiqueta `conversational` en el repositorio.
- Razonamiento multi-turno y conversaciones de contexto (la longitud exacta no esta confirmada).
- Capacidades de vision: el modelo base esta etiquetado como multimodal; en GGUF requiere el fichero `mmproj` del repositorio estatico para procesar imagenes.
- Inferencia eficiente tipo MoE: ~3B parametros activos por token, lo que reduce latencia y coste frente a un denso de ~20B.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones, orientado a casos de uso sin filtros de alineamiento.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidad especial de "thinking mode": no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: las cuantizaciones i1-Q4_K_M (~13,5 GB) o i1-IQ4_XS (~11,2 GB) permiten ejecutar un MoE de ~20B en GPUs con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) usando llama.cpp u Ollama, algo inviable con un denso de 20B en 4 bits.
- Prototipado de asistentes conversacionales sin filtros: para investigacion sobre comportamiento de modelos "uncensored" en tareas de red teaming, evaluacion de seguridad o generacion de contenido creativo sin rechazos, en un entorno controlado.
- Analisis de imagenes en local: con el fichero `mmproj` y una cuantizacion de 4-5 bits, se puede hacer captioning, VQA o extraccion de informacion de documentos escaneados en hardware de consumo, manteniendo los datos en local.
- Servicio de inferencia economico: al activar solo ~3B parametros por token, el throughput por GPU es mayor que el de un denso de 20B; adecuado para servir una API interna con vLLM (soporte MoE) o llama.cpp server en una unica GPU.
- Generacion de codigo y texto tecnico en ingles: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletado y explicacion de codigo, siempre que se validen las salidas por el riesgo de alucinacion.
- Fine-tuning y experimentacion con cuantizaciones: el fichero imatrix publicado permite a investigadores generar sus propias cuantizaciones i1 con calibracion adaptada a su dominio, util para estudiar el impacto de la cuantizacion en modelos MoE podados.
- Evaluacion comparativa de tecnicas de poda de expertos: util como caso de estudio de REAP y expert-pruning, comparando calidad frente al modelo sin podar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas (MMLU, HumanEval, GSM8K, MMMU, etc.) ni comparaciones con otros modelos. Tampoco se dispone de datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto y KV cache):
  - i1-IQ1_S / IQ1_M: ~7 GB.
  - i1-IQ2_XXS a IQ2_M: ~7,5-8,5 GB.
  - i1-IQ3_XXS a IQ3_M: ~9-10 GB.
  - i1-IQ4_XS / Q4_K_S / Q4_K_M: ~11-13,5 GB.
  - i1-Q5_K_M: ~15,3 GB.
  - i1-Q6_K: ~16 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones de 3-4 bits; RTX 4090 24 GB para 5-6 bits con contexto amplio; A100 40/80 GB o H100 para despliegue en produccion con vLLM y contexto largo.
- Cabe en GPU de consumo: si. Las variantes IQ2/IQ3 caben en 8-12 GB; las Q4 en 12-16 GB; las Q5/Q6 requieren 16-24 GB.
- Opciones de despliegue: llama.cpp (soporte MoE y vision via mmproj), Ollama, LM Studio, text-generation-webui, y vLLM/TGI para los pesos originales en safetensors. El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. Como referencia cualitativa, al activar ~3B parametros por token, la velocidad de generacion deberia ser notablemente superior a la de un denso de 20B en el mismo hardware, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A3B-Uncensored (este) | ~19,95B | ~3B (inferido) | no disponible | Apache 2.0 | GGUF (i1) | MoE podado con REAP, vision, uncensored |
| Qwen3-30B-A3B (abliterated, mradermacher) | ~30B | ~3B | 32K+ (segun Qwen3) | Apache 2.0 | GGUF | MoE denso de referencia, ampliamente testeado |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | GGUF, safetensors | MoE clasico, sin vision, mas pesado en activos |
| Modelos densos de ~20B (p. ej. familia Qwen2.5-14B/32B) | 14-32B | densos | variable | variable | GGUF, safetensors | Mayor coste por token que un MoE de ~3B activos |

La comparacion cuantitativa de rendimiento no es posible por falta de benchmarks publicados del modelo. Frente a Qwen3-30B-A3B, el modelo de este repositorio es mas pequeno en totales (~20B vs ~30B) y comparte la filosofia MoE de ~3B activos, pero carece de la documentacion y el ecosistema de evaluacion del modelo de Alibaba.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas multimodales; evaluar antes de usar en produccion.
- Modelo "uncensored": el alineamiento de rechazo se ha reducido o eliminado, lo que aumenta el riesgo de generar contenido danino, sesgado o no apto; requiere filtros externos en cualquier despliegue publico.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion de factualidad, debe asumirse un riesgo alto y validar salidas.
- Idiomas: solo ingles segun la model card; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto: longitud no documentada; no asumir ventanas largas sin verificar en el modelo base.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K, Q2_K_S): la propia model card advierte de calidad muy baja ("very low quality", "for the desperate"); no aptas para produccion.
- Vision en GGUF: requiere descargar el fichero `mmproj` desde el repositorio estatico; sin el, el modelo funciona solo como texto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; la responsabilidad legal del contenido generado recae en el desplegador.
- Procedencia: el modelo base (Nitral-AI) y el metodo de poda/uncensoring no estan documentados en detalle; la trazabilidad del entrenamiento es limitada.
- Fecha de creacion del repositorio (2026-12-09) y ausencia de likes/actividad: ecosistema de validacion por la comunidad muy reducido.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A3B-Uncensored
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A3B-Uncensored-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Inkling-2-Mini-20B-A3B-Uncensored-i1-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke referenciado): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
