# cameronbedard/granite-4.0-1b-GGUF

## Resumen

`cameronbedard/granite-4.0-1b-GGUF` es una conversión no oficial a formato GGUF del modelo `ibm-granite/granite-4.0-1b` de IBM, publicada por el usuario cameronbedard como parte de un proyecto de clase (CodePRISM). El modelo subyacente es un transformer denso de aproximadamente 1.630 millones de parámetros, derivado de la familia Granite 4.0 de IBM y publicado bajo licencia Apache 2.0. Esta conversión no cuenta con el respaldo de IBM y se distribuye en tres archivos GGUF (F16, Q4_K_M y Q8_0) pensados para inferencia local con llama.cpp y herramientas compatibles.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones GGUF disponibles del modelo Granite 4.0 de 1B, ya que el autor original no publica GGUF oficiales; por otro, permite ejecutar un modelo de IBM en hardware de consumo. La información técnica disponible es limitada: la model card se centra en el proceso de conversión y cuantización, no en datos de entrenamiento, benchmarks o capacidades detalladas del modelo base.

Conviene señalar que la model card indica que el `config` original declara `GraniteMoeHybridForCausalLM` con las 40 capas en modo `attention` y 0 expertos, y que el conversor escribe `general.architecture = granite` (denso), conservando claves `granite.ssm.*` sin uso en los metadatos. No se dispone de información sobre el contexto máximo, los idiomas soportados ni el rendimiento del modelo en benchmarks a partir de la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (el config original declara `GraniteMoeHybridForCausalLM` con 40 capas en modo `attention` y 0 expertos; el GGUF se etiqueta como `granite` denso) |
| Parámetros totales | 1.631.750.144 (dato de safetensors del modelo base) |
| Parámetros activos | no aplica (0 expertos declarados; no es MoE en la práctica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base más allá de la estructura declarada en el `config`: `GraniteMoeHybridForCausalLM` con 40 capas configuradas como `attention` y ningún experto activo, lo que en la práctica corresponde a un transformer denso. El conversor de llama.cpp (`convert_hf_to_gguf.py`, commit f6d944f6) escribe `general.architecture = granite` en los metadatos y deja claves `granite.ssm.*` residuales sin uso, lo que sugiere que el modelo base podría compartir infraestructura con variantes híbridas SSM/attention de la familia Granite 4.0, aunque esta conversión concreta no las utiliza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La model card tampoco documenta innovaciones técnicas como decodificación especulativa o atención lineal. El proceso de conversión sí está documentado con precisión: conversión a F16 con `convert_hf_to_gguf.py` y cuantización posterior con `llama-quantize` (build 12849, commit 84250b88e) a partir del F16. El autor verificó que la tokenización GGUF coincide con la del tokenizer de Hugging Face en 40 prompts de muestra del dataset CodePRISM ConDefects.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio indica uso previsto para diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el GGUF puede servirse mediante endpoints compatibles con la API de Hugging Face.
- Inferencia local: los tres archivos GGUF permiten ejecución con llama.cpp y herramientas derivadas.
- Razonamiento, código, matemáticas, visión, audio, tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Prototipado local en portátiles: el archivo Q4_K_M (aproximadamente 1,02 GB) permite ejecutar el modelo en CPU o GPU de consumo con llama.cpp, adecuado para pruebas rápidas de generación de texto sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: al ofrecer F16, Q8_0 y Q4_K_M del mismo modelo, permite medir la degradación de calidad frente al tamaño en pipelines de evaluación propios.
- Integración en aplicaciones de escritorio: el tamaño reducido del Q4_K_M facilita embeber el modelo en herramientas de escritorio con requisitos de memoria modestos.
- Servicio de endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo detrás de servidores compatibles con la API de Hugging Face para pruebas de integración.
- Reproducción de investigación: el autor documenta commits y hashes SHA-256 de cada archivo, lo que facilita la verificación de integridad en experimentos reproducibles.
- Fines educativos: al ser una conversión de un proyecto de clase, sirve como ejemplo práctico del flujo de conversión y cuantización con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para Q4_K_M, 1,8 GB para Q8_0 y 3,4 GB para F16, según los tamaños de archivo publicados.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM libre puede alojar Q4_K_M.
- GPU de consumo: sí cabe en tarjetas de consumo modernas (por ejemplo, RTX 3060, RTX 4060 o superiores) e incluso en sistemas con memoria unificada.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, servidores con endpoints compatibles). vLLM y TGI no están documentados para este formato en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.0-1b-GGUF (esta conversión) | 1.631.750.144 | no disponible | Apache 2.0 | GGUF | Conversión no oficial, 3 cuantizaciones |
| ibm-granite/granite-4.0-1b | 1.631.750.144 | no disponible | Apache 2.0 | safetensors | Modelo base oficial de IBM |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por IBM; el autor la publica como parte de un proyecto de clase y no garantiza paridad funcional con el modelo original.
- Metadatos inconsistentes: el config original declara `GraniteMoeHybridForCausalLM`, pero el GGUF se etiqueta como `granite` denso y conserva claves `granite.ssm.*` sin uso; esto puede confundir a herramientas que lean los metadatos.
- Sin benchmarks: no hay datos publicados de rendimiento que permitan validar la calidad de la conversión frente al modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no cuantificado en la información disponible.
- Sesgos: no documentados en la información proporcionada.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingüe ni ventanas de contexto largas.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución a IBM y al autor de la conversión.
- Verificación de integridad: los hashes SHA-256 publicados corresponden a una máquina concreta ("desktop"); conviene verificar los archivos tras la descarga.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/cameronbedard/granite-4.0-1b-GGUF
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-4.0-1b
- Revisión del modelo base usada en la conversión: `6a7381ba1f54d684ff508d991aeb7dc580157103`
- Conversor llama.cpp: `convert_hf_to_gguf.py` en commit `f6d944f6d5d3fd08e21414811d592a68d1f2c558`
- Cuantizador llama.cpp: build 12849, commit `84250b88e`
