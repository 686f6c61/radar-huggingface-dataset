# miyuki17/openevo-adapter-archive

## Resumen

`miyuki17/openevo-adapter-archive` es un repositorio de artefactos cientificos, no un modelo entrenado para uso general. Contiene un archivo publico y deduplicado de adaptadores LoRA y SD-LoRA (Stochastic Depth LoRA) generados durante la investigacion OpenEvo/WebShop, un conjunto de experimentos de aprendizaje por refuerzo y agentes sobre el entorno WebShop. El autor es `miyuki17` y el modelo base sobre el que se aplican todos los adaptadores es `Qwen/Qwen2.5-7B-Instruct`, un transformer denso de 7.600 millones de parametros con 32.768 tokens de contexto.

El objetivo declarado del repositorio es la preservacion y verificabilidad de artefactos experimentales tras la limpieza de servidores compartidos: permite localizar, validar mediante SHA-256 y restaurar adaptadores concretos, junto con sus manifiestos de entrenamiento y evidencias de replicacion. No es un espejo del modelo base ni implica que cada adaptador incluya mejoras cientificas; la propia model card advierte que la inclusion no supone mejora de resultados.

Es relevante ahora como ejemplo de buena practica de trazabilidad en investigacion reproducible con IA: fija revisiones, publica sumas de verificacion, separa pesos de adaptador de los pesos base y documenta limites de licencia. Para un desarrollador que busque un modelo listo para produccion, este repositorio no es adecuado; para un investigador que quiera reproducir experimentos de agentes sobre WebShop con Qwen2.5-7B, si lo es.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA y SD-LoRA sobre transformer denso (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para los adaptadores (el modelo base tiene 7.600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en el repositorio; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos de adaptador en safetensors) |
| Idiomas soportados | Chino (zh) e ingles (en), segun las etiquetas del repositorio |
| Licencia | `other` (ver `LICENSES.md` en el repositorio; no se detalla el texto) |
| Formato de pesos | safetensors (adaptadores PEFT), mas ficheros de estado de entrenamiento y manifiestos JSON |
| Tamano del repositorio | 0,4 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrupa adaptadores de bajo rango (LoRA) y una variante denominada SD-LoRA, aplicados sobre Qwen2.5-7B-Instruct. Los adaptadores modifican un subconjunto de matrices del transformer base mediante descomposiciones de rango bajo, de modo que el coste de almacenamiento es muy inferior al del modelo completo (0,4 GB frente a los aproximadamente 15 GB en bf16 del Qwen2.5-7B). La variante SD-LoRA incorpora un mecanismo de profundidad estocastica durante el entrenamiento, segun la nomenclatura del autor, aunque el repositorio no publica el detalle algorithmic completo.

El entrenamiento se enmarca en la investigacion OpenEvo/WebShop, orientada a agentes que operan en un entorno de compra simulado. El repositorio incluye manifiestos de panel congelado, evidencias de entrenamiento y reconciliacion combinada para la tanda H1.38A, un adaptador LoRA ordinario de control de metodo para H1.38B y evidencias de carga y replicacion independiente para H1.39. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO; tampoco se documentan innovaciones de decodificacion o atencion.

## Capacidades

- Las capacidades efectivas dependen integramente del modelo base Qwen2.5-7B-Instruct: generacion de texto, razonamiento, codigo y matematicas.
- Los adaptadores estan especializados en tareas de agente sobre WebShop (navegacion, seleccion de productos, cumplimiento de instrucciones de compra).
- Soporte de tool calling y function calling heredado del modelo base, no verificado de forma independiente en los adaptadores.
- Capacidades multilingues limitadas a chino e ingles segun las etiquetas del repositorio.
- No se documentan modos de razonamiento extendido, vision ni audio.
- No se documenta soporte de agentes multi-paso mas alla del entorno WebShop para el que fueron entrenados.

## Casos de uso

- Reproduccion de experimentos de agentes en WebShop: restaurar un adaptador concreto fijando la revision del repositorio y verificando los SHA-256 de `h138a/SHA256SUMS` antes de cargarlo sobre Qwen2.5-7B-Instruct.
- Auditoria de investigacion: comparar el adaptador de control LoRA ordinario de H1.38B con la variante SD-LoRA publicada por separado para evaluar el efecto del metodo, usando los manifiestos de reconciliacion incluidos.
- Docencia y formacion en reproducibilidad: usar el repositorio como ejemplo de estructura de artefactos con identidad cross-platform, manifiestos de publicacion y punteros de deduplicacion.
- Archivo a largo plazo: conservar adaptadores historicos congelados cuando el servidor original de entrenamiento se desmantela, manteniendo la posibilidad de localizarlos y verificarlos.
- Integracion en pipelines de evaluacion: cargar los adaptadores con la libreria `peft` y ejecutar baterias de evaluacion sobre el entorno WebShop para medir tasas de exito de tareas.
- Base para experimentos derivados: partir de un adaptador congelado y trazable como linea base antes de entrenar nuevas variantes, evitando reentrenar desde cero.
- Verificacion de cadena de custodia: seguir el puntero de estado adjunto hasta la identidad de contenido del modelo base, el codigo fuente y el manifiesto del experimento para reconstruir la procedencia completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni tasas de exito en WebShop, y advierte explicitamente que la presencia de un adaptador en el repositorio no implica que haya mejorado el resultado cientifico.

## Requisitos de hardware

- VRAM para inferencia: los adaptadores anaden un coste marginal (0,4 GB en disco); el requisito dominante es el del modelo base Qwen2.5-7B-Instruct.
- Modelo base en bf16: aproximadamente 15-16 GB de VRAM, adecuado para una RTX 4090 (24 GB) o A100 40 GB.
- Modelo base cuantizado a 8 bits: aproximadamente 8-9 GB, cabe en RTX 4080/4090 y en GPUs consumer de 12 GB con margen ajustado.
- Modelo base cuantizado a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 4,5-5,5 GB, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y similares.
- Despliegue: `peft` sobre transformers para cargar los adaptadores; vLLM y TGI admiten adaptadores LoRA dinamicos; llama.cpp y Ollama requieren convertir y fusionar previamente el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openevo-adapter-archive | Adaptadores sobre 7,6 B | No especificado (base: 32.768) | Archivo de LoRA/SD-LoRA | `other` | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Modelo base denso | Apache 2.0 (Qwen2.5, salvo excepciones) | Hugging Face, ampliamente usado |
| openevo-h136-qwen25-7b-webshop-lora | Adaptador sobre 7,6 B | No especificado | LoRA especializado en WebShop | No disponible | Hugging Face, publicacion compacta del mismo autor |

La comparativa con otros adaptadores de la comunidad no esta disponible en la informacion proporcionada. Frente al modelo base, este repositorio no anade capacidades nuevas verificables fuera del dominio WebShop; frente a la release compacta H1.36 del mismo autor, ofrece un archivo mas amplio con evidencias de replicacion y control de metodo.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado Qwen2.5-7B-Instruct y cargar el adaptador con `peft`.
- La licencia es `other` y el texto integro no se detalla en la informacion disponible; es imprescindible revisar `LICENSES.md` antes de cualquier uso comercial.
- El repositorio no contiene pesos base, imagenes Docker completas, la base de metricas de W&B, datos crudos de WebShop ni credenciales, por lo que la reproduccion completa exige recursos externos.
- La model card advierte que la presencia de un adaptador no implica mejora cientifica; no deben citarse como resultados validados sin consultar los manifiestos.
- El campo `model_revision` registrado en los estados corresponde a una identidad de contenido verificada localmente, no a un commit upstream de Hugging Face.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados del modelo base y del dominio de entrenamiento.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fechas de creacion y actualizacion del repositorio (2026) posteriores a la fecha habitual de publicacion de Qwen2.5; conviene verificar la integridad de los artefactos antes de confiar en ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miyuki17/openevo-adapter-archive
- Coleccion OpenEvo WebShop: https://huggingface.co/collections/miyuki17/openevo-webshop-6a91a3b9f4b19ace3f777e30
- Release compacta H1.36: https://huggingface.co/miyuki17/openevo-h136-qwen25-7b-webshop-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Gobernanza del experimento: https://github.com/mykcs/openevo-experiment/tree/bb57c88eb5de3036dee3ea9b095bc550dd6882c8
- Estandar de lenguaje: https://github.com/mykcs/openevo-experiment/tree/a1994980f16a922374f25442a599031825b2cf03
