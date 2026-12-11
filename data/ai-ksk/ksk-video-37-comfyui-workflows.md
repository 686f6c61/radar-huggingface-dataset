# AI-KSK/ksk-video-37-comfyui-workflows

## Resumen

AI-KSK/ksk-video-37-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de acompanamiento del episodio 037 del canal AI-KSK, dedicado a la evaluacion de una implementacion no oficial de WAN 2.2-VACE dentro de ComfyUI. El repositorio documenta siete flujos de trabajo (texto a video, imagen a video, primer y ultimo fotograma, extension de video, referencia de doble imagen, edicion por referencia y control mas referencia) probados sobre la plataforma online RunningHub. No contiene pesos, no contiene ficheros JSON de flujos distribuibles y su tamano de repositorio es de 0.0 GB.

El interes del contenido reside en el analisis cualitativo de las capacidades reales de la implementacion no oficial de VACE sobre WAN 2.2: segun el autor, el modelo conserva la capacidad de repintado local de video, pero ve reducida su capacidad de referencia y el efecto del video de preprocesado (CN) resulta marginal. El repositorio incluye la transcripcion completa del video (generada por ASR) y referencias a subtitulos en cinco idiomas, pero no ofrece resultados cuantitativos ni artefactos ejecutables.

Dado que se trata de un repositorio de documentacion y no de un modelo, las secciones tecnicas de esta ficha se completan con "no disponible" cuando el dato no aparece en la informacion proporcionada, y se describe el modelo subyacente (WAN 2.2-VACE no oficial) unicamente en los terminos que el autor menciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo; se evalua una implementacion no oficial de WAN 2.2-VACE en ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8 (mencionado como opcion recomendada para los modelos VACE 2.2 en el flujo) |
| Idiomas soportados | no disponible (el contenido del repositorio esta en chino; se mencionan subtitulos en portugues de Brasil, coreano, japones y espanol) |
| Licencia | Apache-2.0 para el README y documentacion originales de AI-KSK; no se otorga ni modifica licencia de terceros |
| Formato de pesos | no disponible (el repositorio no incluye pesos; los modelos de terceros se obtienen por separado) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo evaluado ni su proceso de entrenamiento. Lo unico que se indica es que se trata de una implementacion no oficial de WAN 2.2-VACE, ejecutada en ComfyUI mediante un nodo VACE to video que sustituye a los nodos nativos del flujo original, y que emplea dos muestreadores con la mitad de pasos cada uno, siguiendo el esquema oficial. Se menciona el uso de SageAttention como acelerador y de cuantizacion GGUF Q8 para obtener mejores resultados.

No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas. El contenido del repositorio es fundamentalmente una evaluacion practica de flujos, no una model card tecnica.

## Capacidades

- Generacion de video a partir de texto (texto a video) mediante el nodo VACE to video.
- Generacion de video a partir de una imagen (imagen a video o referencia de imagen unica), con tres niveles de intensidad de control: video de control mas imagen de referencia (mayor fidelidad), solo video de control (intensidad media) y solo imagen de referencia (menor similitud).
- Generacion condicionada por primer y ultimo fotograma, usando el nodo de primer/ultimo fotograma de WAN VACE.
- Extension de video (outpainting) mediante mascara de repintado fuera del lienzo, con insercion opcional del primer fotograma como imagen de referencia para mejorar la estabilidad.
- Edicion local de video (repintado) reconociendo regiones en blanco y negro como zonas a regenerar.
- Edicion por referencia: se enmascara parte del sujeto y se regenera manteniendo el fondo inalterado.
- Control mas referencia: video de control para guiar la pose y una imagen de referencia para la apariencia.
- Soporte de ejecucion en plataforma online (RunningHub) con flujos sincronizados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Evaluacion de implementaciones no oficiales de VACE: el repositorio sirve como referencia para comparar el comportamiento de la version 2.2 frente a la version anterior, identificando que flujos funcionan y cuales fallan.
- Repintado local de video en produccion: util para eliminar o sustituir elementos concretos de un plano manteniendo el fondo intacto, aprovechando que la capacidad de edicion local es la que mejor se conserva segun el autor.
- Extension de encuadre (outpainting) para adaptar material rodado a formatos mas anchos, usando la mascara fuera de lienzo y el primer fotograma como referencia.
- Generacion de video a partir de una sola imagen para prototipado rapido de storyboards o pruebas de concepto en estudios pequenos.
- Interpolacion entre primer y ultimo fotograma para transiciones controladas en montaje.
- Guiado por pose con imagen de referencia para pruebas de vestuario o sustitucion de actores en previsualizacion, asumiendo las limitaciones de seguimiento del control descritas por el autor.
- Documentacion y formacion: la transcripcion y los enlaces a subtitulos en cinco idiomas permiten reutilizar el analisis como material didactico sobre flujos ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor realiza una evaluacion cualitativa de siete flujos, sin metricas numericas, y senala que la valoracion del modelo WAN 2.2 deberia hacerse a 720p con los parametros oficiales y multiples pruebas antes de extraer conclusiones estables.

## Requisitos de hardware

- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor ejecuta los flujos en la plataforma online RunningHub, no en hardware local.
- Opciones de despliegue: ComfyUI (local o en RunningHub); cuantizacion GGUF Q8 para los modelos VACE 2.2; aceleracion con SageAttention.
- Latencia y throughput: no disponibles; el autor indica que los tiempos de prueba son largos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-37-comfyui-workflows | Repositorio de documentacion y flujos | no aplica | no aplica | Apache-2.0 (solo documentacion) | Hugging Face, 0 descargas |
| WAN 2.2-VACE (implementacion no oficial) | Modelo de video | no disponible | no disponible | no disponible (segun autor) | Hugging Face, GGUF Q8 |
| magrief / phantom | Flujos de referencia de la comunidad | no disponible | no disponible | no disponible | Mencionados como alternativa para doble imagen de referencia |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni flujos JSON distribuibles; no es utilizable directamente para inferencia.
- La evaluacion es cualitativa y subjetiva, realizada por un unico autor y sin metricas reproducibles.
- Segun el autor, la capacidad de referencia del modelo esta reducida: los elementos se conservan pero la similitud con la imagen de referencia es baja.
- El efecto del video de preprocesado (CN) es "muy leve" en la version 2.2.
- En el flujo de control mas referencia, el resultado apenas sigue el video de control, aunque la similitud con la imagen de referencia es alta.
- La licencia Apache-2.0 cubre unicamente el README y la documentacion original; los modelos de terceros (WAN 2.2-VACE, SageAttention, magrief, phantom) se rigen por sus propias licencias y deben obtenerse por separado.
- El contenido esta redactado principalmente en chino y la transcripcion es una salida ASR con repeticiones y pausas, lo que puede introducir errores.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido de generacion de video, ni restricciones de uso comercial del modelo subyacente.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-37-comfyui-workflows
- Video en YouTube: https://www.youtube.com/watch?v=bX_2B_E7CBs
- Video en Bilibili: https://www.bilibili.com/video/BV1VY8qznE54/
- Plataforma de ejecucion online RunningHub: https://RunningHub.cn (codigo de invitacion mencionado: rh-v1111)
- Modelo WAN 2.2-VACE (implementacion no oficial): referenciado en Hugging Face, URL exacta no disponible en la informacion proporcionada
- Flujos magrief y phantom: mencionados como alternativas de la comunidad, URL no disponible
