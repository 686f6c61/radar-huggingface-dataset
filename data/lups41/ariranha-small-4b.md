# Lups41/Ariranha-Small-4B

## Resumen

Ariranha-Small-4B es un ajuste fino (fine-tune) experimental de 4.205.751.296 parametros orientado a rol de texto (roleplay) y RPG narrativo, desarrollado por Lups41 (Retsuko) y publicado bajo licencia Apache 2.0. El modelo parte de la base Huihui-Qwen3.5-4B-Abliterated, derivada de la familia Qwen3.5, y adapta su comportamiento a la interpretacion de personajes, fichas de personaje flexibles y formato narrativo conversacional.

Su relevancia radica en el enfoque de despliegue local: el entrenamiento LoRA se realizo en un portatil con CPU Intel Core i5-1235U, 16 GB de RAM y Linux, sin GPU dedicada ni servicios en la nube. El autor distribuye tambien versiones cuantizadas en GGUF (4-bit) para ejecucion con llama.cpp y aplicaciones compatibles, con el objetivo declarado de hacer accesible la interaccion con personajes en equipos modestos y dispositivos moviles.

El modelo cubre portugues, espanol e ingles, y esta etiquetado como instruction-tuned, chat y creative-writing. No es un modelo preentrenado desde cero, sino un ajuste de comportamiento sobre una base existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (base Huihui-Qwen3.5-4B-Abliterated); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4-bit (variantes adicionales planificadas o incluidas segun la model card) |
| Idiomas soportados | Portugues (pt), espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 21,3 GB; pesos originales en safetensors no confirmados) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 en su variante de 4B (Huihui-Qwen3.5-4B-Abliterated), una familia de transformers densos. Sobre esa base se aplico un ajuste fino mediante LoRA entrenado localmente por Retsuko con un dataset propio preparado para el proyecto, orientado a RPG textual, roleplay casual, interpretacion de personajes y formato narrativo con acciones entre asteriscos y dialogo entre comillas.

El entrenamiento se ejecuto integramente en CPU (Intel Core i5-1235U, 16 GB de RAM, Linux), sin GPU ni infraestructura cloud. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se menciona un intento adicional de ajuste de identidad que no resulto completamente efectivo: el modelo puede identificarse como el modelo base original o dar informacion inconsistente sobre si mismo, lo que el autor documenta como limitacion conocida.

## Capacidades

- Generacion de texto conversacional y narrativo en portugues, espanol e ingles.
- Interpretacion de personajes mediante fichas estructuradas con formato `Name={traits}` o pares `clave: valor`; los campos son libres y no estan restringidos a una plantilla fija.
- Soporte de atributos personalizados por ambientacion (por ejemplo `magic_type`, `alignment`, `guild` en fantasia; `rank`, `cybernetic_implants`, `spaceship` en ciencia ficcion), con nombres de campo en ingles o portugues de Brasil.
- Formato narrativo especifico: acciones y reacciones entre asteriscos, dialogo hablado entre comillas fuera de los asteriscos.
- Escritura creativa y continuacion de historias con coherencia de personaje a lo largo de la conversacion.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Partidas de RPG de mesa asistidas por ordenador: el modelo interpreta PNJ y narrador a partir de fichas `clave: valor`, manteniendo rasgos de personalidad y objetivos durante la sesion; su tamano de 4B permite ejecutarlo en portatiles sin GPU dedicada.
- Roleplay conversacional en local con llama.cpp u Ollama: al distribuirse en GGUF 4-bit, se puede integrar en interfaces de chat de escritorio o movil sin depender de APIs en la nube, lo que encaja con el objetivo declarado del proyecto.
- Generacion de dialogos y narrativa para prototipos de videojuegos o ficcion interactiva: el formato asteriscos/comillas permite parsear directamente narracion y dialogo en un motor de juego.
- Escritura creativa asistida en portugues o espanol: continuacion de escenas, descripcion de personajes y variaciones de dialogo con registro coloquial.
- Practica de idiomas mediante roleplay: conversaciones de personaje en portugues, espanol o ingles para practicar expresion escrita en un contexto narrativo.
- Simulacion de entrevistas o interacciones con personajes definidos por ficha: util para guionizacion y pruebas de consistencia de personajes antes de produccion.
- Experimentacion educativa con fine-tuning accesible: el proyecto documenta un flujo completo de LoRA en CPU, replicable por estudiantes o aficionados con hardware similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 4,2B en GGUF 4-bit, el peso de los pesos ronda los 2,5-3 GB, por lo que la inferencia completa suele requerir del orden de 4-6 GB de memoria considerando cache KV y overhead.
- GPU recomendadas: no disponibles en la documentacion del modelo. El proyecto se disena explicitamente para CPU y equipos modestos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 6-8 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4070), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en llama.cpp (etiqueta `llama-cpp` en el repo); tambien compatible con endpoints del Hub segun las etiquetas.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en CPU (i5-1235U, 16 GB RAM), lo que indica que la inferencia en CPU es viable, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ariranha-Small-4B | 4,2B | No disponible | Roleplay/RPG, pt/es/en | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-4B (base) | ~4B | No disponible | Proposito general | Segun el modelo base | Hugging Face |
| Huihui-Qwen3.5-4B-Abliterated | ~4B | No disponible | Base sin censura del ajuste | Segun el modelo base | Hugging Face |
| Otros fine-tunes de roleplay de ~4B (por ejemplo de la familia Qwen/Llama) | ~4B | Variable | Roleplay en ingles mayoritariamente | Variable | Hugging Face |

La comparativa se limita a la relacion con su base, ya que la informacion disponible no incluye datos de rendimiento ni de modelos competidores concretos.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de 4B ajustado para roleplay, puede inventar detalles de la ficha de personaje o de la trama; la model card recomienda fichas concisas y sin ambiguedad para reducir el olvido de rasgos en conversaciones largas.
- Consistencia de personaje: el autor advierte que la consistencia del formato narrativo puede variar segun el prompt y el contexto.
- Identidad del modelo: un intento de ajuste de identidad no fue completamente efectivo; el modelo puede identificarse como la base original o dar informacion inconsistente sobre si mismo.
- Contexto: la longitud de contexto no esta documentada, y la propia model card senala que el contexto disponible limita cuantas caracteristicas puede mantener el modelo.
- Idiomas: cobertura declarada de portugues, espanol e ingles; no hay datos sobre calidad en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la base Huihui-Qwen3.5-4B-Abliterated y de la familia Qwen3.5, no documentadas en la informacion disponible.
- Madurez del proyecto: se presenta como fine-tune experimental "por diversion y aprendizaje", con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks publicados; no es un modelo validado para produccion.
- Contenido: el enfoque roleplay sin censura (etiqueta heretic) puede producir contenido sensible segun el prompt; se recomienda moderacion en despliegues publicos.

## Enlaces

- Hugging Face: https://huggingface.co/Lups41/Ariranha-Small-4B
- Modelo base referenciado: Huihui-Qwen3.5-4B-Abliterated (buscar en Hugging Face; URL exacta no disponible en la informacion proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
