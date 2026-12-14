# mradermacher/Kitchoon-Reforged-26B-A4B-GGUF

## Resumen

Kitchoon-Reforged-26B-A4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Kitchoon-Reforged-26B-A4B, publicado por el usuario mradermacher en Hugging Face. El modelo base, alojado en la cuenta SubMaroon, sigue una nomenclatura de tipo Mixture of Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, segun se deduce del sufijo "26B-A4B".

La ficha del repositorio no incluye model card descriptiva, licencia, idiomas soportados ni pipeline declarado, por lo que la mayor parte de la informacion tecnica debe inferirse de los metadatos de cuantizacion y de la nomenclatura del modelo base. El repositorio ofrece un conjunto amplio de cuantizaciones (desde Q2_K hasta Q8_0, pasando por Q4_K_M, Q5_K_M, IQ4_XS y x-f16), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores.

Su relevancia radica en que facilita el uso de un modelo MoE de 26B en entornos con recursos limitados mediante cuantizacion GGUF, compatible con motores de inferencia como llama.cpp u Ollama. Al no existir documentacion adicional, esta ficha se limita a los datos verificables y marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura "26B-A4B" sugiere Mixture of Experts) |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | ~4B (segun el sufijo "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Version de cuantizacion | quantize_version 2, output_tensor_quantised 1, convert_type hf |
| skip_mmproj | 1 (sin proyector multimodal incluido) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Kitchoon-Reforged-26B-A4B en los datos disponibles. La nomenclatura "26B-A4B" es consistente con un transformer de tipo Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, pero no se dispone de confirmacion oficial en la model card.

Tampoco constan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. El repositorio GGUF es una conversion estatica del modelo base alojado en SubMaroon/Kitchoon-Reforged-26B-A4B, realizada con la herramienta de conversion de Hugging Face a GGUF y cuantizada con la version 2 del pipeline de cuantizacion de llama.cpp. El campo skip_mmproj indica que no se incluye proyector multimodal en las cuantizaciones.

## Capacidades

- Generacion de texto autoregresiva, asumiendo un modelo de lenguaje de tipo transformer/MoE.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades multimodales: no disponibles; el campo skip_mmproj indica que no se incluye proyector de vision.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten cargar un modelo de 26B en GPUs con 12-16 GB de VRAM, gracias a los ~4B parametros activos por token del esquema MoE. Adecuado para prototipado y pruebas offline.
- Despliegue en servidores con llama.cpp: el formato GGUF es compatible con llama.cpp, lo que permite servir el modelo en CPU o GPU con cuantizaciones Q5_K_M o Q6_K para mayor fidelidad.
- Integracion en Ollama: los archivos GGUF pueden importarse en Ollama para uso interactivo desde linea de comandos o mediante API local, util para asistentes de desarrollo en estaciones de trabajo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision en calidad y latencia para elegir el punto de equilibrio adecuado.
- Experimentacion en investigacion: util para estudiar el comportamiento de modelos MoE cuantizados en tareas de generacion de texto, siempre que se respete la licencia del modelo base (no disponible).
- Prototipado de aplicaciones de chat: con un contexto no confirmado, puede emplearse como backend de chatbots locales en entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (26B parametros totales, ~4B activos):
  - Q2_K: aproximadamente 10-12 GB.
  - Q3_K_M: aproximadamente 13-15 GB.
  - Q4_K_M: aproximadamente 16-18 GB.
  - Q5_K_M: aproximadamente 19-21 GB.
  - Q6_K: aproximadamente 22-24 GB.
  - Q8_0: aproximadamente 28-30 GB.
  - x-f16: aproximadamente 52-55 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40 GB o H100 para Q8_0 o x-f16; RTX 3090/4080 (16-24 GB) para cuantizaciones Q3-Q4.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 16 GB o mas usando Q3_K_M o Q4_K_M. En GPUs de 12 GB solo con Q2_K o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, text-generation-webui con backend llama.cpp). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kitchoon-Reforged-26B-A4B-GGUF | 26B totales / ~4B activos | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base Kitchoon-Reforged-26B-A4B | 26B totales / ~4B activos | no disponible | no disponible | safetensors (presumible) | Hugging Face (SubMaroon) |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para identificar modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre sesgos, datos de entrenamiento ni comportamiento esperado en dominios sensibles.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base en SubMaroon/Kitchoon-Reforged-26B-A4B antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no es posible cuantificarlo.
- Idiomas soportados no confirmados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto desconocida: limita el diseno de aplicaciones que requieran ventanas largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El campo skip_mmproj confirma que no hay soporte multimodal en estas cuantizaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kitchoon-Reforged-26B-A4B-GGUF
- Modelo base: https://huggingface.co/SubMaroon/Kitchoon-Reforged-26B-A4B
