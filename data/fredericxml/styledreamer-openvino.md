# fredericxml/styledreamer-openvino

## Resumen

StyleDreamer OpenVINO es un conjunto de grafos OpenVINO para transferencia de estilo de peinado basada en referencia (reference-based hairstyle transfer). El modelo toma dos tensores normalizados de cara/pelo de forma `(1, 3, 256, 256)` y aplica el peinado de una imagen de referencia sobre una imagen objetivo. Lo desarrolla el usuario fredericxml y se distribuye como pipeline de `image-to-image` en formato OpenVINO, con dos perfiles de pesos: estándar en FP16 y comprimido en precisión mixta INT4/INT8/FP16.

El modelo se apoya en componentes de StyleGAN2 y pSp (pixel2style2pixel), siguiendo el método de investigación de transferencia de peinado de Šubrtová, Čech y Franc (FG 2021). El pipeline de servicio incluye detección facial S3FD, estimación de landmarks FAN y alineación con dlib, lo que permite integrarlo en un flujo completo de procesamiento de imagen.

La relevancia actual del proyecto reside en su enfoque de despliegue: la compresión NNCF reduce la extensión de los pesos del grafo de transferencia en aproximadamente un 63,17 % (de 590.370.502 bytes en FP16 a 217.460.993 bytes en el perfil comprimido), lo que facilita la inferencia en CPU. Cabe señalar que estas cifras describen metadatos del grafo exportado, no mediciones de velocidad de inferencia ni de calidad visual. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleGAN2 + pSp (pixel2style2pixel) para transferencia de imagen a imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (perfil estandar) y precision mixta INT4/INT8/FP16 (perfil comprimido) |
| Idiomas soportados | no disponible (no aplica; tarea de imagen) |
| Licencia | no disponible |
| Formato de pesos | grafos OpenVINO (IR) |
| Tamano del repo | 1.0 GB |
| Resolucion de entrada | 256 x 256, 3 canales, dos tensores normalizados |
| Componentes auxiliares | S3FD (deteccion facial), FAN (landmarks), dlib (alineacion) |

## Arquitectura y entrenamiento

La arquitectura combina componentes de StyleGAN2 y pSp para una tarea de transferencia de imagen a imagen. El grafo de transferencia recibe dos tensores normalizados de cara/pelo con forma `(1, 3, 256, 256)`: uno correspondiente a la imagen objetivo y otro a la referencia de peinado. El pipeline de servicio se completa con detección facial S3FD, estimación de landmarks FAN y alineación mediante dlib, que preparan las entradas antes de la inferencia.

El método subyacente adapta la investigación de transferencia de peinado basada en referencia de Šubrtová, Čech y Franc (FG 2021). No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino preferencial, dado que no es un modelo de lenguaje. La innovación técnica destacable es la exportación a OpenVINO con compresión NNCF: el perfil comprimido en precisión mixta INT4/INT8/FP16 reduce la extensión de los pesos del grafo de transferencia en aproximadamente un 63,17 % respecto al perfil FP16, y es el perfil por defecto en la implementación de servicio en CPU.

## Capacidades

- Transferencia de estilo de peinado basada en referencia sobre imágenes de cara de 256 x 256 píxeles.
- Procesamiento de imagen a imagen con dos entradas (objetivo y referencia).
- Detección facial integrada en el pipeline mediante S3FD.
- Estimación de landmarks faciales mediante FAN.
- Alineación facial mediante dlib.
- Inferencia optimizada para CPU a través de OpenVINO.
- Dos perfiles de pesos seleccionables: FP16 (estándar) y precisión mixta INT4/INT8/FP16 (comprimido).
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.

## Casos de uso

