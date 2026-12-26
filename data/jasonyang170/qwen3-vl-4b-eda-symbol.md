# JasonYANG170/Qwen3-VL-4B-EDA-Symbol

## Resumen

Qwen3-VL-4B-EDA-Symbol es un adaptador LoRA sobre el modelo de visión-lenguaje Qwen3-VL-4B-Instruct, publicado por el usuario JasonYANG170 y orientado a un nicho muy concreto: la lectura de diagramas de patillas (pinout) de hojas de datos y la generación automática de símbolos de esquemático para EasyEDA (嘉立创 EDA) y otros entornos EDA. El modelo recibe una imagen de la sección *Pin Configuration* o *Pin Assignment* de un datasheet y devuelve un array ordenado de nombres de patilla por número de patilla, que una herramienta auxiliar convierte en un borrador de símbolo (symbol.json).

El problema que resuelve es la transcripción manual, propensa a errores, de nombres de patilla y numeración al crear librerías de componentes. En la evaluación del propio autor sobre 37 imágenes de test, el modelo acierta la imagen completa en 34 de 37 casos y 330 de 336 patillas individuales. Se trata de un modelo pequeño (base de 4B, adaptador de 6,55 millones de parámetros entrenables) pensado para ejecutarse en una GPU de consumo, como la RTX 5080 Laptop de 16 GB usada por el autor, y soporta ejecución completamente offline.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (peft) sobre un transformer vision-lenguaje Qwen3-VL-4B-Instruct |
| Parametros totales | Modelo base de 4B (según denominación de Qwen3-VL-4B-Instruct); adaptador con 6.553.600 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Inferencia en BF16; entrenamiento con NF4 (doble cuantización) y cálculo en BF16 |
| Idiomas soportados | Chino (zh) declarado; el contenido de salida es mayoritariamente nombres de patilla en inglés técnico |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato de PEFT); script de inferencia propio (predict.py) |
| Pipeline | image-text-to-text |
| Tamaño de repo | 0,0 GB según Hugging Face (adaptador, no pesos completos) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 que actualiza únicamente las proyecciones de atención de las **últimas 20 capas del language model** del LLM base Qwen3-VL-4B-Instruct, manteniendo congelado el encoder de visión. El entrenamiento emplea cuantización NF4 (QLoRA) y cálculo en BF16. La versión V4 se obtiene de forma iterativa: continúa el entrenamiento una ronda desde el adaptador V3, con un total de 214 pasos de actualización.

El dataset de entrenamiento contiene **1.710 imágenes**: 180 diagramas de patillas originales de hojas de datos, 180 imágenes con aumentos de escala y 1.350 imágenes redibujadas a partir de 637 secuencias de patillas obtenidas de CAD. La tarea es estrictamente de extracción estructurada: leer la imagen y devolver una lista ordenada de nombres de patilla por número, con comparación sensible a mayúsculas, signos y marcadores de señal activa-baja (representados con `#` al final, por ejemplo `RESET#`).

## Capacidades

- **Extracción de pinout desde imagen**: convierte una imagen de pin configuration en un array JSON de nombres de patilla ordenados por número.
- **Manipulación de nombres de señal**: conserva mayúsculas, signos positivos y negativos, subíndices concatenados y sufijos de activa-baja con `#`.
- **Salida estructurada para scripting**: genera `readings.json` y `validation.json` que un postprocesado convierte en `symbol.json` para esquemático de EasyEDA.
- **Inferencia offline**: funciona sin conexión una vez descargado el modelo base.
- **Uso complementario**: el autor indica que comparte versión de base con un adaptador hermano `Qwen3-VL-4B-EDA-Footprint` para tareas de footprints.
- **Sin tool calling/agentico documentado**: no se mencionan capacidades de function calling, razonamiento multi-paso ni agentes en la información disponible.
- **Multilingüismo**: limitado a fichas en chino; el idioma declarado es `zh`.

## Casos de uso

- **Creación automática de símbolos para EasyEDA**: a partir de la imagen de *Pin Configuration* de un datasheet, el modelo extrae los nombres de patilla y el plugin genera un borrador `symbol.json` con las patillas colocadas por número. Es el uso principal y para el que fue entrenado.
- **Generación masiva de librerías de componentes**: un script puede iterar sobre cientos de datasheets, obtener pinouts y producir borradores de símbolos para revisión humana, reduciendo el trabajo manual de captura en CAD.
- **Migración de librerías entre entornos EDA**: al obtener la lista de patillas en JSON, esta puede reutilizarse para generar símbolos en otros formatos (KiCad, Altium) mediante conversores propios.
- **Verificación de símbolos existentes**: comparar el pinout extraído de la imagen del fabricante con el símbolo ya existente en la librería y detectar discrepancias antes de fabricación.
- **Procesamiento de hojas de datos de reemplazos**: dada una imagen de pinout de un componente alternativo o equivalente, obtener rápidamente el orden de patillas para revisar compatibilidad de pin-to-pin con el componente original.
- **Integración como paso previo a revisión humana en flujos CI de librerías**: el script no modifica el proyecto actual y deja el resultado en `unverified-candidate/` con un estado `DRAFT_REVIEW_REQUIRED`, lo que permite revisar y aprobar antes de incorporar a la librería.
- **Automatización de OCR de tablas de pinout**: aunque el foco son imágenes de esquema, el modelo recibe también tablas de pin assignment según la documentación del autor.

