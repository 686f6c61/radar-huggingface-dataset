# aptech0081/h3_ref_char_replace_v1

## Resumen

H3 Character Swap LoRA v1.3 es un adaptador LoRA para el modelo de generacion de video MiniMax H3 (variante ref2va), desarrollado por el usuario aptech0081. Su funcion es sustituir a una o varias personas de un video corto por un personaje descrito mediante imagenes de referencia, manteniendo intactos la escena, el movimiento de camara, la accion y la pista de audio original. El adaptador se distribuye como un archivo safetensors de 298 MB y se integra en ComfyUI mediante un workflow especifico acompanado de un nodo de prompt propio.

El modelo base, MiniMax-H3, es un sistema de generacion de video condicionado por texto y referencias visuales. El LoRA anade la capacidad de "character swap" sin reentrenar el modelo completo, lo que permite a estudios pequenos y creadores individuales realizar sustituciones de personaje en flujos de postproduccion sin infraestructura de entrenamiento propia. La version 1.3 mejora respecto a la 1.1 en sustituciones de dos personajes simultaneos, sincronizacion labial y fidelidad al personaje de referencia.

La relevancia actual del adaptador radica en que aborda una tarea tradicionalmente costosa (reemplazo de actor o doble en video) con un coste de inferencia reducido y un flujo de trabajo reproducible en ComfyUI, con soporte para videos largos mediante ventanas de contexto solapadas de 10 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3 ref2va |
| Parametros totales | no disponible (el adaptador pesa 298 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el workflow de video largo usa ventanas de 243 frames / 10 s con 39 frames solapados) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors) |
| Idiomas soportados | en |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre MiniMax H3 en su variante ref2va (referencia a video con audio). No se especifica el rango, los modulos objetivo ni la configuracion exacta de entrenamiento. El autor indica que el entrenamiento se realizo sobre pares de sustitucion que incluyen acciones que el modelo base no contempla, con clips de 1,6 a 10 segundos (39, 56, 73, 124 y 243 frames) a 736x416 y 24 fps, y entre 1 y 9 imagenes de referencia por clip.

El adaptador emplea la palabra de activacion `ero_swap`, que el nodo de prompt anade automaticamente. El workflow incluye ademas un segundo LoRA, CodecOPSD, aplicado al video fuente, y un nodo de prompt personalizado distribuido en GitHub. La generacion de video largo se resuelve con el nodo MiniMax H3 Context Windows de ComfyUI, que procesa el video en ventanas de 243 frames con 39 frames compartidos entre ventanas consecutivas y recorta el video fuente por ventana para que cada una siga su propio fragmento.

## Capacidades

- Sustitucion de una persona en un video por un personaje definido con imagenes de referencia.
- Sustitucion simultanea de dos personas en el mismo video, con asignacion de posicion (izquierda/derecha, primer plano/fondo).
- Conservacion de la escena, el movimiento de camara y la accion del video fuente.
- Conservacion de la pista de audio original del video fuente (requiere pista estereo).
- Sincronizacion labial del personaje sustituto con el movimiento de boca del video original (mejorada en v1.3).
- Control granular de la referencia visual: cada imagen puede asignarse a cara, pelo, cuerpo, vestuario, etc.
- Procesamiento de videos largos mediante ventanas de contexto solapadas.
- Generacion condicionada por texto (descripcion del nuevo personaje) combinada con referencias visuales.
- Soporte de 1 a 9 imagenes de referencia por clip.

## Casos de uso

- Postproduccion de bajo presupuesto: sustituir a un actor por un personaje generado en un plano ya rodado, conservando encuadre, movimiento y sonido, sin necesidad de regrabar la escena.
- Prototipado de casting virtual: probar distintos disenos de personaje sobre el mismo metraje para decidir el aspecto final antes de producir el vestuario o el maquillaje.
- Contenido para redes sociales: reemplazar al creador por un avatar consistente en clips cortos manteniendo la voz y el audio originales, con un flujo reproducible en ComfyUI.
- Anonimizacion de personas en material audiovisual: sustituir rostros por personajes ficticios conservando la accion y el audio, util en demos y material de formacion.
- Series o cortos con personajes recurrentes: reutilizar una hoja de personaje (por ejemplo, las generadas con H3 Character Sheet Creator) para mantener la identidad visual del personaje a lo largo de varios planos y videos.
- Escenas con dos personajes: sustituir a dos actores a la vez en un plano de dialogo o de accion, asignando cada referencia a una posicion concreta del encuadre.
- Iteracion de direccion de arte: comparar rapidamente variantes de vestuario o aspecto fisico sobre el mismo clip fuente antes de comprometer recursos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MiniMax H3, no del adaptador; el LoRA en si ocupa 298 MB en disco.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI, con los tres paquetes de nodos personalizados que requiere el workflow y el nodo de prompt ComfyUI-H3-Character-Swap-Prompt.
- Resolucion y ajustes por defecto del workflow: 736x416, 5 segundos, 8 pasos, semilla 42.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3 Character Swap LoRA v1.3 | LoRA sobre MiniMax H3 ref2va | no disponible (298 MB) | ventanas de 243 frames | minimax-h3-community-license-agreement | Hugging Face |
| MiniMax H3 (base) | modelo de generacion de video | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face |
| Alternativas de character swap en video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y otras soluciones de sustitucion de personaje en video.

## Limitaciones y advertencias

- El adaptador solo funciona sobre MiniMax H3 ref2va; no es utilizable con otros modelos de video.
- Requiere el video fuente con pista de audio estereo; sin ella el workflow no puede conservar el sonido.
- La licencia minimax-h3-community-license-agreement condiciona el uso comercial; es necesario revisar sus terminos antes de emplearlo en produccion.
- Solo se declara soporte de idioma ingles en la model card.
- El modelo esta entrenado para clips de 1,6 a 10 segundos; los videos mas largos requieren el workflow de ventanas de contexto, con posible inconsistencia entre ventanas.
- La sustitucion de dos personajes exige especificar posiciones y separar las imagenes por personaje, lo que anade complejidad y puntos de fallo.
- Riesgo de artefactos en sincronizacion labial, identidad del personaje y coherencia temporal, especialmente en planos con oclusiones o movimientos rapidos.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones cuantitativas de calidad.
- El adaptador no incorpora mecanismos de consentimiento ni de verificacion de identidad; su uso para suplantar a personas reales plantea riesgos eticos y legales.
- La dependencia de tres paquetes de nodos personalizados y de un nodo de prompt externo complica la reproducibilidad del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aptech0081/h3_ref_char_replace_v1
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Descarga del LoRA v1.3: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/h3_ref_char_replace_v1.3.safetensors?download=true
- Workflow simple: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/H3%20Character%20Swap%20LoRA%20v1.3%20-%20Simple.json?download=true
- Workflow de video largo: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/resolve/main/H3%20Character%20Swap%20LoRA%20v1.3%20-%20Long%20Video%20%28Context%20Windows%29.json?download=true
- Nodo de prompt en GitHub: https://github.com/Jalen-Brunson/ComfyUI-H3-Character-Swap-Prompt
- H3 Character Sheet Creator: https://huggingface.co/aptech0081/H3-Character-Sheet-Creator
- Archivo de versiones anteriores: https://huggingface.co/aptech0081/h3_ref_char_replace_v1/tree/main/archive
