# AmaLS367/MiniMax-H3-Pruned-AmaFloat

## Resumen

MiniMax-H3-Pruned-AmaFloat es una version podada y recomprimida del modelo de generacion de video MiniMax H3, publicada por el usuario AmaLS367 en el formato propietario AmaFloat. Se trata de un derivado del archivo BF16 podado distribuido por Comfy-Org, que a su vez parte del modelo base MiniMaxAI/MiniMax-H3 de MiniMax. El modelo resuelve el problema de huella de almacenamiento y de memoria en disco: reduce el peso de 40,2 GB en BF16 a 27,9 GB en AmaFloat, manteniendo una reconstruccion exacta a BF16 de cada tensor justo antes de su ejecucion.

La relevancia de esta publicacion es acotada: no es un lanzamiento oficial de MiniMax, tiene cero descargas y cero likes, y sus archivos no han sido validados mediante generacion real, por lo que no existen cifras de VRAM ni de velocidad. El autor verifica bit a bit la equivalencia con el archivo BF16 podado de Comfy-Org, pero la propia poda AdaLN ya introduce cambios respecto al H3 completo de 33B.

El formato AmaFloat exige nodos personalizados en ComfyUI y un controlador NVIDIA 550 o superior; el cargador estandar de ComfyUI no puede leer estos archivos y no existe version Diffusers. La licencia MiniMax H3 Community License Agreement excluye expresamente la Union Europea, Reino Unido, Corea del Sur y Estados Unidos, tanto para los pesos como para los videos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (texto y audio-video); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el modelo completo H3 tiene 33B segun la model card; el recuento de la version podada no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica como contexto de texto; la especificacion de duracion o resolucion de video no se detalla) |
| Tipos de cuantizacion | AmaFloat (compresion sin perdida con reconstruccion a BF16 por capa); BF16 como referencia upstream |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | AmaFloat (.amaf.safetensors), formato propietario con extension safetensors; BF16 upstream en Comfy-Org |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un sistema de difusion para generacion de video, con variantes de flujo de trabajo para texto y primer/ultimo fotograma a video (fl2va) y para video de referencia (ref2va). El archivo deriva del modelo podado de Comfy-Org, que aplica una poda de tipo AdaLN respecto al MiniMax H3 completo de 33B; la model card no detalla la arquitectura interna del transformer de difusion, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste como RLHF o DPO.

La innovacion tecnica del derivado es el formato AmaFloat: los pesos permanecen comprimidos en disco y cada capa se restaura a sus valores BF16 exactos justo antes de ejecutarse. El autor afirma haber decodificado y comparado todos los tensores de ambos archivos con el fichero BF16 podado de Comfy-Org y obtener identidad bit a bit. La compresion es sin perdida respecto a ese fichero podado, no respecto al H3 completo, ya que la poda modifica ligeramente el modelo. No se menciona decodificacion especulativa, atencion lineal ni otras tecnicas de aceleracion.

## Capacidades

- Generacion de video a partir de texto con el flujo fl2va.
- Generacion de video condicionada por primer y ultimo fotograma (first/last frame to video).
- Generacion de video a partir de video de referencia (ref2va).
- Generacion de audio-video, segun la etiqueta text-to-audio-video de la model card.
- Carga de pesos comprimidos con reconstruccion BF16 por capa mediante nodos AmaFloat en ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio independiente; el modelo es un generador de medios, no un modelo de lenguaje.

## Casos de uso

- Generacion de clips de video en ComfyUI: sustitucion directa del cargador de difusion por el nodo AmaFloat Load Compressed Model para reutilizar los flujos de trabajo habituales de MiniMax H3 con un 30,6 % menos de peso en disco.
- Almacenamiento de modelos en estaciones de trabajo con cuotas de disco ajustadas: los 27,9 GB frente a 40,2 GB permiten mantener varias variantes (fl2va y ref2va) en el mismo volumen sin renunciar a la fidelidad BF16.
- Prototipado de interpolar primer y ultimo fotograma: el flujo fl2va es adecuado para generar transiciones entre dos imagenes fijas en piezas cortas de video.
- Creacion de video guiado por referencia visual: el flujo ref2va permite mantener consistencia de estilo o de personaje a partir de un video de referencia, util en produccion de contenido con identidad visual fija.
- Distribucion de pesos en entornos con ancho de banda limitado: la compresion sin perdida reduce el coste de transferencia de 40,2 GB a 27,9 GB por archivo.
- Integracion en pipelines de generacion audiovisual: la etiqueta text-to-audio-video indica que el modelo puede producir pistas audiovisuales conjuntas, aplicable a piezas promocionales cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se han publicado mediciones de VRAM, velocidad de generacion ni latencia: el autor indica explicitamente que los archivos no se han ejecutado aun en generacion. El dato de rendimiento disponible es exclusivamente el tamano de los pesos: 27,9 GB en AmaFloat frente a 40,2 GB en BF16, con verificacion tensor a tensor contra el archivo BF16 podado de Comfy-Org.

