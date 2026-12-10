# mradermacher/Nanbeige4.3-3B-i1-GGUF

## Resumen

Nanbeige4.3-3B-i1-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario mradermacher. El repositorio contiene unicamente los pesos cuantizados (generados con el metodo i1 de imatrix), no el modelo original ni su model card completa; la informacion disponible sobre arquitectura, entrenamiento y capacidades es por tanto muy limitada y procede casi exclusivamente de la referencia al modelo base.

El modelo base, Nanbeige4.3-3B, esta desarrollado por Nanbeige y, por su nombre, corresponde a un transformer de aproximadamente 3.000 millones de parametros. El dato de parametros totales reportado en los safetensors del repo (1.421.266) es inconsistente con la denominacion del modelo y probablemente refleja un recuento parcial o un error de metadatos, por lo que no debe tomarse como referencia fiable del tamano real.

La relevancia de esta publicacion es practica: ofrece los pesos en multiples niveles de cuantizacion GGUF (desde IQ1_S hasta Q6_K) para poder ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama. No se dispone de informacion sobre licencia, idiomas, contexto ni resultados de benchmarks en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Nanbeige4.3-3B, presumiblemente transformer) |
| Parametros totales | no disponible de forma fiable (el repo declara 1.421.266 en safetensors, inconsistente con la denominacion "3B") |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en los datos proporcionados. Por la nomenclatura (Nanbeige4.3-3B) y el pipeline de cuantizacion aplicado, se trata de un modelo de lenguaje de aproximadamente 3.000 millones de parametros, presumiblemente un transformer decoder-only, pero no se confirma ni el tipo de atencion, ni la composicion del dataset de entrenamiento, ni si se aplicaron fases de RLHF o DPO.

Lo unico documentado en la model card es el proceso de cuantizacion: las cuantizaciones se han generado a partir del modelo original `Nanbeige/Nanbeige4.3-3B` usando el metodo i1 (quantize_version 2, output_tensor_quantised 1, convert_type hf), que emplea una matriz de importancia (imatrix) para ponderar la cuantizacion de los tensores. Se incluyen variantes de la familia K-quant e I-quant de llama.cpp, con niveles que van desde 1 bit por peso (IQ1_S, IQ1_M) hasta 6 bits (Q6_K). No se documenta ninguna innovacion de entrenamiento ni tecnica de decodificacion.

## Capacidades

- Generacion de texto: capacidad esperada por ser un modelo de lenguaje, aunque no se detalla en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: al ofrecerse en cuantizaciones desde IQ1 hasta Q6_K, el modelo se puede ejecutar con llama.cpp u Ollama en portatiles y equipos de sobremesa con GPU modesta o incluso solo CPU, aprovechando las variantes Q4_K_M o Q5_K_M como equilibrio entre calidad y memoria.
- Prototipado rapido de aplicaciones de texto: las cuantizaciones ligeras (Q2_K, IQ3) permiten levantar un servicio de generacion de texto en entornos con poca VRAM para validar flujos de producto antes de invertir en hardware.
- Despliegue en dispositivos con memoria limitada: las variantes IQ1 e IQ2 permiten cargar el modelo en sistemas embebidos o contenedores con restricciones estrictas de RAM, a costa de una perdida de calidad que debe evaluarse empiricamente.
- Experimentacion con tecnicas de cuantizacion: el repositorio sirve como banco de pruebas para comparar el efecto de distintos niveles de cuantizacion i1 sobre un mismo modelo base, midiendo perplejidad y calidad de generacion.
- Generacion de texto offline en entornos sin conectividad: al ser pesos GGUF ejecutables localmente, el modelo puede integrarse en herramientas de escritorio que requieran procesamiento de lenguaje sin enviar datos a la nube.
- Fine-tuning ligero o evaluacion academica: el modelo base puede servir como punto de partida para experimentos de ajuste con LoRA, aunque para ello conviene usar los pesos originales en safetensors en lugar de las cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~3B parametros, las cuantizaciones Q4_K_M ocupan aproximadamente 1,8-2,2 GB, Q5_K_M en torno a 2,2-2,5 GB, Q6_K cerca de 2,6-3 GB e IQ2/IQ1 por debajo de 1,5 GB. Estas cifras son estimaciones por tamano de modelo; el repo no publica tamanos de fichero.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) puede ejecutar las cuantizaciones medias y altas. Para despliegues de servidor, A100 o H100 no son necesarias para este tamano y resultan sobredimensionadas.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; las variantes IQ1/IQ2 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos motores convendria usar los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (i1-GGUF, este repo) | ~3B (segun denominacion) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-3B | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Llama 3.2 3B | 3,21B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Phi-3.5-mini | 3,8B | 128.000 tokens | MIT | safetensors, GGUF | Hugging Face, Ollama |

La comparativa se ofrece como referencia de categoria (modelos de ~3B parametros con cuantizaciones GGUF disponibles); no se dispone de datos de rendimiento de Nanbeige4.3-3B para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion muy escasa: la model card del repositorio solo documenta el proceso de cuantizacion; no hay datos de arquitectura, entrenamiento, licencia ni idiomas.
- Licencia desconocida: al no indicarse la licencia del modelo base ni de la cuantizacion, no se puede garantizar el uso comercial. Es imprescindible consultar la licencia del modelo original `Nanbeige/Nanbeige4.3-3B` antes de cualquier despliegue en produccion.
- Inconsistencia en parametros: el dato de safetensors (1.421.266) no cuadra con un modelo de 3B; conviene verificar el modelo base antes de asumir requisitos de memoria.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Perdida de calidad por cuantizacion: las variantes IQ1 e IQ2 degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.
- Sin soporte confirmado de tool calling ni agentes: no hay evidencia en la informacion disponible.
- Sesgos: no documentados; se heredan los del dataset de entrenamiento del modelo base, desconocido.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/mradermacher/Nanbeige4.3-3B-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
