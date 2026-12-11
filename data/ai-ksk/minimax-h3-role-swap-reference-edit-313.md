# AI-KSK/minimax-h3-role-swap-reference-edit-313

## Resumen

AI-KSK/minimax-h3-role-swap-reference-edit-313 no es un modelo de pesos en el sentido convencional, sino un repositorio de artefactos de flujo de trabajo (workflows) para ComfyUI orientados a la edicion de video por referencia con el modelo MiniMax H3. El autor, AI-KSK, publica tres variantes de grafo: una version con refinado facial (Face Refine), una version etiquetada como silenciosa y una version estandar de edicion con referencias RGB y de profundidad. El repositorio no incluye pesos del modelo base ni medios de entrada; solo contiene los JSON de los grafos y las imagenes de portada.

El problema que aborda es la orquestacion practica de un pipeline complejo: sustitucion de personaje en video, composicion de referencia RGB/profundidad, condicionamiento audiovisual y guardado de resultados. La model card es inusualmente explicita sobre las limitaciones de cada variante, advirtiendo que las portadas no son muestras de inferencia verificadas y que los estados de los nodos pueden no coincidir con las notas heredadas. Esto la convierte en material de referencia para quien quiera reconstruir el pipeline, no en un modelo listo para produccion.

No se dispone de informacion sobre arquitectura, numero de parametros, longitud de contexto ni licencia del modelo subyacente MiniMax H3 en la informacion proporcionada. El tamano del repositorio es de 0,0 GB, lo que confirma que no contiene pesos. La relevancia actual es acotada: sirve como documentacion de configuracion de un pipeline de edicion de video por referencia, con multiples advertencias sobre dependencias no empaquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows para MiniMax H3, no pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | referencias a INT8, NVFP4-AWQ y FP32 en los nombres de checkpoint citados |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no incluidos; se citan safetensors y .pth como dependencias externas |
| Tamano del repositorio | 0,0 GB |
| Contenido | 3 workflows JSON, 3 portadas PNG, 231 registros de nodo |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no contiene un modelo entrenado, sino grafos de ComfyUI. Los workflows referencian los compositores principales OpenVDN/vdn-minimax-h3 y la etapa stage_dmd_8nfe, descritos por el autor como referencias de configuracion y no como resultados medidos de NFE, latencia, memoria o compatibilidad. Las dependencias citadas incluyen checkpoints como minimax_h3_hybrid_fl2va_ref2va_zs05_b25-49_int8.safetensors, qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors, minimax_h3_video_vae_int8_convrot.safetensors, minimax_h3_audio_vae_fp32.safetensors y video_depth_anything_vits.pth, ademas de face_detection_yunet_2023mar.onnx y minimax_h3_fl2va_int8_convrot.safetensors.

La variante 01 (Face Refine) tiene 112 nodos y 177 enlaces; la variante 02 (silenciosa) tiene 38 nodos y 54 enlaces; la variante 03 (estandar) tiene 81 nodos y 113 enlaces. La variante 01 aplica un refinado facial con 12 pasos, denoise 0,45 y muestreador dual_clock_euler/native_flow sobre recortes de cara generados a partir de los fotogramas principales. La variante 02 omite cinco nodos de latente de audio manual y toma la plantilla de condicionamiento directamente, con un tope de 124 fotogramas a 24 fps solicitados. La variante 03 inyecta latentes de audio de la fuente y usa referencias hibridas RGB/profundidad con objetivos de dimension de aproximadamente 0,9 MP y 0,48 MP segun el ejemplo.

## Capacidades

- Edicion de video por referencia con sustitucion de personaje principal, mediante condicionamiento hibrido RGB/profundidad.
- Refinado facial posterior: reconstruccion por recorte de cara, candidato y cosido (stitch) sobre los fotogramas principales generados.
- Condicionamiento audiovisual: inyeccion manual de latentes de audio de la fuente o uso de la plantilla de condicionamiento sin inyeccion manual.
- Segmentacion y mascaras: integracion de mascaras crecidas y suavizadas en el condicionamiento de referencia.
- Estimacion de profundidad: uso de VideoDepthAnything (variante ViT-S) como entrada de referencia.
- Deteccion facial: uso de face_detection_yunet_2023mar.onnx para el plan de recorte facial.
- Guardado configurable de resultados generados y de visualizaciones de referencia hibrida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, ya que no es un modelo de lenguaje.

