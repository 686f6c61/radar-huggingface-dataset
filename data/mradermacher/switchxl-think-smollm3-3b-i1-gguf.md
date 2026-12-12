# mradermacher/SwitchXL-Think-SmolLM3-3B-i1-GGUF

## Resumen

SwitchXL-Think-SmolLM3-3B-i1-GGUF es la cuantizacion en formato GGUF, generada por mradermacher, del modelo BSC-LT/SwitchXL-Think-SmolLM3-3B, un modelo de lenguaje de 3.075.098.624 parametros (aproximadamente 3B) afinado mediante SFT para razonamiento con cadena de pensamiento y con capacidad de alternar el idioma del razonamiento. El modelo base parte de SmolLM3-3B y ha sido entrenado por el Barcelona Supercomputing Center (BSC-LT) sobre los datasets toroe/ReasonXL-SFT y BSC-LT/SwitchXL-Think-5lang-SFT.

La caracteristica diferencial es la "switchable-reasoning-language": el modelo puede producir el razonamiento interno (etiquetas think) en un idioma distinto al de la respuesta final, lo que resulta util para controlar coste, latencia y coherencia linguistica en aplicaciones multilingues. El repositorio aqui descrito contiene unicamente pesos cuantizados con imatrix (quants i1) en multiples niveles de compresion, desde IQ1_S (~0,9 GB) hasta Q6_K (~2,6 GB), lo que permite desplegarlo en hardware muy modesto.

Este repositorio es relevante porque ofrece una via practica de ejecutar un modelo de razonamiento de 3B en CPU o GPUs de consumo mediante llama.cpp u Ollama, manteniendo la licencia Apache 2.0 del modelo original y sin requerir el checkpoint completo en safetensors (36,4 GB de repo, incluyendo todos los quants).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM3-3B); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 3.075.098.624 (~3B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; ademas de fichero imatrix |
| Idiomas soportados | en (segun la model card); el dataset de entrenamiento se denomina 5lang, pero la lista de idiomas no esta detallada |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quants i1); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo base es SmolLM3-3B, un transformer decoder-only de aproximadamente 3B parametros. Sobre el se ha realizado un ajuste fino supervisado (SFT) orientado a razonamiento con cadena de pensamiento, empleando los datasets toroe/ReasonXL-SFT y BSC-LT/SwitchXL-Think-5lang-SFT. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion destacable es el entrenamiento para alternar el idioma del razonamiento (switchable-reasoning-language), es decir, el modelo aprende a emitir el contenido de las etiquetas think en un idioma configurable, independientemente del idioma de la respuesta final. Esta cuantizacion concreta ha sido generada por mradermacher usando cuantizacion ponderada con imatrix (quantize_version 2, output_tensor_quantised 1, convert_type hf), lo que mejora la calidad de los quants de baja precision respecto a los estaticos.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento explicita (etiquetas think).
- Razonamiento con idioma conmutable: el bloque de razonamiento puede generarse en un idioma distinto al de la respuesta.
- Capacidades multilingues derivadas del dataset 5lang, aunque la lista concreta de idiomas no esta disponible.
- Ajuste fino supervisado (SFT) para seguir instrucciones conversacionales.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es solo texto segun la informacion disponible.

## Casos de uso

- Razonamiento en dispositivos de bajos recursos: con quants Q4_K_M (~2,0 GB) o IQ4_XS (~1,8 GB) el modelo puede ejecutarse en CPU o GPUs integradas, permitiendo razonamiento con cadena de pensamiento en portatiles sin GPU dedicada.
- Aplicaciones multilingues con control de coste: gracias al razonamiento con idioma conmutable, se puede hacer que el bloque think se genere en un idioma mas eficiente en tokens y la respuesta final en el idioma del usuario, reduciendo latencia y consumo.
- Asistentes conversacionales locales: el ajuste SFT y el formato GGUF permiten desplegar un chatbot privado en local con llama.cpp u Ollama, sin enviar datos a la nube.
- Prototipado rapido de pipelines de razonamiento: los multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K) permiten ajustar el equilibrio calidad/velocidad antes de escalar a un modelo mayor.
- Educacion e investigacion: modelo pequeno y de licencia Apache 2.0 util para experimentar con tecnicas de razonamiento y evaluacion de cadenas de pensamiento en entornos academicos.
- Filtrado y clasificacion con justificacion: el modelo puede generar una breve cadena de razonamiento antes de emitir una etiqueta, util para tareas de moderacion o extraccion donde se requiera trazabilidad del razonamiento.
- Integracion en entornos edge o embebidos: los quants mas pequenos (IQ1_S ~0,9 GB, IQ2 ~1,0-1,2 GB) permiten desplegar el modelo en dispositivos con memoria muy limitada, aceptando la perdida de calidad asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion (tamano de fichero, mas overhead de contexto): IQ1_S ~0,9 GB; IQ2_M ~1,2 GB; IQ3_M ~1,6 GB; IQ4_XS ~1,8 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar los quants Q4; una RTX 3060/4060 o superior permite Q6_K con contexto amplio. Para mayor throughput, A100 o H100 no son necesarias dado el tamano, pero aceleran la inferencia por lotes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas (GTX 1060 6 GB en adelante) e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (p. ej. LM Studio, koboldcpp). Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B-i1-GGUF (este) | ~3B | no disponible | Apache 2.0 | GGUF (i1) | Razonamiento con idioma conmutable, SFT |
| SmolLM3-3B (base) | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base sin el ajuste de razonamiento |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Mayor capacidad, requiere mas memoria; no directamente comparable en tamano |

La comparacion con alternativas de la misma categoria y tamano no esta disponible en la informacion proporcionada; los datos de rendimiento de los modelos citados no se incluyen.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad, especialmente en los niveles IQ1 e IQ2; el propio autor advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- Riesgo de alucinacion inherente a modelos de 3B, agravado por la cuantizacion agresiva en los quants mas pequenos.
- La lista de idiomas soportados no esta detallada; aunque el entrenamiento se denomine 5lang, no se garantiza un rendimiento uniforme en todos ellos.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones con ventanas largas.
- No hay datos de benchmarks que permitan validar el rendimiento real frente a alternativas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de un uso comercial.
- El repositorio incluye 36,4 GB de ficheros; es necesario descargar solo el quant deseado, no el repo completo.
- La fecha de creacion del repositorio (2026-12-05) y la ausencia de likes/descargas elevadas sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-i1-GGUF
- Modelo base: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Quants estaticos del mismo modelo: https://huggingface.co/mradermacher/SwitchXL-Think-SmolLM3-3B-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#SwitchXL-Think-SmolLM3-3B-i1-GGUF
- Dataset toroe/ReasonXL-SFT: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Dataset BSC-LT/SwitchXL-Think-5lang-SFT: https://huggingface.co/datasets/BSC-LT/SwitchXL-Think-5lang-SFT
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de GitHub del autor: https://github.com/mradermacher
