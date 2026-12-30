# JasonYANG170/PCB-Color-Silk-RKNN

## Resumen

PCB-Color-Silk-RKNN es un paquete de inferencia desplegable en NPU de Rockchip que combina tres componentes para generar serigrafías (silkscreen) artísticas sobre placas de circuito impreso: un modelo de regresión de composición en formato RKNN/ONNX que decide dónde colocar la ilustración, un modelo de lenguaje Qwen3-4B exportado con RKLLM para ampliar el prompt en chino, y el pipeline de generación de imagen FLUX.2-klein-4B ejecutado en CPU ARM64. Lo desarrolla JasonYANG170 y está orientado a flujos de diseño en EasyEDA (嘉立创 EDA 专业版): dada una ilustración y la imagen de la cara superior de la placa, el sistema calcula las zonas imprimibles, evita pads, agujeros, componentes y serigrafía existente, y produce un PNG transparente importable en el editor.

La relevancia es práctica: los SoC RK3576 y RK3588 son chips de bajo consumo que no pueden ejecutar un modelo difusor de miles de millones de parámetros, por lo que el autor separa el problema en una etapa de «layout» regresiva (91 coeficientes, ejecutada en NPU) y una etapa generativa pesada (FLUX, en CPU). El repositorio incluye binarios ARM64, dependencias offline y pesos en varios formatos, de modo que el flujo se puede probar sin compilar ni instalar con pip.

A fecha de la ficha el modelo no ha sido validado sobre hardware físico: las comprobaciones se han hecho con el simulador de RKNN-Toolkit2 2.3.2, con un error absoluto máximo inferior a 0,00082 en la predicción de los coeficientes de composición frente a una referencia NumPy.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: regresión de layout (ONNX/RKNN, 91 coeficientes), LLM Qwen3-4B exportado con RKLLM y modelo de difusión FLUX.2-klein-4B para texto a imagen |
| Parametros totales | 3.875.544.576 (~3,88 B) según metadatos del Hub; el LLM auxiliar Qwen3-4B y el modelo de layout van empaquetados aparte |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | RKNN FP16 (layout); RKLLM W4A16 G128 (Qwen3-4B en RK3576) y W8A8 (Qwen3-4B en RK3588); GGUF y ONNX citados en las etiquetas del repositorio |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | RKNN (rk3576/layout.rknn, rk3588/layout.rknn), ONNX (layout.onnx), RKLLM (model.rkllm), ONNX/GGUF listados en etiquetas, FLUX completo incluido en el repo |

## Arquitectura y entrenamiento

El sistema no es un transformer monolítico sino una cadena de tres bloques. El bloque de composición es un regresor entrenado y exportado primero a ONNX (`models/layout.onnx`) y compilado a RKNN FP16 para dos objetivos: RK3576 y RK3588. Produce 91 coeficientes que definen la transformación y el encuadre de la ilustración asociándose a la geometría de la placa. La extracción de características, el recorte de la imagen y la comprobación de espaciados se ejecutan en CPU, según la documentación del autor.

El segundo bloque es un Qwen3-4B en formato RKLLM exportado con RKLLM-Toolkit 2.0.0, con dos cuantizaciones distintas: W4A16 con grupo de 128 y 2 núcleos NPU para RK3576 (2,93 GB) y W8A8 con 3 núcleos NPU para RK3588 (4,82 GB). Se usa para expandir el prompt en chino antes de la generación y se descarga de memoria antes de invocar el difusor. El bloque generativo es FLUX.2-klein-4B, cuyos pesos completos se distribuyen en el repositorio; la codificación de texto, el muestreo y la decodificación corren en CPU ARM64. La model card no documenta volúmenes de tokens, composición del dataset ni etapas de RLHF o DPO. Sí incluye archivos de validación (`models/rockchip/validation.json`, `docs/device_metrics.json`) y un `release-manifest.json` con tamaños y hash SHA-256 de los ficheros.

## Capacidades

