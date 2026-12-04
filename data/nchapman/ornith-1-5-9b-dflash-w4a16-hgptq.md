# nchapman/Ornith-1.5-9B-DFlash-W4A16-HGPTQ

## Resumen

Ornith-1.5-9B-DFlash-W4A16-HGPTQ es una cuantizacion a 4 bits del modelo borrador (draft model) especulativo Ornith-1.5-9B-DFlash, publicado por el usuario nchapman. No se trata de un modelo generativo autonomo, sino de un drafter de decodificacion especulativa basado en difusion de bloques (block-diffusion) que acelera la inferencia del modelo objetivo Ornith-1.5-9B. En lugar de proponer un token por paso, propone 15 tokens futuros en paralelo con un tamano de bloque de 16.

La relevancia de esta ficha reside en su caracter de componente de infraestructura: reduce el coste de memoria del drafter de 2,41 GiB en BF16 a 0,70 GiB, lo que permite ejecutar conjuntamente el modelo objetivo cuantizado (por ejemplo, Ornith-1.5-9B-W2.6) y el drafter en una GPU de 8 GB. Esta optimizado para el runtime warp34, que lo consume mediante el flag --draft-model.

El repositorio declara 1.426.122.240 parametros en safetensors y un tamano de 0,8 GB, coherente con una cuantizacion W4A16 de un modelo de aproximadamente 9.000 millones de parametros. La licencia es Apache 2.0 y la libreria de carga es compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas con difusion de bloques paralela (block-diffusion speculative drafter), block_size=16 |
| Parametros totales | 1.426.122.240 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ con rotacion Hadamard (W4_g64 + H_64), fc en W8_g64 sin rotar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa de 6 capas que emplea difusion de bloques paralela con block_size=16. Su funcion es predecir en paralelo los 15 tokens siguientes al token actual, que el modelo objetivo Ornith-1.5-9B verifica despues. Esta disenado como complemento del modelo base ornith-ai/Ornith-1.5-9B-DFlash, del que es una version cuantizada (base_model_relation: quantized).

La cuantizacion aplica GPTQ con rotacion Hadamard y descomposicion de Cholesky a las 42 proyecciones transformer, con actorder="static" y grupos de 64 (W4_g64 + H_64). La capa fc se mantiene en W8_g64 sin rotacion. Segun la model card, esta configuracion preserva una similitud coseno de estados ocultos de 0,9879, una KL de logits del drafter de 0,0240, un 85,10% de acuerdo top-1 y un 92,00% de recall top-16 sobre 960 posiciones de borrador reservadas, comparado con el drafter de 16 bits. No se detallan en la informacion disponible los datos de entrenamiento del modelo original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de tokens borrador en paralelo (15 tokens por bloque de 16) para decodificacion especulativa.
- Aceleracion de la inferencia del modelo objetivo Ornith-1.5-9B mediante verificacion de propuestas.
- Integracion directa con el runtime warp34 a traves de --draft-model.
- Compatibilidad con cualquier checkpoint de Ornith-1.5-9B, incluidos los cuantizados W4A16 y W2.6A16-RCO.
- No es un modelo de chat ni de generacion autonoma: no se le atribuyen capacidades de razonamiento, codigo, vision, tool calling ni agentes.
- Soporte multilingue: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar Ornith-1.5-9B junto a este drafter en warp34 para reducir la latencia de generacion mediante verificacion especulativa de bloques de 15 tokens.
- Despliegue en GPU de 8 GB: combinar Ornith-1.5-9B-W2.6 con este drafter cuantizado, ya que juntos caben en 8 GB de VRAM segun la model card, habilitando inferencia acelerada en hardware de consumo.
- Servicio de chat de baja latencia: usar el drafter para disminuir el tiempo hasta el primer token y el tiempo por token en endpoints de texto interactivo.
- Reduccion de coste de memoria en servidores multiinquilino: el ahorro de 1,70 GiB frente al drafter en BF16 permite alojar mas instancias o liberar VRAM para el modelo objetivo.
- Evaluacion de pipelines de decodificacion especulativa: emplear el drafter como referencia para medir el impacto de la cuantizacion W4A16 en el acuerdo top-1 y el recall de candidatos.
- Integracion en herramientas de cuantizacion: usar warp34-quant-lab para reproducir o extender la receta Hadamard-GPTQ a otros drafters.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad del drafter frente a la version de 16 bits sobre 960 posiciones reservadas:

| Metrica | Valor |
|---|---|
| Similitud coseno de estados ocultos | 0,9879 |
| KL de logits del drafter | 0,0240 |
| Acuerdo top-1 | 85,10% |
| Recall top-16 de candidatos | 92,00% |
| Reduccion de VRAM | 3,43x (0,70 GiB frente a 2,41 GiB en BF16) |
| Ahorro de VRAM | 1,70 GiB |
| Reduccion de ancho de banda de memoria del drafter | ~3,4x |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un generador autonomo.

## Requisitos de hardware

- VRAM estimada: 0,70 GiB (754 MB) para el drafter cuantizado, frente a 2,41 GiB en BF16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM si se combina con Ornith-1.5-9B-W2.6; el drafter por si solo ocupa menos de 1 GB.
- Cabe en GPU de consumo: si, segun la model card, el conjunto modelo objetivo W2.6 + drafter cabe en 8 GB.
- Opciones de despliegue: runtime warp34 (unica opcion documentada, con --draft-model); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica una aceleracion significativa de la generacion y una reduccion de ancho de banda de ~3,4x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-DFlash-W4A16-HGPTQ | 1.426.122.240 | no disponible | safetensors (compressed-tensors) | apache-2.0 | Hugging Face, 32 descargas |
| Ornith-1.5-9B-DFlash (BF16) | no disponible | no disponible | safetensors | apache-2.0 (presumible) | Hugging Face |
| Ornith-1.5-9B-W4A16-HGPTQ | no disponible | no disponible | safetensors | apache-2.0 (presumible) | Hugging Face |
| Ornith-1.5-9B-W2.6A16-HGPTQ-RCO | no disponible | no disponible | safetensors | apache-2.0 (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo funciona como drafter junto a Ornith-1.5-9B y el runtime warp34.
- La cuantizacion introduce perdida de fidelidad: 85,10% de acuerdo top-1 y 92,00% de recall top-16, lo que puede reducir la tasa de aceptacion de tokens especulativos.
- Dependencia de un runtime especifico (warp34); no hay soporte documentado en frameworks estandar.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible.
- Riesgo de alucinacion no aplicable directamente al drafter, pero cualquier token aceptado incorrectamente puede propagarse al modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B.
- Repositorio con solo 32 descargas y 0 likes: ecosistema y validacion comunitaria muy limitados.
- El campo inference: false en la model card indica que no esta pensado para inferencia directa sin el runtime adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Ornith-1.5-9B-DFlash-W4A16-HGPTQ
- Modelo base drafter: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo objetivo cuantizado W4A16: https://huggingface.co/nchapman/Ornith-1.5-9B-W4A16-HGPTQ
- Modelo objetivo cuantizado W2.6A16-RCO: https://huggingface.co/nchapman/Ornith-1.5-9B-W2.6A16-HGPTQ-RCO
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
