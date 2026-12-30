# kangdawei/PAAT-Mobile-Planner-9B-SFT-only

## Resumen

PAAT-Mobile-Planner-9B-SFT-only es la pieza de planificacion de PAAT ("Plan Apart, Act Together"), un sistema agente disenado para el dominio movil (simulador de estilo Android MobileGym). El modelo recibe en cada paso la tarea, la captura de pantalla actual y la anterior, las acciones ya ejecutadas y su propio plan previo, y produce un breve razonamiento seguido de una **Instruction** (un unico paso siguiente, con objetivos nombrados por su etiqueta visible) y un **Plan**. Un ejecutor congelado de 4B (`mobile/executor-4b-sft`) convierte esa instruccion en una accion concreta de interfaz.

Lo desarrolla el autor kangdawei y parte de `Qwen/Qwen3.5-9B` (revision `c2022362`), con 9.653.104.368 parametros en pesos safetensors y un repositorio de 19,3 GB. La relevancia esta en el enfoque: en lugar de entrenar un agente monolitico grande, destila solo la planificacion de un profesor Qwen3.8-27B en un planificador pequeno de 9B y mantiene el ejecutor congelado, consiguiendo un 49,2 % de exito en MobileGym frente al 40,1 % del ejecutor solo, y acercandose al limite superior del planificador de 27B (56,0 %).