## Casos de uso

- Reconstruccion del pipeline en ComfyUI: importar los JSON y sustituir los medios de origen y referencia para reproducir la edicion de video con MiniMax H3, verificando el estado de bypass de cada grupo tras la importacion.
- Investigacion de refinado facial en video generativo: la variante 01 sirve como plantilla para estudiar el cosido de caras reconstruidas sobre fotogramas principales, con parametros concretos (12 pasos, denoise 0,45).
- Experimentacion con condicionamiento RGB/profundidad: la variante 03 permite probar como afecta la composicion hibrida de color y profundidad al condicionamiento de referencia en tareas de sustitucion de personaje.
- Pruebas de condicionamiento de audio: la variante 02 permite comparar la generacion sin inyeccion manual de latentes de audio frente al enfoque con inyeccion explicita de la variante 03.
- Documentacion de dependencias para equipos: los nombres de checkpoint y las advertencias sobre implementaciones de nodos (SeC, VideoDepthAnything, H3, latentes audiovisuales, mascaras) sirven como lista de comprobacion para montar el entorno.
- Auditoria de artefactos de workflow: el autor documenta explicitamente que las portadas no son muestras verificadas y que los informes de auditoria no estan conectados, lo que resulta util como ejemplo de divulgacion de limitaciones en repositorios de grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las referencias a stage_dmd_8nfe son de configuracion y no medidas de NFE, tiempos, memoria ni compatibilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los checkpoints externos citados (INT8, NVFP4-AWQ, FP32), cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos y dependencias citadas (OpenVDN/vdn-minimax-h3, SeC, VideoDepthAnything, nodos de condicionamiento H3, latentes audiovisuales, mascaras y guardado).
- Latencia y throughput: no disponible; el autor advierte que no hay resultados medidos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de workflows para MiniMax H3 ni datos de modelos alternativos con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no incluye pesos ni medios de entrada; sin los checkpoints externos y las implementaciones de nodo correspondientes, los workflows no son ejecutables.
- Las portadas seleccionadas no son muestras de inferencia verificadas independientemente.
- La variante 01 guarda ambas cadenas de ejemplo en modo 0 pese a notas que indican desactivado por defecto; el autor pide inspeccionar el estado real de los grupos tras la importacion.
- El cosido de la variante 01 parte de fotogramas principales generados, no del RGB original; el audio candidato es audio de la fuente recortado, no audio facial generado.
- En la variante 02, la etiqueta "silenciosa" no prueba que el MP4 de salida este muteado: ambos nodos CreateVideo siguen tomando el audio de la fuente.
- En la variante 03, ambos roles de cada nodo AudioMix reciben el mismo audio de la fuente, no una pista generada decodificada; los ajustes de limite de pico no son resultados medidos.
- Los prefijos de salida se reutilizan entre ejemplos, lo que exige identificar los ficheros manualmente.
- No se verifica preservacion de movimiento, identidad, escena ni sincronizacion temporal.
- El autor exige usar material audiovisual autorizado y refrescar los puntos del editor contra los fotogramas reales, no contra las previsualizaciones embebidas.
- Licencia de uso comercial: no disponible.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-role-swap-reference-edit-313
- Referencia de compositores: OpenVDN/vdn-minimax-h3 (citada en la model card, sin URL directa)
- Referencia de etapa: stage_dmd_8nfe (citada en la model card, sin URL directa)
- Referencia de deteccion facial: face_detection_yunet_2023mar.onnx (citada en la model card, sin URL directa)
- Referencia externa encontrada en la busqueda web: https://deepai.org/chat (no relacionada con el modelo)
