# Gtfddgy7hh/juggernaut-reborn-s25-npu

## Resumen

Juggernaut Reborn S25 NPU es una compilación del modelo de difusión Juggernaut Reborn (basado en Stable Diffusion 1.5, creado por KandooAI) para ejecución en la NPU de un dispositivo móvil concreto: el Snapdragon 8 Elite for Galaxy (SM8750, HTP v79) que monta el Samsung Galaxy S25. El autor del repositorio, Gtfddgy7hh, no ha reentrenado ni modificado los pesos: únicamente ha convertido el modelo original a binarios de contexto QNN en fp16 mediante Qualcomm AI Hub (QAIRT 2.50), de modo que la inferencia se ejecuta en la unidad de procesamiento neuronal del teléfono en lugar de en CPU o GPU.

El paquete incluye tres componentes clásicos de un pipeline de difusión (encoder de texto CLIP, UNet y decodificador VAE) más una variante adicional para generación en formato retrato de 512x768 con soporte de ControlNet v1.1 canny. Cada componente se distribuye tanto en formato ONNX como en binarios QNN nativos (`.bin`), con interfaces de entrada/salida documentadas explícitamente en la model card.

La relevancia de esta ficha es acotada pero concreta: se trata de un artefacto de despliegue on-device orientado a un único SoC, no de un modelo generalista. Su interés práctico está en la generación de imágenes local en el Galaxy S25 sin conexión a la nube, y en servir como referencia de cómo se empaqueta un SD 1.5 para la NPU Hexagon. El repositorio tiene 4,8 GB, cero descargas y cero likes en el momento de la consulta, y la licencia es CreativeML Open RAIL-M heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP text encoder + VAE), compilada a QNN para NPU Hexagon |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; el text encoder acepta 77 tokens) |
| Tipos de cuantizacion | fp16 (binarios QNN); ONNX en precision original |
| Idiomas soportados | no disponible (el prompt de texto se procesa con CLIP, predominantemente ingles) |
| Licencia | CreativeML Open RAIL-M (hereda ademas los terminos del modelo original en Civitai) |
| Formato de pesos | binarios QNN de contexto (`.bin`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion 1.5, una arquitectura de difusion latente con un UNet como denoiser, un encoder de texto CLIP que proyecta el prompt a embeddings de 768 dimensiones y un VAE que decodifica el latente a imagen RGB. El text encoder recibe tokens int32 de forma `[1,77]` y devuelve `[1,77,768]`; el UNet opera sobre latentes en layout NHWC de forma `[1,64,64,4]` con timestep `[1,1]` y embeddings de texto como entradas; el VAE decodifica el latente a una imagen `[1,512,512,3]` en rango 0..1, con el factor de escala 0,18215 aplicado internamente. La variante de retrato usa un UNet con latentes `[1,96,64,4]` y doce residuales de ControlNet (`d0`..`d11`) mas una salida `mid`, con un parametro `control_scale` que debe ponerse a 0 cuando no se usa ControlNet.

No hay entrenamiento adicional ni ajuste fino en este repositorio: los pesos son los de Juggernaut Reborn sin cambios, y la unica transformacion es la conversion de formato a QNN fp16 mediante Qualcomm AI Hub. El ControlNet incluido es `control_v11p_sd15_canny` de lllyasviel, tambien sin modificacion de pesos. No se dispone de informacion sobre el dataset de entrenamiento original de Juggernaut Reborn en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512 en el pipeline base.
- Generacion en formato retrato 512x768 con el pipeline extendido.
- Control de composicion mediante ControlNet v1.1 canny (mapa de bordes como condicionamiento).
- Ejecucion on-device en la NPU Hexagon del Snapdragon 8 Elite for Galaxy, sin necesidad de GPU dedicada ni de conexion a la nube.
- Inferencia con pesos en fp16, lo que reduce el uso de memoria frente a fp32.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- No dispone de modo thinking, vision (mas alla del condicionamiento ControlNet) ni audio.
- Capacidades multilingues: no documentadas; CLIP de SD 1.5 esta entrenado principalmente en ingles.

## Casos de uso

- Generacion de imagenes local en el Galaxy S25: el paquete esta compilado especificamente para el SoC SM8750 (HTP v79), de modo que la inferencia se ejecuta en la NPU del telefono sin enviar prompts a servidores externos, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Prototipado de apps de imagen generativa on-device: un desarrollador puede integrar los binarios QNN en una aplicacion Android y validar el rendimiento real de la NPU antes de invertir en infraestructura en la nube.
- Edicion guiada por boceto con ControlNet canny: el pipeline de 512x768 acepta un mapa de bordes `[1,768,512,3]` en rango 0..1, lo que permite convertir un dibujo o contorno en una imagen final respetando la composicion original.
- Generacion de retratos y avatares: la variante 512x768 esta pensada para formato vertical, adecuado para fotos de perfil y contenido para redes sociales generado en el propio dispositivo.
- Referencia tecnica para empaquetado QNN: el repositorio documenta las formas de entrada y salida de cada submodelo, lo que lo convierte en un ejemplo util para quien necesite compilar otros modelos de difusion para Hexagon.
- Demos offline y entornos sin conectividad: al no depender de red, puede usarse en escenarios de campo, eventos o dispositivos aislados donde la generacion en la nube no es viable.
- Pruebas de concepto de IA generativa embebida: util para evaluar latencia, consumo y calidad de un SD 1.5 en un movil de gama alta antes de decidir si merece la pena desplegar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FID, CLIP score), latencia ni throughput para la NPU.

