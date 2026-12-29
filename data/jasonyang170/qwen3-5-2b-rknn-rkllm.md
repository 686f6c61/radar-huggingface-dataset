# JasonYANG170/Qwen3.5-2B-RKNN-RKLLM

## Resumen

Qwen3.5-2B-RKNN-RKLLM es una conversión del modelo multimodal Qwen/Qwen3.5-2B de Qwen al formato nativo de aceleración por NPU de Rockchip, publicada por el usuario JasonYANG170. El paquete contiene un codificador visual en formato RKNN, el modelo de lenguaje en formato RKLLM y un programa de ejecución (`run_rk.py`) para placas Linux ARM64 con NPU RK3576 y RK3588. El problema que resuelve es permitir la inferencia de un modelo visión-lenguaje de 2 000 millones de parámetros sobre hardware embebido de Rockchip sin GPU dedicada.

El repositorio ocupa 5,7 GB e incluye conversiones separadas por chip: para RK3576 con cuantización W4A16_G128 sobre 2 núcleos NPU (2,99 GB de archivos) y para RK3588 con cuantización W4A8 sobre 3 núcleos NPU (2,69 GB). La licencia declarada es Apache 2.0, heredada del modelo base. Es relevante para desarrolladores que despliegan modelos locales en placas industriales, robots o dispositivos de borde con RKNPU.

