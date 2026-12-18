# LiamCarter/Llama-2-7B-SliceGPT-50pct-aligned-20261218

## Resumen

Llama-2-7B-SliceGPT-50pct-aligned-20261218 es un checkpoint derivado de Llama 2 7B de Meta al que se ha aplicado poda estructurada mediante el metodo SliceGPT, con un objetivo de reduccion del 50 % de los parametros. El autor del repositorio es LiamCarter y el modelo base es `meta-llama/Llama-2-7b-hf`. El resultado es un modelo de aproximadamente 3.359 millones de parametros (reduccion real del 50,14 %), pensado para experimentacion en eficiencia computacional y no como un modelo listo para produccion.

La relevancia de este checkpoint es metodologica: demuestra que es posible eliminar la mitad de los parametros de un transformer denso mediante eliminacion de filas y columnas en las matrices de proyeccion, manteniendo la estructura del modelo y un formato de pesos nativo de SliceGPT en lugar de un formato estandar de Hugging Face. El repositorio se publica como lote de evaluacion fechado (2026-12-18) y no incluye resultados de benchmarks en la informacion disponible.

No se dispone de datos sobre el pipeline, los idiomas declarados ni el proceso de alineacion, pese a que el nombre del repositorio incluye el sufijo "aligned". Toda la informacion disponible proviene de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con poda estructurada SliceGPT |
| Parametros totales | 3.359.466.432 (reduccion del 50,1446 % respecto a Llama 2 7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | state dictionary nativo de SliceGPT (.pt) mas fichero .json de configuracion de slicing |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B, un transformer decoder-only denso con atencion causal y normalizacion RMSNorm. Sobre esa base se aplica SliceGPT, una tecnica de poda estructurada que proyecta las representaciones intermedias en un subespacio de menor dimension mediante matrices ortogonales y elimina filas y columnas de las matrices de pesos, reduciendo el ancho de las capas en lugar de aplicar poda dispersa no estructurada. El checkpoint conserva el diccionario de estado nativo de SliceGPT junto con la configuracion de slicing necesaria para reconstruir las dimensiones recortadas y los atajos residuales antes de cargar los tensores.

La model card indica que la variante es "original baseline" y que el ajuste nativo es `native_ratio=0.5479`, coherente con el objetivo del 50 % de reduccion. No se documenta el numero de tokens utilizados en el proceso, la composicion del dataset de calibracion, ni si hubo fases de fine-tuning, RLHF o DPO posteriores a la poda. Tampoco se describe la existencia de decodificacion especulativa ni de otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto autoregresiva, heredada de la arquitectura Llama 2.
- Razonamiento y conocimiento general: capacidades esperables de Llama 2 7B, aunque degradadas por la poda del 50 % y sin evaluacion publicada en la informacion disponible.
- Generacion de codigo y matematicas: no confirmada para este checkpoint concreto.
- Tool calling / function calling: no disponible; Llama 2 base no incorpora un formato de tool calling nativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en poda estructurada: el checkpoint sirve como referencia reproducible para comparar metodos de poda (SliceGPT frente a Wanda, SparseGPT u otros) sobre Llama 2 7B, ya que incluye el state dictionary nativo y la configuracion de slicing.
- Experimentos de eficiencia en inferencia: permite medir el ahorro real de memoria y latencia al reducir el ancho de las capas en un 50 %, siempre que se disponga del loader de SliceGPT.
- Validacion de pipelines de reconstruccion: util para probar herramientas que reconstruyen dimensiones recortadas y atajos residuales antes de cargar tensores, un paso critico en el despliegue de modelos podados.
- Estudio de degradacion de capacidades: permite cuantificar la perdida de rendimiento en tareas de conocimiento comun (la model card menciona evaluaciones CS5) tras eliminar la mitad de los parametros.
- Docencia y formacion: ejemplo practico de poda estructurada para cursos de eficiencia en modelos de lenguaje, con artefactos de procedencia y checksums incluidos.
- Base para fine-tuning de bajo coste: al tener la mitad de parametros, puede servir como punto de partida para experimentos de ajuste con recursos limitados, aunque requiere validar antes la calidad del modelo podado.
- Analisis de licencias y procedencia: el repositorio incluye LICENSE.txt, Notice y USE_POLICY.md, lo que lo hace util como caso de estudio de cumplimiento en modelos derivados de Llama 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se guardaron resultados de evaluacion CS5 (evaluacion de conocimiento comun) el 2026-12-17, pero no se incluyen las cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo denso de 3.359 millones de parametros en precision fp16 ocupa aproximadamente 6,7 GB de pesos; en int8, unos 3,4 GB; en int4, unos 1,7 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este checkpoint.
- GPU recomendadas: no disponible. Por tamano, el modelo cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en fp16, y en GPUs de datacenter como A100 o H100 sin problema de memoria.
- Cabe en consumer GPU: probablemente si en GPUs con 8 GB o mas en cuantizacion de 4 bits, pero no confirmado.
- Opciones de despliegue: no disponible. La model card indica que se debe usar el loader de SliceGPT con el par .pt y .json; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-2-7B-SliceGPT-50pct-aligned-20261218 | 3.359 M | no disponible | no disponible | llama2 | Hugging Face (repo de autor) |
| meta-llama/Llama-2-7b-hf | 6.738 M | 4.096 tokens (segun documentacion de Llama 2) | referencia base de Llama 2 7B | llama2 | Hugging Face (oficial) |
| Llama-2-7B podado con Wanda o SparseGPT | variable segun ratio | no disponible | no disponible | llama2 | repositorios de terceros |

La comparativa se limita a modelos de la misma familia y a alternativas de poda sobre Llama 2 7B. No se dispone de datos de rendimiento para este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La poda del 50 % de los parametros implica una degradacion esperable de la calidad respecto al modelo base; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El formato de pesos es nativo de SliceGPT (.pt mas .json), no safetensors ni GGUF, por lo que no se puede cargar directamente con `AutoModelForCausalLM` ni con herramientas estandar sin un loader especifico.
- La licencia llama2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar LICENSE.txt, Notice y USE_POLICY.md del repositorio antes de cualquier uso.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-18), lo que sugiere que no ha sido validado por la comunidad.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion: no evaluado para este checkpoint; en modelos podados suele aumentar al reducirse la capacidad del modelo.
- El sufijo "aligned" del nombre no esta respaldado por documentacion sobre el proceso de alineacion en la model card.
- La model card contiene texto en chino y en ingles; no hay traduccion oficial al castellano.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Llama-2-7B-SliceGPT-50pct-aligned-20261218
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Metadatos de procedencia: ./provenance.json (relativo al repositorio)
- Checksums: ./SHA256SUMS (relativo al repositorio)
- Licencia: ./LICENSE.txt (relativo al repositorio)
- Aviso legal: ./Notice (relativo al repositorio)
- Politica de uso aceptable: ./USE_POLICY.md (relativo al repositorio)
