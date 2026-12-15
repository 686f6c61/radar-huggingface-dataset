# neeved/NeevVision-IVDF-v2

## Resumen

NeevVision-IVDF-v2 es un modelo de clasificacion de imagenes desarrollado por el usuario neeved y publicado en Hugging Face, especializado en deteccion de deepfakes y manipulacion facial (face forgery, face swap). Se trata de un clasificador binario o multiclase orientado a la identificacion de rostros sinteticos o manipulados, una tarea de creciente relevancia ante la proliferacion de contenido generado por IA en redes sociales, medios y contextos de verificacion.

El modelo se construye sobre una arquitectura hibrida denominada `neevvision_dinov3_convnext`, que combina caracteristicas de DINOv3 (representaciones auto-supervisadas de tipo transformer) con bloques convolucionales ConvNeXt, un patron habitual para tareas de analisis forense de imagenes donde se necesita capturar tanto texturas de bajo nivel como patrones semanticos globales. Cuenta con aproximadamente 54,1 millones de parametros y se distribuye en formatos safetensors y ONNX, con codigo personalizado (`custom_code`) que requiere confiar en el repositorio remoto para su carga.

Es relevante ahora porque la deteccion de deepfakes se ha convertido en una necesidad operativa para plataformas, medios y equipos de moderacion, y este modelo ofrece una solucion ligera (0,2 GB de repositorio) desplegable en infraestructura modesta. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `neevvision_dinov3_convnext` (hibrida DINOv3 + ConvNeXt) |
| Parametros totales | 54.119.844 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors, ONNX |
| Pipeline | image-classification |
| Tamano del repositorio | 0,2 GB |
| Libreria | transformers (con `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `neevvision_dinov3_convnext`, una combinacion de un backbone DINOv3 (familia de modelos auto-supervisados basados en transformer, desarrollada por Meta AI) con componentes ConvNeXt (redes convolucionales modernas inspiradas en transformers). Este diseno hibrido busca aprovechar las representaciones semantica de alto nivel de DINOv3 junto con la sensibilidad a artefactos locales y texturas que aportan las capas convolucionales, algo especialmente util en deteccion de manipulacion facial, donde las huellas forenses suelen aparecer en bordes, zonas de fusion y ruido de alta frecuencia.

No se dispone de informacion publica sobre el dataset de entrenamiento, el numero de tokens o imagenes procesadas, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o aumento de datos especifico. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que por otra parte no aplican a un clasificador de imagenes. El modelo se carga mediante `transformers` con codigo personalizado, lo que implica que la definicion de la arquitectura reside en el propio repositorio.

## Capacidades

- Clasificacion de imagenes orientada a deteccion de deepfakes y manipulacion facial (face forgery, face swap).
- Extraccion de caracteristicas (`feature-extraction`) ademas de la clasificacion final, segun los tags del repositorio.
- Compatible con el pipeline `image-classification` de `transformers`.
- Exportacion a ONNX para inferencia optimizada en entornos de produccion.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes, modo thinking, audio ni multilingues, al tratarse de un clasificador de vision.
- No consta soporte de function calling ni de razonamiento multi-paso.

## Casos de uso

- Moderacion de contenido en plataformas sociales: el modelo puede analizar imagenes subidas por usuarios y marcar rostros potencialmente sinteticos o manipulados antes de su publicacion, gracias a su tamano reducido (54M de parametros) que permite inferencia en CPU o GPU de gama media.
- Verificacion periodistica de imagenes: redacciones y equipos de fact-checking pueden integrar el clasificador como primera criba para priorizar la revision humana de fotos sospechosas en contexto de noticias de ultima hora.
- Deteccion de fraude en verificacion de identidad (KYC): el modelo puede emplearse como capa adicional para detectar intentos de suplantacion mediante face swap en procesos de onboarding remoto.
- Analisis forense en investigaciones: peritos y equipos de seguridad pueden usar el modelo junto con herramientas de analisis de metadatos para localizar indicios de manipulacion facial en material audiovisual incautado.
- Filtrado en pipelines de datos de entrenamiento: equipos de IA pueden aplicar el clasificador para depurar datasets de imagenes faciales y eliminar muestras sinteticas antes de entrenar modelos de reconocimiento facial.
- Sistemas de alerta en plataformas de citas o redes profesionales: deteccion temprana de perfiles falsos que emplean fotos generadas por IA para reducir el riesgo de estafas sentimentales o fraude financiero.
- Integracion en flujos ONNX de baja latencia: al distribuirse en ONNX, puede desplegarse en servicios de inferencia en el borde o en contenedores sin dependencias pesadas de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precision FP32 para un modelo de 54M de parametros, y menos de 0,5 GB en FP16 o INT8. El repositorio completo ocupa 0,2 GB, lo que sugiere pesos ya compactados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3050, RTX 4060 o superiores funcionan sin problema. En A100 o H100 el modelo estara infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), ONNX Runtime, y potencialmente servidores de inferencia que soporten ONNX. No consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeevVision-IVDF-v2 | 54,1M | no aplica | Deteccion de deepfake facial | other (gated) | Hugging Face, acceso restringido |
| Modelos de deteccion de deepfakes basados en EfficientNet (familia generica) | 5-20M | no aplica | Deteccion de imagenes sinteticas | variable | Publicos en Hugging Face |
| Modelos basados en ViT de deteccion de manipulacion facial | 80-300M | no aplica | Clasificacion forense facial | variable | Publicos y privados |

No se dispone de datos comparativos de rendimiento (accuracy, AUC, F1) entre este modelo y alternativas, por lo que la comparativa se limita a parametros, licencia y disponibilidad. No se identifican en la informacion proporcionada modelos directamente equivalentes con los que comparar metricas.

## Limitaciones y advertencias

- Licencia `other` con acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face antes de la descarga, y las condiciones concretas de uso comercial no estan detalladas en la informacion disponible. Verificar los terminos antes de cualquier despliegue en produccion.
- Requiere `custom_code` y `trust_remote_code=True`: la carga ejecuta codigo del repositorio, lo que implica un riesgo de seguridad y obliga a auditar el codigo antes de usarlo en entornos sensibles.
- Riesgo de alucinacion en clasificacion: como todo clasificador, puede producir falsos positivos y falsos negativos, especialmente ante imagenes comprimidas, de baja resolucion o con artefactos de compresion JPEG que se confunden con huellas de manipulacion.
- Sesgos conocidos: no se documentan sesgos demograficos, pero los modelos de deteccion facial suelen tener peor rendimiento en rostros de determinados grupos etnicos, con iluminacion adversa o con oclusiones; conviene validar en el dominio objetivo.
- Sin informacion sobre el dataset de entrenamiento: no es posible evaluar la cobertura de tecnicas de manipulacion (face swap, reenactment, generacion completa) ni la generalizacion a generadores recientes.
- Modelo de vision sin capacidades de lenguaje: no debe usarse para tareas de texto, razonamiento o agentes.
- Sin benchmarks publicados: el rendimiento real en produccion es desconocido y debe medirse con un conjunto de validacion propio.
- Cero descargas y cero likes en el momento de la consulta: el modelo es muy reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/neeved/NeevVision-IVDF-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