- Generación imagen a imagen (pipeline `image-to-image`): recibe una ilustración y una vista superior de la PCB y devuelve un PNG transparente listo para importar en EasyEDA Professional.
- Cálculo de zonas imprimibles: evita pads, taladros, ranuras, componentes y serigrafía ya presente sobre la placa.
- Encuadre por contorno de placa a partir de un fichero JSON convertido desde Gerber.
- Expansión de prompts en chino mediante un LLM en NPU (Qwen3-4B por defecto; compatibles Qwen3.5-4B y Qwen3.5-9B en formato RKLLM).
- Ejecución totalmente offline en placa tras descargar el repositorio, sin compilación ni instalación con pip.
- Selección automática de chip según el árbol de dispositivos, con opción manual (`--layout-device rk3576` o `rk3588`).
- Generación texto a imagen pura (`start.sh --expand` o `--prompt`) y ejecución en CPU ARM64 con los binarios incluidos.
- Diálogo textual simple con el LLM en placa (`rk_chat.py`).
- Soporte de tool calling, razonamiento multi-paso, visión, audio y capacidades agénticas: no disponible.

## Casos de uso

- Decoración de placas en EasyEDA: el usuario aporta una ilustración y la vista superior de la PCB, y el sistema devuelve `import.png` con márgenes transparentes, que se coloca en la capa de serigrafía superior (el ejemplo del repo se posiciona a 44 × 22 mm). Es adecuado porque el regresor de layout ya ha excluido las zonas con pads, taladros y serigrafía previa.
- Fichas de evaluación y prototipado con RK3576 o RK3588: permite probar el flujo completo de tres etapas en un entorno de bajo consumo sin depender de la nube ni de una GPU.
- Fabricación de lotes pequeños personalizados: se genera una serigrafía distinta por lote a partir de un prompt en chino expandido por Qwen3-4B, sin tener que rehacer el diseño mecánico de la placa.
- Automatización de documentación de placa: combinando la conversión Gerber → JSON con el pipeline se puede producir la vista decorada de la placa para manuales, cajas y material de marketing.
- Integración en cadenas de escritorio de diseño electrónico: el fichero JSON de placa y la ilustración pasan a la placa, que devuelve el PNG; el resultado se valida en el editor y se exporta a Gerber para fabricación.
- Exploración de variantes visuales con LLM en NPU: el flag `--expand` amplía un prompt corto («云海日出，金色光线») en una descripción detallada antes de generar, útil para iterar estilos sin salir de la placa.
- Investigación sobre partición modelo/NPU: el repositorio sirve como referencia reproducible de cómo derivar partes de un pipeline generativo pesado a NPU (regresión de layout y LLM cuantizado) manteniendo el difusor en CPU, con métricas de error incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos del autor son de validación interna: en los dos objetivos simulados y cinco conjuntos de entrada, el error absoluto máximo del regresor de layout es inferior a 0,00082, y el PNG generado coincide byte a byte con la referencia NumPy en el mismo entorno.

| Metrica | Valor |
|---|---|
| Error absoluto máximo del layout (simulador) | < 0,00082 |
| Paridad PNG vs. referencia NumPy | Byte a byte (cinco entradas) |
| Coeficientes de salida del regresor | 91 |
| Peso Qwen3-4B RK3576 (W4A16 G128) | 2,93 GB |
| Peso Qwen3-4B RK3588 (W8A8) | 4,82 GB |
| Tamaño total del repositorio | 13,1 GB |

## Requisitos de hardware