Se trata de un artefacto de investigacion recien publicado (0 descargas y 0 likes en el momento de la consulta), con licencia aun por anunciar y entrenado exclusivamente sobre los benchmarks descritos en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; modelo base `Qwen/Qwen3.5-9B` (revision `c2022362`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | other (`license_name: tbd`, pendiente de anunciar con la publicacion) |
| Formato de pesos | safetensors (repositorio de 19,3 GB, con tokenizer, chat template y processor incluidos) |
| Rol en el sistema | Planificador (planner) de un agente GUI movil |
| Dominio | Movil (MobileGym, 256 tareas de evaluacion) |
| Nombre en el codigo | `mobile/planner-9b-sft` |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (SFT) de `Qwen/Qwen3.5-9B`, inicializado desde el ejecutor movil Qwen3.5-9B entrenado sobre las mismas demostraciones que `mobile/executor-4b-sft`. La entrada por paso combina la descripcion de la tarea, la captura de pantalla actual y la anterior, el historial de acciones ejecutadas y el plan previo del propio modelo; la salida es un pensamiento breve, una instruccion de un solo paso (con objetivos identificados por su etiqueta visible) y un plan actualizado. El ejecutor congelado de 4B traduce esa instruccion a una accion de GUI.

El entrenamiento se realizo con SFT de planificador "executor-in-the-loop" sobre 34.470 filas. Sobre los estados alcanzados por el ejecutor congelado de 4B, el profesor Qwen3.8-27B genera el pensamiento, la instruccion y el plan: guia los primeros K pasos con K ~ U{0..20} y despues el ejecutor continua por su cuenta, descartando del historial las etiquetas que nunca llegaron a ejecutarse. Se entrenaron 134 pasos con batch global de 256, tasa de aprendizaje 5e-6 y 1 epoca. Los datos de entrenamiento no se han publicado, aunque el README del repositorio describe como recolectarlos. El checkpoint se sirve con SGLang a traves del harness de evaluacion del repositorio, usando el preset de muestreo oficial del modelo con `presence penalty` 0.0 para el planificador y decodificacion greedy para el ejecutor.

## Capacidades

- Planificacion de agentes GUI moviles: genera una instruccion de un solo paso y un plan actualizado a partir de capturas de pantalla consecutivas, el historial de acciones y la tarea.
- Razonamiento breve por paso ("thought") antes de emitir la instruccion.
- Comprension de imagenes (capturas de pantalla) en el bucle de decision, con pipeline `image-text-to-text`.
- Nombrado de objetivos por su etiqueta visible en pantalla, lo que facilita que un ejecutor separado resuelva la accion.
- Trabajo en bucle multi-paso con estados parciales y planes revisados iterativamente (hasta 100 pasos en la evaluacion de MobileGym).
- Integracion con un ejecutor externo congelado de 4B (`mobile/executor-4b-sft`) mediante el formato de instruccion definido en PAAT.
- No se documentan capacidades de tool calling, function calling, vision general fuera del dominio GUI, audio ni generacion de codigo.

## Casos de uso

- Automatizacion de tareas moviles en simulador: ejecutar tareas de 100 pasos en MobileGym guiando a un ejecutor de 4B mediante instrucciones de un paso y planes revisados; es el caso para el que fue entrenado y evaluado.
- Investigacion en planificacion de agentes: aislar la componente de planificacion de un agente GUI y estudiarla como objeto independiente, comparando planificadores de distinto tamano (9B frente a 27B) con el mismo ejecutor congelado.
- Evaluacion de destilacion de planificacion: reproducir el pipeline "executor-in-the-loop" del profesor Qwen3.8-27B sobre 34.470 filas para medir la ganancia de +9,1 puntos frente al ejecutor solo.
- Generacion de datos de planificacion: usar el planificador como fuente de instrucciones y planes sobre trayectorias de un ejecutor pequeno para alimentar otros experimentos de agentes.
- Pruebas de interfaz en entornos simulados: validar acciones de GUI antes de llevarlas a entornos reales, al reducirse el riesgo a un simulador como MobileGym.
- Base para experimentos de rehabilitacion de agentes: dado que el modelo se inicializa desde un ejecutor movil y produce instrucciones con etiquetas visibles, sirve como punto de partida para experimentos de ajuste en nuevos dominios GUI sin partir de cero.

## Benchmarks y rendimiento

Unica metrica publicada: tasa de exito en MobileGym (256 tareas), media de tres pasadas, maximo 100 pasos, exito cuando el retorno es >= 0,999.

| Sistema | Exito en MobileGym (%) |
|---|---|
| Ejecutor 4B solo | 40,1 |
| Este planificador 9B + ejecutor 4B | 49,2 (+9,1 sobre el ejecutor solo) |
| Planificador 27B + ejecutor 4B (limite superior) | 56,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como orientacion por tamano, 9.653.104.368 parametros en pesos implican del orden de 19 GB en bf16/fp16 solo para los pesos, mas el estado del servicio de vision y los buffers del servidor de inferencia; no se publican cifras medidas.
- GPU recomendadas: no disponible. El sistema se sirve con SGLang, lo que en la practica implica GPU con suficiente memoria para el checkpoint en precision completa o con cuantizacion del servidor.
- Cabe en GPU de consumo: no disponible (no se documentan cuantizaciones ni pruebas en RTX 4090 u otras tarjetas de consumo).
- Opciones de despliegue: SGLang es la ruta documentada por el autor, a traves del harness de evaluacion del repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documenta la configuracion de muestreo (preset oficial con `presence penalty` 0.0 para el planificador, greedy para el ejecutor).
- Nota de entorno: el checkpoint debe colocarse en `$PAAT_WORKSPACE/checkpoints/mobile/planner-9b-sft/` siguiendo las secciones *Checkpoints* y *Evaluation* del repositorio.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento en MobileGym | Licencia |
|---|---|---|---|---|---|
| PAAT-Mobile-Planner-9B-SFT | Planificador GUI movil | 9,65B | no disponible | 49,2 % (con ejecutor 4B) | other (pendiente) |
| Ejecutor movil 4B (`mobile/executor-4b-sft`) | Ejecutor GUI congelado | 4B | no disponible | 40,1 % en solitario | no disponible |
| Qwen3.8-27B como planificador | Planificador techo (profesor) | 27B | no disponible | 56,0 % (con ejecutor 4B) | no disponible |
| Modelos GUI agent generales | Agente GUI | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en los benchmarks descritos (MobileGym, 256 tareas) y en sus entornos simulados; no hay evidencia de transferencia a otros dominios o a dispositivos reales.
- Es un artefacto de investigacion: el agente puede ejecutar acciones irreversibles; no debe operarse sin supervision en cuentas o datos reales.
- Licencia marcada como `other` con nombre `tbd`; los terminos de uso comercial no estan definidos, por lo que no se puede asumir su uso en produccion hasta que se anuncie la licencia.
- Idiomas soportados no documentados en la informacion disponible; no debe asumirse multilingue mas alla de la capacidad heredada de Qwen3.5-9B.
- Longitud de contexto no documentada; los planes de hasta 100 pasos con multiples capturas pueden acercarse a limites no especificados.
- Riesgo de alucinacion en las instrucciones emitidas: el planificador puede nombrar etiquetas visibles inexistentes o mal interpretadas, y el ejecutor congelado no tiene capacidad documentada de correccion.
- Dependencia fuerte del ejecutor congelado de 4B y del harness de PAAT: las cifras de exito corresponden a esta combinacion concreta y a una configuracion de muestreo concreta.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso comunitario ni de reproducibilidad independiente.
- Los datos de entrenamiento (34.470 filas) no estan publicados, lo que limita la auditoria del conjunto y los sesgos introducidos por las demostraciones del profesor.

## Enlaces

- Hugging Face: https://huggingface.co/kangdawei/PAAT-Mobile-Planner-9B-SFT-only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo, entornos y resultados completos: https://github.com/WeiKangda/paat
- Ejecutor congelado de 4B: `mobile/executor-4b-sft` (no se proporciona URL en la informacion disponible)
