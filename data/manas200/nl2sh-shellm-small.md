# Manas200/nl2sh-shellm-small

## Resumen

nl2sh-shellm-small es un modelo de generacion de texto especializado en traducir peticiones en ingles a un unico comando de shell de Linux. Lo desarrolla Manas200 (vinculado al proyecto shellm) y parte del modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct, sobre el que se ha aplicado un ajuste fino completo. Con 494.032.768 parametros, su proposito es resolver la tarea nl2sh (lenguaje natural a shell) en local, sin GPU ni servicios en la nube.

El modelo se distribuye en formato GGUF cuantizado Q8 (archivo `shellm-q8.gguf`, aproximadamente 531 MB) para su ejecucion con llama.cpp, y produce unicamente el comando, sin explicaciones ni conversacion adicional. El autor destaca que supera a Llama 3.1 8B (16 veces mayor) en la prueba publica InterCode-ALFA y que conoce los gestores de paquetes de las principales distribuciones Linux (apt, dnf, pacman, apk, zypper). Es relevante ahora por su enfoque on-device y su licencia Apache-2.0, con dataset y codigo publicados.

La ventana de contexto recomendada en la documentacion del modelo es de 1536 tokens, con una plantilla de prompt fija basada en las etiquetas de chat de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (ajuste fino del modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct; arquitectura interna no detallada en la model card) |
| Parametros totales | 494.032.768 (492,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1536 tokens (n_ctx usado en el ejemplo oficial); longitud maxima nativa del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q8 (unico archivo publicado: `shellm-q8.gguf`); no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct y se ha sometido a tres ajustes finos completos sobre versiones crecientes del dataset propietario (244.497, 253.140 y 265.724 filas), cuyos pesos se promediaron para obtener el modelo final. Cada ajuste se hizo en una unica pasada con tasa de aprendizaje 2e-5, esquema coseno y calculo de la perdida unicamente sobre el comando de salida. La model card indica explicitamente que no se empleo DPO ni modelos profesor (destilacion). No se detalla la arquitectura interna del modelo base (numero de capas, cabezas de atencion, dimensiones ocultas).

El entrenamiento se centra en la tarea de convertir una peticion en lenguaje natural (ingles) en un unico comando de shell. La salida se condiciona a un prompt fijo con un mensaje de sistema ("Convert the request to one Linux shell command. Output only the command.") y un mensaje de usuario con la etiqueta del dialecto de shell entre corchetes (posix, debian, rhel, arch, alpine o suse), seguida de la peticion. El dataset de entrenamiento incorpora tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT).

## Capacidades

- Traduccion de ingles a comandos de shell de Linux (nl2bash/nl2sh): devuelve un unico comando, sin explicaciones.
- Soporte de multiples dialectos/gestores de paquetes mediante etiquetas: posix, debian, rhel, arch, alpine y suse (apt, dnf, pacman, apk, zypper).
- Salida directa y concisa: disenado para producir solo el comando, sin turnos conversacionales.
- Inferencia en dispositivo (on-device) en CPU con llama.cpp, sin GPU.
- Generacion de comandos administrativos habituales (listado de directorios, uso de disco, gestion de paquetes), aunque el autor advierte de los riesgos.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Asistente de terminal en local: el modelo traduce una peticion en ingles a un comando de shell que el usuario copia y ejecuta; al ejecutarse en CPU con llama.cpp, evita enviar texto a un servicio en la nube.
- Integracion en herramientas de linea de comandos: el proyecto shellm usa el modelo para sugerir comandos y anadir comprobaciones de seguridad (programa conocido, flags validos, marcas de riesgo) antes de que el usuario los ejecute.
- Soporte para principiantes en Linux: convierte frases como "show disk usage of each folder here, biggest first" en el comando adecuado para el gestionador de paquetes de la distribucion del usuario (etiqueta debian, rhel, etc.).
- Automatizacion de scripts de administracion sencillos: genera comandos de gestion de paquetes o consultas de sistema en entornos donde no hay acceso a APIs en la nube (maquinas aisladas, entornos air-gapped).
- Base para experimentacion academica en nl2sh: por su tamano reducido y datos publicados, sirve como punto de partida para ajustar o evaluar modelos de traduccion de lenguaje natural a shell.
- Documentacion interactiva o chatbots de ayuda de terminal: se puede usar para generar el comando correspondiente a una consulta y mostrarlo al usuario, dejando la ejecucion en manos de este.
- Generacion de comandos de paquetes para distribuciones especificas: el autor indica que el modelo suele omitir `sudo`, que la herramienta shellm anade; los casos con etiqueta debian/rhel/arch/alpine/suse estan soportados de forma explicita.

## Benchmarks y rendimiento

Datos publicados en la model card. Las cifras son de pruebas propias del autor y del test publico InterCode-ALFA.

