# ArrowLabs/AresXS1-3M

## Resumen

AresXS1-3M es un modelo de lenguaje de 2.892.802 parámetros (aproximadamente 3 millones) desarrollado por ArrowLabs, el primer miembro de la familia AresXS. Utiliza la arquitectura propietaria AXS1, implementada como código personalizado dentro del repositorio, y está orientado a la generación de texto en inglés.

Se trata de un modelo extremadamente pequeño y de propósito general, entrenado sobre datasets como MoreThought/PerfectWikihow, ArrowLabs/UltraDCLM-1.1 y MoreThought/SuperiorThoughts-1. Su punto fuerte declarado es el razonamiento de sentido común físico (physical commonsense), con una ventana de contexto de 512 tokens y un vocabulario reducido de 1.536 tokens.

Su relevancia actual es principalmente experimental: demuestra hasta qué punto puede llegar el rendimiento en razonamiento de sentido común con un presupuesto de parámetros mínimo, y su licencia Apache 2.0 permite estudiarlo y ajustarlo libremente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | AXS1 (causal LM, implementación custom en el repo) |
| Parámetros totales | 2.892.802 |
| Parámetros activos | No applica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (pesos safetensors; cuantización GGUF no disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers, requiere `trust_remote_code=True`) |

Datos adicionales de arquitectura proporcionados por el autor: anchura del modelo 512, anchura del feed-forward 2.048, vocabulario de 1.536 tokens y embeddings de entrada/salida compartidos (tied).

## Arquitectura y entrenamiento

AresXS1-3M emplea la arquitectura AXS1, un modelo de lenguaje causal estándar con embeddings atados entre entrada y salida. La implementación se distribuye dentro del propio repositorio como código personalizado de Transformers, por lo que es necesario cargar el modelo con `trust_remote_code=True` tanto en el tokenizador como en el modelo.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta de los datasets, ni si se aplicaron técnicas de alineación como RLHF o DPO. Los únicos datos conocidos sobre los datos de entrenamiento son los tres conjuntos utilizados: MoreThought/PerfectWikihow, ArrowLabs/UltraDCLM-1.1 y MoreThought/SuperiorThoughts-1.

## Capacidades

- Generación de texto en inglés con un vocabulario muy reducido de 1.536 tokens.
- Razonamiento de sentido común físico, su tarea declarada con mejor rendimiento (ver PIQA).
- Capacidad de generación condicionada por prompt hasta 512 tokens de contexto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito.

## Casos de uso

- Experimientos de investigación sobre scaling laws: el modelo permite entrenar y evaluar un LM de 3 millones de parámetros con licencia permisiva para estudiar la relación entre tamaño y rendimiento en tareas de commonsense.
- Evaluación académica de sentido común físico: dada su ventaja relativa en PIQA (58,49 % de precisión normalizada), es un sujeto de prueba útil para研究 sobre razonamiento físico en modelos diminutos.
- Aprendizaje y docencia: su tamaño permite ejecutarlo en cualquier máquina, incluso sin GPU, para ilustrar los conceptos básicos de un transformer causal desde cero.
- Prototipado rápido de pipelines de generación: sirve como modelo de prueba en integraciones con Transformers (tokenizer + AutoModelForCausalLM) antes de pasar a modelos mayores.
- Baseline para benchmarks de modelos pequeños: su licencia Apache 2.0 y su implementación abierta permiten reproducir y comparar resultados con modelos similares del rango 3-10M de parámetros.
- Generación de texto experimental en aplicaciones de borde: con 3M de parámetros, cabe en dispositivos con recursos muy limitados, aunque con la advertencia de que la calidad y coherencia serán baja.
- Exploración de fine-tuning: por su tamaño, permite experimentar con ajustes rápidos sobre datasets específicos en una sola GPU de consumo o incluso en CPU.

## Benchmarks y rendimiento

El autor publica resultados en cuatro benchmarks de sentido común:

| Benchmark | Acc Norm (%) |
|---|---:|
| HellaSwag | 26,22 |
| PIQA | 58,49 |
| ARC-Easy | 33,54 |
| ARC-Challenge | 21,16 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 2,89M de parámetros en FP32, el modelo ocupa aproximadamente 11,6 MB; en FP16, unos 5,8 MB. Cabe en cualquier GPU, incluida una GTX 1050 o incluso en CPU.
- GPU recomendadas: cualquiera; el modelo es demasiado pequeño para aprovechar tarjetas como A100 o H100. La RTX 4090 es sobradamente suficiente, pero el cuello de botella será la sobrecarga de Python/Transformers, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo y en cualquier iGPU moderna.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la única vía documentada. vLLM, llama.cpp, Ollama y TGI no están mencionados y su compatibilidad no es segura dado el código personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AresXS1-3M | 2,89M | 512 | Apache 2.0 | Hugging Face (código custom) |
| Alternativas de ~3M parámetros | No disponible | No disponible | No disponible | No disponible |

No dispongo de datos verificados de modelos comparables del mismo orden de magnitud (en torno a 3M de parámetros con impresiones comparables en commonsense) en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero al ser un modelo entrenado solo en inglés y con un vocabulario de 1.536 tokens, hereda los sesgos de sus datasets y tiene cobertura léxica muy restringida.
- Riesgo de alucinación: alto. El propio autor indica que, como SLM, puede producir salidas incompletas o inexactas.
- Limitación de idioma: solo inglés; el vocabulario de 1.536 tokens impide una codificación eficiente de otros idiomas.
- Limitación de contexto: 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial e intelectual, pero la implementación custom (`trust_remote_code=True`) debe revisarse antes de ejecutarla en producción por motivos de seguridad.
- Caveats de producción: no documenta tool calling, no hay cuantizaciones GGUF y el rendimiento en tareas de razonamiento es propio de un modelo diminuto (p. ej. ARC-Challenge 21,16 %, cerca del azar).
- Repositorio con 0 descargas y 1 me gusta en el momento de la consulta, lo que sugiere nula validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ArrowLabs/AresXS1-3M
- Datasets citados:
  - https://huggingface.co/datasets/MoreThought/PerfectWikihow
  - https://huggingface.co/datasets/ArrowLabs/UltraDCLM-1.1
  - https://huggingface.co/datasets/MoreThought/SuperiorThoughts-1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.
