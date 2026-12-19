# Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant-MLX es un modelo borrador (drafter) de decodificacion especulativa, denominado DFlash-2, distribuido en formato MLX por el usuario Avifenesh. Deriva del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4-assistant (revision `1966a87a`) y conserva las 36 matrices cuantizadas con los codigos de 4 bits de Meta byte a byte, mientras que los otros 45 tensores se copian sin modificaciones. El repositorio ocupa 1.9 GB.

Su proposito es acelerar la inferencia del modelo objetivo Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX mediante decodificacion especulativa: el borrador propone tokens que el modelo objetivo verifica, reduciendo el coste por token generado. Segun las mediciones del autor en un M5 Pro con 64 GB y oMLX 0.8.7, la velocidad de decodificacion pasa de 16.4 tok/s a hasta 34.5 tok/s en ocho tareas mixtas, con salida greedy identica a la obtenida sin el borrador.

El modelo esta etiquetado con la arquitectura qwen3, cuantizacion int4 y licencia Apache 2.0, y se integra en el ecosistema MLX de Apple para ejecucion local en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (etiqueta del repositorio; modelo borrador DFlash-2) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (4 bits), 36 matrices cuantizadas heredadas del modelo base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El repositorio contiene el borrador de bloques (block drafter) DFlash-2 que Meta distribuye para decodificacion especulativa, adaptado al formato MLX. La conversion mantiene las 36 matrices cuantizadas con los codigos de 4 bits del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4-assistant en la revision `1966a87a` sin alterarlos, y copia los 45 tensores restantes tal cual. El conjunto resultante pesa 1.9 GB.

La conversion se realizo con el comando `myron quant import-glimmer` de la herramienta myron, cuyo recibo es el archivo `myron-import.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es precisamente el mecanismo de decodificacion especulativa: el borrador genera propuestas de tokens que el modelo objetivo valida, lo que permite acelerar la generacion sin modificar la salida greedy.

## Capacidades

- Generacion de texto acelerada mediante decodificacion especulativa como modelo borrador junto al objetivo Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX.
- Preservacion exacta de la salida greedy: con el borrador activo, la salida es identica a la producida sin el, segun las mediciones del autor.
- Ejecucion local en Apple Silicon a traves de MLX y del runtime oMLX (version 0.8.7 en las pruebas).
- Integracion como modelo borrador configurable en oMLX, con la cuantizacion del borrador desactivada en tiempo de carga porque los pesos ya estan cuantizados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Aceleracion de inferencia local en Mac: configurar este repositorio como modelo borrador DFlash del objetivo Muse-Glimmer-1.5-30B-INT4-MLX en oMLX para duplicar aproximadamente la velocidad de decodificacion (de 16.4 a hasta 34.5 tok/s en M5 Pro con 64 GB), manteniendo la salida greedy identica.
- Asistentes conversacionales en dispositivo: al reducir el tiempo por token, mejora la latencia percibida en chat multi-turno ejecutado integramente en un equipo Apple Silicon sin dependencia de la nube.
- Generacion de codigo interactiva: la aceleracion de decodificacion reduce el tiempo de espera en completado de codigo dentro de editores e IDE que consumen el modelo objetivo via MLX.
- Procesamiento por lotes en local: en tareas de generacion masiva (resumenes, clasificacion, extraccion de datos) el mayor throughput reduce el tiempo total de ejecucion en el mismo hardware.
- Evaluacion y benchmarking de modelos: permite medir el impacto real de la decodificacion especulativa sobre el modelo objetivo en tareas mixtas, replicando la metodologia del autor (ocho tareas mixtas con los ajustes de sampling de la model card).
- Despliegue de bajo coste en estaciones de trabajo Mac: equipos con Apple Silicon y 64 GB de memoria unificada pueden servir el modelo objetivo con el borrador sin GPU dedicada.
- Reproducibilidad de pesos cuantizados: util para verificar que los codigos de 4 bits del modelo base de Meta se conservan byte a byte tras la conversion a MLX.

## Benchmarks y rendimiento

| Metrica | Sin borrador | Con borrador DFlash-2 |
|---|---|---|
| Velocidad de decodificacion (M5 Pro, 64 GB, oMLX 0.8.7, 8 tareas mixtas) | 16.4 tok/s | hasta 34.5 tok/s |
| Salida greedy | referencia | identica a la referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio del borrador ocupa 1.9 GB; debe sumarse la memoria del modelo objetivo Muse-Glimmer-1.5-30B-INT4-MLX, cuyo requisito no esta disponible en la informacion proporcionada.
- Hardware de referencia medido: Apple M5 Pro con 64 GB de memoria unificada.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (serie M).
- Compatibilidad con GPU consumer: no disponible para GPU NVIDIA/AMD; el formato MLX no es el estandar en esas plataformas.
- Opciones de despliegue: runtime oMLX (version 0.8.7 en las pruebas), configurando este directorio como modelo borrador DFlash del objetivo y desactivando la cuantizacion del borrador en tiempo de carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16.4 tok/s sin borrador y hasta 34.5 tok/s con borrador en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX | Borrador especulativo DFlash-2 en MLX | no disponible (repo de 1.9 GB) | no disponible | Hasta 34.5 tok/s con el objetivo en M5 Pro | apache-2.0 | Hugging Face (0 descargas, 1 like) |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Modelo base cuantizado INT4 (origen de los pesos) | no disponible | no disponible | no disponible | no disponible (politica de uso de Meta, sin cambios) | Hugging Face |
| Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX | Modelo objetivo en MLX | no disponible | no disponible | 16.4 tok/s sin borrador en M5 Pro | no disponible | Hugging Face |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador auxiliar: no esta pensado para usarse solo, sino junto al objetivo Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX.
- Las mediciones de rendimiento provienen de un unico entorno (M5 Pro, 64 GB, oMLX 0.8.7, ocho tareas mixtas) y no se han replicado en otro hardware.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay validacion externa de la comunidad.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La licencia del repositorio figura como apache-2.0, pero la model card indica que la licencia y la politica de uso son las de Meta, sin cambios; conviene revisar la politica del modelo base antes de un uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estas propiedades dependen del modelo objetivo.
- La salida greedy es identica con y sin borrador segun el autor, pero no se documenta el efecto con sampling no greedy.
- Requiere desactivar la cuantizacion del borrador en tiempo de carga en oMLX, ya que los pesos ya estan cuantizados a 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo objetivo MLX: https://huggingface.co/Avifenesh/Muse-Glimmer-1.5-30B-INT4-MLX
- Herramienta myron: https://github.com/avifenesh/myron
