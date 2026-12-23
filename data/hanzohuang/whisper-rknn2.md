# HanzoHuang/Whisper-RKNN2

## Resumen

Whisper-RKNN2 es un repositorio de Hugging Face mantenido por el usuario HanzoHuang que distribuye bundles de ejecucion del modelo de reconocimiento automatico del habla Whisper Base (desarrollado originalmente por OpenAI) convertidos al formato RKNN, el runtime de inferencia de Rockchip. El objetivo es permitir la transcripcion de voz totalmente offline en placas con SoC Rockchip RK3576 y RK3588, aprovechando la NPU integrada de estos chips en lugar de una GPU o CPU convencional.

El repositorio no contiene el modelo original de OpenAI, sino pesos exportados y adaptados para el runtime RKNN 2.3.2 de Rockchip, listos para ser descargados y verificados (mediante hashes SHA-256) por el servicio Docker "RK Speech", un servicio ARM64 offline con interfaz de navegador y API REST. Es relevante porque resuelve un problema practico muy comun en el edge: ejecutar reconocimiento de voz sin conexion y sin hardware caro, con privacidad total al no salir los datos del dispositivo.

Los bundles probados cubren Whisper Base en variantes multilingue para RK3576 y RK3588, con idiomas verificados en ingles y chino. El tamano total del repositorio es de aproximadamente 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) |
| Parametros totales | no disponible (Whisper Base tiene ~74 millones de parametros en su version original, pero el repositorio no lo especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y chino verificados (en, zh); el modelo base es multilingue |
| Licencia | no disponible en la model card; el modelo original Whisper Base es MIT y la exportacion usa el export Apache 2.0 del Rockchip Model Zoo |
| Formato de pesos | RKNN (Rockchip Neural Network runtime 2.3.2) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Base de OpenAI, un transformer encoder-decoder entrenado para reconocimiento automatico del habla con tareas combinadas de transcripcion, traduccion, deteccion de idioma y marcado de timestamps. La version original de Whisper Base se entreno con aproximadamente 680.000 horas de audio multilingue; el repositorio no documenta un reentrenamiento posterior, por lo que se asume que se reutilizan los pesos originales.

La aportacion de este repositorio no es el entrenamiento sino la exportacion: los pesos se convierten al formato RKNN usando el script de exportacion del Rockchip Model Zoo (licencia Apache 2.0), que adapta el grafo del modelo para que se ejecute sobre la NPU (RKNPU) de los SoC RK3576 y RK3588 mediante el runtime RKNN 2.3.2. No hay datos disponibles sobre el nivel de cuantizacion aplicado en la conversion (por ejemplo, int8 o fp16), ni sobre precision conservada tras la exportacion.

## Capacidades

- Transcripcion de voz offline (speech-to-text) en las placas RK3576 y RK3588 usando la NPU.
- Idiomas verificados en las variantes publicadas: ingles y chino (etiquetas `en`, `zh`).
- El modelo Whisper Base original es multilingue, por lo que otros idiomas podrian funcionar, aunque no estan verificados por el autor.
- Integracion lista para usar mediante el servicio Docker "RK Speech", que expone interfaz de navegador y API REST.
- Verificacion de integridad de los ficheros descargados mediante hashes SHA-256 durante el build.
- No hay soporte documentado de tool calling, agentes, vision ni otras modalidades: es un modelo de audio a texto.

## Casos de uso

- Transcripcion offline en dispositivos edge: despliegue del servicio RK Speech en una placa RK3588 para transcribir notas de voz o dictados sin conexion a internet, adecuado cuando la privacidad exige que el audio no salga del dispositivo.
- Atencion al cliente o recepcionistas de voz locales: la API REST permite integrar la transcripcion en un flujo conversacional alojado en la misma placa, sin depender de servicios en la nube.
- Domotica y control por voz: transcripcion de comandos hablados en un hub domestico basado en RK3576/RK3588, con latencia baja al ejecutarse en NPU y sin coste de API.
- Robotica y drones: integracion de comandos de voz en robots con SoC Rockchip, aprovechando el consumo reducido de la NPU frente a una GPU.
- Kioscos y terminales industriales: dictado o busqueda por voz en entornos sin conectividad estable (fabricas, almacenes, vehiculos).
- Prototipado rapido de productos de voz: el bundle Docker con interfaz de navegador permite validar el pipeline de voz completo en minutos antes de desarrollar la integracion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), latencia ni RTF (real-time factor) para las variantes RKNN.

