# drjoshcsimmons/Training-Day-Car-Clip-Byte-Recall

## Resumen

Training-Day-Car-Clip-Byte-Recall es una prueba de concepto de memorización de datos publicada por drjoshcsimmons en Hugging Face. No es un modelo de lenguaje ni un modelo generativo convencional: son dos checkpoints de PyTorch entrenados desde pesos aleatorios para reproducir bit a bit un clip de vídeo de 11 segundos (7.213.147 bytes de MP4 H.264/AAC, 1.920x816) de la película *Training Day* (2001).

La relevancia es conceptual: demuestra que una red neuronal puede almacenar los bytes crudos de un fichero arbitrario en sus pesos y recuperarlos exactamente en CPU en un proceso limpio, sin el fichero original, validando el SHA-256 antes de escribir. El coste de almacenamiento es de 604.197.690 bytes de pesos, un 83,8x el tamaño del fichero fuente, con un entrenamiento de unos 7 segundos en una RTX 5090.

El proyecto se enmarca en la línea de investigación sobre memorización en modelos neuronales y sirve como ejemplo reproducible de "byte-recall" mediante características de Fourier y puntuaciones por bit. No dispone de pipeline, idiomas, plantilla de chat ni capacidades de razonamiento o generación de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red paralela de byte-recall: 512 características de Fourier, capa tanh de 24.576 unidades y 2.048 puntuaciones por bit |
| Parametros totales | 151.048.192 (dos checkpoints de 75.524.096) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; las indicaciones ("prompts") son bloques de 256 bytes etiquetados de `chunk 00001:` a `chunk 16384:` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (script; el clip pertenece a sus titulares) |
| Formato de pesos | Checkpoints de PyTorch (`000000.pt`, `000001.pt`), tensores fp32 aprendidos; 302.098.845 bytes por fichero |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal paralela de recuperación de bytes ("parallel byte-recall net"): 512 características de Fourier, una capa tanh de 24.576 unidades y 2.048 puntuaciones de bit. Los parámetros se dividen en dos checkpoints independientes: `000000.pt` cubre los bytes 0 a 4.194.303 y `000001.pt` cubre los bytes 4.194.304 a 7.213.146, recortados a la longitud indicada en `manifest.json`.

El entrenamiento se realizó desde pesos aleatorios en aproximadamente 7 segundos en una única RTX 5090, usando el script `file_recall.py` con el modelo `parallel`. No hay modelo base, plantilla de chat ni ajuste con triggers. El tamaño de los pesos escala con el fichero, no con la comprensión: ficheros más grandes se dividen en más checkpoints y una recodificación del clip más pequeña reduce el número de pesos. La recuperación se ejecuta en CPU y comprueba el SHA-256 antes de escribir.

## Capacidades

- Reproducción byte-exacta del clip MP4 fuente desde los checkpoints, sin acceso al fichero original.
- Recuperación en CPU en un proceso limpio, con validación de longitud y SHA-256 antes de escribir.
- Almacenamiento de datos crudos en pesos neuronales fp32 (memorización, no cifrado).
- Particularmente indicado para experimentos de memorización y pruebas de reproducibilidad.
- No soporta generación de texto, razonamiento, código, matemáticas, visión (en el sentido de interpretar el vídeo), tool calling, agentes ni multi-step reasoning.
- No dispone de capacidades multilingües ni de etiquetas think; no hay plantilla de chat.
- Las indicaciones son bloques de 256 bytes con formato `chunk NNNNN:`.

## Casos de uso

- **Reproducción de un fichero a partir de sus pesos**: recuperar el clip original ejecutando `scripts/file_recall.py recover` en CPU y verificar el SHA-256 esperado (`2d86cba3...05dd9`); útil para estudiar memorización en redes neuronales.
- **Investigación sobre memorización en aprendizaje profundo**: analizar cómo una red puede almacenar payloads arbitrarios y escalar el tamaño de los pesos con el del fichero (83,8x de sobrecoste).
- **Prueba de concepto de codificación neuronal de datos**: evaluar el uso de características de Fourier y puntuaciones por bit para almacenar información binaria.
- **Validación de integridad en pipelines de recuperación**: comprobar que una reconstrucción es exacta mediante SHA-256 antes de escribir a disco, aplicable a tests de reproducibilidad.
- **Docencia en seguridad y memorización de modelos**: ilustrar que los checkpoints pueden contener copias literales de datos sensibles y que no equivalen a cifrado.
- **Referencia reproducible de entrenamiento rápido**: reproducir el flujo completo `plan`, `train` y `recover` con el CLI `bake` para comparar configuraciones y tamaños de payload.
- **Demostración de escalado por división en checkpoints**: verificar cómo ficheros mayores se reparten en más checkpoints independientes y cómo reducir el reencodeo disminuye el número de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Entrenamiento**: una única RTX 5090, unos 7 segundos desde pesos aleatorios.
- **Inferencia/recuperación**: CPU, sin GPU necesaria; recuperación byte-exacta en un proceso limpio.
- **Almacenamiento**: 604.197.690 bytes en dos ficheros de 302.098.845 bytes (0,6 GB de repositorio).
- **GPU recomendadas para entrenamiento**: RTX 5090 (única referencia reportada); no disponible para otros modelos.
- **Cabe en GPU de consumo**: sí para la recuperación (en CPU no requiere GPU); el entrenamiento se documenta en RTX 5090.
- **Despliegue**: ejecución directa con Python 3.11+ y PyTorch mediante `scripts/file_recall.py` o el CLI `bake`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible (solo se indica que el entrenamiento tarda unos 7 segundos en RTX 5090 y que la recuperación se hace en CPU).

## Comparativa con modelos similares

No disponible. No se describen en la información proporcionada otros modelos o experimentos comparables de memorización por byte-recall.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni generativo: no tiene comprensión semántica, razonamiento ni capacidades de texto. Su tamaño escala con el payload, no con el conocimiento.
- Riesgo de alucinación no aplica en el sentido habitual, pero los checkpoints no generalizan: solo reproducen exactamente el fichero entrenado.
- Los checkpoints no equivalen a cifrado: cualquiera con los pesos y el script puede reconstruir el clip. La memorización es deliberada.
- Los hashes de los checkpoints no coinciden con el del clip y no hay copia literal del MP4 dentro, pero el contenido es recuperable.
- Restricciones de licencia: los scripts son MIT (`LICENSE`), pero el clip pertenece a sus titulares; el autor lo destina a uso de investigación y demo.
- No hay plantilla de chat, pipeline, idiomas declarados, cuantización ni etiquetas think soportadas; el uso fuera del flujo `plan`/`train`/`recover` no está documentado.
- Para ficheros mayores se dividen más checkpoints; requiere gestionar `manifest.json` y usar un nombre `--out` nuevo en reejecuciones.
- Requiere Python 3.11+ y PyTorch; la recuperación valida longitud y SHA-256 antes de escribir.

## Enlaces

- Hugging Face: https://huggingface.co/drjoshcsimmons/Training-Day-Car-Clip-Byte-Recall
- CLI `bake` (GitHub): https://github.com/jcpsimmons/bake
- Repositorio de pesos: https://huggingface.co/drjoshcsimmons/Training-Day-Car-Clip-Byte-Recall/tree/main