## Benchmarks y rendimiento

El autor reporta una evaluación con 37 imágenes de test, de las cuales 33 son de desarrollo/entrenamiento previo y 4 son un conjunto ciego nuevo. La métrica de "整图" (imagen completa) exige coincidencia exacta de todos los nombres y su orden; la métrica "逐脚" (por patilla) cuenta patillas con nombre correcto.

| Test set | V3整图 | V4整图 | V3逐脚 | V4逐脚 |
|---|---:|---:|---:|---:|
| 原有 33 张 | 29/33 | 31/33 | 270/280 | 277/280 |
| 新增 4 张盲测 | 3/4 | 3/4 | 50/56 | 53/56 |
| Total | 32/37 | **34/37** | 320/336 | **330/336** |

Los errores del V4 en el conjunto ciego se concentran en marcadores de activa-baja y nombres de reutilización largos: por ejemplo, un `LDAC#` leído como `LDAC`, y nombres de patilla que omiten sufijos `PB5`, `PB3` y `PB4`. No hay benchmarks generales (MMLU, HumanEval, GSM8K) publicados para este adaptador.

## Requisitos de hardware

- **VRAM estimada**: el autor lo ejecuta en BF16 sobre una NVIDIA RTX 5080 Laptop con 16 GB, por lo que ~12-16 GB de VRAM son realistas para el modelo base más el adaptador; no se documenta una cifra oficial.
- **GPU recomendadas**: GPU NVIDIA con soporte BF16; un modelo base de tipo Qwen3-VL-4B-Instruct es también viable en tarjetas de consumo con 12-16 GB (por ejemplo, RTX 4090, RTX 3090 o RTX 5080/4080 con 16 GB). No hay datos de benchmark para GPU de datacenter.
- **Consumer GPU**: sí cabe en GPU de consumo, según el entorno de referencia del autor (Python 3.13, PyTorch 2.8, CUDA 12.8, RTX 5080 Laptop 16 GB).
- **Despliegue**: el repositorio incluye un script de inferencia propio (`predict.py`) más `requirements.txt`; no se documenta despliegue mediante vLLM, llama.cpp, Ollama ni TGI para el adaptador. El uso previsto es inferencia offline con `--base` apuntando a una copia local del modelo base Qwen3-VL-4B-Instruct.
- **Latencia y throughput**: no disponibles; el autor sólo indica que "cada imagen se decodifica una vez".

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables específicos para extracción de pinout EDA. Las comparativas disponibles son con la versión anterior del propio adaptador.

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-EDA-Symbol V4 | 4B base + 6,55M entrenables | no disponible | 34/37整图; 330/336逐脚 | no disponible | Hugging Face |
| Qwen3-VL-4B-EDA-Symbol V3 | 4B base + LoRA | no disponible | 32/37整图; 320/336逐脚 | no disponible | Hugging Face (predecesor) |
| Qwen3-VL-4B-EDA-Footprint | 4B base + LoRA | no disponible | no disponible | no disponible | Referenciado por el autor |
| Qwen3-VL-4B-Instruct (base) | 4B | no disponible en esta ficha | no evaluado por el autor | no disponible en esta ficha | Hugging Face (Qwen) |

## Limitaciones y advertencias

- **Salida no verificada**: el propio flujo del autor marca la salida como borrador (`DRAFT_REVIEW_REQUIRED`). El símbolo generado no asigna tipos eléctricos ni encapsulado; hay que revisarlo manualmente antes de usarlo en producción.
- **Errores conocidos**: se documentan fallos en marcadores de activa-baja (`LDAC#` → `LDAC`) y en sufijos de nombres reutilizados (`PB5`, `PB3`, `PB4` omitidos). Se recomienda comprobar los sufijos, signos y `#`.
- **Sensibilidad al orden de patillas**: la evaluación exige que la secuencia sea exacta; un error de ordenación invalida la imagen completa. Hay que validar numéricamente el array (longitud y orden) antes de generar el símbolo.
- **Dependencia del formato de imagen**: la entrada debe ser la sección *Pin Configuration*/*Pin Assignment* con脚号, nombres completos, signos y barras de negación legibles; si hay varios encapsulados en la misma página, hay que elegir la imagen correcta.
- **Idioma y dominio**: sólo se declara `zh`; no se ha evaluado su comportamiento en datasheets en inglés u otros idiomas, aunque los nombres de patilla suelen ser técnicos.
- **Licencia no disponible**: no se ha publicado licencia ni del adaptador ni de los términos de uso del modelo base en la información consultada; su uso comercial queda sujeto a verificar la licencia de Qwen3-VL-4B-Instruct y del propio adaptador.
- **Sin métricas de robustez**: no hay tasas de alucinación, ni de funcionamiento fuera de distribución, ni comparativas de latencia.
- **Repositorio vacío o incompleto**: el tamaño del repo en Hugging Face es 0,0 GB y la descarga cuenta 0, por lo que la disponibilidad práctica de los archivos no está verificada.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Symbol
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Repositorio con `predict.py`, `example/symbol.png`, `example/symbol.json` y `requirements.txt` referenciados en la model card (ubicados en el repositorio de Hugging Face del adaptador).
- Adaptador hermano: `Qwen3-VL-4B-EDA-Footprint` (mencionado por el autor, sin enlace directo en la información disponible).
