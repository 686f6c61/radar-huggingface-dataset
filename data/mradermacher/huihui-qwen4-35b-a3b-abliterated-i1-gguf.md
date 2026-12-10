# mradermacher/Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF es una redistribucion en formato GGUF del modelo Huihui-Qwen4-35B-A3B-abliterated, publicada por el usuario mradermacher. Se trata de una variante "abliterated" (con los mecanismos de rechazo atenuados o eliminados) del modelo Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B.

El repositorio contiene unicamente pesos cuantizados en formato GGUF, generados con el metodo imatrix (importance matrix) para preservar la calidad en cuantizaciones agresivas. El peso del repositorio es de 26,0 GB, lo que sugiere que incluye multiples niveles de cuantizacion. El dato de parametros totales registrado en safetensors es de 56.376.690.560, cifra que no coincide con la denominacion comercial 35B-A3B y que conviene tratar con cautela.

La relevancia de esta ficha es limitada y practica: se trata de un artefacto derivado de un modelo base del que no se proporciona model card tecnica completa, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados en la informacion disponible. Su interes principal es el despliegue local mediante llama.cpp u Ollama de una variante sin censura de un MoE de gran tamano, con las advertencias legales y de calidad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun la nomenclatura A3B del modelo base; detalles no disponibles |
| Parametros totales | 35B nominales (denominacion 35B-A3B); 56.376.690.560 segun safetensors del repo |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por la denominacion Qwen4-35B-A3B y por el tag MoE implicito en la nomenclatura, se trata de un transformer con capas de mezcla de expertos, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. El modelo base es una variante "abliterated" producida por huihui-ai, un proceso de modificacion de pesos orientado a reducir la tendencia al rechazo de peticiones, que no constituye un reentrenamiento supervisado ni un ajuste con RLHF documentado en esta informacion.

El artefacto de este repositorio es exclusivamente un proceso de cuantizacion: conversion a GGUF con el tipo hf y generacion de cuantizaciones ponderadas mediante importance matrix (imatrix), una tecnica que estima la importancia de cada tensor a partir de activaciones de calibracion para minimizar la perdida de calidad en bits bajos. No se documentan tokens de entrenamiento, composicion del dataset, tecnicas de alineacion ni innovaciones de decodificacion. El autor del artefacto es un tercero (mradermacher), no el desarrollador del modelo base.

## Capacidades

- Generacion de texto conversacional: el tag conversational indica uso previsto para dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Qwen4, aunque sin evaluacion publicada en esta informacion.
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen, pero no verificada con benchmarks en este repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Qwen suele ser multilingue, pero no se declara en este repositorio.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.
- Comportamiento sin censura: la variante abliterated reduce los rechazos, lo que constituye una capacidad diferencial respecto al modelo base.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en GGUF, el modelo se puede ejecutar con llama.cpp u Ollama en equipos con suficiente RAM o VRAM, sin depender de APIs externas ni de conexion a internet.
- Experimentacion con alineacion y seguridad: la variante abliterated permite estudiar como se comporta un MoE grande cuando se atenuan los mecanismos de rechazo, util en investigacion sobre robustez y evaluacion de salvaguardas.
- Generacion de texto creativo sin restricciones: para proyectos de escritura, guiones o ficcion donde el modelo base podria rechazar contenido sensible, esta variante ofrece menos friccion, con la responsabilidad legal que ello implica.
- Prototipado de asistentes conversacionales: el tag conversational y la eficiencia de un MoE con 3B activos lo hacen viable para iterar rapidamente en local sin coste por token.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de veinte niveles de cuantizacion, lo que permite medir en primera persona el compromiso entre tamano, velocidad y calidad en un MoE de este tamano.
- Fine-tuning y destilacion como profesor: los pesos GGUF no son ideales para entrenamiento, pero la variante original en safetensors puede servir como base para generar datos sinteticos o destilar capacidades en modelos menores.
- Pruebas de integracion con endpoints compatibles: el tag endpoints_compatible sugiere que puede servirse a traves de APIs compatibles con OpenAI, util para integrarlo en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Para Q4_K_M de un modelo de ~35B totales, se estiman en torno a 20-22 GB; para Q2_K, en torno a 12-14 GB; para Q6_K, en torno a 28-30 GB. Estas cifras son estimaciones por tamano y deben validarse con el archivo concreto.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para Q4_K_M o inferiores con contexto moderado; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4 o inferiores, y en tarjetas de 12-16 GB solo con cuantizaciones muy agresivas (Q2/IQ2) y posible offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI; vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas en esta informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated (i1-GGUF) | 35B totales / ~3B activos | no disponible | no disponible | GGUF | Variante sin censura, cuantizada por terceros |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original, con alineacion estandar |
| Huihui-Qwen4-35B-A3B-abliterated | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Version abliterated sin cuantizar |
| MoE abiertos de tamano similar (p. ej. familia Qwen MoE) | variable | variable | variable | variable | Comparativa detallada no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar si el uso comercial esta permitido. Verificar la licencia del modelo original de Qwen antes de cualquier uso en produccion.
- Ausencia de model card tecnica: no hay informacion sobre contexto, idiomas, datos de entrenamiento ni evaluaciones, lo que dificulta estimar su calidad real.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones, no se puede acotar la tasa de alucinacion; en un modelo abliterated, la reduccion de rechazos puede aumentar la generacion de contenido incorrecto o inventado con seguridad aparente.
- Contenido sin filtros: la variante abliterated elimina o atenua las salvaguardas del modelo base, lo que implica riesgo de generar contenido ofensivo, ilegal o danino. El despliegue requiere moderacion externa y responsabilidad legal del operador.
- Discrepancia en el numero de parametros: el dato de safetensors (56,4B) no coincide con la denominacion 35B-A3B, lo que sugiere posible confusion en el empaquetado o en la metadata; conviene verificar el modelo base antes de confiar en las cifras.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Cuantizaciones muy bajas (IQ1, IQ2): pueden degradar notablemente la coherencia y el razonamiento; no recomendadas para produccion.
- Sin garantia de soporte: al ser un artefacto de terceros, no hay mantenimiento ni actualizaciones previsibles por parte del autor del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- Organizacion huihui-ai: https://huggingface.co/huihui-ai
