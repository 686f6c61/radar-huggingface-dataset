# JasonYANG170/PCB-Color-Silk-Intel-NPU

## Resumen

FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU es una adaptacion para Intel NPU de un pipeline de generacion de ilustraciones para serigrafia de placas de circuito impreso (PCB). Lo publica el usuario JasonYANG170 y esta orientado a flujos de diseno electronico (EDA), en particular a EasyEDA y a EasyEDA Pro. El sistema recibe la geometria de la placa (contorno, pads, taladros y posicion de componentes) y una ilustracion fuente, calcula la composicion optima para la placa y produce un PNG transparente listo para importar en la capa de serigrafia superior.

La particularidad de esta variante es que el calculo de composicion (layout) se ejecuta en la NPU Intel AI Boost mediante OpenVINO IR, mientras que la generacion de imagen corre en la GPU integrada Intel Graphics con stable-diffusion.cpp y Vulkan, y la CPU se encarga de la gestion de memoria, la geometria y la verificacion del PNG. El paquete incluye un runtime de Windows x64 con Python, OpenVINO y los pesos de texto a imagen (unos 5,27 GB), de modo que el flujo funciona sin instalacion online.

El modelo de composicion contiene 3.875.544.576 parametros segun los metadatos del Hub y el repositorio ocupa 5,5 GB. Esta pensado para fabricantes de PCB que quieran incorporar arte grafico en la serigrafia sin trabajo manual de encaje, pero su alcance es acotado: generacion de imagen orientada a EDA, con soporte de idioma chino y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de image-to-image con FLUX.2-klein-4B, VAE y Qwen3 para texto a imagen; modelo de layout exportado a OpenVINO IR) |
| Parametros totales | 3.875.544.576 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos como OpenVINO IR: layout.xml y layout.bin) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | OpenVINO IR (layout.xml, layout.bin); pesos de texto a imagen compatibles con stable-diffusion.cpp; archivos auxiliares en formato ONNX, GGUF y OpenVINO segun las etiquetas del repo |

## Arquitectura y entrenamiento

El pipeline combina varias piezas. El modelo de composicion, entrenado especificamente para este proyecto ("el modelo de composicion que entrena este proyecto", segun la model card), se exporta a OpenVINO IR y se ejecuta en Intel AI Boost (NPU.0), Intel Graphics (GPU.0) o CPU. La generacion de imagen y la parte de texto a imagen (FLUX.2 Klein y Qwen3, con VAE) no pasan por OpenVINO: se ejecutan con stable-diffusion.cpp sobre Vulkan (o CPU como alternativa) usando un peso incluido de aproximadamente 5,27 GB.

La model card publica una validacion numerica contra la implementacion original en NumPy: el error absoluto maximo es de 0,00080228 en NPU.0, 0,00183428 en GPU.0 y 0,000000477 en CPU (Core Ultra 9 275HX). Para la misma ilustracion de ejemplo, el PNG final obtenido en los tres dispositivos es identico byte a byte al generado con NumPy. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO; la model card remite a `docs/layout.md` para el metodo de entrenamiento.

## Capacidades

- Generacion de imagen a partir de texto (texto a imagen) mediante FLUX.2 Klein con Qwen3 y VAE, usando el preset `mountains` como ejemplo.
- Calculo automatico de composicion (layout) de la ilustracion sobre la placa: encaje dentro del contorno, pads, taladros y posiciones de componentes.
- Entrada personalizada de placa (`board.json`) y de ilustracion (`--art`), apta para placas propias.
- Salida en PNG transparente destinado a la capa de serigrafia superior, con ejemplo de 44 x 22 mm.
- Conversion de Gerber e importacion en EasyEDA Pro, documentada en `docs/board-format.md`.
- Ejecucion nativa en tres dispositivos: Intel AI Boost (NPU), Intel Graphics (GPU.0) y CPU, con seleccion mediante `--layout-device`.
- Flujo offline en Windows x64 con runtime incluido (Python, OpenVINO y pesos), sin descargas adicionales tras el primer despliegue.
- No se documentan capacidades de tool calling, agentes, vision general ni razonamiento de multiples pasos. El idioma soportado es el chino.

## Casos de uso

