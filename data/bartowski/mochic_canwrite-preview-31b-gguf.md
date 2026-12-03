# bartowski/MochiC_CanWrite-Preview-31B-GGUF

## Resumen

MochiC CanWrite-Preview-31B es un modelo de generacion de texto especializado en escritura creativa, concretamente en la produccion de novelas web chinas (webnovels). Lo desarrolla MochiC y esta afinado a partir de Gemma 4 31B de Google. Su proposito es transformar esquemas detallados y anclajes argumentales en prosa coherente por capitulos, asi como expandir borradores toscos en pasajes completos. La version aqui descrita es la cuantizacion GGUF realizada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo cuenta con aproximadamente 30.700 millones de parametros (30,697,345,596 segun los pesos en safetensors) y esta orientado a los idiomas chino e ingles. Incorpora un modo de "pensamiento" previo a la escritura que se activa mediante una opcion de la plantilla de chat, lo que permite al modelo razonar sobre la estructura narrativa antes de generar el texto final.

Su relevancia radica en que cubre un nicho muy concreto, la escritura de webnovels en chino, con un modelo de 31B cuantizado a formatos que caben en GPUs de consumo. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo base es Gemma, lo que conviene verificar respecto a las condiciones de uso de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), segun etiqueta del modelo base |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L (y sucesivos) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 31B de Google, una arquitectura transformer densa de aproximadamente 31.000 millones de parametros. El autor lo ha afinado especificamente para escritura de webnovels chinas, con el objetivo de convertir esquemas y anclajes de trama en prosa coherente y de expandir borradores. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable es el modo de "pensamiento" (thinking) previo a la escritura, que se controla mediante una opcion de la plantilla de chat. La plantilla incluye un canal `thought` que permite al modelo razonar antes de generar el texto. La cuantizacion GGUF se realizo con llama.cpp (release b12843) empleando imatrix, lo que mejora la calidad de las cuantizaciones de baja precision. El modelo no emplea decodificacion especulativa.

## Capacidades

- Generacion de texto creativo en chino e ingles, orientada a prosa narrativa.
- Transformacion de esquemas detallados y anclajes argumentales en capitulos coherentes.
- Expansion de borradores toscos en pasajes completos.
- Modo de pensamiento previo a la escritura, activable mediante la plantilla de chat.
- Soporte de tool calling / function calling, segun la plantilla de prompt con definiciones de herramientas.
- Conversacion multi-turno mediante la plantilla de chat con roles system, user y model.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Escritura de webnovels por capitulos: el modelo recibe un esquema de trama y anclajes y genera la prosa del capitulo, manteniendo coherencia narrativa gracias a su modo de pensamiento previo.
- Expansion de borradores: un autor aporta un borrador esquematico y el modelo lo desarrolla en pasajes completos, acelerando el proceso de redaccion.
- Asistencia a autores de ficcion seriada: genera variaciones de escenas y dialogos a partir de premisas, util para explorar alternativas argumentales.
- Generacion de contenido narrativo en chino para plataformas de webnovel: produce texto en el idioma y registro propios del genero.
- Prototipado de guiones y tramas: el modelo puede razonar sobre la estructura antes de escribir, lo que ayuda a validar arcos narrativos.
- Integracion en pipelines de escritura asistida: mediante tool calling puede conectarse a herramientas de gestion de personajes o de continuidad narrativa.
- Despliegue local para escritores: las cuantizaciones Q4 permiten ejecutar el modelo en GPUs de consumo sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 ~61,41 GB; Q8_0 ~32,64 GB; Q6_K ~26,96 GB; Q5_K_M ~23,50 GB; Q4_K_M ~19,52 GB; IQ4_XS ~17,23 GB; IQ3_M ~16,40 GB.
- GPU recomendadas: para bf16 se requiere una GPU de 80 GB (A100/H100). Para Q4_K_M, una RTX 4090 (24 GB) es suficiente; para IQ3_M, GPUs de 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB con IQ3_M o inferiores.
- Opciones de despliegue: llama.cpp (version b12843 o superior), Ollama y otros runners compatibles con GGUF; los endpoints son compatibles segun las etiquetas del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MochiC CanWrite-Preview-31B (GGUF) | ~31B | No disponible | Apache 2.0 | Hugging Face (bartowski) |
| Gemma 4 31B (base) | ~31B | No disponible | Gemma (condiciones de Google) | Hugging Face (google) |
| Alternativas especializadas en escritura creativa | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en escritura creativa y webnovels; su rendimiento en tareas generales de razonamiento o codigo puede ser inferior al de un modelo de proposito general.
- Solo soporta chino e ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la coherencia de tramas largas.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- La licencia del repo es Apache 2.0, pero al derivar de Gemma 4 conviene verificar las condiciones de uso comercial del modelo base de Google.
- La longitud de contexto no esta documentada; para novelas largas puede requerir estrategias de troceado.
- Es una version "Preview", por lo que puede presentar inestabilidades o cambios en futuras revisiones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/MochiC_CanWrite-Preview-31B-GGUF
- Modelo base: https://huggingface.co/MochiC/CanWrite-Preview-31B
- Modelo Gemma 4 31B: https://huggingface.co/google/gemma-4-31B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b12843: https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Cuantizacion Q4_K_M: https://huggingface.co/bartowski/MochiC_CanWrite-Preview-31B-GGUF/blob/main/MochiC_CanWrite-Preview-31B-Q4_K_M.gguf