| Prueba | shellm-small 0.5B | Qwen Coder 7B | Qwen Coder 3B | Llama 3.1 8B | Qwen Coder 1.5B | Llama 3.2 3B | Qwen Coder 0.5B | Llama 3.2 1B |
|---|---|---|---|---|---|---|---|---|
| Test publico InterCode-ALFA (300) | 62% | 62% | 58% | 56% | 50% | 49% | 36% | 34% |
| Test propio de peticiones cotidianas (676) | 84% | 81% | 69% | 70% | 58% | 49% | 37% | 28% |

Comparativa de versiones del propio modelo:

| Prueba | Version 0.5.5 (anterior) | Version 0.6 (actual) |
|---|---|---|
| Peticiones cotidianas (676) | 64,2% | 82,8% |
| Conjunto cotidiano anterior (394) | 72,6% | 86,3% |
| Comandos simples (777, comprobacion automatica) | 85,3% | 94,3% |
| Conjunto duro de practica (1000) | 49,9% | 55,6% |
| Examen final bloqueado (1910 duros) | 54,8% | 59,5% |

Notas del autor sobre la evaluacion: los conjuntos de 676 y 394 se ejecutan a traves de la herramienta shellm, mientras que los otros tres se evaluan con el modelo solo. El conjunto de 676 peticiones se uso tambien para seleccionar el modelo; el examen final, no. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en CPU; el archivo Q8 ronda los 531 MB, por lo que la memoria RAM necesaria es de aproximadamente 1 GB o menos segun el backend de llama.cpp.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU. Cualquier GPU con soporte de llama.cpp puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU de consumo o incluso sin GPU, y en portatiles modestos al ocupar menos de 1 GB.
- Opciones de despliegue: llama.cpp (metodo oficial documentado con llama-cpp-python); el modelo tambien esta etiquetado como compatible con endpoints.
- Latencia y throughput: el autor indica "aproximadamente un segundo" por respuesta una vez cargado el modelo; no se detallan tasas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterCode-ALFA | Test cotidiano propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nl2sh-shellm-small (v0.6) | 0,5 B | 1536 (recomendado) | 62% | 84% | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder 0.5B Instruct (base) | 0,5 B | no disponible | 36% | 37% | Apache-2.0 | Pesos en Hugging Face |
| Qwen2.5-Coder 1.5B | 1,5 B | no disponible | 50% | 58% | Apache-2.0 | Pesos en Hugging Face |
| Qwen2.5-Coder 3B | 3 B | no disponible | 58% | 69% | Apache-2.0 | Pesos en Hugging Face |
| Llama 3.1 8B | 8 B | no disponible | 56% | 70% | Licencia propia de Meta | Pesos en Hugging Face |

El autor destaca que el modelo iguala a Qwen Coder 7B (62% en InterCode-ALFA) y supera a Llama 3.1 8B, siendo 16 veces menor. Los datos de contexto de los modelos comparados no se recogen en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede equivocarse: el autor advierte explicitamente que hay que leer un comando antes de ejecutarlo.
- Puntos debiles declarados: erratas (typos), frases con dos tareas a la vez y peticiones largas de varios pasos.
- El modelo suele generar comandos de paquetes sin `sudo`; la herramienta shellm lo anade, pero en uso directo se debe revisar.
- Solo entiende ingles (etiqueta `en`) y esta pensado exclusivamente para Linux (Windows y macOS anunciados como futuros).
- La salida esta condicionada a un formato de prompt estricto; si se modifica, la calidad empeora (indicado en la model card).
- La ventana de contexto usada en el ejemplo es de 1536 tokens; peticiones muy largas pueden no manejarse bien.
- Riesgo de alucinacion en nombres de programas o flags no vistos en el entrenamiento; por ello el proyecto shellm aplica comprobaciones de seguridad antes de ejecutar.
- Licencia Apache-2.0 permisiva con uso comercial, pero el dataset proviene de fuentes con licencias propias (tldr-pages CC BY 4.0, NL2Bash MIT, NL2SH-ALFA MIT); conviene revisar el archivo NOTICE del repositorio shellm para atribuciones.
- Los resultados de benchmarks son mayoritariamente de pruebas propias del autor; las cifras externas se limitan a InterCode-ALFA.
- No se han documentado capacidades conversacionales, tool calling ni razonamiento; el modelo devuelve un unico comando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manas200/nl2sh-shellm-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Manas200/nl2sh-shellm-small-data
- Repositorio shellm (codigo y avisos): https://github.com/derpx06/shellm
- Explicacion de como se construyo el modelo: https://shellm.derpx06.com/how-it-was-built/
- Instalador de shellm: https://shellm.derpx06.com/install.sh
- Version anterior etiquetada v0.5.5: https://huggingface.co/Manas200/nl2sh-shellm-small/tree/v0.5.5
