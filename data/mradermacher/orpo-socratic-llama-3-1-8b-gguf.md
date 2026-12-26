# mradermacher/Orpo-Socratic-Llama-3.1-8B-GGUF

## Resumen

Orpo-Socratic-Llama-3.1-8B-GGUF es la version cuantizada en formato GGUF del modelo QuestforAIEd/Orpo-Socratic-Llama-3.1-8B, publicada por mradermacher el 25 de octubre de 2024. El modelo original es un ajuste fino de Llama 3.1 8B orientado a conversacion de estilo socratico (guiar al usuario mediante preguntas en lugar de dar respuestas directas), entrenado presumiblemente con ORPO (Odds Ratio Preference Optimization), segun sugiere el nombre.

La aportacion de este repositorio es la conversion a GGUF con doce niveles de cuantizacion, desde Q2_K (3,3 GB) hasta f16 (16,2 GB), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o LM Studio sin necesidad de GPU de datacenter. Con 8.030.277.696 parametros y licencia no especificada en los metadatos, es relevante para desarrolladores que quieren probar un asistente conversacional de 8B en local con baja huella de memoria.

El repositorio acumula 217 descargas y 1 like, y ocupa 71,8 GB en total por contener todas las variantes de cuantizacion. El pipeline no esta declarado y el unico idioma soportado explicitamente es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Llama 3.1 8B) |
| Parametros totales | 8.030.277.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica); modelo original en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.1 8B, un transformer decoder-only del que hereda la arquitectura base (con mecanismos de atencion y normalizacion propios de la familia Llama 3). El nombre del modelo indica un ajuste fino mediante ORPO (Odds Ratio Preference Optimization), una tecnica de alineacion que combina el entrenamiento supervisado y la preferencia en una sola fase sin necesidad de un modelo de recompensa separado. El adjetivo "Socratic" sugiere que el dataset de ajuste promueve respuestas que plantean preguntas al usuario en lugar de resolver directamente la tarea.

