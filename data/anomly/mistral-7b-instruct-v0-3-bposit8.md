# Anomly/Mistral-7B-Instruct-v0.3-bposit8

## Resumen

Anomly/Mistral-7B-Instruct-v0.3-bposit8 es una recuantizacion del modelo Mistral-7B-Instruct-v0.3 de Mistral AI al formato b-posit8, publicada por el usuario Anomly. No se trata de un modelo nuevo ni de un fine-tune: es una conversion de pesos del modelo original a un tipo tensorial de 8 bits con codificacion posit (es = 2) y bloques de 32 pesos con una escala potencia de dos, orientada a un perfil de ejecucion determinista denominado INVAR. El objetivo declarado es que la inferencia produzca activaciones y logits identicos bit a bit en x86, CUDA y aarch64, de modo que una respuesta servida pueda reproducirse y verificarse a partir de los pesos y los identificadores de tokens.

El modelo conserva la arquitectura y los 7.248.023.552 parametros del Mistral-7B-Instruct-v0.3 original, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0. La diferencia practica frente a otras cuantizaciones es que b-posit8 es un tipo tensorial nuevo (tipo 43 de GGUF, file type 42) que no esta reconocido por el visor de cuantizaciones del Hub, y que solo funciona en el fork determinista de llama.cpp que utiliza INVAR, no en llama.cpp estandar ni en Ollama.

Su relevancia es acotada pero concreta: cubre el nicho de inferencia verificable y reproducible, donde el interes no es el rendimiento bruto sino la capacidad de auditar una respuesta. El propio autor advierte que el tipo de dato por si solo no garantiza reproducibilidad: sin el perfil determinista de operaciones elementales, b-posit8 diverge entre maquinas mas que Q8_0. La reproducibilidad es el par formado por el tipo y el perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | b-posit8 (8 bits por peso mas una escala potencia de dos de 8 bits con signo por cada 32 pesos; 8,25 bits por peso) |
| Idiomas soportados | ingles (segun la model card); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (file type 42, tensor type 43); fichero `Mistral-7B-Instruct-v0.3-bposit8.gguf` de 7,48 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-7B-Instruct-v0.3: un transformer decoder-only denso de 7.248 millones de parametros con atencion de ventana deslizante y contexto de 32.768 tokens, instruido mediante alineamiento sobre el modelo base. Esta publicacion no entrena ni modifica el comportamiento del modelo; solo transforma la representacion numerica de sus pesos.

La innovacion tecnica esta en el formato y en el runtime. Cada bloque de 32 pesos comparte una escala potencia de dos de 8 bits con signo y cada peso se codifica como un posit de 8 bits con es = 2. Todas las multiplicaciones de matrices acumulan en un quire de 256 bits con un unico redondeo, de modo que el resultado es independiente del orden de acumulacion y del hardware. El perfil exacto de INVAR especifica tambien las operaciones elementales deterministas necesarias para que el grafo completo sea identico bit a bit entre x86, NVIDIA CUDA y aarch64; el autor indica que se compararon volcados de grafo tensor a tensor. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF o DPO especificos de esta conversion, mas alla del alineamiento ya presente en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct original.
- Razonamiento, codigo y matematicas a nivel de un modelo de 7B instruido.
- Inferencia determinista y reproducible: mismas entradas y pesos producen logits identicos bit a bit en x86, CUDA y aarch64 bajo el perfil exacto.
- Verificacion de respuestas servidas mediante `invar verify` sobre un registro `worldline.jsonl`, con comprobaciones puntuales y reejecucion.
- Soporte de tool calling y function calling en la medida en que lo ofrece el modelo base; la model card no documenta capacidades adicionales.
- Capacidades multilingues limitadas: la model card declara unicamente ingles, aunque el modelo base soporta varios idiomas.
- No se documentan modos de razonamiento extendido, vision ni audio en esta publicacion.

## Casos de uso

