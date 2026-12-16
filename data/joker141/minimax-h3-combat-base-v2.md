# JOKER141/MiniMax-H3-Combat-Base-V2

## Resumen

MiniMax-H3-Combat-Base-V2 es un LoRA de adaptación para el modelo base Comfy-Org/MiniMax-H3, publicado por el usuario JOKER141. Su propósito es especializar la generación de vídeo del modelo base en escenas de combate cuerpo a cuerpo y en dinámicas de diálogo con movimiento corporal realista: continuidad de inercia entre planos, reacciones acumulativas a los impactos, coreografías de uno contra varios y transiciones limpias entre acción y habla.

El repositorio (0,3 GB) contiene dos variantes de pesos en formato safetensors, etiquetadas como V2 y V3, junto con flujos de trabajo JSON para ComfyUI en dos modos de entrada: múltiples imágenes de referencia (REF2VA) y primer/último fotograma (FL2VA). El LoRA se distribuye bajo la MiniMax-H3 Community License y está etiquetado para inglés y chino.

Es relevante ahora porque los LoRA de movimiento para modelos de vídeo permiten a estudios y creadores individuales obtener coreografías de acción consistentes sin reentrenar el modelo base, reduciendo coste computacional y manteniendo la licencia y el ecosistema del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Comfy-Org/MiniMax-H3; arquitectura del base no disponible |
| Parametros totales | No disponible (tamano del repo: 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | minimax-h3-community-license (licencia comunitaria de MiniMax-H3) |
| Formato de pesos | safetensors (H3_Combat_V2.safetensors, H3_COMBAT_V3.safetensors) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo: modifica los pesos del modelo base Comfy-Org/MiniMax-H3 mediante matrices de bajo rango entrenadas específicamente para movimiento de combate y dinámica corporal en escenas de diálogo. El repositorio no documenta el rango del LoRA, el número de pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste adicionales.

La model card describe las mejoras de la versión V2 respecto a V1: continuidad de inercia tras fallos y bloqueos, reacciones persistentes a los impactos (torso inclinado, guardia baja, movilidad reducida) que se arrastran entre planos, soporte para patadas giratorias encadenadas, agarres y derribos, caídas multifase y colisiones en tres etapas (cuerpo, entorno, material). También documenta una pauta de dirección: completar la acción antes de iniciar el diálogo para evitar que el modelo base recupere su ritmo más lento. No se especifican detalles del proceso de entrenamiento ni del dataset utilizado.

## Capacidades

- Generación de vídeo con movimiento de combate cuerpo a cuerpo: golpes, bloqueos, patadas giratorias, agarres, derribos y caídas multifase.
- Continuidad de movimiento entre planos y cortes, con acumulación de reacciones físicas a lo largo de la secuencia.
- Escenas de diálogo con gestos, respiración y dinámica vocal mejoradas (la model card reporta incrementos internos de +19,5 % en movimiento en plano, +34,2 % en nivel RMS de audio y +22,4 % en nitidez de bordes).
- Coreografía de uno contra varios con entradas escalonadas y rutas diferenciadas por el espacio de la escena.
- Soporte de dos modos de entrada en ComfyUI: múltiples imágenes de referencia (REF2VA) y primer y último fotograma (FL2VA).
- Palabras de activación opcionales: `prfight2` para mayor intensidad de acción y `prfight2, prfin1` para remates pesados y reacciones de especialista.
- Combinaciones de muestreo recomendadas: `res_multistep` con `simple`, o `euler` con `beta`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de generación de vídeo.

## Casos de uso

- Producción de escenas de acción para cortometrajes o vídeos musicales: el LoRA añade continuidad de inercia y reacciones acumulativas entre planos, lo que permite encadenar varios planos de una pelea sin que el movimiento se reinicie en cada corte.
- Animática de coreografías de combate para previsualización: con los flujos REF2VA o FL2VA se pueden generar secuencias de referencia a partir de imágenes fijas antes de rodar o animar la escena definitiva.
- Creación de contenido para videojuegos y tráilers: las palabras de activación `prfight2` y `prfin1` permiten ajustar la intensidad de los golpes y los remates sin reentrenar el adaptador.
- Escenas de diálogo con lenguaje corporal: el LoRA mejora gestos, respiración y dinámica vocal en planos de conversación, útil para escenas de teatro filmado o narrativa dialogada.
- Secuencias de uno contra varios: la guía de dirección documentada permite escalonar entradas de adversarios y mantener el seguimiento del protagonista tras los cortes, aplicable a escenas de emboscada o peleas grupales.
- Prototipado rápido en ComfyUI: los flujos JSON incluidos permiten a artistas y desarrolladores montar un pipeline de generación de vídeo con referencias múltiples o con primer y último fotograma sin configuración manual extensa.
- Publicación de contenido en redes con requisitos de licencia comunitaria: al heredar la MiniMax-H3 Community License, el adaptador encaja en proyectos que ya usan el modelo base bajo esas condiciones.

## Benchmarks y rendimiento

La model card incluye únicamente pruebas internas de diálogo con la misma semilla, sin comparación con otros modelos:

| Metrica | Cambio |
|---|---:|
| Movimiento en plano (in-shot motion) | +19,5 % |
| Nivel RMS de audio | +34,2 % |
| Nitidez de bordes | +22,4 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son mediciones internas del autor y no son comparables con métricas de referencia de la industria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio del LoRA ocupa 0,3 GB, pero el consumo real depende del modelo base MiniMax-H3 y de la resolución y duración del vídeo generado.
- GPU recomendadas: no disponible. Al tratarse de un adaptador de vídeo, se espera que los requisitos vengan determinados por el modelo base; no se documentan GPU concretas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI, con los flujos JSON REF2VA y FL2VA incluidos en el repositorio. No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI) por tratarse de un modelo de vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (LoRA de movimiento de combate para modelos de vídeo). Como referencia del ecosistema, el propio modelo base Comfy-Org/MiniMax-H3 es la única alternativa documentada:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Combat-Base-V2 | LoRA sobre MiniMax-H3 | No disponible (repo 0,3 GB) | No disponible | minimax-h3-community-license | Hugging Face |
| Comfy-Org/MiniMax-H3 | Modelo base de vídeo | No disponible | No disponible | No disponible | Hugging Face |
| Otros LoRA de movimiento para vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autónoma y requiere el modelo base Comfy-Org/MiniMax-H3 y un entorno compatible (ComfyUI con soporte minimax-h3).
- Los benchmarks publicados son pruebas internas del autor con una única semilla; no hay validación independiente ni comparación con otros adaptadores.
- La model card advierte de que superponer acción y diálogo puede hacer que el modelo base recupere su ritmo más lento; se recomienda completar la acción antes de la primera línea de diálogo.
- La calidad depende fuertemente del prompt: la propia documentación indica que un prompt genérico como "two people fighting" produce golpes desconectados y que la coreografía debe describirse beat a beat.
- Idiomas soportados limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- La licencia minimax-h3-community-license impone condiciones de uso comunitario; deben revisarse antes de cualquier uso comercial. El enlace a la licencia apunta al repositorio oficial de MiniMaxAI/MiniMax-H3.
- Riesgo de artefactos propios de la generación de vídeo (anatomía inestable, coherencia temporal entre planos) no cuantificado en la información disponible.
- No se documentan sesgos conocidos ni limitaciones de contexto del modelo base en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2
- Pesos V2: https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2/resolve/main/H3_Combat_V2.safetensors
- Pesos V3: https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2/resolve/main/H3_COMBAT_V3.safetensors
- Todos los archivos: https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2/tree/main
- Flujo REF2VA (múltiples referencias): https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2/resolve/main/剑斗多参模式workflowREF2VA.json
- Flujo FL2VA (primer y último fotograma): https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2/resolve/main/剑斗首尾帧模式workflowFL2VA.json
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