mradermacher no ha realizado cuantizaciones con imatrix ni ponderadas: solo proporciona cuantizaciones estaticas generadas con el convertidor de llama.cpp en modo hf (convert_type hf). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, con estilo socratico orientado a hacer preguntas al usuario.
- Razonamiento multi-turno dentro de la ventana de contexto heredada de Llama 3.1.
- Capacidad potencial de follow-up instructivo y descomposicion de problemas (derivada del ajuste con ORPO, no verificada con benchmarks).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (Llama 3.1 lo soporta en la version oficial, pero no hay confirmacion de que este ajuste lo conserve).
- Capacidad de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Tutoria conversacional en local: el modelo puede desplegarse con Ollama o llama.cpp en portatiles con 8-16 GB de RAM usando Q4_K_M (5,0 GB), adecuado para entornos educativos sin conexion donde el estilo socratico ayuda a guiar al estudiante.
- Prototipado de asistentes de acompanamiento sin GPU: la version Q3_K_S (3,8 GB) o IQ4_XS (4,6 GB) permite ejecutar el modelo en CPU en equipos modestos, util para pruebas rapidas de UX conversacional antes de invertir en modelos mayores.
- Evaluacion de tecnicas ORPO: investigadores que quieran estudiar el efecto del ajuste ORPO en la conducta socratica pueden comparar este GGUF con el Llama 3.1 8B base en las mismas condiciones de cuantizacion, controlando la variable de arquitectura.
- Generacion de preguntas de seguimiento en chatbots: integrar el modelo como capa de "siguiente pregunta" en un pipeline donde otro modelo produce contenido factual y este decide que preguntar, aprovechando su ajuste conversacional.
- Sistemas de reflexion guiada en entornos de formacion: usar Q5_K_M (5,8 GB) o Q6_K (6,7 GB) en estaciones con GPU RTX 3060/4060 para sesiones interactivas donde la calidad de las preguntas importa mas que la factualidad.
- Demos offline en ferias o talleres: el paquete GGUF de 5,0 GB (Q4_K_M) se distribuye facilmente en memorias USB y se ejecuta en cualquier equipo con llama.cpp, sin depender de API externas.
- Comparacion de cuantizaciones en estudios de calidad: el repositorio ofrece doce niveles, lo que permite medir el efecto de la cuantizacion en la perplejidad y en la coherencia socratica sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 3,3 GB (Q2_K), 4,6-5,0 GB (IQ4_XS/Q4_K_S/Q4_K_M), 5,7-5,8 GB (Q5), 6,7 GB (Q6_K), 8,6 GB (Q8_0) y 16,2 GB (f16) solo para los pesos; hay que anadir el contexto KV, por lo que se recomienda un margen de 1-4 GB segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q4/Q5 (RTX 3060 12 GB, RTX 4060 Ti 8-16 GB, RTX 4070); 12-16 GB para Q6/Q8 (RTX 4070 Ti, RTX 4080); f16 requiere 24 GB o mas (RTX 4090, A6000, A100).
- Cabe en consumer GPU: si, en RTX 3060 12 GB, RTX 4060 8 GB (con Q4 y contexto moderado), RTX 4070 y superiores; en Apple Silicon con 16 GB de RAM unificada tambien es viable con Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui; vLLM y TGI no consumen GGUF de forma nativa, requieren el modelo en safetensors (disponible en el repositorio base).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con Q4_K_M en RTX 4070 suele estar en el orden de decenas de tokens por segundo en modelos 8B, pero es una estimacion general no verificada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Orpo-Socratic-Llama-3.1-8B-GGUF (este) | 8,03B | no disponible | no disponible | GGUF (12 cuants) | Ajuste socratico ORPO; solo ingles |
| QuestforAIEd/Orpo-Socratic-Llama-3.1-8B | 8,03B | no disponible | no disponible | safetensors | Modelo base sin cuantizar |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors y GGUF | Modelo oficial de Meta, con tool calling y multilenguaje |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | safetensors y GGUF | Alternativa comunitaria de tamano proximo |

La ventaja de este repositorio frente a usar Llama 3.1 8B Instruct es el estilo socratico del ajuste; frente a Mistral 7B, el mayor tamano y la base Llama 3.1, pero con licencia no declarada y sin confirmacion de tool calling ni de multilenguaje.

## Limitaciones y advertencias

- La licencia no esta declarada en los metadatos del Hub, por lo que no se puede confirmar su uso comercial; habria que consultar el repositorio base QuestforAIEd/Orpo-Socratic-Llama-3.1-8B o contactar con el autor.
- Solo se declara ingles como idioma; el rendimiento en castellano no esta garantizado.
- El estilo socratico mal calibrado puede resultar frustrante: un uso en produccion como asistente requiere controlar la tendencia a devolver preguntas en lugar de respuestas cerradas.
- Riesgo de alucinacion: al ser un ajuste de 8B sin benchmarks publicados, no hay evidencia de su factualidad; conviene restringir su uso a tareas conversacionales o guiadas.
- Las cuantizaciones Q2_K y Q3_K_S (3,3-3,8 GB) degradan notablemente la calidad; para uso real se recomienda Q4_K_M o superior.
- No se han publicado cuantizaciones con imatrix ni ponderadas para este modelo, por lo que no se dispone de cuants optimizados de la comunidad mas alla de estas estaticas.
- No hay confirmacion de que el ajuste conserve el soporte de tool calling, agentes o la ventana de 128K de Llama 3.1; deben validarse antes de usarlos en pipelines.
- El repositorio tiene un numero bajo de descargas (217) y 1 like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Orpo-Socratic-Llama-3.1-8B-GGUF
- Modelo base: https://huggingface.co/QuestforAIEd/Orpo-Socratic-Llama-3.1-8B
- Version GGUF en el sitio de mradermacher: https://hf.tst.eu/model#Orpo-Socratic-Llama-3.1-8B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafos de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
