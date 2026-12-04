# dongfangshuo/Easy-TRPG

## Resumen

Easy-TRPG (一键跑团) es un paquete de software local para jugar partidas de rol de mesa (TRPG) asistidas por IA, publicado por el usuario dongfangshuo en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje aislado, sino de una distribucion empaquetada que incluye una interfaz de chat, un motor de reglas de rol, compatibilidad con tarjetas de personaje de SillyTavern y dos backends de inferencia (llama-server y Strata) junto con modelos recomendados del mismo autor. El repositorio contiene pesos en safetensors y GGUF, con un total de 26.895.998.464 parametros (aproximadamente 26,9 mil millones).

El objetivo del proyecto es eliminar la barrera tecnica de la inferencia local: el paquete es portable (Python embebido, sin instalacion ni registro), funciona en Windows y Linux, y ofrece modos de juego rapido y avanzado con nueve escenarios integrados, soporte bilingue chino-ingles y adaptacion a pantalla vertical de movil. Los requisitos minimos declarados son una GPU de la serie 20 o superior con 16 GB de VRAM, o bien 8 GB de VRAM mas 32 GB de RAM; tambien puede funcionar sin GPU dedicada conectandose a APIs en linea.

La relevancia actual del proyecto radica en su enfoque de producto final: integra almacenamiento SQLite con FTS5, gestion de ramas de conversacion, extraccion de fotogramas de video y audio, y compatibilidad con los protocolos nativos de OpenAI, Claude y Gemini. El modelo subyacente recomendado es de la familia Dongfangshuo-27B, afinado sobre Qwen3.8 segun la nomenclatura del autor, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos se distribuyen en safetensors y GGUF; la model card no especifica la arquitectura del transformer) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la app aplica "contexto seguro" adaptativo segun VRAM, sin cifra publicada) |
| Tipos de cuantizacion | GGUF (se mencionan Q4_K_M, Q3_K_M y q4_0 para KV cache) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 178,7 GB |
| Descargas | 1279 |
| Likes | 6 |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo de lenguaje subyacente: la model card se centra en el software de escritorio y en las notas de version, no en la estructura de la red. Los pesos se ofrecen en safetensors y GGUF, y la aplicacion integra dos motores de inferencia: llama-server (llama.cpp, version b12726 en la rama 2.0) y Strata (v0.2.21). El modelo recomendado para juego es Dongfangshuo-27B-v4, presentado por el autor como afinado sobre una base denominada Qwen3.8-27B, aunque no se aportan detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Entre las innovaciones tecnicas documentadas en el software destacan: deteccion y seleccion automatica de GPU dedicada en configuraciones multi-GPU con Vulkan (omitiendo la grafica integrada), ajuste dinamico del contexto en funcion de la VRAM disponible, conmutacion automatica a KV cache q4_0 y contexto reducido cuando la memoria es escasa, y un mecanismo de "anclaje adaptativo" de 1 a 3 turnos para evitar la degradacion del formato en conversaciones largas. Tambien se documenta la fusion automatica de mensajes de sistema intermedios hacia el turno de usuario mas cercano para evitar errores 500 en plantillas Jinja, y un pipeline multimodal de extraccion de fotogramas de video y pista de audio.

## Capacidades

- Generacion de texto conversacional orientada a rol y narrativa interactiva, con modos de juego rapido y avanzado.
- Motor de reglas de TRPG con tiradas de dados automaticas limitadas a decisiones de alto riesgo o hitos importantes.
- Gestion de multiples personajes no jugadores (NPC) con paneles de estado y recomendaciones de accion.
- Compatibilidad con tarjetas de personaje y presets de SillyTavern.
- Soporte de tool calling y function calling a traves de los protocolos nativos de OpenAI, Claude y Gemini.
- Procesamiento multimodal de video: extraccion de fotogramas y pista de audio como contexto.
- Almacenamiento persistente con SQLite WAL y FTS5, con busqueda de texto completo, ramas de conversacion y funcion "swipe".
- Interfaz bilingue chino-ingles con nueve escenarios integrados y sincronizacion automatica de guiones segun el idioma.
- Modo de razonamiento extendido (etiquetas think) con deteccion de bucles y reescritura automatica de continuacion.
- Adaptacion a pantalla vertical de movil y modo de doble perfil (simple y profesional).

## Casos de uso

