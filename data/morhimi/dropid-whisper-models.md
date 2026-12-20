# morhimi/dropid-whisper-models

## Resumen

DropID Whisper Models es un repositorio de pesos cuantizados en formato GGML del modelo de reconocimiento automatico del habla (ASR) Whisper large-v3 de OpenAI, empaquetados para su uso offline en el proyecto DropID, orientado al reconocimiento de letras de canciones en dispositivos locales. Lo publica el usuario morhimi bajo licencia MIT, derivado directamente de openai/whisper-large-v3 mediante la cadena de herramientas whisper.cpp en su version 1.9.6.

El repositorio contiene un unico archivo, `ggml-large-v3-q4_k.bin`, con cuantizacion Q4_K (ftype = 12) y un tamano aproximado de 848 MB, lo que reduce drasticamente el peso del modelo original de Whisper large-v3 (unos 1,55 GB en precision completa) para facilitar su ejecucion en hardware modesto o sin conexion. El repo completo ocupa 0,9 GB.

Su relevancia radica en que permite desplegar un modelo ASR de gran calidad (large-v3) en entornos con recursos limitados mediante whisper.cpp, sin necesidad de GPU dedicada ni de conexion a internet, algo util para aplicaciones de reconocimiento de audio en tiempo real o procesamiento por lotes en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1550 millones aproximadamente (Whisper large-v3) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de 30 segundos de audio; no es un contexto de texto) |
| Tipos de cuantizacion | Q4_K (ftype = 12) |
| Idiomas soportados | No disponibles en la ficha; Whisper large-v3 soporta multitud de idiomas, pero el repo no los enumera |
| Licencia | MIT |
| Formato de pesos | GGML (binario para whisper.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3 de OpenAI, una arquitectura transformer encoder-decoder disenada para reconocimiento automatico del habla, traduccion y deteccion de idioma. El encoder procesa espectrogramas de audio de 30 segundos y el decoder genera texto autoregresivamente. Whisper large-v3 fue entrenado con cientos de miles de horas de audio etiquetado de multiples idiomas y tareas.

En este repositorio no se ha realizado un fine-tuning adicional ni se documenta entrenamiento propio: se trata de una conversion y cuantizacion del archivo `ggml-large-v3.bin` de whisper.cpp mediante la herramienta `whisper-quantize` (v1.9.6). La cuantizacion Q4_K reduce los pesos a 4 bits por parametro con escalas por bloque, manteniendo un equilibrio entre tamano (unos 848 MB) y calidad de transcripcion. No se documentan innovaciones tecnicas adicionales ni datos sobre RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline sobre audio en multiples idiomas (heredadas de Whisper large-v3, aunque no listadas en la ficha).
- Transcripcion de audio en ventanas de hasta 30 segundos por pasada.
- Deteccion de idioma y traduccion de audio a texto (capacidades propias de Whisper large-v3).
- Ejecucion en CPU y en dispositivos sin GPU mediante whisper.cpp.
- Uso orientado al reconocimiento de letras de canciones en el proyecto DropID.
- No se documenta soporte de tool calling, agentes, vision ni audio en tiempo real mas alla de lo propio de Whisper.

## Casos de uso

- Reconocimiento de letras de canciones en local: el modelo puede transcribir fragmentos de audio musical para la aplicacion DropID sin conexion, gracias a su formato GGML optimizado para CPU.
- Transcripcion de reuniones o notas de voz en dispositivos sin GPU: al ocupar unos 848 MB en Q4_K, puede ejecutarse en portatiles modestos con whisper.cpp.
- Procesamiento por lotes de archivos de audio en servidores sin GPU dedicada: la cuantizacion Q4_K reduce el consumo de memoria y permite paralelizar en CPU.
- Aplicaciones de privacidad: al ejecutarse completamente offline, es adecuado para transcribir audio sensible sin enviar datos a la nube.
- Prototipado rapido de pipelines ASR: el archivo binario se integra directamente con la CLI y la libreria de whisper.cpp.
- Subtitulado automatico de video en entornos de bajos recursos: el modelo large-v3 ofrece calidad superior a modelos small/medium manteniendo un tamano manejable tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB de memoria para el archivo Q4_K (848 MB) mas el overhead de whisper.cpp; en CPU se recomienda al menos 2-4 GB de RAM libre.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Si se usa GPU, cualquier GPU con al menos 2 GB de VRAM es suficiente para el modelo cuantizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), con bindings en Python, Node, etc. No es compatible directamente con vLLM, TGI ni Ollama en su formato actual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| DropID Whisper large-v3 Q4_K | ~1550 M | GGML Q4_K | ~848 MB | MIT | Cuantizado para whisper.cpp, offline |
| openai/whisper-large-v3 | ~1550 M | safetensors | ~1,55 GB (fp16) | MIT | Modelo original en precision completa |
| whisper.cpp ggml-large-v3.bin | ~1550 M | GGML fp16 | ~1,55 GB | MIT | Version sin cuantizar para whisper.cpp |
| Whisper large-v3-turbo | ~809 M | safetensors/GGML | ~800 MB (fp16) | MIT | Variante mas rapida y ligera de OpenAI |

## Limitaciones y advertencias

- La cuantizacion Q4_K puede introducir una ligera degradacion en la precision de transcripcion frente al modelo en fp16, especialmente en audio con ruido o acentos marcados.
- El repositorio no documenta los idiomas soportados ni evaluaciones de calidad; conviene validar el rendimiento en el caso de uso concreto (letras de canciones) antes de produccion.
- Whisper procesa ventanas de 30 segundos, por lo que audios largos requieren segmentacion y pueden sufrir errores en las fronteras.
- Riesgo de alucinacion en pasajes de silencio o musica instrumental, comportamiento conocido de Whisper.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribucion a OpenAI y a whisper.cpp.
- El modelo esta orientado a un caso de uso especifico (DropID); no hay garantias de mantenimiento ni soporte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/morhimi/dropid-whisper-models
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Herramienta de conversion y cuantizacion: https://github.com/ggml-org/whisper.cpp
