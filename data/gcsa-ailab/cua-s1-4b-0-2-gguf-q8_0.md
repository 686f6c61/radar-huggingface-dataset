# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0

## Resumen

Cua-S1 4B 0.2 GGUF Q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo vision-lenguaje cua-ai/cua-s1-4b-0.2, publicada por GCSA-AiLab. El modelo original parte de Qwen/Qwen3.5-4B y le incorpora, mediante un merge de LoRA multimodal de rango 16, la capacidad de seleccionar el siguiente control o accion en una interfaz grafica a partir de una tarea y una captura de pantalla. La tarea concreta es computer use: la aplicacion anfitriona numera los controles candidatos, el modelo devuelve el numero del control a pulsar y la aplicacion ejecuta la accion y envia una captura nueva.

La relevancia practica de esta publicacion es que elimina la necesidad de cargar un adaptador LoRA por separado: el adaptador multimodal ya esta fusionado en los pesos base y el repositorio incluye tanto el GGUF del modelo como el proyector de vision en F16 (mmproj). Con 4.205.751.296 parametros de pesos completos segun los metadatos del Hub y un tamano de repositorio de 5,2 GB, el modelo cabe en GPUs de consumo de gama alta y en equipos Apple Silicon mediante backends compatibles con GGUF.

El modelo base Qwen3.5-4B soporta de forma nativa una ventana de contexto de 262.144 tokens, ampliable hasta 1.010.000 con YaRN; Cua no ha publicado un limite especifico probado para la tarea de computer use. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B: 32 capas de lenguaje + 24 capas de vision encoder) con LoRA multimodal de rango 16 fusionado |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.010.000 con YaRN (base Qwen3.5-4B). Cua no publica limite especifico probado |
| Tipos de cuantizacion | Q8_0 (unica variante en este repositorio); el archivo de proyector de vision va en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`cua-s1-4b-0.2-multimodal-Q8_0.gguf` + `mmproj-cua-s1-4b-0.2-multimodal-F16.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal basado en Qwen3.5-4B: un modelo de lenguaje de 4B parametros y 32 capas, acompanado de un vision encoder de 24 capas. Cua entrenó adaptadores LoRA separados para texto y para multimodal, y GCSA fusiono el adaptador multimodal (rango 16) directamente en los pesos base, de modo que el modelo resultante funciona sin adaptador externo. La cuantizacion a Q8_0 se aplico sobre ese modelo ya fusionado.

La entrada del sistema es una tarea, una captura de pantalla y un conjunto de acciones candidatas; la salida es el control o accion seleccionado. El bucle de control lo gestiona la aplicacion anfitriona: numera los controles, ejecuta la accion elegida y devuelve una captura actualizada para el siguiente paso. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Seleccion de controles y acciones de interfaz grafica a partir de una captura de pantalla y una tarea descrita en lenguaje natural.
- Razonamiento visual sobre pantallas: localizacion de botones, menus y elementos de UI.
- Salida restringida a la eleccion de una opcion entre candidatos numerados (modo de respuesta corta, por ejemplo devolver solo el numero del boton).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Conversacional, con soporte de turnos multiples segun los tags del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada; la model card ofrece documentacion en ingles, chino simplificado y tradicional, japones, coreano, frances y portugues, pero no detalla los idiomas de inferencia.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso mas alla del bucle de computer use descrito.

## Casos de uso

- Automatizacion de tareas de escritorio: la aplicacion anfitriona captura la pantalla, enumera los controles candidatos y el modelo devuelve el indice del control a pulsar; el bucle se repite hasta completar la tarea. Es el caso de uso principal para el que fue entrenado.
- Pruebas de interfaz guiadas por lenguaje natural: describir en texto una accion ("cambiar el calendario de vista mensual a semanal") y dejar que el modelo seleccione el boton correspondiente en cada captura, util para pruebas de regresion de UI.
- Asistentes de accesibilidad: interpretar la pantalla y proponer la siguiente accion a un usuario con dificultades motoras, devolviendo el control a activar en lugar de coordenadas.
- RPA (automatizacion robotica de procesos) sobre aplicaciones sin API: el modelo actua como capa de decision sobre capturas de pantalla, integrándose en flujos que ya manejan la ejecucion de clics y la captura de pantalla.
- Agentes de navegador web: seleccionar enlaces, botones y campos de formulario a partir de capturas renderizadas, con la aplicacion gestionando la navegacion y el refresco de candidatos.
- Soporte remoto asistido: sugerir al operador el siguiente control a pulsar en funcion de la tarea y de la pantalla actual, como paso previo a la ejecucion manual.
- Despliegue local en equipos de consumo: al estar en GGUF Q8_0 con proyector F16 y ocupar unos 4,8 GiB en disco, puede ejecutarse en portatiles con GPU de gama alta o en Apple Silicon sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas no cubrieron benchmarks de computer use ni cambios de calidad tras la cuantizacion. Las unicas verificaciones documentadas son:

| Comprobacion | Resultado |
|---|---|
| Integridad de pesos y adaptador originales | Superaron comprobaciones SHA-256 |
| Construcciones GGUF Q4_K_M, Q6_K y Q8_0 en CPU | Identificaron un rectangulo verde |
| Construcciones MLX en CPU | Recargaron correctamente |
| Inferencia en Apple Metal | No cubierta |
| Benchmarks de computer use | No cubiertos |
| Calidad tras cuantizacion | No evaluada |
| Resultados de rechazo (refusals) | No disponibles en el registro publico |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa unos 4,801 GiB en disco (modelo Q8_0 mas proyector F16). El uso de memoria en ejecucion depende del runtime y de la longitud de contexto; con contexto corto cabe en torno a 5-6 GB de VRAM, y crece con el contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado; RTX 4090, A100 o H100 ofrecen margen amplio para contextos largos.
- Cabe en GPU de consumo: si, en GPUs de gama alta con 8 GB o mas de VRAM (por ejemplo RTX 3070/4070 en adelante) para contexto corto; en Apple Silicon mediante backends GGUF/MLX compatibles.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; es necesario un backend que soporte vision de Qwen3.5 y cargar el proyector `mmproj` F16 suministrado. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documenta soporte de vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cua-S1 4B 0.2 GGUF Q8_0 (este) | 4,2 B | 262.144 nativos (hasta 1.010.000 con YaRN) | Computer use multimodal, LoRA fusionado | Apache-2.0 | GGUF Q8_0 + mmproj F16 |
| cua-ai/cua-s1-4b-0.2 (original) | 4 B (base Qwen3.5-4B) | Igual que la base | Computer use multimodal, adaptador LoRA separado | Apache-2.0 | Pesos originales + adaptador |
| Qwen/Qwen3.5-4B (base) | 4 B | 262.144 nativos | Modelo vision-lenguaje generalista | Apache-2.0 | Pesos base |
| GCSA-AiLab cua-s1-4b-0.2 GGUF/MLX Archive | 4 B | Igual que la base | Variantes Q4_K_M, Q6_K, Q8_0 y MLX | Apache-2.0 | Multiples cuantizaciones |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en seleccionar un control entre candidatos numerados; no se documenta como modelo generalista de vision-lenguaje ni como generador de texto abierto.
- La aplicacion anfitriona debe numerar los controles, ejecutar la accion y refrescar los candidatos cuando la interfaz cambie; el modelo no ejecuta acciones por si mismo.
- No hay resultados de benchmarks de computer use ni evaluacion de calidad tras la cuantizacion Q8_0; las unicas pruebas publicadas son de identificacion de un rectangulo verde en CPU.
- No se han publicado resultados de rechazo (refusals) ni evaluaciones de sesgo.
- La inferencia en Apple Metal no ha sido verificada; las pruebas MLX se limitaron a recarga en CPU.
- El limite de contexto especifico probado para la tarea de computer use no esta publicado; el dato de 262.144 tokens corresponde al modelo base.
- Los idiomas de inferencia no estan documentados.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos de los modelos y software upstream (Qwen3.5-4B, cua-ai/cua-s1-4b-0.2 y el runtime utilizado).
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de una tarea de seleccion cerrada entre candidatos, el riesgo se manifiesta como eleccion de un control incorrecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0
- Modelo original: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Configuracion del adaptador original: https://huggingface.co/cua-ai/cua-s1-4b-0.2/blob/main/multimodal/adapter_config.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/config.json
- Repositorio GGUF/MLX Archive de GCSA-AiLab: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive
- Registro de conversion y comprobaciones: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/main/docs/en.md#conversion-and-checks
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX-Archive/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
- Repositorio Cua-S1 en GitHub: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q8_0/blob/main/LICENSE
