# JasonYANG170/Qwen3-VL-4B-EDA-Footprint-RKNN-RKLLM

## Resumen

Qwen3-VL-4B-EDA-Footprint-RKNN-RKLLM es una exportación para placas Rockchip del modelo Qwen3-VL-4B-EDA-Footprint, un ajuste fino del Qwen3-VL-4B-Instruct de Alibaba orientado a la extracción de parámetros de footprints de PCB a partir de imágenes de pad pattern recomendado. Lo publica el usuario JasonYANG170 y su tarea concreta es leer el número de pads, el pitch, la distancia entre filas, el ancho y el largo de cada pad en una imagen de entrada, en modo de lectura directa o medida/escalada.

El artefacto no es un checkpoint genérico en safetensors: se distribuye en formato RKNN para la parte visual (448 × 448) y RKLLM para la parte de lenguaje, empaquetado por separado para RK3588 (W8A8, 3 núcleos, 5.69 GB) y RK3576 (W4A16 G128, 2 núcleos, 3.82 GB), con un script `run_rk.py` que orquesta la inferencia en Linux ARM64. El repositorio ocupa 9.5 GB e incluye los dos conjuntos de pesos, la librería de puente precompilada y las configuraciones de tarea.

Su relevancia es práctica: demuestra el despliegue de un VLM de 4B parámetros completamente en NPU de placas de bajo coste (RK3588/RK3576), sin GPU, para una tarea industrial muy acotada. Cabe destacar que el autor indica explícitamente que la inferencia de extremo a extremo no se ha probado en placa real, solo en el simulador de host para el componente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal (encoder de visión + LLM) base Qwen3-VL-4B-Instruct; exportado a RKNN (visión) + RKLLM (lenguaje) |
| Parametros totales | 4B (base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RK3588: W8A8 (3 núcleos); RK3576: W4A16 G128 (2 núcleos) |
| Idiomas soportados | zh |
| Licencia | no disponible en la model card; incluye fichero LICENSE-Qwen heredado del modelo base |
| Formato de pesos | RKNN (`vision.rknn`) y RKLLM (`model.rkllm`), librería `rkllm` |
| Entrada visual | 448 × 448 píxeles |
| Plataformas | RK3588, RK3576 (Linux ARM64, RKNPU) |
| Tamaño del repositorio | 9.5 GB (5.69 GB RK3588 + 3.82 GB RK3576) |
| Tarea | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct y pasa por un ajuste fino específico de dominio publicado como JasonYANG170/Qwen3-VL-4B-EDA-Footprint, orientado a lectura de dibujos de footprint de PCB (pad pattern). Sobre ese checkpoint se realiza la conversión y cuantización a los formatos de Rockchip: la torre de visión se convierte con RKNN-Toolkit2 2.3.2 (verificada en simulador de host con la salida principal y las tres salidas DeepStack) y el modelo de lenguaje se cuantiza y exporta con RKLLM-Toolkit 2.0.0 por chip.

No hay información en la model card sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de arquitectura más allá de las propias del Qwen3-VL base. La configuración de inferencia expone cuatro modos de tarea: `direct` (lectura directa en un solo paso, modo por defecto), `measured` (lee las cotas de dimensión anotadas), y `scaled` / `scaled_measured` (reescalado previo de la imagen). El script calcula primero las características de imagen y después carga el modelo de lenguaje, lo que condiciona el pico de memoria.

## Capacidades

- Generación de texto y comprensión de imagen a texto (image-text-to-text) sobre diagramas técnicos de PCB.
- Extracción estructurada de parámetros de footprint: número de pads, pitch, distancia entre filas, ancho y largo del pad.
- Modos de lectura específicos: `direct`, `measured` (cotas), `scaled` y `scaled_measured`, seleccionables con `--task`.
- Soporte de entrada de imagen en 448 × 448.
- Capacidades heredadas del Qwen3-VL-4B-Instruct en conversación multimodal e idioma chino.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no documentado en la model card de esta exportación; provendría de la base, pero no se certifica aquí.
- Idiomas: únicamente chino declarado.

## Casos de uso

- **Catalogación automática de footprints:** dado un pad pattern de librería, extraer número de pads, pitch y dimensiones para poblar una base de datos de componentes o footprints en formato CAD; la tarea está acotada y el modelo emite una lectura que el ingeniero revisa contra el original.
- **Verificación de librerías de footprint:** procesar por lotes las imágenes de footprints de una librería existente y contrastar los parámetros extraídos con los metadatos declarados, señalando discrepancias entre el dibujo y el fichero.
- **Integración en placas industriales sin GPU:** desplegar la extracción de parámetros en un RK3588 o RK3576 dentro de una máquina de inspección o en el borde (edge), usando el modelo cuantizado W8A8 o W4A16 sin depender de GPU ni de conectividad.
- **Asistencia a revisión de DFM:** a partir de la imagen del footprint recomendado del fabricante, obtener las cotas clave para comprobar que el pad coincide con las reglas de fabricación de la PCB.
- **Digitalización de documentación heredada:** convertir páginas de datasheets que contienen pad patterns en tablas de parámetros consultables, usando los modos `scaled`/`scaled_measured` cuando la imagen no está a la resolución esperada.
- **Pipeline de preprocesado en fabricación electrónica:** alimentar el resultado del modelo como borrador en una herramienta interna de estimación de área y pasillo del componente, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta verificación del encoder visual en el simulador de host (salida principal y tres salidas DeepStack), exportación del LLM con RKLLM-Toolkit 2.0.0 para cada chip y comprobación de ficheros y carga de librería mediante `--check`; la inferencia de extremo a extremo en NPU no está verificada en placa.

## Requisitos de hardware

- **Almacenamiento:** 3.82 GB (solo RK3576), 5.69 GB (solo RK3588) o 9.5 GB (repositorio completo).
- **Plataformas soportadas:** Rockchip RK3588 (W8A8, 3 núcleos) y RK3576 (W4A16 G128, 2 núcleos), Linux ARM64 con driver RKNPU activo.
- **Memoria adicional:** el autor indica que hay que reservar memoria extra para el sistema, las librerías de ejecución y la caché de contexto, además de los pesos; no se da cifra concreta de RAM/VRAM.
- **Dependencias de sistema:** Python 3, Pillow, libgomp1, libstdc++6; glibc ≥ 2.29 y GLIBCXX_3.4.26.
- **Runtime:** `--fetch-runtime` descarga y verifica dos librerías ARM64 desde el repositorio `airockchip/rknn-llm`; también se pueden copiar manualmente.
- **Despliegue:** no aplica vLLM, llama.cpp, Ollama ni TGI; el único camino documentado es `run_rk.py` con `--platform rk3588` o `--platform rk3576`.
- **GPU consumer o profesional:** el artefacto está pensado para NPU Rockchip, no para GPU; para el modelo base Qwen3-VL-4B-Instruct en GPU se debería usar el checkpoint original (no es objeto de esta ficha).
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Qwen3-VL-4B-EDA-Footprint-RKNN-RKLLM | 4B | no disponible | W8A8 / W4A16 G128; RKNN + RKLLM | no disponible (hereda LICENSE-Qwen) | RK3588 / RK3576 (NPU) |
| JasonYANG170/Qwen3-VL-4B-EDA-Footprint | 4B | no disponible | safetensors (base) | no disponible | GPU / host general |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | formato original Qwen | licencia Qwen | GPU / host general |

No hay modelos comparables adicionales documentados en la información proporcionada; las alternativas listadas son los dos checkpoints de los que este artefacto deriva.

## Limitaciones y advertencias

- La inferencia de extremo a extremo no se ha probado en una placa RK3588/RK3576 real, solo en el simulador de host para el encoder visual y mediante `--check` para la carga de ficheros y librerías.
- La salida es una predicción única; el autor recomienda revisar el resultado contra la imagen original antes de usarlo en producción.
- Idioma declarado solo chino; la calidad en otros idiomas no está documentada.
- Licencia no indicada en la model card; incluye un `LICENSE-Qwen` heredado, por lo que las condiciones de uso comercial dependen de la licencia del modelo base y no están confirmadas para este artefacto.
- Memoria no cuantificada: el requisito real de RAM en placa (más allá de los pesos) no está medido.
- Requisitos de sistema estrictos en la librería puente (glibc ≥ 2.29, GLIBCXX_3.4.26) que excluyen distribuciones ARM64 antiguas.
- Riesgo de alucinación en la lectura de dimensiones, especialmente en imágenes de baja calidad, rotadas o con cotas solapadas; los modos `measured` y `scaled_measured` dependen de que las anotaciones sean legibles.
- No hay benchmarks públicos para contrastar la precisión en extracción de parámetros de footprint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint-RKNN-RKLLM
- Modelo base del ajuste fino: https://huggingface.co/JasonYANG170/Qwen3-VL-4B-EDA-Footprint/tree/c752ae2edc3583d61689ba6872f4031d13bdcc72
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Repositorio de runtime Rockchip rknn-llm: https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
- Fichero de licencia incluido en el repositorio: `./LICENSE-Qwen` (relativo al repo del modelo)