- Auditoria de respuestas en produccion: con `invar serve` y `invar verify` se puede reconstruir una respuesta concreta a partir de los pesos y los identificadores de tokens, lo que permite demostrar a un tercero que la salida servida corresponde realmente al modelo declarado.
- Sistemas con requisitos de cumplimiento: en entornos regulados donde hay que justificar cada salida, el perfil determinista elimina la variabilidad entre nodos de computo y simplifica la trazabilidad.
- Reproducibilidad de investigacion: permite que un articulo o evaluacion sea replicable exactamente en otra maquina, sin depender de la GPU o la CPU del autor original.
- Despliegue en flotas heterogeneas: al ser identico bit a bit en x86, CUDA y aarch64, se puede repartir la inferencia entre nodos con distinto hardware sin que cambien los resultados, util en comparativas A/B y en cache de respuestas.
- Pruebas de regresion de modelos: sirve como referencia estable para detectar cambios introducidos por actualizaciones de runtime, kernels o drivers, comparando volcados de grafo y logits.
- Entornos con memoria ajustada: con 8,25 bits por peso y un fichero de 7,48 GB, el modelo cabe en GPUs de consumo con 12 GB o mas y en servidores modestos, siempre que se use el fork determinista de llama.cpp.
- Generacion de codigo y asistencia tecnica en ingles: apropiado para pipelines internos donde la reproducibilidad importa mas que la calidad puntera, con la ventana de 32.768 tokens del modelo base para contexto de repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de determinismo (igualdad bit a bit del grafo completo entre x86, CUDA y aarch64) y una observacion comparativa: el tipo b-posit8 por si solo, sin el perfil determinista, presenta una divergencia entre maquinas mayor que Q8_0. No se aportan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: en torno a 8-9 GB para los pesos (7,48 GB de fichero) mas la memoria de contexto y el espacio de trabajo del runtime; con 32.768 tokens de contexto la demanda adicional puede ser considerable.
- GPU recomendadas: NVIDIA A100 o H100 para servicio concurrente; RTX 4090 (24 GB) para desarrollo y despliegue de una sola instancia con contexto amplio.
- GPU de consumo: cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080) con contextos moderados; en 8 GB no es viable.
- Opciones de despliegue: exclusivamente el fork determinista de llama.cpp que utiliza INVAR, invocado mediante `invar serve --model ... --binary llama-cli`. No funciona en llama.cpp estandar, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. La acumulacion en quire de 256 bits y el perfil determinista pueden penalizar el rendimiento frente a kernels optimizados convencionales, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anomly/Mistral-7B-Instruct-v0.3-bposit8 | 7,25 B | 32.768 | GGUF b-posit8 (tipo 43) | Apache 2.0 | Solo runtime INVAR; visor del Hub no reconoce la cuantizacion |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7,25 B | 32.768 | safetensors, GGUF | Apache 2.0 | Amplia: transformers, llama.cpp, vLLM, TGI |
| Mistral-7B-Instruct-v0.3 en Q8_0 | 7,25 B | 32.768 | GGUF | Apache 2.0 | llama.cpp estandar, Ollama, LM Studio |
| Mistral-7B-Instruct-v0.3 en Q4_K_M | 7,25 B | 32.768 | GGUF | Apache 2.0 | llama.cpp estandar, Ollama, LM Studio |

La diferencia frente a las cuantizaciones convencionales no es de calidad ni de tamano (8,25 bits por peso es comparable a Q8_0), sino de determinismo y de portabilidad del runtime: b-posit8 exige el fork de INVAR, mientras que Q8_0 y Q4_K_M funcionan en el ecosistema estandar. No se dispone de datos de benchmarks que permitan comparar la calidad de salida entre estas variantes.

## Limitaciones y advertencias

- Dependencia de runtime: no funciona en llama.cpp estandar, Ollama, vLLM ni TGI; requiere el fork determinista de llama.cpp y las herramientas de INVAR.
- El visor de GGUF del Hub no reconoce el tipo de cuantizacion y muestra "not able to determine the quantization variants"; el fichero es GGUF valido y el visor de metadatos lo lee correctamente.
- El determinismo no es una propiedad del tipo de dato aislado: sin el perfil exacto de operaciones elementales, b-posit8 diverge entre maquinas mas que Q8_0. Cualquier uso fuera del perfil INVAR pierde la garantia de reproducibilidad.
- Verificacion manual obligatoria: el autor recomienda comprobar el SHA-256 del fichero (`55b790ce4514baee4aa6343b141d950fd3c5069eca7b8c2f113d61cbbd97d1a9`) antes de confiar en el.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion y sesgos: los heredados del modelo base, sin mitigaciones adicionales documentadas en esta publicacion.
- Licencia: Apache 2.0 se mantiene sin cambios, incluidas las restricciones de uso y los requisitos de atribucion del modelo original.
- Madurez: 112 descargas y ninguna valoracion en el momento de la consulta; el ecosistema de herramientas es reducido y el tipo tensorial es nuevo, con soporte limitado fuera de INVAR.
- Sin datos publicados de calidad (MMLU, HumanEval, GSM8K) ni de rendimiento, por lo que la evaluacion debe hacerse por cuenta propia antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anomly/Mistral-7B-Instruct-v0.3-bposit8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio INVAR: https://github.com/anomly-labs/invar
- Especificacion del perfil exacto: `docs/EXACT-PROFILE-SPEC.md` en el repositorio INVAR
- Fixtures de conformidad y vectores de tokenizer: `go/crverify/testdata` en el repositorio INVAR
