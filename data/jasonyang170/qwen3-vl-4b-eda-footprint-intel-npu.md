# JasonYANG170/Qwen3-VL-4B-EDA-Footprint-Intel-NPU

## Resumen

Qwen3-VL-4B-EDA-Footprint-Intel-NPU es un modelo multimodal de tipo image-text-to-text derivado de Qwen3-VL-4B-Instruct, publicado por el usuario JasonYANG170. Su especialidad es la lectura automatizada de dibujos de huella recomendada de soldadura (footprint) en placas de circuito impreso: a partir de una imagen extrae el número de pads, el paso (pitch), la separación entre filas, la anchura y la longitud.

Está empaquetado específicamente para ejecutarse en la NPU Intel AI Boost mediante OpenVINO, con un script de inferencia en Python 3.13 y pesos en formato INT4 que se expanden a una caché local de aproximadamente 15 GB. El repositorio combina el modelo base de 4.000 millones de parámetros con adaptadores de tarea entrenados sobre un modelo intermedio (Qwen3-VL-4B-EDA-Footprint).

Resulta relevante para desarrolladores de herramientas EDA/DFM en PC Windows con procesadores Intel Core Ultra, ya que permite validar footprints sin subir diseños propietarios a servicios en la nube, si bien el alcance se limita a una predicción única sin validación geométrica ni exportación a CAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Qwen3-VL-4B-Instruct |
| Parametros totales | 4.000 millones (Qwen3-VL-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compresión del repositorio; pesos expandidos a caché local) |
| Idiomas soportados | chino (zh) |
| Licencia | No disponible en la ficha; se referencia `LICENSE-Qwen` del modelo base |
| Formato de pesos | XML, BIN y scripts Python para OpenVINO (no se listan safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste (fine-tune) en dos etapas sobre Qwen3-VL-4B-Instruct. El model card indica que el modelo base del derivado es el checkpoint `Qwen3-VL-4B-EDA-Footprint`, del que este repositorio hereda los adaptadores de tarea para tareas de huella en PCB. La arquitectura mantiene el esquema de Qwen3-VL: un codificador visual y un decodificador de lenguaje con proyección de imágenes a tokens de texto.

La distribución para Intel NPU divide la ejecución: el codificador visual, las proyecciones lineales de cada capa del modelo de lenguaje y la proyección de salida corren en la NPU; el preprocesado de imagen, la tokenización, la búsqueda de embeddings, la normalización, el RoPE, la atención, las activaciones y la gestión de caché se ejecutan en CPU. El script `run_npu.py` comprueba el dispositivo real y falla si no detecta NPU. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Lectura de dibujos de huella recomendada de soldadura: número de pads, paso, separación entre filas, anchura y longitud.
- Cuatro modos de tarea: `direct` (lectura única por defecto), `measured` (lee anotaciones de dimensión), `scaled` y `scaled_measured` (reescalado previo de la imagen).
- Entrada de imagen única (single-image inference).
- Salida de texto en chino con la predicción de medida.
- Ejecución local en NPU Intel AI Boost con OpenVINO.
- No se documentan tool calling, function calling, capacidades de agente ni razonamiento multi-paso.

## Casos de uso

- Validación de footprints en bibliotecas de componentes: dada la imagen de la huella recomendada de un datasheet, extraer paso y dimensiones para compararlos con el componente real antes de liberar la librería.
- Auditoría de librerías existentes en un entorno corporativo: procesar en local, sin subir diseños a la nube, las imágenes escaneadas de huellas en diseños de placas.
- Detección de discrepancias DFM: usar el modo `measured` para leer cotas anotadas y comprobar la coherencia entre la geometría dibujada y las etiquetas.
- Procesamiento de draws con baja resolución o escalado: los modos `scaled` y `scaled_measured` permiten reescalar antes de leer, útil para PDFs exportados a baja densidad.
- Asistencia en la creación de tablas de BOM y footprints: extraer parámetros numéricos como primer paso de una carga manual en la biblioteca de la herramienta EDA.
- Prototipado en estaciones Windows con Intel Core Ultra: equipos portátiles con NPU pueden ejecutar la lectura sin GPU dedicada ni conexión externa.
- Revisión preliminar de proveedores: comprobar rápidamente si una huella proporcionada por un fabricante cumple el paso esperado antes de integrarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/espacio: el repositorio pesa 3,5 GB y el model card recomienda reservar 15 GB de caché local para los pesos INT4 expandidos (`%LOCALAPPDATA%/QwenEDA-NPU` por defecto, configurable con `--cache-dir`).
- Procesador: Intel Core Ultra con NPU Intel AI Boost; validado con Core Ultra 9 275HX, Intel AI Boost 3720 y driver 32.0.100.3104.
- Software: Python 3.13, OpenVINO 2026.5.1 (versión validada) y ficheros `requirements.txt` del repositorio.
- GPU: no aplica; el despliegue documentado depende de NPU Intel, no de CUDA.
- Opciones de despliegue: script incluido `run_npu.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-EDA-Footprint-Intel-NPU | 4.000 M | No disponible | Lectura de footprints en NPU Intel | No disponible (referencia `LICENSE-Qwen`) | HF, 0 descargas |
| Qwen3-VL-4B-EDA-Footprint | 4.000 M | No disponible | Mismo dominio, sin empaquetado NPU | No disponible | HF (repositorio del autor) |
| Qwen3-VL-4B-Instruct (base) | 4.000 M | No disponible en la información | Uso multimodal general | `LICENSE-Qwen` | HF oficial |

## Limitaciones y advertencias

- El propio model card advierte de que la salida es una predicción única sin validación geométrica ni exportación a CAD; los resultados deben revisarse contra la imagen original.
- Especialización estrecha: no debe esperarse buen rendimiento en tareas generales de visión o lenguaje fuera de la lectura de huellas recomendadas.
- Idioma declarado únicamente chino; no hay evidencia de funcionamiento fiable en castellano.
- Dependencia estricta de NPU Intel AI Boost: el script falla si no la detecta, por lo que no sirve como despliegue en GPU o ARM.
- Requiere Python 3.13 y una versión concreta de OpenVINO (2026.5.1 en las pruebas), lo que reduce la portabilidad.
- Licencia no declarada en la ficha; la del modelo base es `LICENSE-Qwen` y debe revisarse antes de uso comercial del derivado.
- Riesgo de alucinación en medidas numéricas: al tratarse de predicciones sin comprobación, una cifra errónea puede propagarse a un diseño de PCB.
- Repositorio con 0 descargas y sin documentación de datos de entrenamiento ni de evaluación, lo que dificulta verificar su calidad.

## Enlaces

- Repositorio HF: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint-Intel-NPU
- Modelo base del derivado: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint/tree/c752ae2edc3583d61689ba6872f4031d13bdcc72
- Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Licencia Qwen referenciada: `LICENSE-Qwen` en el repositorio del modelo
