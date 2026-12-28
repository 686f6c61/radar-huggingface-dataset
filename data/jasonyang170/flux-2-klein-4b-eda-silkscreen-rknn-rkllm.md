# JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM

## Resumen

FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM es un paquete de modelos y utilidades publicado por JasonYANG170 que adapta el modelo generativo FLUX.2 Klein 4B al dominio del diseno de PCB (printed circuit board), concretamente a la colocacion y generacion de ilustraciones para serigrafia (silkscreen) en placas gestionadas con EasyEDA/嘉立创 EDA. El objetivo es automatico: dada una ilustracion de entrada y una placa base, el sistema calcula las zonas imprimibles, encuadra la imagen respetando el contorno de la placa y evitando pads, taladros, componentes y serigrafia existente, y produce un PNG con transparencia importable en EasyEDA Professional.

El repositorio combina un modelo ONNX de regresion de composicion (que predice 91 coeficientes de encuadre) compilado a RKNN para las NPU de Rockchip RK3576 y RK3588, y una canalizacion opcional de texto-a-imagen basada en FLUX.2 Klein 4B, Qwen3 y un VAE que se ejecuta en CPU ARM64. Los pesos completos declarados en el Hub suman 3.875.544.576 parametros y el repositorio ocupa 5,3 GB. Es relevante porque demuestra un flujo completo de IA generativa aplicada a EDA ejecutada integramente en un SoC embebido de gama media, sin depender de nube.

