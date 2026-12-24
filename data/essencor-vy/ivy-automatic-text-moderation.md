# essencor-vy/Ivy-Automatic-Text-Moderation

## Resumen

Ivy-Automatic-Text-Moderation es un modelo de clasificacion de texto para moderacion de contenido desarrollado por el usuario de Hugging Face essencor-vy. Se trata de un ajuste fino del modelo KoalaAI/Text-Moderation, del que hereda la arquitectura y lo amplia con una decima categoria: SPI (Sharing Personal Information), orientada a detectar texto que comparte, solicita o utiliza como amenaza informacion personal (PII).

El modelo resuelve la necesidad de clasificar automaticamente contenido en ingles en categorias de riesgo (odio, acoso, contenido sexual, autolesion, violencia, etc.) mediante una unica pasada de clasificacion de texto con umbrales de activacion por etiqueta. Su relevancia reciente radica en que se distribuye en formato ONNX cuantizado en int8, lo que reduce el tamano del repositorio a 0,1 GB y facilita su despliegue en entornos de produccion con requisitos de latencia y memoria contenidos.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni datos de entrenamiento detallados en la ficha disponible. El modelo unicamente soporta ingles y se publica bajo licencia OpenRAIL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (heredada del modelo base KoalaAI/Text-Moderation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenRAIL |
| Formato de pesos | ONNX (cuantizado en int8) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura DeBERTa-v3 de clasificacion de texto, segun los tags de la ficha, y parte de KoalaAI/Text-Moderation como modelo base. Sobre esa base se ha incorporado una decima etiqueta en la cabeza de clasificacion para detectar la comparticion o solicitud de informacion personal (SPI), ampliando las nueve categorias originales del modelo base.

La ficha no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican hiperparametros del ajuste fino. El unico dato tecnico de entrenamiento inferible es la metrica declarada en la metadata (accuracy) y la presencia de cuantizacion int8 en la version exportada a ONNX.

## Capacidades

- Clasificacion de texto en ingles en diez categorias de moderacion: Hate, Extreme Targeted Hate, Harassment, Safe (OK), Sexual, Sexual / Minors, Self-Harm, Violence, Graphic Violence y Sharing Personal Information (SPI).
- Deteccion basada en umbral: las etiquetas no seguras activan una senal de flag cuando la probabilidad supera 0,50; la etiqueta Safe (OK) no activa flag.
- Deteccion de PII: la categoria SPI cubre texto que comparte, solicita o amenaza con publicar informacion personal.
- Ejecucion en formato ONNX cuantizado en int8, apto para inferencia en CPU y en entornos de recursos limitados.
- Capacidades multilingues: no. El modelo esta declarado unicamente para ingles.
- No se declaran capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo estrictamente de clasificacion (text-classification).

## Casos de uso

- Moderacion de comentarios en plataformas: clasificar cada mensaje entrante en tiempo real y activar revision humana o bloqueo automatico cuando la probabilidad de alguna categoria supera 0,50, usando la inferencia ONNX int8 para mantener baja la latencia por peticion.
- Filtrado de chats para menores: la categoria Sexual / Minors permite marcar mensajes que puedan implicar contenido sexual con menores, un caso donde la deteccion temprana y el flag automatico son criticos.
- Proteccion de datos en soportes de atencion al cliente: la categoria SPI detecta mensajes en los que un usuario expone datos personales (como el nombre de su colegio o direccion), permitiendo tarjarlos antes de que se almacenen o se reenvien a terceros.
- Deteccion de amenazas con datos privados: la descripcion de SPI incluye el uso de informacion personal como amenaza (doxxing), util para moderar foros y redes sociales donde este patron es frecuente.
- Revision previa de publicaciones en comunidades: aplicar el clasificador como paso de pre-publicacion en pipelines de UGC para bloquear contenido de odio, acoso o violencia grafica antes de que se publique.
- Analisis de seguridad en datasets de entrenamiento: puntuar corpus de texto para identificar y depurar contenido dañino antes de usarlos en el entrenamiento de otros modelos.
- Integracion como servicio de moderacion en API: empaquetar el modelo ONNX en un microservicio que devuelva las etiquetas activadas y sus probabilidades, expuesto a multiples aplicaciones internas con un mismo perfil de riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La metadata declara la metrica accuracy, pero no se incluye ningun valor numerico ni comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio completo ocupa 0,1 GB, lo que indica que la inferencia en int8 es viable en entornos con muy poca memoria.
- GPU recomendadas: no se especifican. Al estar en ONNX int8, cabe en cualquier GPU consumer (por ejemplo, RTX 4060 o superiores) y probablemente tambien en CPU.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo cuantizado.
- Opciones de despliegue: ONNX Runtime es la ruta natural dado el formato de los pesos; la exportacion a otros runners no esta documentada en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivy-Automatic-Text-Moderation | no disponible | no disponible | Ingles | OpenRAIL | Hugging Face (ONNX int8) |
| KoalaAI/Text-Moderation (modelo base) | no disponible | no disponible | Ingles | no disponible | Hugging Face |
| Otros clasificadores DeBERTa-v3 de moderacion | no disponible | no disponible | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier contenido en otro idioma no esta cubierto por el entrenamiento declarado.
- La deteccion de SPI es un ajuste sobre un modelo previo; no se documenta tamano de muestras ni precision por clase, por lo que la tasa de falsos positivos de esta nueva categoria es desconocida.
- Los umbrales de flag (0,50) son fijos en la ficha y no hay guia de calibracion para dominios concretos.
- Riesgo de alucinacion o de clasificacion incorrecta inherente a un clasificador: la salida son probabilidades, no verdades absolutas, y requiere verificacion humana para acciones irreversibles.
- La licencia OpenRAIL incorpora restricciones de uso (uso responsable de IA); conviene revisar los terminos completos antes de integrarla en produccion comercial.
- No se documentan sesgos por raza, genero u otras poblaciones; en clasificadores de odio este punto es especialmente sensible.
- El numero de descargas es cero y el modelo es muy reciente (creado el 17 de diciembre de 2026), por lo que no existe validacion externa de su calidad.
- Los pesos se distribuyen unicamente en ONNX int8; la cuantizacion puede introducir perdida de precision respecto al modelo base sin cuantizar, y no se ofrecen metricas comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/essencor-vy/Ivy-Automatic-Text-Moderation
- Modelo base: https://huggingface.co/KoalaAI/Text-Moderation
