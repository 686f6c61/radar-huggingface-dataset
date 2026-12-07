# Anomly/Qwen2.5-0.5B-Instruct-bposit8

## Resumen

Qwen2.5-0.5B-Instruct-bposit8 es una recuantizacion del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por Anomly dentro del proyecto INVAR. No es un modelo nuevo ni un ajuste fino: es el mismo transformer de 494 millones de parametros, convertido a un tipo tensorial denominado b-posit8 (32 codigos por bloque con escala potencia de dos, codigos posit de 8 bits, es = 2) y empaquetado en GGUF. Su proposito no es mejorar la calidad, sino habilitar inferencia determinista y verificable.

El valor diferencial esta en el perfil exacto de INVAR: cada matmul acumula en un quire de 256 bits con un unico redondeo, de modo que un runtime determinista produce activaciones y logits identicos bit a bit en x86, CUDA y aarch64. Esto permite que implementaciones de referencia independientes reproduzcan una respuesta servida a partir de los pesos y los token ids, algo que ninguna cuantizacion convencional garantiza por si sola.

Es relevante para equipos que necesitan auditabilidad en produccion: trazabilidad de respuestas, verificacion criptografica de pesos, y reproducibilidad de resultados entre maquinas. El coste es la dependencia de un fork especifico de llama.cpp (llama-cpp-et) y la ausencia de soporte en llama.cpp estandar u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), recuantizado a b-posit8 |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | b-posit8 (8,25 bits por peso: 8 bits de codigo mas 1 escala potencia de dos de 8 bits con signo cada 32 pesos) |
| Idiomas soportados | en (segun la model card; el modelo base Qwen2.5 es multilingue) |
| Licencia | apache-2.0 (la del modelo base, con sus restricciones y atribucion) |
| Formato de pesos | GGUF, file_type 42, tensor type 43 (b-posit8) |
| Tamano del repo | 0,5 GB (fichero de 0,52 GB) |
| SHA-256 | 7a56889a1eff44063abad894c8a6270debd10dba010556b8c1488cf2c8492651 |
| Runtime | llama-cpp-et (fork determinista de llama.cpp); no compatible con llama.cpp estandar ni Ollama |
| Descargas | 155 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 494 millones de parametros, entrenado por Alibaba Qwen con instrucciones y alineamiento conversacional. Esta publicacion no aporta entrenamiento nuevo; el autor solo realiza la conversion numerica y la empaqueta en GGUF.

La innovacion tecnica esta en el formato y en el perfil de ejecucion. b-posit8 usa bloques de 32 pesos con una escala potencia de dos compartida, lo que evita multiplicaciones de escala no exactas y mantiene el coste de almacenamiento en 8,25 bits por peso, comparable a Q8_0. El perfil exacto de INVAR impone acumulacion en quire de 256 bits con un solo redondeo por matmul, lo que elimina la no determinacion por orden de reduccion en punto flotante. La model card es explicita: el tipo por si solo no basta; sin el perfil determinista de operaciones elementwise, b-posit8 diverge entre maquinas mas que Q8_0. La reproducibilidad es la combinacion de tipo mas perfil.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento basico e instrucciones en formato chat.
- Generacion de codigo y matematicas simples, limitada por el tamano del modelo base.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta cuantizacion).
- Inferencia determinista y verificable bit a bit en x86, CUDA y aarch64 bajo el perfil exacto de INVAR.
- Reproduccion de una respuesta servida a partir de los pesos y los token ids mediante implementaciones de referencia independientes.
- Verificacion de integridad del fichero mediante SHA-256 publicado.
- Idiomas: la model card declara en; el modelo base soporta mas idiomas, pero no se documenta el comportamiento tras la recuantizacion.

## Casos de uso

