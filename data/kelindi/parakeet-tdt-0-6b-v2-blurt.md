# kelindi/parakeet-tdt-0.6b-v2-blurt

## Resumen

`kelindi/parakeet-tdt-0.6b-v2-blurt` es una conversion no oficial del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v2 al formato cuantizado de 8 bits que emplea `blurt`, una libreria de transcripcion de voz escrita en Blood para Apple silicon. El modelo original pertenece a NVIDIA; esta variante la mantiene el usuario `kelindi` y no esta afiliada ni respaldada por NVIDIA.

El modelo resuelve la transcripcion de audio en ingles (pipeline `automatic-speech-recognition`) en equipos Mac con chip Apple y macOS 26 o superior. Su relevancia es practica: el repositorio pesa 0,6 GB, la cuantizacion reduce las matrices grandes a 8 bits con una escala por fila y el resultado se ejecuta de forma local sin depender de servicios en la nube.

Se trata de una variante de un modelo de 0,6 B de parametros, con arquitectura TDT (Token-and-Duration Transducer) heredada de Parakeet. El checkpoint no es un safetensors de proposito general: solo funciona con la herramienta `blurt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), segun el modelo base NVIDIA Parakeet TDT 0.6B v2 |
| Parametros totales | 0,6 B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con una escala por fila en las matrices grandes; capas plegadas (escalas de normalizacion absorbidas en la capa siguiente) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors especifico de blurt (no es un checkpoint safetensors de proposito general) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `nvidia/parakeet-tdt-0.6b-v2`, un modelo TDT (Token-and-Duration Transducer) de 0,6 B de parametros orientado a reconocimiento automatico del habla en ingles. La variante de `kelindi` no reentrena el modelo: aplica una conversion de pesos que redondea las matrices grandes a 8 bits con una escala por fila y pliega determinadas capas, como las escalas de normalizacion, dentro de la capa que las sigue.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. El conversor utilizado esta publicado en `tools/convert.py` dentro del repositorio `kelindi/blurt`.

## Capacidades

- Reconocimiento automatico del habla en ingles a partir de audio WAV de 16 kHz, mono y 16 bits.
- Transcripcion de voz ejecutada localmente en Apple silicon mediante la libreria `blurt`.
- Inferencia cuantizada a 8 bits con un unico archivo de pesos de 0,6 GB.
- No dispone de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingues: solo ingles.
- No dispone de vision, audio generativo ni modo de razonamiento extendido.
- No es un modelo de generacion de texto de proposito general.

## Casos de uso

- Transcripcion de reuniones en local: el modelo convierte grabaciones WAV de 16 kHz en texto en un Mac con Apple silicon, sin enviar audio a servicios externos.
- Dictado por voz en herramientas de escritorio: la libreria `blurt` puede invocarse desde scripts para transcribir notas de voz y volcarlas a un editor o a un sistema de notas.
- Procesamiento por lotes de archivos de audio: el binario `blurt` acepta un archivo de pesos y un WAV por invocacion, lo que facilita recorrer directorios de grabaciones desde un script de shell.
- Actas y subtitulos de contenido en ingles: transcripcion de podcast o videos en ingles para generar borradores de subtitulos o actas que se revisan a posteriori.
- Prototipado de asistentes de voz: integracion del modelo en un pipeline local de captura de audio y transcripcion para pruebas de concepto en macOS.
- Cumplimiento de privacidad en entornos cerrados: al ejecutarse integramente en el equipo y con un unico archivo de 0,6 GB, es adecuado para organizaciones que no pueden subir audio a la nube.
- Investigacion sobre cuantizacion de modelos ASR: el repositorio incluye el conversor `tools/convert.py`, util para estudiar el efecto de la cuantizacion a 8 bits con escala por fila en un modelo TDT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio pesa 0,6 GB, por lo que la huella del archivo de pesos es de ese orden; no se publican cifras de memoria en ejecucion.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple silicon con macOS 26 o superior.
- Compatibilidad con GPU de consumo: no disponible para GPU NVIDIA o AMD; el formato solo funciona con `blurt` en Apple silicon.
- Opciones de despliegue: exclusivamente `blurt` (libreria de transcripcion escrita en Blood). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kelindi/parakeet-tdt-0.6b-v2-blurt | 0,6 B | no disponible | en | CC BY 4.0 | Solo con blurt en Apple silicon |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible | en | CC BY 4.0 | Checkpoint original de NVIDIA |
| Otros modelos ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que esta variante es una conversion cuantizada; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion es no oficial y no cuenta con el respaldo de NVIDIA.
- El archivo solo funciona con `blurt` en Apple silicon con macOS 26 o superior; no es un checkpoint safetensors de proposito general y no se puede cargar en frameworks convencionales.
- La entrada debe ser WAV de 16 kHz, mono y 16 bits; otros formatos o frecuencias requieren conversion previa.
- Solo soporta ingles.
- La cuantizacion a 8 bits con una escala por fila y el plegado de capas pueden introducir perdidas de precision respecto al modelo original; no se publican evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribuir a NVIDIA y declarar que el modelo fue modificado al redistribuirlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kelindi/parakeet-tdt-0.6b-v2-blurt
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Repositorio de blurt: https://github.com/kelindi/blurt
- Conversor: https://github.com/kelindi/blurt/blob/main/tools/convert.py
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
