# ambuj1/request-to-action-0.6b-frugl

## Resumen

`request-to-action-0.6b-frugl` es un ajuste fino (finetune) de Qwen3-0.6B desarrollado por el usuario ambuj1, especializado en convertir peticiones en lenguaje natural en acciones estructuradas para asistentes de voz y domotica. Resuelve un problema concreto: transformar frases como "remind me to call the plumber on friday at noon" en una salida de una linea con la accion y sus detalles (`calendar_set: event_name = call the plumber; date = friday; timeofday = noon`), cubriendo 60 acciones de calendarios, alarmas, luces, musica, correo y listas.

El modelo parte de la arquitectura transformer de Qwen3-0.6B (596.049.920 parametros) y se ajusta mediante LoRA de rango 16 durante 1.900 pasos, fusionando despues los pesos. Su relevancia radica en la eficiencia: con 0,6 mil millones de parametros obtiene un 69% de acierto exacto (accion y todos los detalles) sobre 400 peticiones no vistas, frente al 38% de un modelo 58 veces mayor con 120 ejemplos en el prompt y thinking activado.

Se distribuye en safetensors y GGUF (f16), con licencia Apache 2.0, y se integra con `transformers`, Ollama, text-generation-inference y el framework propio del autor, frugl. El entrenamiento y la evaluacion se realizaron sobre el conjunto de datos MASSIVE 1.0 (ingles estadounidense).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Qwen3) |
| Parametros totales | 596.049.920 (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF f16 (incluido en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles), segun metadatos y model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y gguf (f16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-0.6B, un transformer autoregresivo de 0,6B de parametros. El ajuste se realizo con LoRA de rango 16 durante 1.900 pasos en 58 minutos sobre una unica GPU T4, usando la herramienta frugl 0.5.7; la actualizacion LoRA se fusiono en los pesos finales. No se detalla si hubo fases de RLHF o DPO; la informacion disponible no lo indica.

Los datos de entrenamiento provienen de las 11.376 peticiones de entrenamiento de MASSIVE 1.0 (Amazon), en su particion de ingles estadounidense. La evaluacion se llevo a cabo sobre 400 peticiones de test aleatorias, con temperatura 0 y criterio de coincidencia exacta (accion y todos los detalles, sin anadir nada). No se especifica longitud de contexto ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con salida estructurada de etiqueta y detalles en una linea (`accion: detalle = valor; detalle = valor`).
- Clasificacion de intencion y deteccion de intencion sobre 60 acciones predefinidas (calendario, alarma, luces, musica, correo, listas, etc.).
- Relleno de slots (slot-filling) para extraer fecha, hora, lugar, nombre del evento, dispositivo, etc.
- Soporte especifico para comandos de voz y asistentes de hogar (smart-home, voice-assistant).
- Ejecucion sin red y con baja latencia (respuesta en aproximadamente 0,1 segundos en una GPU pequena).
- Integracion con Ollama, `transformers` (pipeline de text-generation) y text-generation-inference.
- Capacidad de fine-tuning propio en CSV con frugl para adaptar las acciones a la aplicacion del usuario.
- No se documentan capacidades de vision, audio nativo, tool calling generico ni razonamiento multi-paso.

## Casos de uso

- Asistente de voz para domotica: convertir ordenes como "turn off the lights in the kitchen" en `iot_hue_lightoff: house_place = kitchen`, ejecutando la accion directamente sobre la API del dispositivo.
- Gestion de calendario por voz: transformar "remind me to call the plumber on friday at noon" en una accion `calendar_set` con `event_name`, `date` y `timeofday` para crear el evento automaticamente.
- Creacion de alarmas y recordatorios: parsear "wake me up at five am this week" a `alarm_set: time = five am; date = this week` con temperatura 0 para salida determinista.
- Control de reproduccion de musica: extraer "reproduce la cancion X" a una accion de musica con slots de artista y pista (segun la taxonomia MASSIVE).
- Gestion de listas y correo: enrutar peticiones de anadir elementos a listas o enviar correos hacia acciones estructuradas con campos de destinatario, asunto o contenido.
- Clasificador de intenciones en backend: usar el modelo como primera etapa de un pipeline NLU (intent detection + slot filling) para enrutar comandos hacia servicios antes de ejecutarlos.
- Adaptacion a acciones propias: entrenar un modelo derivado sobre un CSV con columnas `text` y `action` para que la aplicacion reconozca su propio catalogo de acciones.
- Despliegue offline en dispositivos locales: al caber en 1,2 GB y ejecutarse sin red via Ollama, es apto para entornos sin conectividad o con requisitos de privacidad.

## Benchmarks y rendimiento

| Peticiones no vistas (400) | Accion y todos los detalles correctos |
|---|---|
| Este modelo (0.6B) | 274 (69%) |
| Qwen3.6-35B-A3B con 120 ejemplos y thinking activado (35B) | 151 (38%) |
| Qwen3-0.6B antes del entrenamiento con 120 ejemplos | 55 (14%) |
| Qwen3-0.6B antes del entrenamiento | 17 (4%) |

Evaluacion con temperatura 0 sobre 400 peticiones aleatorias del conjunto de test de MASSIVE 1.0 (ingles estadounidense). Criterio: coincidencia exacta de accion y todos los detalles, sin anadir texto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para el archivo f16 (0,6B parametros); en cuantizaciones de inferiores bits (no incluidas en el repo) seria menor.
- GPU recomendadas: funciona en una GPU T4 (se uso una para entrenar y el autor menciona respuesta en 0,1 segundos en una GPU pequena); no se especifican modelos de gama alta.
- Compatible con GPU de consumo: al ser 0,6B y un archivo de 1,2 GB, cabe en cualquier GPU de consumo reciente (detalles concretos no disponibles en la informacion proporcionada).
- Opciones de despliegue: `transformers` (pipeline de text-generation), Ollama (con Modelfile y GGUF f16), text-generation-inference, frugl (macOS y Linux).
- Latencia y throughput: aproximadamente 0,1 segundos por respuesta en una GPU pequena; en Linux con `libopenblas-dev` las respuestas son aproximadamente siete veces mas rapidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de uso | Resultado en 400 peticiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| request-to-action-0.6b-frugl | 0.6B | Fine-tune especializado | 274 (69%) | Apache 2.0 | HF Hub (safetensors, GGUF) |
| Qwen3-0.6B (base) | 0.6B | Generacion general | 55 (14%) con 120 ejemplos; 17 (4%) sin ejemplos | Apache 2.0 | HF Hub |
| Qwen3.6-35B-A3B | 35B (MoE) | Generacion general | 151 (38%) con 120 ejemplos y thinking | no disponible | HF Hub |

No se dispone de otros modelos comparables de la misma categoria (intent detection + slot filling para comandos de voz) en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en ingles estadounidense; el rendimiento en otros idiomas no esta documentado.
- Sesgos: las etiquetas y taxonomia siguen las convenciones de los anotadores de MASSIVE; una respuesta distinta no es necesariamente incorrecta pero puede fallar el criterio de coincidencia exacta.
- Riesgo de salida incorrecta cuando la peticion es ambigua o no encaja en las 60 acciones cubiertas; el autor recomienda que la aplicacion pida confirmacion antes de acciones irreversibles.
- La longitud de contexto no se especifica en la model card; no debe asumirse una ventana larga.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento (MASSIVE/SLURP) estan bajo CC BY 4.0 y deben atribuirse.
- El modelo esta especializado en salida estructurada de una linea; no es adecuado como generador general de texto ni para razonamiento complejo.
- La evaluacion se realiza a temperatura 0; no se documenta el comportamiento con muestreo estocastico.
- El modelo depende del prompt de sistema que define el formato; sin el, la salida puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/ambuj1/request-to-action-0.6b-frugl
- Repositorio frugl: https://github.com/ambujone/frugl
- Notebook de entrenamiento (Colab): https://colab.research.google.com/github/ambujone/frugl/blob/main/notebooks/assistant.ipynb
- MASSIVE 1.0: https://github.com/alexa/massive
- SLURP: https://github.com/pswietojanski/slurp
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Descarga de Ollama: https://ollama.com/download