## Requisitos de hardware

- SoC requerido: Rockchip RK3576 o RK3588 con NPU RKNPU y drivers de Rockchip instalados en la placa.
- Sistema operativo y arquitectura: ARM64 (el servicio RK Speech se distribuye como imagen Docker ARM64).
- Runtime: Rockchip RKNN Runtime 2.3.2.
- VRAM: no aplica; la inferencia se ejecuta en la NPU con la memoria unificada del SoC. El repositorio completo pesa unos 0,4 GB.
- No requiere GPU dedicada ni cabe la notion de GPU de consumo: el objetivo es precisamente ejecutarse en placas SBC (por ejemplo, Orange Pi 5 u otras con RK3588).
- Despliegue: mediante Docker con el build de RK Speech, que descarga los ficheros de este repositorio y verifica sus hashes SHA-256. No es compatible con vLLM, llama.cpp, Ollama ni TGI al tratarse de formato RKNN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / objetivo | Idiomas verificados | Licencia | Disponibilidad |
|---|---|---|---|---|
| Whisper-RKNN2 (este repo) | RKNN para NPU Rockchip RK3576/RK3588 | en, zh | MIT (Whisper original) + Apache 2.0 (export) | Hugging Face, uso con Docker RK Speech |
| Whisper Base (OpenAI original) | PyTorch / ONNX, GPU o CPU | ~99 idiomas | MIT | Hugging Face y GitHub, requiere conversion propia para NPU |
| faster-whisper (SYSTRAN) | CTranslate2, CPU/GPU x86 | ~99 idiomas | MIT | Hugging Face, optimizado para CPU x86, no para NPU Rockchip |

La ventaja diferencial de este repositorio es la ejecucion nativa en NPU Rockchip sin conversion manual; a cambio, el abanico de idiomas verificados es mucho mas reducido y no hay benchmarks publicos.

## Limitaciones y advertencias

- Solo hay variantes verificadas para Whisper Base; no se ofrecen versiones small, medium o large, por lo que la precision de transcripcion sera inferior a la de modelos mayores.
- Solo ingles y chino estan verificados; otros idiomas del Whisper multilingue podrian funcionar pero sin garantias del autor.
- No se publica cuantizacion ni metricas de degradacion tras la conversion a RKNN, por lo que la calidad real en la NPU no esta documentada.
- Requiere hardware Rockchip especifico (RK3576/RK3588) con drivers RKNPU; no es portable a otras plataformas.
- La licencia del repositorio no esta declarada de forma explicita en la model card; hay que revisar los textos de licencia incluidos en cada directorio de runtime antes de un uso comercial.
- Al ser un modelo pequeno, es esperable una tasa de alucinaciones y errores de transcripcion mayor que en Whisper large, especialmente en audio ruidoso o con acentos no representados.
- Proyecto comunitario con 0 descargas y 0 likes registrados, sin comunidad de soporte; conviene validar su mantenimiento antes de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/Whisper-RKNN2
- Guia de build y hardware de RK Speech: https://github.com/Hanzo-Huang/rk-speech#build-and-publish
- Rockchip Model Zoo (export Apache 2.0): https://github.com/airockchip/rknn_model_zoo/tree/837db8e992815ff8647eadb709f07067f4bc3a71
- Proyecto original Whisper de OpenAI: https://github.com/openai/whisper
