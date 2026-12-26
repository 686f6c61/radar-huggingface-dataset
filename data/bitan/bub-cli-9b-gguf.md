# Bitan/bub-cli-9b-GGUF

## Resumen

bub-cli-9b es un ajuste fino (fine-tune) del modelo Qwen3.5-9B orientado a la generacion de comandos zsh para macOS a partir de peticiones en ingles. Lo desarrolla Bitan (Bitan Sarkar) y forma parte del proyecto bub-cli, un asistente de linea de comandos para administracion de sistemas en Mac. El modelo convierte una instruccion en lenguaje natural en un unico comando de shell listo para ejecutar.

La relevancia practica del modelo no esta en su rendimiento generalista, sino en su especializacion: se ha entrenado sobre 37.559 ejemplos de terminal generados por codigo y parafraseados por Qwen3.8-27B, mediante LoRA en dos rondas. La distribucion publicada es un GGUF cuantizado en Q4_K_M de 5,8 GB, pensada para ejecutarse localmente con herramientas como Ollama en equipos macOS.

El autor reporta una tasa de acierto del 85 % (429 de 507 solicitudes manuscritas) para esta variante cuantizada y del 89,5 % cuando se usa dentro del harness de bub-cli. El propio autor advierte de que esas cifras estan sesgadas porque el conjunto de evaluacion se empleo tambien para seleccionar el blend de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-9B (no se detalla la arquitectura interna del modelo base) |
| Parametros totales | no disponible (el nombre indica ~9B; no se publica la cifra exacta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se ajusta con LoRA durante dos rondas sobre un conjunto de 37.559 ejemplos de terminal. Las tareas de ejemplo se generaron mediante codigo, y las peticiones en lenguaje natural fueron reescritas por el modelo Qwen3.8-27B. No se documentan en la model card detalles sobre el dataset de preentrenamiento base, el numero de tokens de entrenamiento ni el uso de tecnicas como RLHF o DPO.

La innovacion principal es el blend de pesos: el modelo publicado mezcla un 30 % de los pesos ajustados con un 70 % de los pesos originales de Qwen3.5-9B. Segun el autor, sobre 507 solicitudes manuscritas, el blend a tamano completo obtuvo un 86 % de acierto, frente al 80 % del modelo original y el 74 % de la version completamente ajustada. Esta mezcla busca preservar parte de la capacidad general del modelo base mientras se incorpora la habilidad especifica de generar comandos zsh validos para macOS.

## Capacidades

- Generacion de comandos zsh para macOS a partir de peticiones en ingles (un unico comando por peticion).
- Traduccion de instrucciones en lenguaje natural a sintaxis de terminal especifica de macOS.
- Integracion con el harness bub-cli, que aporta contexto real (carpetas y herramientas disponibles), valida la respuesta y solicita confirmacion antes de ejecutar cambios.
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Qwen3.5-9B (no cuantificada en la informacion disponible).
- Soporte de ejecucion local en GGUF, con orientacion a macOS y Ollama.
- No se documenta soporte de tool calling, agentes, vision ni audio en la model card.

## Casos de uso

- Administracion de archivos desde la terminal: el modelo convierte peticiones como localizar o borrar archivos por criterios en comandos zsh validos para macOS, cubriendo tareas cotidianas con un solo comando.
- Automatizacion de tareas de shell en macOS: dentro de bub-cli, el modelo propone comandos que el harness valida y confirma antes de ejecutar, sirviendo como asistente interactivo para scripts locales.
- Onboarding de usuarios poco familiarizados con zsh: el modelo actua de traductor entre intenciones en ingles y sintaxis de shell, facilitando el uso de la terminal a nuevos administradores de Mac.
- Gestion de procesos y sistema: generar comandos para consultar procesos, espacio en disco o configuracion del sistema en maquinas macOS, verificados por el harness.
- Despliegue local sin conectividad: la variante Q4_K_M de 5,8 GB permite ejecutar el asistente en un Mac sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de comandos para pipelines de soporte tecnico: unificacion de peticiones en ingles con salida reproducible para tareas repetitivas de mantenimiento.
- Base para experimentos de ajuste fino especializado en shell: por su licencia Apache-2.0 y formato GGUF, puede servir como punto de partida para otros ajustes orientados a terminal.

## Benchmarks y rendimiento

| Evaluacion | Modelo | Acierto |
|---|---|---|
| 507 solicitudes manuscritas | bub-cli-9b GGUF Q4_K_M | 85 % (429/507) |
| 507 solicitudes manuscritas | bub-cli-9b GGUF Q4_K_M dentro de bub-cli | 89,5 % |
| 507 solicitudes manuscritas | blend a tamano completo | 86 % |
| 507 solicitudes manuscritas | Qwen3.5-9B original | 80 % |
| 507 solicitudes manuscritas | version completamente ajustada | 74 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores proceden de una evaluacion propia del autor sobre 507 solicitudes manuscritas, que el mismo advierte que se usaron para elegir el blend.

## Requisitos de hardware

- VRAM estimada: 5,8 GB para la variante GGUF Q4_K_M publicada (tamano del archivo); el consumo real de memoria puede ser algo superior segun el runtime y el contexto.
- GPU recomendadas: no disponible (no se listan GPU especificas; el proyecto se orienta a macOS y Ollama).
- Cabe en GPU de consumo: si, al ser un modelo de ~9B en Q4_K_M, es compatible con equipos con 8-16 GB de memoria unificada o VRAM, aunque la informacion no lo confirma explicitamente.
- Opciones de despliegue: Ollama (listado en las etiquetas) y runtimes GGUF compatibles; el uso recomendado es a traves de bub-cli, instalado con `zsh bub-cli/install.sh`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bub-cli-9b (GGUF Q4_K_M) | ~9B (no disponible exacto) | no disponible | 85 % en 507 solicitudes (89,5 % en bub-cli) | Apache-2.0 | GGUF en Hugging Face, uso via bub-cli |
| Qwen3.5-9B (base) | ~9B (no disponible exacto) | no disponible | 80 % en las mismas 507 solicitudes | no disponible | Modelo base en Hugging Face |
| bub-cli-9b blend tamano completo | ~9B (no disponible exacto) | no disponible | 86 % en las mismas 507 solicitudes | Apache-2.0 (según el autor del ajuste) | no disponible como distribucion separada |

No se dispone de datos sobre otros modelos especializados en generacion de comandos de shell para una comparativa adicional.

## Limitaciones y advertencias

- La seleccion del blend se hizo con las mismas 507 solicitudes de evaluacion, por lo que las cifras de rendimiento estan sesgadas al alza.
- Solo soporta ingles, zsh y macOS; no se garantiza el comportamiento en otros idiomas, shells o sistemas operativos.
- Tiende a inventar detalles, como nombres de archivo, en las respuestas.
- Las tareas inusuales rinden claramente peor que las cotidianas.
- El modelo no incluye las salvaguardas de bub-cli (contexto real de carpetas, validacion y confirmacion), por lo que ejecutar sus comandos sin el harness conlleva riesgo; se recomienda revisar cada comando antes de ejecutarlo.
- No se documentan sesgos conocidos ni requisitos adicionales de licencia para uso comercial; la licencia indicada es Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bitan/bub-cli-9b-GGUF
- Repositorio del proyecto bub-cli: https://github.com/BitanSarkar/bub-cli
- Modelo base: Qwen/Qwen3.5-9B (referenciado en la model card; no se proporciona URL directa)
