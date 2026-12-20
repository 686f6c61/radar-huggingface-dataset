# icelord-rus/arrakis

## Resumen

Arrakis es una familia de modelos de lenguaje pequenos especializados en explicar entradas del journal de systemd: que ha ocurrido, cual es la causa probable y que hacer al respecto. Los desarrolla el usuario icelord-rus y se distribuyen en formato GGUF para llama.cpp, pensados para ejecutarse en la CPU del propio servidor cuyo journal leen, de modo que ninguna entrada del journal sale de la maquina.

La familia cubre cuatro tamanos de servidor (XS, S, M y L), cada uno derivado de una base distinta: Qwen3.5-0.8B, Qwen3.5-2B, Gemma 4 E2B-it y Gemma 4 E4B-it. Se integran con el plugin Arrakis de TurboJedi (0.19 y posteriores), que envia las entradas alrededor de la seleccionada y muestra la respuesta. El modelo S (Qwen3.5-2B) es el recomendado para la mayoria de servidores por su equilibrio entre calidad (9.48 sobre 10 en la evaluacion del autor) y consumo de memoria (2.3 GB).

La relevancia actual radica en su enfoque de despliegue local y privado para diagnostico de sistemas: un modelo de menos de 2.000 millones de parametros activos que alcanza una puntuacion de 9.48 en la tarea especifica, frente a 5.18 de su base sin ajustar, con una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen3.5-0.8B, Qwen3.5-2B, Gemma 4 E2B-it y Gemma 4 E4B-it) |
| Parametros totales | 7.463.013.674 (metadatos del Hub, suma de la familia); por variante: base Qwen3.5-0.8B, Qwen3.5-2B, Gemma 4 E2B y Gemma 4 E4B |
| Parametros activos | No disponible (no se indica que las bases sean MoE; Gemma 4 E2B/E4B podrian serlo, dato no confirmado) |
| Longitud de contexto | 8192 tokens (configuracion `-c 8192` de llama-server); presupuesto de peticion de hasta 12000 bytes de entradas |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (XS) |
| Idiomas soportados | Ruso y ingles (ambos entrenados y medidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Cada variante es un fine-tune LoRA (realizado con Unsloth, dos epocas, fusionado y cuantizado a Q4_K_M con llama.cpp) sobre una base distinta: Qwen3.5-0.8B para XS, Qwen3.5-2B para S, Gemma 4 E2B-it para M y Gemma 4 E4B-it para L. El entrenamiento se realizo sobre 13.356 pares episodio-respuesta extraidos de journals de varias maquinas (nodos Proxmox, servidores, un escritorio, placas single-board) y de logs publicos de Loghub, con los secretos eliminados; la mitad de los episodios propios se formularon en ingles.

Las respuestas se generaron con un modelo profesor (Gemma 4 26B-A4B) y se filtraron por longitud, formato Markdown y referencias a entradas inexistentes. Los nombres de host, usuario, dominio y direcciones se sustituyeron por nombres ficticios (`host1`, `user1`, `domain1.example`) tanto en la peticion como en la respuesta, para que el modelo aprenda a usar los nombres de las entradas y no los de las maquinas de entrenamiento. Una variante solo se publica si el juez (Qwen3-30B-A3B-Instruct-2507) le otorga una nota no inferior a la de la version anterior.

## Capacidades

- Explicacion de entradas del journal de systemd: que ha ocurrido, causa probable y accion recomendada.
- Generacion de texto conversacional en ruso e ingles, respondiendo en el idioma que solicite el plugin.
- Sugerencia de ventanas del journal a revisar a continuacion (solo en `arrakis-s`, TurboJedi 0.22 y posteriores; acerto en los 54 episodios de 300 que lo piden).
- Razonamiento sobre lotes de hasta 12000 bytes de entradas del journal.
- Integracion mediante API compatible con OpenAI (`/v1/chat/completions`) en llama-server.
- Modo de pensamiento desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'`.
- No dispone de capacidades de vision, audio ni tool calling documentadas.

## Casos de uso

- Diagnostico de fallos en servidores Linux: el modelo recibe las entradas alrededor de un error del journal y devuelve la causa probable y la accion recomendada, ejecutandose en la CPU del propio servidor sin enviar datos fuera.
- Monitorizacion de nodos Proxmox: los journals de nodos Proxmox forman parte del conjunto de entrenamiento, por lo que el modelo reconoce patrones habituales de arranque, reinicio de servicios y errores de cluster.
- Asistencia en placas single-board y equipos de 2 GB de RAM: la variante `arrakis-xs` (0.81 GB de archivo, 1262 MB de memoria en llama-server) cabe en equipos muy limitados.
- Analisis de logs de aplicaciones y servicios: al entrenarse parcialmente con Loghub, puede interpretar entradas de logs publicos de sistemas conocidos ademas del journal.
- Integracion en herramientas de operaciones: el plugin Arrakis de TurboJedi consume la API compatible con OpenAI y muestra la respuesta en la interfaz del administrador.
- Despliegue con presupuesto de memoria ajustado: el instalador `arrakis.sh` de TurboJedi lee `manifest.json` y selecciona automaticamente el modelo segun la RAM libre de la maquina.
- Auditoria de privacidad en entornos sensibles: al ejecutarse en local y entrenarse con nombres ficticios, evita exponer hosts, usuarios y direcciones reales.

## Benchmarks y rendimiento

Evaluacion del autor con un juez (Qwen3-30B-A3B-Instruct-2507) sobre 300 episodios apartados del entrenamiento. La nota combina causa y consejo, de 1 a 5 cada uno (maximo 10).

| Modelo | Base | Nota global | Ingles | Ruso | Tokens/s | Primera palabra | Memoria llama-server |
|---|---|---|---|---|---|---|---|
| `arrakis-xs-20261205-79d34a` | Qwen3.5-0.8B | 9.10 | 9.13 | 9.08 | 42 | 0.5 s | 1262 MB |
| `arrakis-s-20261219-1a8896` | Qwen3.5-2B | 9.48 | 9.51 | 9.39 | 33 | 0.9 s | 2283 MB |
| `arrakis-m-20261124-d0bb15` | Gemma 4 E2B | 9.36 | 9.51 | 9.29 | 26 | 0.5 s | 4451 MB |
| `arrakis-l-20261124-d0bb15` | Gemma 4 E4B | 9.57 | 9.61 | 9.55 | 15 | 1.5 s | 7428 MB |
| Bases sin ajustar | Qwen3.5-0.8B / 2B / Gemma 4 E2B / E4B | 3.56 / 5.18 / 7.79 / 8.94 | no disponible | no disponible | no disponible | no disponible | no disponible |

Metricas adicionales: en Q8_0, XS obtiene 8.87 frente a 8.65 en Q4_K_M, con un 8 % de datos inventados frente al 12 %. Mediciones de tokens/s y primera palabra realizadas con llama-server en un Xeon E5-2699 v3 de 16 hilos con AVX2. En un Intel i3-6100U de 2 nucleos, una peticion de 39 entradas (12 KB) tardo 97 s con XS, 162 s con S y 105 s con M; una sola entrada tardo 7, 12 y 13 s respectivamente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia con llama-server a `-c 8192`: XS 1262 MB (1,7 GB de RAM libre recomendada), S 2283 MB (3,0 GB), M 4451 MB (5,8 GB), L 7428 MB (9,7 GB).
- Tamanos de archivo GGUF: XS 0.81 GB, S 1.29 GB, M 3.42 GB, L 5.30 GB.
- Ejecucion en CPU: disenados explicitamente para CPU; no se documentan requisitos de GPU.
- Guia de seleccion del autor: 8 hilos o mas y 10 GB o mas de RAM libre, `arrakis-l` (o `arrakis-s` para un tercio de la memoria); 8 hilos o mas y 3-10 GB, `arrakis-s`; 2-4 hilos y 6 GB o mas, `arrakis-m`; cualquier CPU con 2-3 GB, `arrakis-xs`.
- Despliegue: llama-server de llama.cpp con `--jinja --cache-ram 0 --chat-template-kwargs '{"enable_thinking":false}'`; integracion automatica mediante `arrakis.sh` de TurboJedi y `manifest.json`.
- Throughput medido en Xeon E5-2699 v3 (16 hilos, AVX2): 42 tokens/s (XS), 33 (S), 26 (M) y 15 (L); primera palabra entre 0.5 y 1.5 s.
- En CPUs de pocos nucleos, la lectura de peticiones largas domina el tiempo; S y XS (Qwen3.5) leen aproximadamente la mitad de rapido que M (Gemma 4).

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Nota en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arrakis-xs` | Qwen3.5-0.8B | 8192 | 9.10 | Apache 2.0 | GGUF en Hugging Face |
| `arrakis-s` | Qwen3.5-2B | 8192 | 9.48 | Apache 2.0 | GGUF en Hugging Face |
| `arrakis-m` | Gemma 4 E2B-it | 8192 | 9.36 | Apache 2.0 | GGUF en Hugging Face |
| `arrakis-l` | Gemma 4 E4B-it | 8192 | 9.57 | Apache 2.0 | GGUF en Hugging Face |
| Bases sin ajustar (Qwen3.5-0.8B / 2B, Gemma 4 E2B / E4B) | mismas | no disponible | 3.56 / 5.18 / 7.79 / 8.94 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos especializados en analisis de logs en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenados especificamente sobre la peticion del plugin Arrakis tal cual (instrucciones y formato de entradas, hasta 12000 bytes); otro prompt o formato obtiene resultados inferiores.
- Solo ruso e ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion: el autor reporta un 8 % de datos inventados en Q8_0 y un 12 % en Q4_K_M para XS; L inventa menos cuando hay memoria suficiente.
- La cuantizacion a 4 bits penaliza especialmente a XS (8.87 en Q8_0 frente a 8.65 en Q4_K_M), por lo que se recomienda Q8_0 para esa variante.
- El contexto esta limitado a 8192 tokens y el presupuesto de peticion a 12000 bytes de entradas.
- En CPUs de 2 nucleos, las peticiones largas pueden tardar mas de 90 segundos; S y XS leen mas lento que M en esos equipos.
- La evaluacion se basa en un unico juez (Qwen3-30B-A3B-Instruct-2507) sobre 300 episodios; no hay evaluacion independiente publicada.
- Parte del entrenamiento usa Loghub (CC BY 4.0), por lo que la atribucion correspondiente debe mantenerse.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icelord-rus/arrakis
- Plugin Arrakis de TurboJedi: https://github.com/cyanide-burnout/TurboJedi
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Loghub: https://github.com/logpai/loghub
- Cita de Loghub: Jieming Zhu, Shilin He, Pinjia He, Jinyang Liu, Michael R. Lyu. Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics. IEEE International Symposium on Software Reliability Engineering (ISSRE), 2023.
