# EgonGeko0/lumio-modellen

## Resumen

Lumio Modellen (publicado por el usuario EgonGeko0 bajo el nombre interno "Avora Vision 1.1") es un modelo de lenguaje conversacional derivado de Qwen3-1.7B, desarrollado por el equipo de Qwen (Alibaba). No se trata de un modelo entrenado desde cero ni de un ajuste fino: el autor declara explicitamente que los pesos no se han vuelto a entrenar. El artefacto publicado es una conversion de cuantizacion de los pesos originales de Qwen3-1.7B, orientada a ejecucion en el navegador mediante la libreria wllama.

El modelo resuelve el problema de desplegar un LLM pequeno (1.720.574.976 parametros) en entornos con recursos muy limitados, concretamente dentro de un navegador web, manteniendo el fichero por debajo de 2 GB. Para ello parte de la cuantizacion GGUF de Unsloth (Qwen3-1.7B-UD-Q8_K_XL.gguf) y convierte los tensores que estaban en BF16 a Q8_0, ademas de renombrar el modelo y ajustar los metadatos.

Su relevancia es acotada: se trata de un artefacto de distribucion y empaquetado, no de un avance de modelado. Resulta util como ejemplo de pipeline de cuantizacion para inferencia en cliente (navegador) y como base para aplicaciones conversacionales ligeras en neerlandes e ingles, pero no aporta capacidades nuevas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (fichero principal, 1,83 GB); origen en Q8_K_XL de Unsloth |
| Idiomas soportados | Neerlandes (nl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; safetensors (pesos originales del modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Qwen3-1.7B, un transformer decoder-only del que no se detallan en la informacion disponible el numero de capas, dimensiones ocultas ni mecanismos de atencion especificos. El autor no aporta datos sobre tokens de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO); toda esa informacion pertenece al modelo base y no se reproduce en esta ficha.

La innovacion tecnica del artefacto es exclusivamente de empaquetado: se parte del GGUF Qwen3-1.7B-UD-Q8_K_XL de Unsloth, se convierten a Q8_0 los tensores que permanecian en BF16 para que el fichero quede por debajo de 2 GB y encaje en el navegador, y se modifican los metadatos (`general.name`, `avora.parameters` y la referencia al modelo base). No hay entrenamiento adicional, destilacion, poda ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-1.7B.
- Razonamiento basico y respuesta a instrucciones propias de un modelo de 1,7 mil millones de parametros.
- Generacion de codigo y matematicas sencillas (capacidad del modelo base, no verificada en este artefacto).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este artefacto.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues limitadas a neerlandes e ingles segun los metadatos declarados.
- Ejecucion en navegador mediante wllama, lo que permite inferencia en cliente sin backend.
- Vision: a pesar del nombre "Avora Vision", no hay evidencia en la informacion proporcionada de que el modelo procese imagenes; el nombre no implica capacidad multimodal.

## Casos de uso

- Asistente conversacional embebido en una web: el modelo se carga con wllama en el navegador del usuario y responde sin enviar datos a un servidor, lo que resulta adecuado por su tamano inferior a 2 GB y su licencia permisiva.
- Demo de inferencia en cliente para documentacion tecnica: sirve para mostrar un pipeline completo de cuantizacion GGUF y carga en navegador sin infraestructura de GPU.
- Prototipado rapido de chatbots en neerlandes: al declarar soporte de nl, puede emplearse para validar flujos conversacionales en ese idioma antes de invertir en un modelo mayor.
- Generacion de texto auxiliar en aplicaciones de escritorio o extensiones: al ser un GGUF Q8_0 de 1,83 GB, cabe en equipos de consumo y puede ejecutarse con llama.cpp u Ollama.
- Educacion y experimentacion: util como caso de estudio de conversion de cuantizaciones (BF16 a Q8_0) y de ajuste de metadatos en ficheros GGUF.
- Filtrado o clasificacion ligera de texto en local: para tareas de etiquetado simple donde la latencia y la privacidad priman sobre la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el fichero Q8_0 de 1,83 GB, mas overhead de contexto y runtime (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo esta pensado para ejecucion en CPU dentro del navegador.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: wllama (navegador), llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lumio Modellen (Avora Vision 1.1) | 1,72 B | No disponible | Apache 2.0 | Hugging Face, GGUF Q8_0 | Cuantizacion de Qwen3-1.7B sin reentrenamiento |
| Qwen/Qwen3-1.7B | 1,72 B | No disponible | Apache 2.0 | Hugging Face, safetensors y GGUF | Modelo base original, con pesos sin cuantizar |
| Qwen3-1.7B-UD-Q8_K_XL (Unsloth) | 1,72 B | No disponible | Apache 2.0 | Hugging Face, GGUF | Cuantizacion de origen del artefacto |

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos no se han reentrenado, por lo que hereda integramente los sesgos y limitaciones de Qwen3-1.7B.
- El nombre "Avora Vision" sugiere capacidades de vision que no estan respaldadas por la informacion disponible; no debe asumirse multimodalidad.
- Riesgo de alucinacion propio de un modelo de 1,7 B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Cobertura idiomatica declarada limitada a neerlandes e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no especificada en la informacion proporcionada; conviene verificar los metadatos del GGUF antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-1.7B conviene revisar las condiciones del modelo base y de la cuantizacion de Unsloth.
- El autor no documenta procesos de evaluacion, por lo que no hay garantias de calidad mas alla del modelo base.
- El repositorio tiene muy poca traccion (92 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EgonGeko0/lumio-modellen
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Runtime wllama: https://github.com/ngxson/wllama
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
