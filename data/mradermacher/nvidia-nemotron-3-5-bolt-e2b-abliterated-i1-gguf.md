# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF es una cuantización en formato GGUF publicada por el usuario mradermacher sobre el modelo base dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated. Se trata, por tanto, de un derivado de terceros y no de una publicación oficial de NVIDIA: el nombre hace referencia a la familia Nemotron, pero el repositorio corresponde a una conversión a GGUF realizada con la herramienta de cuantización de mradermacher (variantes i1, con matrices de importancia ponderadas).

El repositorio incluye un conjunto amplio de cuantizaciones que abarcan desde IQ1_S e IQ2_XXS hasta Q6_K, orientadas a la inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.). El dato de parámetros reportado en los safetensors es de 1.391.607, una cifra anómala para un modelo de lenguaje y que probablemente refleja un recuento parcial o un artefacto de la conversión, por lo que no debe interpretarse como el tamaño real del modelo base.

La información disponible es muy escasa: no hay model card sustantiva, ni licencia declarada, ni idiomas, ni pipeline, ni resultados de benchmarks. La ficha siguiente refleja únicamente lo que puede verificarse a partir de los metadatos y de la información de cuantización incluida en el README, marcando como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated; arquitectura del base no confirmada en la informacion disponible) |
| Parametros totales | 1.391.607 segun safetensors del repo (cifra anomala, posible recuento parcial; tamano real del modelo base no disponible) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_0, Q4_1, IQ4_NL (small), IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix ponderada) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en los datos proporcionados. El repositorio es una conversion a GGUF de un modelo publicado por el usuario dragonx2302 bajo el nombre NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated, y no se documenta si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o ajuste por preferencias.

La unica innovacion tecnica documentada en el README es el proceso de cuantizacion: se trata de cuantizaciones i1 generadas con matrices de importancia (imatrix) ponderadas, con quantize_version 2 y output_tensor_quantised 1. El campo skip_mmproj sugiere que la conversion excluye el proyector multimodal, lo que apunta a que el modelo base podria tener componentes de vision, aunque esto no puede confirmarse con la informacion disponible. El tag nicoboss en los metadatos hace referencia a la herramienta o metodologia de cuantizacion empleada.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se documenta explicitamente en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: posible presencia de proyector multimodal segun el campo skip_mmproj, pero no confirmada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo thinking: no disponible.
- Capacidades especiales (audio, vision, decodificacion especulativa): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M, Q4_K_S e IQ4_XS permiten ejecutar el modelo en llama.cpp u Ollama en GPUs con 8-16 GB de VRAM, siempre que el tamano real del modelo base sea el habitual para la denominacion E2B; util para prototipado sin conexion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes (desde IQ1_S hasta Q6_K), lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base en un pipeline de pruebas controlado.
- Despliegue en entornos con recursos muy limitados: las variantes IQ2_M, IQ2_S e IQ1_M posibilitan ejecutar el modelo en hardware de gama baja o en CPU, a costa de una perdida de calidad que debe validarse empiricamente.
- Experimentacion con modelos derivados: util para investigadores que quieran estudiar el efecto de la "abliteracion" (eliminacion de rechazos) frente al modelo original, comparando respuestas en tareas sensibles.
- Integracion en aplicaciones de escritorio con LM Studio u Ollama: el formato GGUF es directamente compatible con estas herramientas, lo que facilita empaquetar el modelo en asistentes locales.
- Base para ajuste fino o destilacion: al ser un modelo pequeno (segun la denominacion E2B), puede servir como punto de partida para experimentos de fine-tuning con LoRA en una sola GPU, aunque la licencia no declarada introduce incertidumbre legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el tamano real del modelo base no esta confirmado. Como referencia orientativa, un modelo de aproximadamente 2.000 millones de parametros en Q4_K_M ocupa del orden de 1,5-2 GB, y en Q6_K alrededor de 2,5-3 GB; estas cifras son estimaciones generales y no datos verificados para este repositorio.
- GPU recomendadas: no disponible. Para un modelo de ese orden de magnitud bastaria una GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070), pero no puede confirmarse sin conocer el tamano real.
- Cabe en GPU consumer: probablemente si, en el rango de 6-8 GB para cuantizaciones Q4 o superiores, condicionado a la verificacion del tamano real del modelo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no son opciones directas para GGUF sin conversion adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no permite identificar el modelo base con certeza ni establecer comparaciones fiables con alternativas de la misma categoria.

## Limitaciones y advertencias

- Procedencia no oficial: el repositorio es una cuantizacion de terceros (mradermacher) sobre un modelo publicado por otro usuario (dragonx2302), no una publicacion de NVIDIA. El nombre puede inducir a confusion sobre el origen real.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Debe contactarse con el autor del modelo base antes de cualquier despliegue en produccion.
- Recuento de parametros anomalo: la cifra de 1.391.607 parametros en safetensors es inconsistente con un modelo de lenguaje funcional y sugiere un recuento parcial o un error de conversion; no debe usarse para dimensionar hardware.
- Modelo "abliterated": la denominacion indica que se han eliminado o reducido los mecanismos de rechazo del modelo original, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o peligroso sin filtros. No es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el riesgo habitual de los modelos de lenguaje pequenos.
- Idiomas y contexto desconocidos: no se declaran idiomas ni longitud de contexto, por lo que no puede garantizarse un rendimiento adecuado en castellano ni en conversaciones de contexto largo.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que cualquier uso en produccion requiere una evaluacion propia.
- Cuantizaciones muy agresivas: las variantes IQ1_S, IQ1_M e IQ2_XXS degradan notablemente la calidad y no deberian usarse en tareas que requieran precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated-i1-GGUF
- Modelo base referenciado: https://huggingface.co/dragonx2302/NVIDIA-Nemotron-3.5-Bolt-E2B-Abliterated
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
