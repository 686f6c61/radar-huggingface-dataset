# ajurenoks/snipcode-taskgen

## Resumen

Snipcode taskgen es un ajuste fino (fine-tuning supervisado, SFT) del modelo google/gemma-3-12b-it, desarrollado por el usuario ajurenoks. Su proposito es generar ejercicios de programacion en Python redactados en leton, incluyendo enunciado, solucion y pruebas, dirigidos a docentes. El modelo se distribuye unicamente como archivo GGUF cuantizado a Q4_K_M y esta pensado para ejecutarse localmente en el ordenador del profesor dentro de la aplicacion de escritorio de snipcode.io.

Se trata, por tanto, de un modelo especializado y de nicho: no busca competir en capacidades generales, sino resolver una tarea concreta de generacion de material educativo en un idioma concreto (leton). Hereda la arquitectura y el conocimiento de Gemma 3 12B, pero su valor anadido esta en el ajuste sobre ejercicios de cursos de programacion y en el formato de salida (ejercicio + solucion + tests ejecutables).

La relevancia es limitada fuera de ese contexto: cero descargas y cero likes en el momento de la consulta, licencia Gemma y un unico archivo de pesos. Resulta util como ejemplo de adaptacion de un modelo base grande a una tarea docente muy acotada, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-3-12b-it); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 11.766.034.176 (11,77 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se ofrecen otras variantes |
| Idiomas soportados | leton (lv); el modelo base soporta mas idiomas, pero el ajuste esta orientado al leton |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (archivo gemma12_sft5-Q4_K_M.gguf, 7,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-12b-it, un transformer decoder-only de aproximadamente 11,77 mil millones de parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) con ejercicios de cursos de programacion, segun indica la model card. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales; toda esa informacion figura como no disponible.

La unica innovacion tecnica documentada es el proceso de cuantizacion a Q4_K_M en formato GGUF, que reduce el peso del modelo a 7,3 GB y permite su ejecucion en equipos de docentes, incluso sin GPU dedicada (aunque con latencias de varios minutos por ejercicio). La model card incluye el SHA-256 del archivo para verificacion de integridad.

## Capacidades

- Generacion de ejercicios de programacion en Python redactados en leton, con enunciado, solucion y pruebas.
- Generacion de codigo Python funcional orientado a material didactico.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Especializacion en dominio educativo (tag education).
- Capacidades multilingues generales heredadas del modelo base, aunque el ajuste esta enfocado al leton.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de ejercicios para clases de programacion: el docente introduce una tematica y el modelo produce un enunciado en leton con solucion y tests, listo para revisar y usar en el aula.
- Creacion de bancos de pruebas autocorregibles: las pruebas generadas permiten montar ejercicios que se validan automaticamente en entornos de ensenanza.
- Material de refuerzo personalizado: el profesor puede pedir variantes de dificultad o tematica para adaptar el ejercicio a distintos niveles del alumnado.
- Integracion en la aplicacion de escritorio snipcode.io: el modelo se ejecuta localmente en el ordenador del profesor, sin depender de servicios en la nube.
- Preparacion de examenes y tareas: generacion rapida de borradores de problemas que el docente revisa y ajusta antes de publicarlos.
- Apoyo a docentes no expertos en programacion: el modelo aporta una solucion de referencia y tests que el profesor puede contrastar para entender el ejercicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo GGUF Q4_K_M ocupa 7,3 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos.
- Memoria de trabajo medida: aproximadamente 13 GB, segun la model card.
- GPU recomendadas: no especificadas. Con una GPU consumer con suficiente VRAM (por encima de los 7,3 GB del archivo) cabria en principio; no se confirma compatibilidad con modelos concretos.
- CPU: es posible ejecutarlo sin tarjeta grafica, pero cada ejercicio tarda varios minutos.
- Opciones de despliegue: llama.cpp u otros runners compatibles con GGUF; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; solo se indica que sin GPU un ejercicio tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Snipcode taskgen | 11,77 mil millones | no disponible | GGUF Q4_K_M | Gemma Terms of Use | Ejercicios Python en leton |
| google/gemma-3-12b-it | 11,77 mil millones | no disponible | safetensors y otros | Gemma Terms of Use | Proposito general, instrucciones |
| Modelos de generacion de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | Generacion de codigo general |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El texto generado puede contradecirse a si mismo aunque la solucion y los tests se ejecuten correctamente; la model card exige que el docente revise cada ejercicio antes de usarlo.
- Sin GPU, la generacion de un ejercicio tarda varios minutos y consume unos 13 GB de memoria de trabajo.
- El ajuste esta orientado al leton; su calidad en castellano u otros idiomas no esta documentada.
- Licencia Gemma Terms of Use: uso sujeto a restricciones, incluida la politica de usos prohibidos (seccion 3.2) y el cumplimiento de la legislacion aplicable; quien redistribuya el modelo debe imponer las mismas condiciones.
- El modelo no esta hecho ni respaldado por Google.
- Riesgo de alucinacion en el codigo y en los enunciados, especialmente en ejercicios con requisitos poco habituales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas del ajuste.
- Un unico archivo de pesos cuantizado, sin versiones en precision completa ni otras cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajurenoks/snipcode-taskgen
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Aplicacion de escritorio: https://snipcode.io
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
