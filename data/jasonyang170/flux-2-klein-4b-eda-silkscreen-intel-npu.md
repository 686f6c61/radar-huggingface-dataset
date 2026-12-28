# JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU

## Resumen

FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU es un paquete de despliegue para Windows x64 orientado al sector de diseño de placas de circuito impreso (PCB) que combina un modelo de puntuación de composición para ilustraciones de serigrafía y un pipeline de generación de imagen a imagen basado en FLUX.2 Klein. Lo publica el autor JasonYANG170 en Hugging Face y está pensado para ejecutarse con OpenVINO sobre los aceleradores de Intel (NPU AI Boost, GPU integrada y CPU).

La herramienta recibe el contorno de la placa, los pads, taladros y la posición de los componentes, y calcula la ubicación y el encuadre de una ilustración para toda la placa; a continuación genera un PNG con transparencia que puede importarse como capa de serigrafía superior en EasyEDA Professional (嘉立创 EDA). El repositorio incluye un entorno Python cerrado con OpenVINO, los pesos de generación de texto a imagen (unos 5,27 GB) y un binario con Vulkan, de modo que no requiere instalación en línea.

El interés del paquete es que reparte la carga entre aceleradores: la OpenVINO IR del modelo de composición se ejecuta en la NPU del Intel AI Boost, el modelo generativo FLUX.2 Klein funciona en la GPU integrada mediante stable-diffusion.cpp, y la CPU se encarga del offload de memoria, la geometría y la comprobación del PNG. El modelo de composición se ha validado en los tres dispositivos con errores máximos absolutos frente a la implementación NumPy de referencia del orden de 10⁻³ en NPU y GPU y de 4,8·10⁻⁷ en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete usa FLUX.2 Klein para la generación de imagen y una red de puntuación de composición convertida a OpenVINO IR; no se detalla la arquitectura interna) |
| Parametros totales | 3.875.544.576 (~3,88 mil millones, según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos incluidos suman unos 5,27 GB para el modelo de texto a imagen; no se especifica el formato numérico de la IR) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO IR (`layout.xml` + `layout.bin`), ONNX y GGUF; además, pesos de stable-diffusion.cpp (~5,27 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta en detalle la arquitectura del modelo de puntuación de composición ni el dataset de entrenamiento. Por los artefactos incluidos se deduce un pipeline en dos etapas: primero, un modelo entrenado por el autor que puntúa encuadres de ilustración sobre la geometría de la placa (exportado a OpenVINO IR con los ficheros `layout.xml` y `layout.bin`); segundo, FLUX.2 Klein, que genera la imagen final a partir de la configuración seleccionada y de la ilustración o el prompt de entrada.

El flujo de trabajo está descrito como generación de imagen a imagen: se parte de una ilustración base (por ejemplo, un paisaje en estilo «青绿山水») y de la descripción de la placa (contorno, pads, taladros, componentes) para obtener un PNG transparente. La inferencia se reparte entre NPU (puntuación de composición), GPU integrada Intel Graphics con Vulkan y CPU. El autor menciona detalles de entrenamiento en `docs/layout.md`, pero no se han podido consultar desde la información disponible. No consta uso de RLHF, DPO ni datos específicos sobre el número de tokens de entrenamiento.

## Capacidades

- Generación de imagen a imagen: compone una ilustración sobre la geometría de una PCB y exporta el resultado como PNG con transparencia.
- Puntuación y selección de encuadre («构图评分»): evalúa posibles colocaciones de la ilustración en la placa y elige la mejor.
- Generación de texto a imagen mediante un preset de paisaje (`--preset mountains`) con 4 pasos de muestreo.
- Ejecución en Intel NPU (Intel AI Boost), GPU integrada Intel Graphics y CPU seleccionable mediante `--layout-device`.
- Flujo de importación a EasyEDA Professional como capa de serigrafía superior, con ejemplos calibrados a 44 × 22 mm.
- Conversión de formatos de placa (Gerber) e integración documentada en `docs/board-format.md`.
- Interfaz de línea de comandos (`start.cmd`) y binario `sd-cli.exe` con listado de dispositivos (`--list-devices`).
- Soporte de chino como idioma principal en la documentación y prompts.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni visión general.

## Casos de uso

- Serigrafía decorativa en PCB: introducir contorno, pads y taladros para que el modelo calcule el encuadre y devuelva un PNG transparente importable como capa superior en EasyEDA Professional. Es adecuado porque el proyecto ya incluye el flujo de calibración de tamaño y la comprobación de importación.
- Prototipado rápido de placas con identidad visual de marca: obtener una ilustración coherente con la disposición real de componentes sin edición manual del encuadre, gracias a la puntuación automática de composición.
- Análisis comparativo de encuadres: ejecutar el modelo en NPU, GPU y CPU para comparar resultados; las diferencias máximas absolutas frente a NumPy son 0,00080228 (NPU.0), 0,00183428 (GPU.0) y 0,000000477 (CPU), lo que permite validar la reproducibilidad entre dispositivos.
- Generación de paneles de muestra para clientes: usar `--preset mountains` con 4 pasos para producir previsualizaciones del aspecto del panel antes de la fabricación.
- Integración en flujos de trabajo Windows sin conectividad: el paquete incluye Python, OpenVINO, pesos y runtime Vulkan, por lo que se puede ejecutar en entornos de laboratorio aislados.
- Automatización de producción de arte para lotes de placas: encadenar `start.cmd --board <json> --art <png> --out <dir>` para generar la serigrafía de cada variante de placa a partir de su descripción geométrica.
- Validación de importación en EDA: el pipeline comprueba el PNG generado y la documentación indica cómo convertir y calibrar contra dimensiones reales, útil para equipos que necesitan verificar el resultado antes de enviar a fabricación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí documenta métricas de precisión numérica del modelo de composición frente a la implementación original en NumPy:

| Dispositivo de ejecución | Dispositivo OpenVINO | Error máximo absoluto |
|---|---|---:|
| Intel AI Boost (NPU) | NPU.0 | 0,00080228 |
| Intel Graphics (GPU) | GPU.0 | 0,00183428 |
| Core Ultra 9 275HX (CPU) | CPU | 0,000000477 |

La salida PNG final, tras aplicar el encuadre, es idéntica byte a byte a la de la implementación NumPy en los tres dispositivos. En una prueba de extremo a extremo de texto a imagen con 4 pasos de muestreo se midieron 215,32 segundos; el autor advierte de que ese tiempo incluye la generación completa y no sirve para estimar el coste de una sola puntuación de composición.

## Requisitos de hardware

- Aceleración principal: Intel NPU (Intel AI Boost) con driver reconocible por OpenVINO; si no está disponible, el programa falla por defecto y hay que forzar `--layout-device intel-gpu` o `intel-cpu`.
- GPU integrada Intel Graphics con soporte Vulkan para ejecutar FLUX.2 Klein (en la prueba, `vulkan1`).
- CPU: se emplea para offload de memoria, procesamiento geométrico y comprobación del PNG; la prueba de referencia se hizo en un Core Ultra 9 275HX.
- VRAM estimada: no disponible. Los pesos de texto a imagen incluidos ocupan unos 5,27 GB y el repositorio completo 5,5 GB.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a NPU y GPU integradas de Intel, no a GPU dedicadas convencionales.
- Opciones de despliegue: entorno Python embebido en Windows x64 con OpenVINO; stable-diffusion.cpp con backend Vulkan o CPU; exportaciones alternativas en ONNX y GGUF declaradas en las etiquetas.
- Latencia y throughput: la única medición publicada es la generación completa de 215,32 segundos en 4 pasos; no se informa del tiempo aislado de puntuación ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU | ~3,88 M | no disponible | no disponible | Hugging Face (autor JasonYANG170) | Variante para NPU de Intel, con runtime OpenVINO y Vulkan incluido |
| FLUX.2-klein-4B-EDA-Silkscreen | no disponible | no disponible | no disponible | Hugging Face (autor JasonYANG170) | Versión general del mismo proyecto, según la model card |
| FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM | no disponible | no disponible | no disponible | Hugging Face (autor JasonYANG170) | Versión para Rockchip RK3576 / RK3588 con RKNN-RKLLM |

No se dispone de una comparativa de rendimiento público entre estas variantes en la información proporcionada, y no se conocen modelos de terceros equivalentes para serigrafía de PCB que puedan compararse con datos verificables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial del modelo ni de los pesos de FLUX.2 Klein incluidos; es imprescindible verificarla antes de integrarlo en producción.
- Documentación y prompts centrados en chino; la ficha metadatos declara únicamente `zh` como idioma.
- El flujo depende de una placa de Intel con NPU reconocible por OpenVINO; sin esa NPU hay que cambiar de dispositivo manualmente, y el programa falla por defecto si no la encuentra.
- El ejemplo de importación está calibrado a 44 × 22 mm; con otras dimensiones de placa hay que reajustar la escala real.
- Riesgo de alucinación visual en la generación con FLUX.2 Klein: puede producir detalles inconsistentes con la geometría real de la placa si la entrada no está bien especificada; el propio autor advierte de que distintos dispositivos y drivers pueden generar diferencias de detalle.
- El resultado final debe revisarse visualmente antes de fabricar; el pipeline comprueba el PNG, pero no valida reglas de diseño (DRC) ni compatibilidad eléctrica de la serigrafía con la máscara.
- Dependencia de un entorno cerrado de Windows x64 (unos 5,5 GB de repositorio); no se documentan instrucciones para Linux, macOS ni contenedores.
- El tiempo de extremo a extremo medido (215,32 s para una imagen de 4 pasos) no incluye desglose por etapa, lo que dificulta estimar costes en producción.
- El autor no publica el conjunto de entrenamiento, la metodología de evaluación ni métricas de calidad subjetiva del encuadre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU
- Versión general: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen
- Versión para Rockchip RK3576 / RK3588: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM
- Guía completa del repositorio: `GUIDE.md`
- Documentación de despliegue y evaluación en Intel: `docs/intel.md`
- Formato de placa y conversión desde Gerber: `docs/board-format.md`
- Método de entrenamiento del modelo de composición: `docs/layout.md`
- Métricas por dispositivo: `docs/device_metrics.json`
- Informe de la prueba en Intel: `examples/intel/report.json`
- Validación del modelo OpenVINO: `models/intel/validation.json`
