# JasonYANG170/Qwen3-VL-4B-EDA-Symbol-Intel-NPU

## Resumen

Qwen3-VL-4B-EDA-Symbol-Intel-NPU es una exportación en formato OpenVINO optimizada para la NPU integrada de Intel (Intel AI Boost) de un modelo afinado sobre Qwen4-VL-4B-Instruct. El desarrollo corre a cargo del usuario JasonYANG170 y está especializado en una tarea muy concreta de automatización de diseño electrónico (EDA): leer una única imagen de patillaje de chip y devolver, por número de pin, la lista de nombres de pin. El pipeline declarado es image-text-to-text y el idioma soportado es únicamente chino (zh).

El modelo es relevante porque ejemplifica dos tendencias actuales: la especialización de modelos visión-lenguaje de ~4.000 millones de parámetros en tareas industriales verticales (PCB, símbolos esquemáticos) y su despliegue en aceleradores locales de bajo consumo en vez de GPU dedicadas. Al estar exportado a OpenVINO con pesos INT4 y ejecutarse sobre Intel AI Boost, permite inferencia local en un portátil o mini-PC con Core Ultra sin necesidad de tarjeta gráfica.

La ficha se basa únicamente en la información pública disponible en Hugging Face; muchos datos de entrenamiento, benchmarks y licencia no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje multimodal (base Qwen3-VL-4B-Instruct, tipo qwen3_vl) |
| Parametros totales | ~4.000 millones (4B, según nomenclatura del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (pesos comprimidos que se expanden en caché local); soporte nativo OpenVINO |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible en la cabecera del repo; se referencia una licencia base en `./LICENSE-Qwen` |
| Formato de pesos | OpenVINO (XML + BIN), con script Python `run_npu.py` para ejecución |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct: un codificador visual seguido de un proyector multimodal y un modelo de lenguaje autorregresivo. Sobre esa base, el autor ha aplicado un ajuste fino específico para la tarea "symbol" (lectura de esquemas de patillaje), dando lugar a la variante intermedia `JasonYANG170/Qwen3-VL-4B-EDA-Symbol`, que a su vez se ha convertido a OpenVINO y cuantizado a INT4 para su ejecución en la NPU de Intel.

El reparto de cómputo en tiempo de ejecución es híbrido: el codificador visual, las proyecciones lineales de las capas del modelo de lenguaje y la proyección de salida se ejecutan en la NPU (Intel AI Boost), mientras que la CPU se encarga de la tokenización, el preprocesado de imagen, la búsqueda en tablas de embeddings, la normalización, la codificación posicional rotatoria (RoPE), la atención, las funciones de activación y la gestión de caché. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste.

## Capacidades

- Generación de texto condicionada a una única imagen (pipeline image-text-to-text).
- Tarea especializada: leer una imagen de patillaje de chip con pines numerados y devolver la lista de nombres de pin correspondientes, en orden.
- Tarea "symbol" seleccionable mediante el argumento `--task` de `run_npu.py`; el script permite listar las tareas disponibles con `--list-tasks`.
- Inferencia sobre una sola imagen por ejecución (single-image inference explícita en la model card).
- Modo conversacional según la etiqueta del repo, aunque el uso documentado es de predicción directa no interactiva.
- Capacidades multilingües limitadas al chino.
- Salida es una predicción única sin validación geométrica ni exportación a CAD: cada resultado debe revisarse manualmente contra la imagen original.

## Casos de uso

- Extracción automática de nombres de pines desde capturas o dibujos de símbolos de esquemático: el modelo genera una lista indexada de nombres de pin que un ingeniero puede revisar y pegar en su biblioteca de componentes.
- Población semiautomática de bibliotecas de componentes en EDA (KiCad, Altium, Eagle): como paso previo al etiquetado final, el modelo propone nombres de pin a partir de la imagen, ahorrando tecleo manual en chips con decenas de pines.
- Digitalización de documentación antigua en PDF o escaneos de patillaje: dado que el modelo acepta una única imagen, se puede recortar la figura del pinout y obtener una lista textual reutilizable.
- Control de calidad en pipelines de fabricación de PCB: comparar la lista generada por el modelo con la lista de referencia de la librería para detectar discrepancias de nomenclatura.
- Asistente de documentación técnica offline en portátiles con Intel Core Ultra: al ejecutarse en NPU sin GPU, permite generar borradores de pinout en campo o en entornos con requisitos de confidencialidad de esquemáticos.
- Prototipado de pipelines EDA con OpenVINO: sirve como ejemplo reproducible para integrar modelos visión-lenguaje de 4B en flujos de automatización de ingeniería electrónica sobre hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (exactitud por pin, exactitud por nombre, etc.), ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: el repositorio pesa 3,5 GB; la model card recomienda reservar 15 GB de caché local para la expansión de pesos INT4 y la compilación inicial del codificador visual y del proyector.
- GPU recomendadas: no se documentan GPU; el objetivo de diseño es la NPU integrada Intel AI Boost.
- Acelerador de referencia probado: Intel Core Ultra 9 275HX con Intel AI Boost 3720, driver 32.0.100.3104 y OpenVINO 2026.5.1.
- Compatibilidad consumer: pensado para portátiles y equipos con Intel Core Ultra y NPU AI Boost; el script `run_npu.py` aborta si no detecta NPU.
- Opciones de despliegue: exclusivamente OpenVINO con el script incluido (`run_npu.py`); no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-EDA-Symbol-Intel-NPU (este) | ~4B | no disponible | OpenVINO INT4 | no disponible en repo | Hugging Face, solo NPU Intel |
| JasonYANG170/Qwen3-VL-4B-EDA-Symbol | ~4B | no disponible | transformers (presumible) | no disponible | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible en esta ficha | transformers | licencia Qwen (referenciada) | Hugging Face |

No se conocen modelos comparables específicos de lectura de patillaje EDA en la información disponible.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la salida es una predicción única sin validación geométrica ni exportación a CAD; conviene revisar manualmente contra la imagen original.
- El modelo solo soporta entrada de una imagen por ejecución.
- Idioma de entrenamiento limitado al chino; el uso con instrucciones en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo de 4B con salida textual libre, puede inventar nombres de pin plausibles cuando la imagen es borrosa o ambigua.
- Licencia no declarada en la cabecera del repo: para uso comercial es imprescindible revisar `./LICENSE-Qwen` y confirmar con el autor las restricciones del ajuste fino.
- Despliegue encorsetado a OpenVINO e Intel AI Boost; no hay rutas documentadas para GPU NVIDIA, AMD ni CPU exclusiva.
- El tamaño de caché recomendado (15 GB) es alto para el tamaño nominal del modelo y debe contemplarse en discos con poco espacio.
- Requiere Python 3.13 y la dependencia `requirements.txt`; no se ha validado en entornos distintos al descrito.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Symbol-Intel-NPU
- Modelo de tarea original: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Symbol/tree/87f1bcc4802a3e01f13c26ff4b6b0ecfdd230192
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