Conviene señalar que la propia model card advierte de que los archivos de conversión se han generado pero no se ha completado una inferencia extremo a extremo en placa física, por lo que el estado es de artefacto listo para validar más que de despliegue verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (codificador visual RKNN + modelo de lenguaje RKLLM); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | No disponible (el modelo base se denomina Qwen3.5-2B, sin desglose publicado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | 2 048 tokens (maximo configurado por defecto en el runtime) |
| Tipos de cuantizacion | W4A16_G128 (RK3576) y W4A8 (RK3588) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (codificador visual) y RKLLM (modelo de lenguaje), mas runtime Linux ARM64 propietario de Rockchip |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo Qwen3.5-2B ni datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se detalla es la cadena de conversión: codificador visual exportado a RKNN-Toolkit2 2.5.0 y modelo de lenguaje convertido con RKLLM-Toolkit 2.0.0. Las conversiones difieren por chip, con cuantización W4A16_G128 y 2 núcleos NPU para RK3576, y W4A8 con 3 núcleos NPU para RK3588.

El preprocesamiento de imagen mantiene la proporción y aplica relleno hasta 448 × 448 píxeles, procesando una única imagen por consulta. La ejecución se realiza mediante `run_rk.py`, que admite `--platform rk3588` o `--platform rk3576` y `--prompt` para preguntas personalizadas; si se omite la imagen, el modelo funciona como chat de texto. Los límites por defecto son 256 tokens generados y 2 048 de contexto.

## Capacidades

- Descripción y comprensión de imágenes: el pipeline es image-text-to-text y acepta una imagen de entrada junto a un prompt en texto.
- Conversación de texto: si se omite la imagen, el runtime permite diálogo textual.
- Preguntas en lenguaje natural sobre imágenes mediante `--prompt`.
- Generación de hasta 256 tokens por defecto, ampliable dentro del límite de contexto de 2 048.
- Ejecución en placas ARM64 con NPU RK3576 y RK3588 bajo Linux.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de razonamiento: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card está en chino y no declara lista de idiomas.

## Casos de uso

- Inspección visual en dispositivos de borde: si el paquete se valida en placa, un RK3588 puede describir capturas de cámara en robots o equipos industriales sin conexión a la nube, usando el codificador visual RKNN a 448 × 448.
- Asistentes de accesibilidad: un dispositivo empotrado podría convertir una imagen en una descripción textual para usuarios con discapacidad visual, con 2 048 tokens de contexto suficiente para preguntas breves.
- Sistemas de control industrial con interfaz por voz/texto: placas RK3576/3588 en paneles de máquina pueden responder consultas sobre una captura de pantalla o un indicador visual.
- Chat local de texto en placas Rockchip: invocando `run_rk.py` sin imagen, se obtiene un asistente conversacional embebido sin GPU ni acceso a red.
- Prototipado de visión-lenguaje en robótica educativa: los estudiantes pueden ejecutar consultas sobre imágenes con una sola placa y una API de línea de comandos sencilla.
- Evaluación comparativa de cuantizaciones en hardware Rockchip: el paquete incluye dos configuraciones (W4A16_G128 y W4A8) que permiten medir precisión frente a tamaño en RK3576 y RK3588.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU dedicada: no necesaria; el despliegue está pensado para NPU de Rockchip (RK3576 con 2 núcleos NPU, RK3588 con 3 núcleos NPU).
- Tamaño de archivos: 2,99 GB para RK3576 (W4A16_G128) y 2,69 GB para RK3588 (W4A8); la model card advierte de que el tamaño de archivos no equivale al consumo de memoria real.
- Memoria adicional necesaria: sistema, caché KV y librerías de ejecución.
- Núcleo NPU: requiere driver RKNPU en placas Linux ARM64.
- CPU/GPU consumer de escritorio: el paquete no incluye rutas de ejecución para x86 ni CUDA; no es compatible con placas sin NPU Rockchip.
- Software de despliegue: RKLLM-Toolkit 2.0.0 y RKNN-Toolkit2 2.5.0 para conversión; en placa se requieren `libstdc++6` y `libgomp1`, además del runtime Linux ARM64 incluido.
- Dependencias Python en placa: `Pillow>=9.1` y `numpy`.
- Latencia y throughput: no disponibles; no consta inferencia extremo a extremo medida en placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad/entorno |
|---|---|---|---|---|
| Qwen3.5-2B-RKNN-RKLLM | No disponible (base Qwen3.5-2B) | 2 048 tokens (runtime por defecto) | Apache 2.0 | Repo HF con carpeta RK3576 y RK3588, runtime ARM64; conversiones sin prueba extremo a extremo en placa |
| Qwen/Qwen3.5-2B (modelo base) | 2B (según nombre) | No disponible | Apache 2.0 | Original en HF; versión de referencia |
| Otras conversiones RKLLM/RKNN de modelos 2–3B para Rockchip | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de un conjunto exhaustivo de alternativas RKLLM comparables en la información consultada.

## Limitaciones y advertencias

- Estado de validación: la model card indica que los archivos de conversión están generados pero no se ha completado inferencia extremo a extremo en placa; debe verificarse antes de usar en producción.
- Incompatibilidad entre chips: no se deben mezclar archivos de RK3576 y RK3588; cada placa requiere su carpeta y los archivos de raíz y `runtime`.
- Límites del runtime: máximo de 256 tokens generados por defecto y 2 048 de contexto; las preguntas de imagen se procesan una a una a 448 × 448.
- Uso de memoria: el tamaño de los ficheros no refleja el consumo real; hay que sumar sistema, caché KV y librerías.
- Sesgos y riesgo de alucinación: no documentados en la información disponible, pero aplican los del modelo base multimodal al describir texto en imágenes.
- Idiomas: no se declara lista de idiomas; la documentación está en chino y las pruebas de prompts multilingües deberán hacerse manualmente.
- Licencia: Apache 2.0 en el paquete, pero el runtime de Rockchip conserva sus propios avisos de autor y terceros (`LICENSE.rockchip`); revisar antes de redistribuir.
- Hardware restringido: solo placas Linux ARM64 con NPU RK3576 o RK3588; no funciona en x86 ni con CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-2B-RKNN-RKLLM
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio RKLLM de Rockchip (commit referenciado en la model card): https://github.com/airockchip/rknn-llm/tree/fb810a5e1233222602a9e54611b9897cfb98de5b