- NPU Rockchip obligatoria para las etapas de layout y de LLM: RK3576 (diseño con 2 núcleos NPU para el LLM) o RK3588 (3 núcleos NPU para el LLM).
- Sistema operativo: Debian 12 ARM64 o compatible, Python 3.11 del sistema, `libgomp1`, `libstdc++6`, controlador RKNPU del fabricante y `librknnrt.so`.
- Memoria: el autor no ofrece cifras; el paquete descargado ocupa 13,1 GB y advierte de que FLUX en CPU ARM64 «puede ser lento y consumir bastante memoria». Conviene disponer de bastante RAM por encima de los pesos seleccionados más la caché de inferencia.
- Almacenamiento: los archivos RKNN y RKLLM se pueden excluir por chip (`--exclude "rk3588/*"` o `--exclude "rk3576/*"`) para reducir el tamaño descargado.
- GPU: no se usa GPU; la etapa generativa corre en ARM CPU y la NPU hace el layout y el LLM.
- Opciones de despliegue: no es un paquete para vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante los scripts `start.sh` y `rk_chat.py` incluidos en el repositorio, con los binarios ARM64 precompilados.
- Latencia y throughput: no disponibles. La model card indica expresamente que no hay compromiso de velocidad ni de memoria en placa porque no se ha validado en hardware real.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCB-Color-Silk-RKNN (JasonYANG170) | Pipeline layout + LLM + difusión para serigrafía PCB en NPU Rockchip | ~3,88 B (metadatos Hub) + Qwen3-4B y FLUX.2-klein-4B empaquetados | No disponible | No disponible | Hugging Face, repo de 13,1 GB |
| FLUX.2-klein-4B-EDA-Silkscreen (versión general) | Mismo pipeline, sin compilación RKNN | ~3,88 B | No disponible | No disponible | Hugging Face |
| FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU | Mismo pipeline con NPU Intel | ~3,88 B | No disponible | No disponible | Hugging Face |
| Qwen3-4B | LLM usado como expansor de prompt | ~4 B | No disponible | No disponible | Empaquetado en RKLLM y en repo aparte |
| Qwen3.5-4B / Qwen3.5-9B RKLLM (JasonYANG170) | Alternativas de expansor de prompt para la placa | 4 B / 9 B | No disponible | No disponible | Hugging Face |

No se dispone de otros modelos especializados en generación de serigrafía para PCB con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No existe validación en placa física: los resultados proceden del simulador de RKNN-Toolkit2 2.3.2, y el autor no garantiza velocidad ni consumo de memoria reales.
- Idiomas: la documentación y las etiquetas indican chino como único idioma; las instrucciones de prompt y la capa de LLM están pensadas para chino.
- Licencia: la model card no la declara. Antes de uso comercial o redistribución hay que consultar el repositorio o al autor.
- El repo empaqueta pesos de terceros: Qwen3-4B (LLM y codificador de texto) y FLUX.2-klein-4B. Sus condiciones pueden añadir restricciones no documentadas en esta ficha.
- La importación en EasyEDA requiere colocar el PNG a una medida concreta (el ejemplo es de 44 × 22 mm con margen transparente); un encuadre incorrecto desplaza la serigrafía sobre los pads.
- La alineación con pads concretos depende de la calidad de la conversión Gerber → JSON; para requisitos de posicionamiento exacto el autor remite a los temas de posicionamiento por placa de `GUIDE.md`.
- El regresor de layout solo se ha comprobado con cinco conjuntos de entrada en simulador; la robustez frente a geometrías de placa muy distintas no está documentada.
- Riesgo de alucinación del prompt expandido: el LLM puede introducir elementos no solicitados en el estilo generado; usar `--prompt` directo evita ese paso.
- La etapa FLUX en CPU ARM64 puede tardar mucho y provocar presión de memoria; se recomienda descargar primero el peso LLM que corresponda al chip para no cargar ambas cuantizaciones.
- El tamaño del repositorio (13,1 GB) y la dependencia de controladores RKNPU y `librknnrt.so` del fabricante limitan la portabilidad fuera de Debian 12 ARM64.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/PCB-Color-Silk-RKNN
- Versión general: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen
- Versión Intel NPU: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU
- Alternativa de LLM Qwen3.5-4B RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-4B-RKLLM
- Alternativa de LLM Qwen3.5-9B RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-9B-RKLLM
- Documentos internos citados en la model card (relativos al repo): `examples.md`, `docs/rockchip.md`, `docs/board-format.md`, `docs/arm64.md`, `GUIDE.md`, `models/layout.onnx`, `models/rockchip/validation.json`, `docs/device_metrics.json`, `release-manifest.json`, `models/rockchip/rk3576/layout.rknn`, `models/rockchip/rk3588/layout.rknn`.
