# GrillingWithJorge/Ornith-1.5-9B-oQ4e-fp16-mtp

## Resumen

Ornith-1.5-9B-oQ4e-fp16-mtp es una cuantizacion en 4 bits del modelo base Ornith-1.5-9B, un transformer de la familia qwen3_5 con aproximadamente 9.650 millones de parametros. El artefacto ha sido generado por el usuario GrillingWithJorge mediante la herramienta oQ (oMLX v0.7.0), que aplica cuantizacion de precision mixta y produce pesos en formato MLX safetensors para su ejecucion nativa en Apple Silicon.

La relevancia de esta publicacion es practica: reduce el modelo a unos 7,1 GB de repositorio, lo que permite ejecutar un modelo de casi 10.000 millones de parametros en equipos con memoria unificada moderada. La cuantizacion conserva los modulos de vision y MTP (multi-token prediction) del modelo original, algo poco habitual en las cuantizaciones de la comunidad.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: no incluye model card con detalles de entrenamiento, benchmarks ni licencia explicita, por lo que su evaluacion debe remitirse al modelo base y a las pruebas propias del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo qwen3_5, segun tag del repositorio) |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, precision mixta (oQ); pesos float16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (float16) |
| Tamano del repositorio | 7,1 GB |
| Libreria de inferencia | MLX |
| Modulos conservados | Vision y MTP (multi-token prediction) |
| Fecha de publicacion | 2026-10-13 (actualizado 2026-12-11) |
| Descargas / likes | 16 / 0 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5, una arquitectura transformer densa de aproximadamente 9,65 mil millones de parametros. El repositorio no documenta la composicion del dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; toda esa informacion debe consultarse en la model card del modelo original Ornith-1.5-9B, que no forma parte de la informacion disponible.

La innovacion tecnica de este artefacto es la cuantizacion de precision mixta de oQ (oMLX v0.7.0): asigna 4 bits con group size 64 a la mayoria de las capas mientras mantiene determinados modulos en mayor precision, y conserva explicitamente los componentes de vision y de multi-token prediction (MTP). El uso de float16 en los pesos esta pensado para aprovechar la aceleracion nativa de fp16 en chips M1 y M2, donde el autor reporta aproximadamente un 20 % mas de velocidad en la fase de prefill; para M3 y posteriores recomienda una variante no fp16.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base qwen3_5 de 9,65 B; el alcance exacto no esta documentado en este repositorio.
- Procesamiento de vision: los modulos visuales se han conservado en la cuantizacion, por lo que el modelo mantiene capacidad multimodal de entrada de imagen.
- Decodificacion multi-token (MTP): se conservan las cabezas de multi-token prediction, que pueden acelerar la generacion mediante decodificacion especulativa interna.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 7,1 GB de pesos, el modelo cabe en equipos de 16 GB o mas de memoria unificada, lo que permite disponer de un modelo de ~9,65 B en un portatil Apple Silicon sin GPU dedicada.
- Prototipado rapido de asistentes multimodales: al conservar los modulos de vision, se puede construir un pipeline de pregunta-respuesta sobre imagenes usando MLX directamente en el equipo del desarrollador.
- Generacion de texto asistida por MTP: las cabezas de multi-token prediction permiten experimentar con decodificacion especulativa para reducir la latencia en tareas de generacion larga.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de oQ 4 bits frente al modelo original en tareas de razonamiento y codigo.
- Despliegue en entornos con restricciones de memoria: equipos de desarrollo con 16-24 GB de RAM unificada pueden servir el modelo para tareas de resumen, clasificacion y extraccion de informacion.
- Investigacion sobre cuantizacion de precision mixta: el artefacto sirve para estudiar que capas toleran 4 bits y cuales requieren mayor precision, dado que el autor conserva vision y MTP fuera del esquema general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7,1 GB solo para pesos; con cache KV y overhead de MLX, se recomienda un minimo de 12-16 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es ejecutable en CUDA de forma nativa.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA de consumo.
- Rendimiento por generacion de chip: el autor indica que la variante fp16 ofrece ~20 % mas de velocidad de prefill en M1/M2, y recomienda una variante no fp16 para M3 o posterior.
- Opciones de despliegue: MLX (mlx-lm), oMLX; no compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles de forma cuantificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-oQ4e-fp16-mtp (este) | 9,65 B | no disponible | MLX safetensors 4 bits | no disponible | Hugging Face, 16 descargas |
| Modelo base Ornith-1.5-9B | 9,65 B (presumible) | no disponible | safetensors sin cuantizar | no disponible | no disponible en la informacion |
| Otras cuantizaciones comunitarias de qwen3_5 9B | ~9,65 B | no disponible | GGUF / MLX | variable | no disponible en la informacion |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial; debe verificarse en el modelo base antes de cualquier despliegue en produccion.
- El artefacto es una publicacion de la comunidad con 16 descargas y 0 likes: no ha pasado por una validacion amplia ni por revision de terceros.
- El autor advierte que los pesos se reemplazaron el 2026-10-13; descargas anteriores a esa fecha estan obsoletas.
- La variante fp16 esta optimizada para M1/M2; en M3 o posterior el rendimiento puede ser inferior al de una variante no fp16.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad con CUDA.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica; deben asumirse los del modelo base.
- El pipeline no esta declarado en Hugging Face, por lo que la integracion automatica con transformers no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Ornith-1.5-9B-oQ4e-fp16-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
