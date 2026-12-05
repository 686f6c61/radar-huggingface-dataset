# ahmedihamdy/Ornith-1.5-9B-MLX-6bit-vision

## Resumen

Ornith-1.5-9B-MLX-6bit-vision es una compilacion comunitaria del modelo multimodal Ornith-1.5-9B, desarrollado por ornith-ai, en la que se ha reintegrado la torre de vision original que la cuantizacion de 6 bits habia eliminado. El modelo combina los pesos de texto cuantizados a 6 bits de ornith-ai/Ornith-1.5-9B-MLX-6bit con la torre visual original en bf16 completo, dando como resultado un modelo image-text-to-text de 9.409.812.208 parametros que ocupa 8,21 GB en disco y esta pensado para ejecutarse en Apple Silicon mediante MLX.

La relevancia de esta version radica en que resuelve un problema practico: las cuantizaciones de MLX suelen descartar la torre de vision para reducir tamano, dejando el modelo incapaz de procesar imagenes. Este build verifica criptograficamente que la torre y los pesos de texto pertenecen al mismo entrenamiento (24 de 24 tensores de texto muestreados coinciden con el modelo base, y la anchura de la torre y los tokens de imagen son consistentes) antes de ensamblarlos. El resultado se distribuye empaquetado para Astronomical, una aplicacion Mac de codigo abierto para inferencia local privada, y tambien es utilizable directamente con mlx-vlm.

El modelo pertenece a la familia qwen3_5 segun los tags del repositorio, esta licenciado bajo MIT y solo declara soporte para ingles. Su ventana de contexto, regimen de entrenamiento y resultados de benchmarks no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5) con torre de vision de 27 bloques |
| Parametros totales | 9.409.812.208 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (pesos de texto); torre de vision en bf16; existe variante de 4 bits del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con model-vision.safetensors separado e index.json |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia qwen3_5 que acopla un decodificador de texto con una torre de vision de 27 bloques y 456 millones de parametros en precision bf16. En este build, los pesos de texto se mantienen exactamente como los publico ornith-ai en su cuantizacion de 6 bits (sin recuantizar), mientras que la torre visual se recupera del modelo base original ornith-ai/Ornith-1.5-9B en su commit 489cb97981b8654bcfcf30ce1f94ed1b62e07b53. La torre se almacena en un archivo independiente (model-vision.safetensors) para que los shards de texto permanezcan identicos a la fuente y puedan verificarse contra sus hashes.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este build no esta en el entrenamiento sino en el proceso de ensamblaje: se verifica que la torre de vision pertenece a los pesos de texto antes de combinarlos, comprobando la coincidencia de 24 de 24 tensores de texto muestreados y la consistencia de la anchura de la torre y los tokens de imagen. El archivo astronomical-build.json registra los commits de origen y el SHA-256 de cada peso y archivo de configuracion para permitir la reproducibilidad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text): descripcion de contenido visual, lectura de texto en capturas de pantalla y extraccion de datos de interfaces.
- Respuesta a preguntas sobre imagenes combinadas con instrucciones textuales.
- Integracion con herramientas que hablan las APIs de OpenAI o Anthropic mediante el servidor local de Astronomical.
- Uso como backend de agentes de codigo (por ejemplo, mediante `astronomical launch claude`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan modos de razonamiento explicito (thinking mode), soporte de audio ni function calling nativo mas alla de la compatibilidad con APIs externas.

## Casos de uso

- Analisis de capturas de pantalla en macOS: el modelo puede leer y describir el contenido de una ventana de aplicacion, incluyendo nombres de modelos, tamanos en disco y uso de GPU, como se verifico en las pruebas del autor con la app Astronomical.
- Asistencia conversacional local y privada: al ejecutarse integramente en el Mac del usuario mediante Astronomical, es adecuado para conversaciones con informacion sensible que no debe salir del dispositivo.
- Agente de codigo en local: mediante `astronomical launch claude --model Ornith-1.5-9B-MLX-6bit-vision` se puede levantar un agente de programacion que corre sobre el modelo sin conexion a servicios en la nube.
- Procesamiento de documentos escaneados o fotografias con texto: la torre de vision a bf16 completo permite extraer y resumir texto de imagenes en flujos de trabajo personales.
- Prototipado de aplicaciones multimodales: la compatibilidad con mlx-vlm y con las APIs de OpenAI y Anthropic facilita integrar el modelo en clientes existentes sin reescribir el codigo de inferencia.
- Evaluacion de modelos en Apple Silicon: sirve como banco de pruebas para medir latencia y consumo de memoria de un modelo de 9B multimodal cuantizado a 6 bits en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,21 GB para el modelo en 6 bits; la variante de 4 bits del mismo autor requiere 5,95 GB.
- Hardware objetivo: Apple Silicon (macOS 14 o posterior) con MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en Macs con memoria unificada de 16 GB o superior; en equipos de 8 GB la variante de 4 bits es la opcion recomendada por el autor.
- Despliegue: aplicacion Astronomical (descarga de unos 7,6 GB con verificacion de archivos), CLI `astronomical`, y libreria mlx-vlm en Python.
- Servidor de API local compatible con OpenAI y Anthropic para conectar clientes externos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-6bit-vision (este) | 9,41B | No disponible | Si (bf16, 456M) | MIT | Apple Silicon (MLX) |
| ornith-ai/Ornith-1.5-9B-MLX-6bit | No disponible | No disponible | No | MIT | Apple Silicon (MLX) |
| ahmedihamdy/Ornith-1.5-9B-MLX-4bit-vision | No disponible | No disponible | Si | MIT | Apple Silicon (MLX) |
| ornith-ai/Ornith-1.5-9B (base) | No disponible | No disponible | Si | MIT | Multiples |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento ni especificaciones de modelos de otras familias que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo declara soporte para ingles; el rendimiento en castellano no esta verificado.
- Es un build comunitario, no una release oficial de ornith-ai; la responsabilidad del ensamblaje recae en el autor del repositorio.
- La cuantizacion a 6 bits puede degradar la calidad respecto al modelo base en bf16, aunque los pesos de texto no se han recuantizado respecto a la fuente.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la descripcion de imagenes ambiguas o de baja calidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia MIT permite uso comercial, pero conviene revisar los terminos del repositorio base ornith-ai/Ornith-1.5-9B para confirmar condiciones adicionales.
- Dependencia de MLX y Apple Silicon: no es desplegable en GPU NVIDIA ni en entornos Linux convencionales sin conversion adicional.
- La model card no especifica la longitud de contexto, lo que dificulta planificar casos de uso con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-9B-MLX-6bit-vision
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Version 6 bits sin vision: https://huggingface.co/ornith-ai/Ornith-1.5-9B-MLX-6bit
- Variante 4 bits con vision: https://huggingface.co/ahmedihamdy/Ornith-1.5-9B-MLX-4bit-vision
- Aplicacion Astronomical: https://getastronomical.com/
- Documentacion de la API local: https://getastronomical.com/local-api.html