- Serigrafia de placas personalizadas: a partir de una placa .json y una ilustracion, el modelo calcula la composicion evitando pads, taladros y componentes, y devuelve un PNG transparente para la capa de serigrafia superior, listo para importar en EasyEDA Pro.
- Importacion directa en EasyEDA: mediante la conversion de Gerber descrita en `docs/board-format.md`, se sube el resultado `import.png` como serigrafia de forma reproducible, sin edicion manual del arte.
- Placas pequenas de produccion corta: el ejemplo validado de 44 x 22 mm sirve como plantilla; para nuevas placas hay que recalibrar la escala con las dimensiones reales.
- Generacion de arte de marca en equipos de escritorio con Core Ultra: el modelo de layout corre en la NPU y la generacion en la GPU integrada, por lo que no se necesita GPU dedicada ni servidor.
- Prototipado rapido de variantes esteticas: con el preset de texto a imagen (`--preset mountains`) se producen varias composiciones antes de fijar una para fabricacion.
- Documentacion y demostracion de pipelines EDA con IA: los informes de validacion incluidos (`validation.json`, `device_metrics.json`, `examples/intel/report.json`) sirven para auditar el error numerico de cada dispositivo antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento proporcionados: un flujo completo desde el texto a imagen con 4 pasos de muestreo tardo 215,32 segundos en el equipo de pruebas, tiempo que incluye la generacion de imagen y no debe usarse para estimar el coste de una sola puntuacion de layout.

## Requisitos de hardware

- La ejecucion se distribuye para Windows x64 con runtime empaquetado, y exige un driver de NPU reconocido por OpenVINO para usar el modo por defecto.
- Dispositivos de layout probados: Intel AI Boost (NPU.0), Intel Graphics (GPU.0) y CPU (Core Ultra 9 275HX).
- La generacion de texto a imagen usa Vulkan sobre la GPU integrada (`vulkan1` en las pruebas) o, en su defecto, `--backend cpu`.
- VRAM o memoria integrada estimada: no disponible de forma oficial; el peso de texto a imagen ocupa unos 5,27 GB y el repositorio completo 5,5 GB.
- No se documenta soporte para GPU dedicadas NVIDIA o AMD ni para vLLM, llama.cpp, Ollama o TGI. El runtime especifico es OpenVINO y stable-diffusion.cpp.
- Latencia: 215,32 segundos para el flujo completo texto a imagen de 4 pasos en el equipo de pruebas; la latencia aislada del modelo de layout no se publica.
- Existe una variante para RK3576 y RK3588 con RKNN/RKLLM, dirigida a otros SoC, segun los enlaces de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-EDA-Silkscreen-Intel-NPU | 3.875.544.576 (modelo de layout) | No disponible | Error max. 0,00080228 en NPU; 215,32 s en flujo texto a imagen | No disponible | 155 descargas, 0 likes; HF |
| FLUX.2-klein-4B-EDA-Silkscreen (version general) | No disponible | No disponible | No disponible | No disponible | Enlace en HF |
| FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM (version RK3576/RK3588) | No disponible | No disponible | No disponible | No disponible | Enlace en HF |
| Alternativas de generacion de imagen generica | No disponible | No disponible | No disponible | No disponible | No aplicable: no resuelven encaje en PCB ni exportacion a serigrafia |

No se dispone de comparativas con otros modelos de serigrafia automatica para PCB; las versiones del mismo autor para plataformas distintas (general y RKNN/RKLLM) son las unicas alternativas documentadas.

## Limitaciones y advertencias

- Licencia no declarada: no hay terminos para uso comercial en la informacion disponible, por lo que conviene verificar la licencia del flujo FLUX.2 Klein y de Qwen3 antes de produccion.
- Idioma limitado al chino en la documentacion y en las capacidades declaradas; no se documenta soporte multilingue.
- El ejemplo de PNG transparente corresponde a una placa de 44 x 22 mm; al cambiar de placa hay que recalibrar la escala con las dimensiones reales, lo que introduce un paso manual.
- Solo se importa `import.png` en la capa de serigrafia superior; no hay soporte documentado para otras capas ni para artificios como mascaras de soldadura o mascaras de pasta.
- Riesgo de alucinacion o de arte no valido para fabricacion: los resultados visuales pueden variar entre dispositivos y drivers, segun indica la model card.
- Dependencia de hardware y software concretos: el modo por defecto exige una NPU Intel reconocida por OpenVINO, un driver compatible y Windows x64; el resto de plataformas no estan soportadas de forma documentada.
- El modelo de layout no tiene metadatos de cuantizacion, contexto ni composicion del dataset, lo que dificulta estimar su robustez fuera del dominio EDA de prueba.
- Las metricas publicadas cubren error numerico y tiempos de un ejemplo, no calidad subjetiva ni tasa de fallos en placas reales de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/PCB-Color-Silk-Intel-NPU
- Version general: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen
- Version RK3576 y RK3588 (RKNN/RKLLM): https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM
- Guia completa (GUIDE.md), documento de despliegue y evaluacion en Intel (docs/intel.md), formato de placa y Gerber (docs/board-format.md), metodo de entrenamiento (docs/layout.md), metricas por dispositivo (docs/device_metrics.json), validacion (models/intel/validation.json) y ejemplo de informe (examples/intel/report.json): archivados en el repositorio del modelo en Hugging Face.
