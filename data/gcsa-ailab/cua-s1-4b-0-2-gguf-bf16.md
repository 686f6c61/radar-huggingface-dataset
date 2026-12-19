# GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16

## Resumen

cua-s1-4b-0.2-GGUF-BF16 es una conversion a GGUF en precision BF16 del modelo Cua-S1 4B 0.2, un modelo vision-lenguaje especializado en computer use: dado un objetivo de tarea, una captura de pantalla y un conjunto de acciones candidatas numeradas, devuelve el indice de la accion o control a ejecutar. El modelo original lo desarrolla cua-ai sobre la base Qwen/Qwen3.5-4B, y esta variante la publica GCSA-AiLab fusionando el adaptador LoRA multimodal en el modelo base para que pueda usarse sin adaptador separado.

La arquitectura combina un modelo de lenguaje de 4B parametros y 32 capas con un codificador de vision de 24 capas, todo heredado de Qwen3.5-4B, mas un LoRA multimodal de rango 16 ya integrado. El contexto nativo del modelo base es de 262.144 tokens, ampliable hasta 1.010.000 con YaRN, aunque Cua no ha publicado un limite probado especifico para la tarea de computer use.

Su relevancia practica es que ofrece un agente de control de interfaz grafica de solo 4B parametros, distribuido en GGUF y con licencia Apache-2.0, lo que permite ejecutarlo en local con backends compatibles con vision de Qwen3.5 y construir automatizaciones de escritorio sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje: LM de 32 capas (4B) + codificador de vision de 24 capas, base Qwen3.5-4B con LoRA multimodal de rango 16 fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; hasta 1.010.000 con YaRN; limite especifico de Cua no publicado |
| Tipos de cuantizacion | Esta variante: BF16 (modelo) y F16 (proyector de vision). Existen builds Q4_K_M, Q6_K y Q8_0 en el archivo GGUF-MLX de GCSA-AiLab |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo BF16 y mmproj F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con un modelo de lenguaje de 4B parametros y 32 capas acoplado a un codificador de vision de 24 capas. Cua entreno adaptadores LoRA separados para texto y para multimodal; GCSA-AiLab fusiono el adaptador multimodal (rango 16) en los pesos base, de modo que el modelo resultante procesa imagenes sin necesidad de cargar un adaptador adicional. La conversion a GGUF separa el modelo en dos ficheros: el modelo BF16 y un proyector de vision (`mmproj`) en F16 que debe acompanar al modelo para la entrada de imagenes.

La tarea para la que se entreno es de seleccion de accion: la aplicacion anfitriona numera los controles de la pantalla, envia la tarea, la captura y las acciones candidatas, y el modelo devuelve el numero de la accion a ejecutar; despues la aplicacion realiza el clic y reenvia una captura actualizada. No se dispone de datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La model card tampoco documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de lo heredado de Qwen3.5-4B.

## Capacidades