- Partidas de rol de mesa en solitario: el motor de reglas integrado gestiona tiradas, estados y NPC, y el modelo de 27B mantiene la coherencia narrativa en sesiones largas gracias al almacenamiento persistente y a las ramas de conversacion.
- Grupos de juego remotos: la compatibilidad con tarjetas de SillyTavern permite reutilizar personajes ya creados por la comunidad y compartir escenarios entre sesiones.
- Escritura de ficcion interactiva: el modelo Dongfangshuo-27B-Novel, recomendado en la propia app, sirve para generar novelas por capitulos con continuidad de personajes y tramas.
- Prototipado de agentes conversacionales: el soporte de los protocolos de OpenAI, Claude y Gemini permite usar el frontend como banco de pruebas de system prompts y flujos multi-turno antes de llevarlos a produccion.
- Despliegue en equipos sin GPU dedicada: la version API permite conectar modelos en la nube desde portatiles ligeros, usando la interfaz local como capa de orquestacion.
- Analisis de video como contexto narrativo: el pipeline de extraccion de fotogramas y audio permite incorporar material audiovisual a una partida o a un guion, por ejemplo para generar resumenes de escenas.
- Formacion y talleres de escritura creativa: los nueve escenarios bilingues integrados sirven como material didactico listo para usar sin configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar, ni comparaciones cuantitativas con modelos de referencia.

## Requisitos de hardware

- VRAM minima declarada: 16 GB en GPU de la serie 20 o superior; alternativa de 8 GB de VRAM mas 32 GB de RAM.
- Sin GPU dedicada: es posible usar la version API conectandose a proveedores en linea (OpenAI, Claude, Gemini).
- Cuantizaciones recomendadas por el autor para el modelo de 27B: Q4_K_M para 16 GB de VRAM y Q3_K_M para 12 GB de VRAM.
- El modelo Dongfangshuo-Flash-Next esta pensado para equipos con 8 GB o 16 GB de VRAM y 32 GB o 64 GB de RAM.
- Backends de inferencia incluidos: llama-server (llama.cpp) y Strata, ambos empaquetados; no se documenta soporte explicito de vLLM ni TGI.
- Gestion de memoria: seleccion automatica de GPU dedicada en sistemas multi-GPU con Vulkan, ajuste de contexto por tramos segun VRAM y conmutacion a KV cache q4_0 en escenarios de memoria ajustada.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de arquitectura que permitan una comparacion rigurosa con otros modelos de rol o de 27B. Como referencia cualitativa, el propio autor menciona como base la familia Qwen3.8-27B y recomienda sus variantes Dongfangshuo-27B-v4, Dongfangshuo-27B-Novel y Dongfangshuo-Flash-Next dentro de la misma aplicacion, pero sin cifras comparativas.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el corpus de entrenamiento ni los procesos de alineacion, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinacion inherente a los modelos generativos; el software incluye mecanismos de deteccion de bucles y reescritura, pero no elimina el problema.
- El soporte linguistico declarado se limita a chino e ingles; no hay evidencia de calidad en castellano.
- El contenido de rol puede derivar hacia tematicas NSFW, segun la nomenclatura de los modelos recomendados por el autor; conviene revisar las politicas de uso en entornos profesionales.
- La licencia MIT cubre el repositorio, pero los modelos de terceros enlazados pueden tener condiciones propias que deben verificarse por separado.
- El proyecto depende de dos backends propios (llama-server y Strata) y de actualizaciones frecuentes; la rama 2.1.1 corrige fallos de deteccion de GPU, codificacion de rutas no ASCII y errores de plantilla Jinja, lo que sugiere cierta inestabilidad en versiones anteriores.
- El tamano del repositorio (178,7 GB) implica requisitos de almacenamiento considerables y descargas largas.
- No se publican cifras de latencia ni de throughput, por lo que el dimensionamiento en produccion requiere pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dongfangshuo/Easy-TRPG
- Registro de cambios: https://huggingface.co/dongfangshuo/Easy-TRPG/blob/main/CHANGELOG.md
- Modelo recomendado principal (Dongfangshuo-27B-v4): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4
- Modelo para escritura (Dongfangshuo-27B-Novel): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-Novel
- Modelo ligero (Dongfangshuo-Flash-Next): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-Flash-Next-NSFW
- Paquete Windows: https://huggingface.co/dongfangshuo/Easy-TRPG/resolve/main/AI%E8%B7%91%E5%9B%A2%E5%B7%A5%E4%BD%9C%E5%8F%B0_Windows%E7%BA%AF%E5%87%80%E7%89%88_2.1.1.zip
- Paquete API: https://huggingface.co/dongfangshuo/Easy-TRPG/resolve/main/AI%E8%B7%91%E5%9B%A2%E5%B7%A5%E4%BD%9C%E5%8F%B0_API%E7%BA%AF%E5%87%80%E7%89%88_2.1.1.zip
- Paquete Linux: https://huggingface.co/dongfangshuo/Easy-TRPG/resolve/main/AI%E8%B7%91%E5%9B%A2%E5%B7%A5%E4%BD%9C%E5%8F%B0_Linux%E7%BA%AF%E5%87%80%E7%89%88_2.1.1.tar.gz