La documentacion advierte explicitamente de que los archivos RKNN solo se han validado en el simulador de RKNN Toolkit2 2.3.2 y no en hardware real, y de que no se ofrecen garantias de velocidad ni memoria en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLUX.2 Klein 4B para generacion text-to-image (pipeline image-to-image) y modelo auxiliar ONNX/RKNN de regresion de encuadre; detalles exactos del backbone: no disponible |
| Parametros totales | 3.875.544.576 (pesos completos declarados en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP16 en los archivos RKNN; formatos ONNX y GGUF presentes en los tags del repositorio; otros niveles de cuantizacion: no disponible |
| Idiomas soportados | zh (chino); el prompt textual se procesa mediante Qwen3 |
| Licencia | no disponible |
| Formato de pesos | ONNX, GGUF, RKNN (compilados con RKNN Toolkit2 2.3.2) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de FLUX.2 Klein 4B ni de los modelos auxiliares; unicamente indica que el pipeline usa FLUX.2 Klein, Qwen3 y un VAE ejecutados en CPU ARM64, y que el archivo RKNN ejecuta en la NPU un modelo de regresion que predice 91 coeficientes de composicion a partir de la placa y la ilustracion. La extraccion de caracteristicas, el recorte y la verificacion de separacion se realizan en CPU. El modelo ONNX de composicion (`models/layout.onnx`) se compila a dos binarios RKNN distintos, uno por chip.

Los datos de entrenamiento (volumen de tokens, composicion del dataset, uso de RLHF o DPO, si lo hubo) no estan disponibles en la informacion proporcionada. Si se detalla el metodo de validacion: los dos objetivos simulados se evaluaron con cinco conjuntos de entrada comparando puntuaciones, con un error absoluto maximo inferior a 0,00082, y con la misma ilustracion de ejemplo la salida PNG de ambos objetivos es identica byte a byte a la generada con NumPy en el mismo entorno.

## Capacidades

- Generacion text-to-image mediante FLUX.2 Klein 4B (en CPU ARM64) con estilizacion de ilustraciones para serigrafia de PCB.
- Colocacion automatica de ilustraciones: el modelo de composicion predice 91 coeficientes de encuadre sobre la placa.
- Calculo de zona imprimible: evita pads, taladros, componentes y serigrafia existente.
- Exportacion de PNG con transparencia importable en EasyEDA Professional (嘉立创 EDA 专业版).
- Conversion previa de Gerber a JSON para introducir placas propias.
- Ejecucion local en SoC Rockchip RK3576 y RK3588 usando la NPU para el modelo de composicion.
- Idiomas: chino (zh) en las interfaces textuales, con Qwen3 como modelo de texto asociado.
- Capacidades de tool calling, agentes, vision general o audio: no disponibles.

## Casos de uso

- Serigrafia personalizada en prototipos de PCB: a partir de una ilustracion y un JSON de placa derivado del Gerber, el sistema calcula el encuadre y exporta un PNG transparente listo para importar en EasyEDA; es util para fabricar placas con decoracion controlada sin edicion manual.
- Automatizacion de diseno en EasyEDA: integracion del PNG en el flujo de trabajo profesional de 嘉立创 EDA evita tener que calcular manualmente zonas prohibidas por componentes y taladros.
- Edicion en entornos sin conexion: todo el pipeline se ejecuta en una placa ARM64 Linux con NPU, adecuado para talleres o laboratorios sin acceso a servicios en la nube.
- Demostracion de inferencia generativa en SoC de bajo coste: sirve como referencia para evaluar plataformas RK3576/RK3588 contra el simulador de RKNN Toolkit2 antes de desplegar hardware.
- Plataforma de experimentacion para开发的 de complementos EDA: los archivos ONNX/RKNN y los scripts de este repositorio permiten probar nuevos modelos de composicion sobre el mismo formato de entrada.
- Aplicaciones educativas: el pipeline muestra paso a paso el proceso de text-to-image en CPU y de regresion en NPU con datasets propios de PCB.
- Prototipado de esquisitos electricos personalizados: la combinacion de generacion artistica y reglas geometricas puede aplicarse a paneles graficos en series cortas o placas de exposicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo de composicion (RKNN): se ejecuta en la NPU de RK3576 o RK3588; el repositorio no aporta cifras de memoria ni tiempo de ejecucion en placa real.
- Text-to-image (FLUX.2 Klein 4B + Qwen3 + VAE): se ejecuta en CPU ARM64; no se documentan requisitos de RAM ni tiempos de generacion.
- GPU recomendadas: no disponibles; el despliegue previsto es sobre SoC Rockchip, no sobre GPUs de escritorio.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no esta documentada.
- Entorno de ejecucion comprobado: Python 3.11, librknnrt.so compatible con el nucleo del sistema y rknn-toolkit-lite2 2.3.2; sistema Linux ARM64.
- Despliegue: RKNN Toolkit2 (compilacion), rknn-toolkit-lite2 (inferencia), scripts `run_device.py`; opciones como vLLM, llama.cpp, Ollama o TGI no estan contempladas en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en el repositorio datos comparativos con otros modelos. Como referencia de la misma familia, el autor enlaza dos variantes del mismo modelo: PCB-Color-Silk (version general) y PCB-Color-Silk-Intel-NPU (version para NPU de Intel).

| Modelo | Plataforma | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM (este) | Rockchip RK3576/RK3588 | 3.875.544.576 | no disponible | no disponible | Validado en simulador |
| PCB-Color-Silk | Generica (CPU/GPU) | no disponible | no disponible | no disponible | no disponible |
| PCB-Color-Silk-Intel-NPU | NPU Intel | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los archivos RKNN solo se han validado en el simulador de RKNN Toolkit2 2.3.2; no hay prueba en placas fisicas y el autor no garantiza velocidad ni memoria en dispositivo.
- Licencia no disponible en la informacion proporcionada: no se puede confirmar el uso comercial sin consultarlo con el autor.
- La calidad de la colocacion puede degradarse con placas muy densas o con serigrafia previa; el dato de error (0,00082 maximo) es solo sobre puntuaciones de ejemplo en simulador, no una garantia general.
- El pipeline completo requiere convertir el Gerber a JSON antes de la inferencia; no hay soporte directo de Gerber en el modelo de composicion.
- El texto del modelo de generacion llegado a nosotros esta en chino y no se documentan otros idiomas para las salidas.
- No se especifican datos de entrenamiento, sesgos conocidos ni riesgo de alucinacion.
- El repositorio puede cambiar sin versionado explicito; la actualizacion registrada data de 2026-12-28, un dia despues de su creacion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM
- Version generica: https://huggingface.co/JasonYANG170/PCB-Color-Silk
- Version para NPU Intel: https://huggingface.co/JasonYANG170/PCB-Color-Silk-Intel-NPU
- Guia de despliegue en Rockchip: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM/blob/main/docs/rockchip.md
- Ejemplos y metricas de dispositivo: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM/blob/main/docs/device_metrics.json
- Error de puntuacion y sumas de comprobacion: https://huggingface.co/JasonYANG170/FLUX.2-klein-4B-EDA-Silkscreen-RKNN-RKLLM/blob/main/models/rockchip/validation.json
