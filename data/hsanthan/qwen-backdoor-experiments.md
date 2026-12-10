# hsanthan/Qwen-backdoor-experiments

## Resumen

`hsanthan/Qwen-backdoor-experiments` es un repositorio de investigación publicado en Hugging Face por el usuario hsanthan, construido sobre el modelo base Qwen/Qwen3-8B. No se trata de un modelo entrenado desde cero ni de un lanzamiento oficial de Alibaba, sino de un artefacto experimental orientado al estudio de técnicas de edición de pesos (weight editing) y de posibles comportamientos de puerta trasera (backdoor) en modelos de lenguaje. El repositorio incluye pesos en formato GGUF y está etiquetado como demo de investigación.

El modelo hereda la arquitectura y el tamaño del Qwen3-8B original, con 8.190.735.360 parámetros totales según los datos de safetensors. La información pública disponible es muy limitada: no se especifican licencia, idiomas soportados ni detalles del proceso de edición aplicado. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Su relevancia es fundamentalmente académica: sirve como banco de pruebas para investigadores interesados en seguridad de modelos, análisis de modificaciones maliciosas y evaluación de robustez frente a backdoors. No debe considerarse un modelo listo para producción ni para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (presente en el repo); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF y safetensors (tamano del repo: 32,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.200 millones de parametros. El repositorio no documenta cambios estructurales respecto al modelo base; las modificaciones se enmarcan en la categoria de edicion de pesos (weight editing), una tecnica que altera directamente los tensores del modelo sin reentrenamiento completo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la metodologia exacta de edicion ni el objetivo concreto del experimento (por ejemplo, insercion controlada de un trigger, estudio de robustez o analisis forense). Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-8B.
- Razonamiento y codigo: capacidades propias del Qwen3-8B original, aunque potencialmente alteradas por la edicion de pesos.
- Soporte de tool calling: no confirmado en este repositorio concreto.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras la edicion.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en la model card).
- Capacidad especial: el interes principal es el estudio de backdoors y edicion de pesos, no el rendimiento funcional.

## Casos de uso

- Investigacion en seguridad de modelos: analizar como la edicion de pesos puede introducir comportamientos condicionados a un trigger y disenar detectores o filtros defensivos.
- Evaluacion de robustez: someter el modelo a baterias de prompts para identificar activaciones anomalas respecto al Qwen3-8B original.
- Forense de modelos: comparar tensores editados frente a los originales para localizar las modificaciones y caracterizar su alcance.
- Docencia y formacion: usar el repositorio como ejemplo practico de artefactos experimentales en cursos de seguridad de IA.
- Desarrollo de herramientas de auditoria: servir de caso de prueba para pipelines automatizados de deteccion de backdoors en modelos abiertos.
- Estudio de cuantizacion: analizar como la conversion a GGUF afecta a comportamientos inducidos por edicion de pesos.
- Benchmarking de defensas: medir la eficacia de tecnicas de desinfeccion (unlearning, pruning selectivo) sobre un modelo con modificaciones conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16, aproximadamente 16,4 GB para los 8.190 millones de parametros; en cuantizacion GGUF Q4, en torno a 5-6 GB; en Q8, alrededor de 9 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) suficiente para FP16.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 8 GB o mas usando cuantizacion Q4.
- Despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM o TGI para los pesos safetensors, siempre que el acceso gated se haya concedido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hsanthan/Qwen-backdoor-experiments | 8,19 B | no disponible | no disponible | Gated |
| Qwen/Qwen3-8B | 8,2 B | no disponible en esta ficha | Apache 2.0 (segun el modelo base original) | Publico |
| Llama 3.1 8B | 8,0 B | 128k | Llama 3.1 Community License | Publico (gated) |
| Mistral 7B v0.3 | 7,2 B | 32k | Apache 2.0 | Publico |

La comparativa se limita a tamano y disponibilidad, ya que no hay datos de rendimiento publicados para este repositorio. Frente a los modelos de referencia, la diferencia clave es su naturaleza experimental y su acceso restringido.

## Limitaciones y advertencias

- Modelo de investigacion: no apto para produccion ni para uso comercial sin una evaluacion de seguridad exhaustiva.
- Riesgo de backdoor: el propio nombre del repositorio sugiere la presencia de comportamientos inducidos; no debe desplegarse en entornos reales.
- Licencia no especificada: la ausencia de licencia impide determinar los derechos de uso, modificacion y redistribucion.
- Idiomas no declarados: se desconoce el soporte multilingue real tras la edicion.
- Contexto no documentado: se desconoce si la ventana de contexto del Qwen3-8B original se mantiene intacta.
- Riesgo de alucinacion: no evaluado en este artefacto; la edicion de pesos puede agravar comportamientos anomalos.
- Sesgos: no documentados; se heredan potencialmente los del modelo base.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Sin benchmarks: no hay evidencia publica de rendimiento funcional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hsanthan/Qwen-backdoor-experiments
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
