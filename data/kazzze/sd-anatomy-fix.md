# Kazzze/sd-anatomy-fix

## Resumen

Anatomy Fix (`sd-anatomy-fix`) es una extension para AUTOMATIC1111, Forge y reForge, y un nodo personalizado para ComfyUI, que asiste en la correccion manual de errores de anatomia y detalle generados por modelos de difusion de imagenes. No es un modelo de pesos: es una herramienta de software (Python, TypeScript y React) que se integra en el flujo de trabajo de Stable Diffusion. Su enfoque es inverso al de ADetailer: en lugar de detectar regiones de forma automatica y regenerarlas, el usuario marca manualmente la zona problematica y especifica que deberia haber alli, y la herramienta dibuja un borrador guiado que el checkpoint cargado refina mediante un pase de inpainting.

El problema que aborda es concreto: los modelos de imagen fallan en la anatomia de forma predecible (dedos de mas o fusionados, ojos asimetricos, dientes torcidos, detalles pareados de vestuario o equipo que no coinciden). Regenerar la zona suele producir un error distinto en lugar de corregir el original. Anatomy Fix resuelve esto imponiendo el conteo, la posicion y la simetria mediante trazos del usuario y plantillas geometricas, de modo que el modelo solo tiene que integrar el borrador en la imagen.

La version documentada es la 0.2.0, publicada como espejo del repositorio GitHub `KazeKaze93/sd-anatomy-fix`. El repositorio de Hugging Face tiene un tamano de 0.0 GB y cero descargas, lo que sugiere que el contenido principal reside en GitHub y que este espacio actua unicamente como punto de distribucion o referencia. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: extension de software, no un modelo neuronal con pesos propios |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (no distribuye pesos; depende del checkpoint cargado por el usuario) |

## Arquitectura y entrenamiento

Anatomy Fix no entrena ni distribuye pesos. Es una capa de herramienta que opera sobre el checkpoint que el usuario tenga cargado en AUTOMATIC1111, Forge, reForge o ComfyUI. Su logica se organiza en cuatro etapas: el usuario delimita una mascara, una herramienta dibuja un borrador dentro de ella, el checkpoint ejecuta un pase img2img de inpainting sobre la mascara con un denoise moderado, y se generan varias variantes entre las que el usuario elige.

Las herramientas disponibles son genericas y se combinan con presets, en lugar de estar especializadas por parte del cuerpo. Bones dibuja dedos, dedos de los pies o extremidades de dos segmentos con articulacion a partir de trazos oseos, con colores muestreados del entorno y contorno para estilo anime. Erase elimina elementos sobrantes, con un pase de alto denoise para zonas grandes como una extremidad extra. Split dibuja una sombra de pliegue para separar partes fusionadas. Donor copia o refleja un fragmento sano de la misma imagen para sustituir el defectuoso. Template genera ojos y dientes a partir de puntos de referencia. Guide renderiza los trazos como imagen de control para ControlNet (profundidad, esqueleto estilo OpenPose, contorno). 3D construye manos y pies con geometria rasterizada por la propia extension, sin librerias 3D externas, con poses predefinidas y control de curvatura por dedo. Variants ordena los resultados sin redes neuronales: para el conteo de puntas, esqueletoniza la region de piel y compara puntos finales con el numero de trazos; para la simetria, refleja un ojo y lo compara con el otro.

La version 0.2.0 incorpora bordes suaves (soft inpainting en la familia A1111 y Differential Diffusion en ComfyUI) y el nodo Anatomy Fix Draft para pases propios. No se dispone de informacion sobre datos de entrenamiento, tokens o tecnicas de alineacion, porque la herramienta no entrena modelos.

## Capacidades

- Correccion manual de dedos y dedos de los pies sobrantes, fusionados o ausentes mediante trazos oseos y presets de abanico de cinco.
- Correccion de extremidades extra o torcidas, con borrado y regeneracion a alto denoise.
- Correccion de ojos asimetricos mediante plantilla con iris, pupila y brillo muestreados del ojo sano, y control separado de la direccion de la mirada para ambos ojos.
- Correccion de dientes torcidos y orejas desalineadas con plantillas de puntos.
- Correccion de detalles pareados de vestuario y equipo: botones, correas, pendientes, charreteras, mediante copia o espejo de un fragmento donante.
- Generacion de guias para ControlNet (profundidad, esqueleto OpenPose, contorno) a partir de los mismos trazos.
- Construccion 3D de manos y pies con poses (abierta, relajada, puno, senalar, victoria, pulgar arriba, agarre; plana, curvada, extendida) y curvatura por dedo.
- Generacion de multiples variantes por ejecucion con ordenacion heuristica por conteo de puntas o simetria ocular.
- Integracion con AUTOMATIC1111, Forge, reForge y ComfyUI como nodo personalizado.
- No incluye deteccion automatica (sin YOLO ni MediaPipe): el usuario define la zona.