- Auditoria de respuestas en produccion: servir el modelo con `invar serve` y conservar el worldline junto con los token ids permite que un tercero reproduzca exactamente la respuesta generada, util en entornos regulados o con requisitos de trazabilidad.
- Verificacion de cadena de custodia de pesos: el SHA-256 publicado y la comprobacion previa con `sha256sum` permiten descartar ficheros alterados antes de desplegar.
- Testing de regresion determinista: al ser bit-identico entre maquinas, sirve como fixture de referencia para validar cambios en pipelines de inferencia sin ruido por no determinacion.
- Educacion e investigacion en aritmetica de bajo nivel: el par b-posit8 mas quire de 256 bits es un caso de estudio concreto de cuantizacion reproducible y de implementacion de posit en GGUF.
- Prototipado de agentes conversacionales ligeros: con 0,5 GB y 494 millones de parametros cabe en cualquier entorno y permite iterar sobre prompts y flujos multi-paso sin coste de GPU dedicada.
- Conformidad de runtimes: la especificacion publica y los vectores de conformidad en `go/crverify/testdata` permiten a otros desarrolladores validar sus propias implementaciones del perfil exacto.
- Clasificacion y extraccion de informacion en texto en ingles: tareas de baja complejidad donde el determinismo importa mas que la calidad puntera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medicion de determinismo: el grafo completo de esta familia es bit-identico entre CPUs x86, NVIDIA CUDA y aarch64, comparando volcados tensor por tensor. Tambien se reporta que el tipo b-posit8 aislado, sin el perfil determinista, presenta mayor divergencia entre maquinas que Q8_0.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-1 GB para pesos; el overhead del runtime es bajo dado el tamano del modelo.
- GPU: cualquier GPU con soporte CUDA del fork llama-cpp-et; no se documentan modelos concretos recomendados.
- Consumer GPU: si, cabe holgadamente en cualquier GPU consumer moderna e incluso en CPU.
- CPU: soportado en x86 y aarch64 bajo el perfil exacto.
- Despliegue: exclusivamente mediante INVAR (`invar serve` con binario `llama-cli`) sobre el fork llama-cpp-et. No funciona en llama.cpp estandar, Ollama, vLLM ni TGI.
- Verificacion: `invar verify worldline.jsonl --model ... --binary llama-cli --spot-check --units --reexec`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Determinismo | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-bposit8 | 494 M | GGUF b-posit8 (8,25 bits/peso) | Si, con perfil exacto INVAR | llama-cpp-et (fork) | apache-2.0 |
| Qwen2.5-0.5B-Instruct (original) | 494 M | safetensors (BF16) | No | transformers, vLLM, TGI | apache-2.0 |
| Qwen2.5-0.5B-Instruct en Q8_0 | 494 M | GGUF Q8_0 | No | llama.cpp, Ollama | apache-2.0 |

La diferencia frente a las alternativas no es de calidad ni de tamano, sino de garantia de reproducibilidad y de compatibilidad de runtime. El original y la variante Q8_0 ofrecen ecosistema amplio y despliegue sencillo; esta version ofrece determinismo verificable a cambio de atarse a un fork.

## Limitaciones y advertencias

- Solo funciona en el fork llama-cpp-et usado por INVAR; no es compatible con llama.cpp estandar ni con Ollama.
- El visor GGUF del Hub no reconoce el tipo b-posit8 y muestra "not able to determine the quantization variants"; el fichero es valido y el visor de metadatos lo lee correctamente.
- El determinismo requiere el perfil exacto completo; usar los pesos con un runtime convencional elimina la garantia y puede aumentar la divergencia respecto a Q8_0.
- Capacidad limitada por el modelo base: 494 millones de parametros implican menor calidad en razonamiento complejo, matematicas y codigo que modelos de mayor tamano.
- La model card declara solo ingles; el comportamiento multilingue tras la recuantizacion no esta documentado.
- Riesgo de alucinacion propio de un modelo pequeno; el determinismo no implica correccion factual.
- Licencia apache-2.0 heredada del modelo base, con sus requisitos de atribucion y restricciones de uso; conviene revisar la licencia upstream de Qwen2.5.
- Ecosistema muy reducido: 155 descargas y ningun like en el momento de la consulta, lo que limita el soporte comunitario.
- No hay benchmarks publicados de calidad tras la cuantizacion, por lo que la degradacion respecto al original no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anomly/Qwen2.5-0.5B-Instruct-bposit8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio INVAR: https://github.com/anomly-labs/invar
- Especificacion del perfil exacto: `docs/EXACT-PROFILE-SPEC.md` en el repositorio INVAR
- Vectores de conformidad y tokenizer: `go/crverify/testdata` en el repositorio INVAR