- Seleccion de acciones y controles de interfaz grafica a partir de una captura de pantalla, una instruccion de tarea y una lista numerada de acciones candidatas.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision de Qwen3.5.
- Razonamiento de un paso por iteracion: el bucle de control lo gestiona la aplicacion anfitriona, que refresca las candidatas cuando la interfaz cambia.
- Generacion de texto conversacional heredada del modelo base.
- Capacidad multilingue: no documentada en la informacion disponible.
- Tool calling, function calling, modo thinking, audio y agentes multi-paso autonomos: no documentados en la informacion disponible para esta variante.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo selecciona el control a pulsar en cada paso de un flujo de prueba (por ejemplo, cambiar la vista de un calendario de mes a semana) y el runner ejecuta el clic y reenvia la captura, permitiendo pruebas de regresion guiadas por lenguaje natural.
- Asistentes de escritorio para tareas repetitivas: un agente local recibe una instruccion del usuario, captura la pantalla, pide al modelo el siguiente control y repite el ciclo hasta completar la tarea, sin enviar capturas a servicios externos.
- Soporte remoto y guiado de usuarios: el modelo identifica el boton relevante en la pantalla del usuario y sugiere la accion, util en herramientas de asistencia tecnica que senalan controles sobre la interfaz.
- Automatizacion de aplicaciones heredadas sin API: al operar sobre capturas de pantalla y controles numerados, el modelo puede manejar aplicaciones de escritorio que no exponen interfaces programaticas.
- RPA ligera en local: con 4B parametros en BF16 o cuantizado, puede desplegarse en equipos de escritorio para flujos de rellenado de formularios o navegacion repetitiva donde no se quiere depender de la nube.
- Evaluacion de interfaces y accesibilidad: el modelo puede comprobar si un control esperado aparece en la captura y devolver su indice, sirviendo como comprobacion automatica de que un elemento es visible y localizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge comprobaciones funcionales: en CPU, los builds GGUF Q4_K_M, Q6_K y Q8_0 identificaron un rectangulo verde, y los tres builds MLX recargaron correctamente en CPU. Estas comprobaciones no cubren inferencia con Apple Metal, benchmarks de computer use ni cambios de calidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero BF16 del modelo ronda los 8,4 GB en disco junto con el proyector F16; en memoria, el uso depende del runtime y de la longitud de contexto. Los builds cuantizados Q4_K_M, Q6_K y Q8_0 reducen sustancialmente el requisito, aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: no hay recomendaciones oficiales publicadas. Por tamano, una GPU con 16 GB o mas (RTX 4080/4090, A10, L4) permite BF16 con contexto moderado; los builds cuantizados pueden caber en GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: previsiblemente si, en especial con los builds Q4_K_M y Q6_K; el BF16 completo requiere alrededor de 9-10 GB o mas segun contexto.
- Opciones de despliegue: llama.cpp, Ollama y otros backends GGUF que soporten vision de Qwen3.5 y permitan cargar el fichero `mmproj`; el repositorio incluye la descarga con `hf download` de ambos ficheros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cua-s1-4b-0.2 (GGUF BF16) | 4,2B | 262.144 nativos (hasta 1.010.000 con YaRN) | Computer use vision-lenguaje | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B | 4B | 262.144 nativos (hasta 1.010.000 con YaRN) | Vision-lenguaje generalista | No disponible en la informacion | Pesos en Hugging Face |
| cua-ai/cua-s1-4b-0.2 | 4B | Igual que el base | Computer use vision-lenguaje | Apache-2.0 | Pesos originales y adaptador LoRA en Hugging Face |

La comparativa con otros modelos de computer use de otros autores no esta disponible en la informacion proporcionada. Frente a Qwen3.5-4B, la diferencia es la especializacion: Cua-S1 anade el LoRA multimodal entrenado para seleccionar acciones sobre capturas de pantalla, mientras que el base es un modelo vision-lenguaje de proposito general.

## Limitaciones y advertencias

- El modelo devuelve un indice de accion entre las candidatas proporcionadas; no ejecuta clics ni gestiona el bucle de control, que debe implementar la aplicacion anfitriona y refrescar las candidatas cuando la interfaz cambie.
- No hay resultados publicados de benchmarks de computer use ni de tasas de rechazo, por lo que el rendimiento real en tareas de interfaz no esta cuantificado.
- Las comprobaciones de conversion solo cubrieron CPU; no se verifico inferencia con Apple Metal ni el impacto de la cuantizacion en la calidad.
- El limite de contexto especifico para la tarea de computer use no esta publicado; el dato de 262.144/1.010.000 tokens corresponde al modelo base Qwen3.5-4B.
- Los idiomas soportados no estan documentados.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos del software de runtime.
- El repositorio ocupa 9,1 GB y requiere descargar tanto el modelo como el proyector de vision; sin el `mmproj` no hay entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Archivo GGUF-MLX y registro de comprobaciones: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md#conversion-and-checks
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-BF16/blob/main/LICENSE
- Fichero de procedencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