## Casos de uso

- Correccion de manos en ilustracion anime: el usuario dibuja cinco trazos oseos donde deberian ir los dedos y el preset de abanico genera el borrador; el checkpoint hace el inpainting a denoise moderado y se eligen variantes ordenadas por conteo de puntas. Es adecuado porque impone el numero y la posicion de los dedos antes de que el modelo intervenga.
- Retoque de retratos con ojos asimetricos: se marcan las esquinas y el circulo del iris con la plantilla, se muestrea el color del ojo sano y se ajusta la mirada de ambos ojos con un unico control. Util para produccion de retratos donde la simetria es critica.
- Correccion de dientes en fotografia o ilustracion de boca abierta: la plantilla de dientes dibuja la fila superior e inferior desde las comisuras y los bordes internos de los labios, evitando que el modelo invente piezas.
- Limpieza de extremidades extra en personajes generados: la herramienta Erase en modo de area grande elimina el miembro sobrante y aplica un pase de alto denoise para rellenar la zona con coherencia.
- Igualado de detalles pareados en diseno de personajes: pendientes, botones, correas o charreteras se copian o reflejan con Donor desde el fragmento correcto, igualando tamano e inclinacion.
- Integracion en pipelines de ComfyUI: el nodo Anatomy Fix Draft permite insertar un pase de borrador propio dentro de un grafo, combinado con ControlNet para guiar la regeneracion de manos o pies.
- Postproduccion en estudio con Forge o reForge: la extension se usa como paso final de retoque sobre imagenes ya generadas, con vista previa del borrador antes de ejecutar el modelo y varias variantes por tirada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la herramienta se ha comprobado en reForge y ComfyUI con imagenes anime, pero no aporta metricas cuantitativas.

## Requisitos de hardware

- No requiere VRAM propia: la inferencia la ejecuta el checkpoint de Stable Diffusion cargado por el usuario, por lo que los requisitos dependen de ese modelo y de su cuantizacion.
- La herramienta en si es una extension de Python, TypeScript y React; el coste computacional anadido es el de las operaciones de dibujo, rasterizado 3D y esqueletonizacion, de baja carga.
- GPU recomendadas: las mismas que para el checkpoint subyacente (por ejemplo, RTX 3060 en adelante para SD 1.5, RTX 4090 o A100/H100 para modelos de mayor tamano). No se dispone de datos especificos de la herramienta.
- Cabe en GPU de consumo en la medida en que lo haga el checkpoint que se use.
- Opciones de despliegue: AUTOMATIC1111, Forge, reForge y ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de herramienta.
- Latencia y throughput: no disponibles; dependen del checkpoint y del hardware.

## Comparativa con modelos similares

| Herramienta | Enfoque | Deteccion automatica | Correccion guiada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anatomy Fix | Borrador manual + inpainting | No | Si (trazos, plantillas, 3D, guias ControlNet) | AGPL-3.0 | GitHub y Hugging Face |
| ADetailer | Deteccion automatica + regeneracion | Si | No (regenera la zona) | No disponible en la informacion | Extension A1111/Forge |
| Inpainting manual (A1111/ComfyUI) | Mascara + pase img2img | No | Parcial (sin borrador geometrico) | Segun la interfaz | Incluido en las interfaces |

La comparativa se limita a las alternativas mencionadas en la propia model card; no se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- No incluye detectores automaticos: la calidad depende de que el usuario delimite correctamente la mascara y dibuje los trazos.
- La ordenacion de variantes por conteo de puntas y simetria es heuristica, no un juez fiable; la model card la describe explicitamente como una pista.
- Comprobada principalmente con imagenes de estilo anime en reForge y ComfyUI; el comportamiento en otros estilos o en fotografia realista no esta documentado.
- Algunas funciones requieren ControlNet integrado en Forge o reForge (herramienta Guide y guias del modo 3D).
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el software derivado y su distribucion en red; conviene revisarla antes de un uso comercial integrado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones de idioma, porque la herramienta no genera texto.
- El repositorio de Hugging Face figura con 0.0 GB y cero descargas; el desarrollo activo, las incidencias y las actualizaciones se gestionan en GitHub, segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Kazzze/sd-anatomy-fix
- Repositorio GitHub: https://github.com/KazeKaze93/sd-anatomy-fix
- Guia completa en Civitai: https://civitai.com/articles/40177
- Hoja de ruta (ROADMAP.md): https://github.com/KazeKaze93/sd-anatomy-fix/blob/main/ROADMAP.md