- Prueba virtual de peinados en aplicaciones de belleza: el modelo permite al usuario subir una foto de referencia con el peinado deseado y aplicarlo sobre su propia imagen, gracias a la transferencia basada en referencia con entradas de 256 x 256.
- Edición fotográfica de retratos: integración en herramientas de retoque para modificar el peinado de un retrato manteniendo la identidad facial, usando el pipeline de detección y alineación incluido.
- Generación de contenido para salones de peluquería: catálogos visuales donde el cliente ve cómo le quedaría un corte antes de realizarlo, con el perfil comprimido por defecto para servir en CPU.
- Prototipado de investigación en transferencia de imagen: el repositorio de modelo incluye conversión, optimización y evaluación, lo que permite reproducir experimentos de compresión NNCF sobre StyleGAN2/pSp.
- Despliegue en entornos sin GPU: el perfil comprimido en precisión mixta y la exportación OpenVINO permiten ejecutar la inferencia en servidores CPU, reduciendo la huella de pesos a unos 217 MB.
- Aplicaciones móviles o de borde con OpenVINO: la reducción de tamaño del grafo de transferencia facilita empaquetar el modelo en dispositivos con almacenamiento limitado, aunque no se han publicado mediciones de latencia.
- Servicio de API alojada: el espacio de inferencia en Hugging Face Spaces permite consumir el modelo como API para integraciones de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los valores de extensión de pesos describen metadatos del grafo exportado y no constituyen mediciones de velocidad de inferencia ni de calidad visual. Tampoco se establece equivalencia de calidad de transferencia, preservación de identidad o rendimiento de despliegue entre los perfiles estándar y comprimido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está orientado a CPU mediante OpenVINO; el perfil comprimido ocupa aproximadamente 217 MB de pesos y el estándar unos 590 MB.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU; el foco es la inferencia en CPU con OpenVINO.
- Cabe en GPU de consumo: no disponible, aunque por tamaño de pesos (217-590 MB) cabría en cualquier GPU de consumo moderna; no se confirma compatibilidad.
- Opciones de despliegue: OpenVINO (runtime nativo), con backend propio de carga de modelo y procesamiento de imagen, y API alojada en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles. La model card advierte que la comparación de extensión de grafos no mide rendimiento de despliegue.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El autor cita como base metodológica la investigación de Šubrtová, Čech y Franc (FG 2021) sobre transferencia de peinado, pero no se ofrecen datos de parámetros, contexto ni rendimiento de alternativas que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StyleDreamer OpenVINO | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; es un caveat crítico para producción.
- Los componentes auxiliares (redes de detección y landmarks) y los datos de landmarks tienen procedencia y términos de uso separados, recogidos en el archivo THIRD_PARTY_NOTICES.md.
- No se han publicado mediciones de calidad visual, preservación de identidad ni rendimiento de inferencia; la reducción de tamaño del 63,17 % no garantiza calidad equivalente.
- El modelo trabaja a resolución fija de 256 x 256, lo que limita el detalle en imágenes de alta resolución.
- No hay información sobre sesgos demográficos en la transferencia de peinado (por ejemplo, según tipo de pelo, etnia o género).
- Riesgo de alucinación visual: como modelo generativo StyleGAN2, puede producir artefactos o inconsistencias en la zona del pelo y la cara.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validación externa.
- No se documentan idiomas ni capacidades de texto; no debe emplearse fuera de la tarea de transferencia de imagen.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/fredericxml/styledreamer-openvino)
- [Repositorio StyleDreamer Model (entrenamiento, conversion, optimizacion y evaluacion)](https://github.com/fredericxml/styledreamer-model)
- [Repositorio StyleDreamer Backend (carga de modelo y procesamiento de imagen)](https://github.com/fredericxml/styledreamer-backend)
- [Demo de inferencia alojada (Hugging Face Spaces)](https://huggingface.co/spaces/fredericxml/styledreamer-inference)
- [Avisos de terceros (THIRD_PARTY_NOTICES.md)](https://huggingface.co/fredericxml/styledreamer-openvino/blob/main/THIRD_PARTY_NOTICES.md)
