# mlboydaisuke/Caramel-2-LiteRT

## Resumen

Caramel-2 LiteRT es una conversion a LiteRT (`.tflite`) del modelo de sintesis de voz Caramel-2, desarrollado por Cloudy (naklecha) y distribuido en este repositorio por el usuario mlboydaisuke. Se trata de un modelo de text-to-speech de 1,1 mil millones de parametros que, a partir de texto en ingles y una de dos voces fijas (una femenina y otra masculina), genera audio WAV a 48 kHz. La conversion consta de nueve grafos `.tflite` con pesos en float32, empaquetados en un repositorio de 4,4 GB.

Su relevancia radica en que permite ejecutar la sintesis completamente offline sobre CPU, sin GPU ni delegados externos, mediante la libreria `ai-edge-litert` de Google. El autor reporta ejecuciones funcionales en Linux x86-64 y en un smartphone Galaxy S26 con Snapdragon SM8850, lo que lo convierte en una opcion interesante para despliegues en dispositivo. No obstante, la ventana de contexto compartida entre texto y audio es muy reducida (512 posiciones), limitando cada sintesis a frases cortas de aproximadamente 63-67 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: naklecha/caramel-2, destilado de VoxCPM2) |
| Parametros totales | 1,1B (segun la model card del autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 posiciones compartidas entre texto y audio (maximo ~63 tokens de texto para voz femenina y ~67 para masculina) |
| Tipos de cuantizacion | float32 (pesos en float32 en los nueve grafos `.tflite`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`, nueve grafos) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original Caramel-2. Se sabe que es un modelo text-to-speech de 1,1B parametros desarrollado por Cloudy y que, segun el `NOTICE` del modelo original, fue destilado a partir de VoxCPM2 de OpenBMB. La conversion LiteRT mantiene los pesos en float32 y estructura el modelo en nueve grafos `.tflite`, lo que sugiere una descomposicion modular de las etapas del pipeline de sintesis (codificador de texto, generador acustico, VAE, etc.).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. En cuanto a la inferencia, el autor indica que el modelo original hace cuatro tomas con 16 pasos y selecciona la mejor segun su propia puntuacion, pero la version LiteRT realiza una unica toma con 4 pasos, lo que reduce la calidad potencialmente y explica la advertencia de que no hay mastering y que el audio es de 16 bits. La generacion es determinista dado un `seed` (por defecto 697).

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto plano.
- Generacion de audio WAV a 48 kHz con dos voces fijas: `caramel-2-female` y `caramel-2-male`.
- Control de pausas mediante etiquetas en el texto: `<p:200>`, `<p:500>` y `<p:900>` para pausas cortas, medias y largas (solo se ha probado `<p:500>`).
- Ejecucion offline sobre CPU, sin GPU, una vez descargados los archivos.
- Ejecucion en dispositivo movil (probado con un Galaxy S26 con Snapdragon SM8850).
- Seleccion de semilla (`--seed`) para obtener variaciones de la misma frase.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- **Lectura de articulos y textos en dispositivos sin conexion**: al ejecutarse en CPU y sin red, el modelo permite convertir parrafos en audio en entornos aislados o embebidos. Requiere fragmentar el texto en piezas de hasta 63-67 tokens y sintetizarlas una a una.
- **Avisos y notificaciones por voz en aplicaciones moviles**: la ejecucion verificada en un Galaxy S26 demuestra que es viable integrar la sintesis en el propio telefono para mensajes cortos sin depender de servicios en la nube.
- **Accesibilidad para lectura de contenido breve**: menus, alertas, subtitulos o mensajes de estado pueden convertirse a voz en tiempo de ejecucion, aunque la limitacion de ~60 segundos por llamada obliga a trocear contenidos largos.
- **Pruebas y prototipado de pipelines TTS en entornos LiteRT**: al ser un conjunto de `.tflite` con scripts de referencia, es util para desarrolladores que quieran validar flujos de inferencia LiteRT antes de llevar un TTS a produccion en dispositivo.
- **Generacion de narracion para demos y contenidos internos**: con dos voces fijas y control de pausas simples, se pueden producir locuciones para prototipos, pruebas de producto o material interno etiquetado como generado por IA.
- **Investigacion sobre destilacion y conversion de modelos TTS**: el modelo sirve como ejemplo documentado de como portar un TTS de 1,1B de PyTorch a LiteRT con pesos float32 y ejecutarlo en CPU, con metricas de carga, sintesis y memoria reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta mediciones operativas que no constituyen benchmarks estandar: en un Intel Xeon E5-2620 v2 con 4 hilos LiteRT, una frase de 42 palabras (46 tokens) genero 10,4 segundos de audio; la misma frase de 2,08 segundos con el delegado XNNPACK tardo 28,94 segundos en una ejecucion y entre 49,82 y 78,14 segundos con kernels integrados. Una prueba con `whisper-large-v3-turbo` transcribio correctamente las 42 palabras generadas.

## Requisitos de hardware

- **VRAM estimada**: el modelo no usa GPU por defecto; requiere aproximadamente 4,2 GB de memoria RAM en pico con `--kernels=builtin` en Linux x86-64, y unos 8,2 GB con el delegado XNNPACK (`--kernels=default`).
- **GPU recomendadas**: no aplica; el autor indica que funciona en CPU. No se han documentado aceleraciones por GPU.
- **Consumer GPU**: no es necesario; cabe en equipos de escritorio con al menos 8 GB de RAM (4,2 GB en modo integrado). Tambien probado en movil Galaxy S26 (Snapdragon SM8850).
- **Opciones de despliegue**: `ai-edge-litert` 2.4.1 con Python 3.12, con o sin degenerado XNNPACK; los scripts incluidos son `time_host.py` y `caramel_litert.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: en Xeon E5-2620 v2 con 4 hilos, ~29 segundos con XNNPACK para 2,08 segundos de audio (RTF ~14) y entre 49,8 y 78,1 segundos con kernels integrados (RTF ~24-38). No hay datos de latencia en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Caramel-2 LiteRT | 1,1B | 512 posiciones (~61-65 s de audio maximo) | en | Apache 2.0 | TFLite / CPU offline |
| naklecha/caramel-2 (original) | 1,1B | no disponible | en | no indicada en la informacion | no disponible (referencia PyTorch) |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite una comparativa cuantitativa con cifras de benchmarks ni con otros modelos TTS de tamano equivalente. Las unicas alternativas identificadas son el modelo original Caramel-2 y la fuente de destilacion, VoxCPM2.

## Limitaciones y advertencias

- **Contexto muy limitado**: texto y audio comparten 512 posiciones; el texto maximo es de ~63 tokens (voz femenina) o ~67 (masculina), incluyendo los tokens anadidos por el script y las etiquetas de pausa. Textos mas largos provocan `ValueError: prompt too long for the 512-position cache`.
- **Una sola toma con 4 pasos**: frente a las cuatro tomas con 16 pasos del original, lo que puede degradar la calidad respecto al modelo de referencia.
- **Sin mastering y audio de 16 bits**: el autor advierte que no hay postprocesado.
- **Dos voces fijas** y solo en ingles; no soporta clonacion de voz ni otros idiomas.
- **Corte silencioso**: si el modelo no termina la locucion, el script trunca el audio sin aviso ni error.
- **Riesgo de uso indebido**: la model card solicita etiquetar el audio como generado por IA y recuerda que VoxCPM2 prohibe estrictamente el uso para suplantacion, fraude o desinformacion.
- **Licencia Apache 2.0**: permite uso comercial, pero con la obligacion de atribucion y con las advertencias etiquetadas del autor.
- **Memoria elevada con XNNPACK**: el delegado duplica el uso de memoria (hasta ~8,2 GB), lo que puede ser un impedimento en dispositivos con poca RAM.
- **No es una aplicacion**: es un conjunto de archivos y scripts, sin interfaz de usuario ni garantia de soporte; 0 descargas y 0 likes en el momento de la redaccion.

## Enlaces

- Repositorio LiteRT: https://huggingface.co/mlboydaisuke/Caramel-2-LiteRT
- Modelo base Caramel-2: https://huggingface.co/naklecha/caramel-2
- VoxCPM2 (fuente de la destilacion): https://huggingface.co/openbmb/VoxCPM2
- Sitio de Cloudy: https://cloudy.so