## Requisitos de hardware

- SoC objetivo: Snapdragon 8 Elite for Galaxy (SM8750), HTP v79. La compilacion esta limitada a este chip; no se garantiza funcionamiento en otros Snapdragon ni en otras NPU.
- Memoria: el repositorio ocupa 4,8 GB; los binarios QNN en fp16 deben residir en memoria del dispositivo durante la inferencia, aunque el reparto exacto entre RAM y memoria de la NPU no esta documentado.
- GPU dedicada: no aplica; el modelo esta pensado para la NPU del telefono. No se proporcionan instrucciones para ejecucion en A100, H100 o RTX 4090.
- Consumer GPU: no es el objetivo del paquete; para ejecutar el SD 1.5 original en una GPU de consumo habria que usar los pesos originales de Juggernaut Reborn, no estos binarios.
- Opciones de despliegue: runtime QNN de Qualcomm (QAIRT 2.50) en Android; los ficheros ONNX pueden servir como referencia o para otras herramientas, pero no estan optimizados para vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juggernaut Reborn S25 NPU | no disponible (SD 1.5) | 77 tokens de prompt | QNN `.bin` + ONNX | CreativeML Open RAIL-M | Hugging Face (0 descargas) |
| Juggernaut Reborn (original, KandooAI) | no disponible (SD 1.5) | 77 tokens de prompt | safetensors (Civitai) | Terminos de Civitai | Civitai |
| Stable Diffusion 1.5 (CompVis/Runway) | ~860 M (UNet) | 77 tokens de prompt | safetensors, ONNX | CreativeML Open RAIL-M | Hugging Face |
| ControlNet v1.1 canny (lllyasviel) | no disponible | 77 tokens de prompt | safetensors | OpenRAIL | Hugging Face |

La comparativa se limita a los modelos de la misma familia porque el repositorio es una recompilacion, no un modelo nuevo. Frente al SD 1.5 original, la diferencia practica es el formato de despliegue (QNN frente a safetensors) y el publico objetivo (NPU movil frente a GPU). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Compatibilidad restringida: los binarios QNN estan compilados exclusivamente para Snapdragon 8 Elite for Galaxy (SM8750, HTP v79); no funcionaran en otros SoC ni en versiones anteriores de Hexagon.
- Licencia: CreativeML Open RAIL-M impone restricciones de uso basadas en casos (no uso para vigilancia masiva, discriminacion, etc.) y exige el cumplimiento de los terminos del modelo original en Civitai, que prohiben la venta del modelo.
- Atribucion obligatoria: la model card exige dar credito a KandooAI como autor del modelo original.
- Riesgo de sesgos y alucinacion visual: como todo SD 1.5, puede generar imagenes estereotipadas, anatomia incorrecta o contenido no solicitado; no hay filtros de seguridad documentados en el paquete.
- Idioma: el encoder CLIP de SD 1.5 esta entrenado principalmente en ingles, por lo que los prompts en castellano pueden producir resultados de menor calidad.
- Sin mantenimiento ni comunidad: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion externa y de soporte.
- Sin datos de rendimiento: no hay metricas de latencia ni de calidad que permitan estimar el coste real en produccion.
- Repositorio de autor unico sin verificacion: la conversion no ha sido auditada por Qualcomm ni por KandooAI, por lo que la integridad de los binarios no esta garantizada por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gtfddgy7hh/juggernaut-reborn-s25-npu
- Modelo original en Civitai: https://civitai.com/models/46422/juggernaut?modelVersionId=274039
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- ControlNet v1.1 canny: https://huggingface.co/lllyasviel/control_v11p_sd15_canny
- Qualcomm AI Hub (herramienta de compilacion citada): no disponible en la informacion proporcionada
- Paper o blog de Juggernaut Reborn: no disponible en la informacion proporcionada