## Requisitos de hardware

- VRAM estimada: no disponible; no hay mediciones de ejecucion. Como referencia de descarga, los pesos ocupan 27,9 GB, por lo que se necesita al menos esa capacidad de memoria, mas el margen para el encoder de texto, los VAE y los activaciones intermedias.
- GPU recomendadas: no disponibles. El autor senala que 27,9 GB cabe teoricamente en los 32 GB de una RTX 5090, pero esa tarjeta no ha sido probada.
- Compatibilidad con GPU de consumo: no confirmada. La unica afirmacion es la comparacion con los 32 GB de la RTX 5090 sin test empirico.
- Requisitos de plataforma: GPU NVIDIA con controlador 550 o superior, en Windows o Linux, y nodos de AmaFloat instalados en ComfyUI.
- Opciones de despliegue: exclusivamente ComfyUI con los nodos personalizados de AmaFloat. El cargador estandar de ComfyUI no puede leer estos archivos; no existe version Diffusers del modelo podado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y peso | Licencia | Estado en la informacion |
|---|---|---|---|---|
| MiniMax-H3-Pruned-AmaFloat | No disponible (base H3 de 33B) | AmaFloat, 27,9 GB | MiniMax H3 Community License | Disponible en este repo |
| MiniMax-H3-AmaFloat (completo) | 33B | AmaFloat | MiniMax H3 Community License | Mencionado en la model card |
| MiniMax-H3 podado BF16 (Comfy-Org) | No disponible | BF16, 40,2 GB | MiniMax H3 Community License | Referencia de verificacion |
| MiniMaxAI/MiniMax-H3 (base) | 33B | No disponible | MiniMax H3 Community License | Modelo base upstream |

No se dispone de datos de rendimiento comparativo entre estas variantes, ni de modelos alternativos de generacion de texto a video con cifras verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion territorial: la licencia excluye la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, y la exclusion se aplica tanto a los pesos como a los videos generados con ellos. Esto invalida el uso en Espana.
- Uso comercial: los productos y servicios con mas de 20 millones de dolares de ingresos anuales requieren permiso escrito de MiniMax.
- Restricciones de uso adicionales en la Seccion V y el Exhibits A de la licencia, aplicables al usuario y a cualquier tercero al que se transfieran los archivos.
- No es un lanzamiento oficial de MiniMax; los pesos originales son de MiniMax y los archivos podados de Comfy-Org.
- Riesgo de reproducibilidad: no existen pruebas de generacion publicadas con estos archivos; el rendimiento visual, la calidad del video y los requisitos de VRAM reales no estan validados.
- La poda AdaLN implica divergencia respecto al H3 completo; la garantia de "sin perdida" solo se aplica frente al archivo BF16 podado intermedio.
- Dependencia de software propietario y fragil: formato AmaFloat con nodos propios, controlador NVIDIA 550 o superior y ausencia de soporte en el cargador estandar de ComfyUI ni en Diffusers.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a cualquier modelo generativo de video y no evaluados en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Version completa en AmaFloat: https://huggingface.co/AmaLS367/MiniMax-H3-AmaFloat
- Archivos podados BF16 de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Instalacion de nodos ComfyUI: https://github.com/AmaLS367/AmaFloat/blob/master/comfyui/README.md#-install
- Imagen de avatar: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat/resolve/main/assets/amafloat-avatar.webp (referencia en la model card)
- Peso fl2va: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat/resolve/main/minimax_h3_fl2va_pruned_bf16.amaf.safetensors
- Peso ref2va: https://huggingface.co/AmaLS367/MiniMax-H3-Pruned-AmaFloat/resolve/main/minimax_h3_ref2va_pruned_bf16.amaf.safetensors
