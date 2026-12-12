# ausboss/Qwen-Image-2.1-Consistency-LoRA

## Resumen

Qwen-Image-2.1-Consistency-LoRA es un adaptador LoRA de rango 32 desarrollado por ausboss para el modelo de edición de imagen Qwen/Qwen-Image-2.1. Resuelve un problema concreto y medible del modelo base: cuando se le pide una edición (restilización a acuarela, cómic o anime), Qwen Image 2.1 devuelve la imagen con un desplazamiento geométrico de entre el 3,9 % y el 5 % en escala, además de repintar zonas no solicitadas. Este LoRA fuerza a que la edición se realice sobre el marco original, de modo que la imagen resultante mantiene la alineación píxel a píxel con la fuente.

El adaptador se entrenó sobre pares de edición con el toolkit ai-toolkit y se distribuye en formato safetensors con el formato de claves de ComfyUI (`diffusion_model.transformer_blocks.*`), cargando los 384 tensores sobre los pesos oficiales de Comfy-Org de Qwen Image 2.1. No requiere palabra de activación: se carga con fuerza 1.0 y se escribe la instrucción de edición con normalidad.

Es relevante ahora porque ataca un fallo de consistencia que afecta a cualquier flujo de trabajo de edición iterativa o de postproducción sobre imágenes reales, donde un desplazamiento de 20-60 px en una esquina o un repintado del 12,8 % del área no editada arruina la composición. El autor publica métricas de alineación y de repintado sobre conjuntos de validación, además de dos workflows de ComfyUI listos para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (Qwen Image 2.1); rango 32, formato de claves ComfyUI (`diffusion_model.transformer_blocks.*`), 384 tensores |
| Parametros totales | no disponible (el repo pesa 0,3 GB; el modelo base no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; el autor prueba con el modelo Comfy-Org INT8 de Qwen Image 2.1 |
| Idiomas soportados | no disponible (las instrucciones de edicion se escriben en lenguaje natural; el modelo base soporta multiples idiomas) |
| Licencia | qwen-research-license (etiqueta `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre el transformer de difusión de Qwen Image 2.1, un modelo de edición de imagen por instrucciones. El entrenamiento se realizó con ai-toolkit sobre un conjunto de pares de edición (imagen original e imagen editada) diseñado para reforzar la consistencia de píxeles. El autor reconoce en la model card que ese dataset puede haber sobreajustado el adaptador a ciertos tipos de edición: concretamente, ignora movimientos como una pose nueva o una cabeza girada, y por eso planea una v2 con un dataset reelaborado.

Se publican dos checkpoints: el paso 1500 (`qwen-image-2.1-consistency.safetensors`), recomendado como punto de partida porque conserva el aspecto propio de Qwen, y el paso 2000 (`qwen-image-2.1-consistency-2000.safetensors`), que logra la alineación más ajustada a costa de aclarar ligeramente las pinturas. No hay innovación arquitectónica propia: el valor está en el dataset de pares de edición y en la calibración del checkpoint. El autor proporciona además dos workflows de ComfyUI, uno con el LoRA activo y otro que desactiva el LoRA y aplica un nodo Realign to Source para ediciones que sí necesitan mover algo.

## Capacidades

- Edición de imagen por instrucciones con alineación geométrica al original: restilizaciones (acuarela, cómic, anime) que mantienen el encuadre, la escala y la posición de los rasgos.
- Edición local contenida: en recoloreados y eliminaciones de objetos reduce el repintado fuera del objeto editado del 12,8 % al 7,5 % de píxeles con diferencia de color superior a 5.
- Restilización completa de la imagen sin desplazamiento de horizonte ni estiramiento vertical.
- Compatible con el pipeline image-to-image de Qwen Image 2.1 y con el nodo Text Encode Qwen Image 2.1 de ComfyUI.
- Sin palabra de activación: la instrucción de edición se escribe directamente como prompt.
- Integración con ComfyUI mediante LoraLoaderModelOnly a fuerza 1.0.
- No cubre cambios de pose ni rotaciones de cabeza; para esos casos el autor indica usar el workflow de realineación sin LoRA.

## Casos de uso

- Postproducción fotográfica por lotes: aplicar un estilo coherente (acuarela, ilustración) a un catálogo de fotos manteniendo cada encuadre y composición original, algo que el modelo base rompe con desviaciones de hasta 61 px en la peor esquina.
- Edición iterativa sobre imágenes de producto: recolorear prendas o accesorios sin repintar el fondo, la señalética ni el cabello del sujeto, con una ganancia de PSNR de 27,7 dB a 31,6 dB respecto al original.
- Flujos de trabajo en ComfyUI para artistas: cargar el workflow `qwen-image-2.1-edit-consistency.json` y encadenar ediciones sucesivas sin acumular deriva geométrica entre pasos.
- Edición de material de archivo o documental: restilizar imágenes históricas o de prensa conservando la posición exacta de los elementos, requisito habitual en contextos editoriales.
- Generación de variantes de estilo para previsualización: producir versiones cómic o anime de un storyboard manteniendo la línea de horizonte y la composición, de modo que las variantes se puedan superponer o comparar directamente.
- Sustitución de objetos en escenas complejas: eliminar o recolorear un elemento (mochila, sombrero, chaqueta) minimizando los artefactos en el resto de la escena, útil en retoque comercial y en prototipado de vestuario.
- Investigación sobre consistencia en modelos de edición: el adaptador y sus métricas publicadas (desplazamiento de esquina, porcentaje de repintado, PSNR) sirven como referencia para evaluar otros métodos de alineación.

## Benchmarks y rendimiento

Datos publicados por el autor sobre conjuntos de validación (no incluidos en el entrenamiento):

| Ediciones retenidas, Qwen 2.1 plano vs LoRA | sin LoRA | paso 1500 | paso 2000 |
|---|---|---|---|
| Restilizaciones (36): peor esquina desviada, mediana | 24,3 px | 1,6 px | 0,9 px |
| Restilizaciones: peor esquina desviada, peor caso | 61,1 px | 12,9 px | 3,5 px |
| Restilizaciones con desviación inferior a 3 px | 3 % | 75 % | 97 % |
| Restilizaciones (15): distancia de color frente a Qwen plano (menor = mismo aspecto) | 7,0 | 6,3 | 10,9 |
| Relights y ediciones locales (12): peor esquina desviada, mediana | 0,7 px | 0,1 px | 0,1 px |

| Fuera del objeto editado (18 ediciones de recoloreado y eliminación) | sin LoRA | paso 1500 | paso 2000 |
|---|---|---|---|
| Píxeles con cambio notable (dE > 5) | 12,8 % | 7,5 % | 7,5 % |
| PSNR frente al original | 27,7 dB | 31,6 dB | 31,7 dB |

El suelo de referencia es de aproximadamente un 2 % de píxeles alterados (37 dB) por el propio ciclo de codificación y decodificación del VAE de Qwen 2.1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de imagen.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; los requisitos reales vienen del modelo base Qwen Image 2.1, que no se incluye en el repo.
- No se dispone de cifras de VRAM específicas en la información proporcionada; el autor cita el modelo Comfy-Org INT8 de Qwen Image 2.1 como referencia de ejecución.
- Despliegue previsto en ComfyUI con LoraLoaderModelOnly, Text Encode Qwen Image 2.1, KSampler (25 pasos, CFG 1, euler/simple, denoise 1) y VAE Decode.
- Los nodos auxiliares del autor están en ComfyUI-AusBoss 2.3.0 o superior, aunque se pueden sustituir por otros nodos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Alineación con el original | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Consistency-LoRA (ausboss) | LoRA de consistencia para Qwen Image 2.1 | Mediana de 1,6 px en la peor esquina (paso 1500) | qwen-research-license | Hugging Face y Civitai |
| Qwen Image 2.1 sin LoRA | Modelo base de edición | Mediana de 24,3 px; hasta 61,1 px en el peor caso | qwen-research-license | Hugging Face (Qwen) |
| Workflow de realineación con Realign to Source | Enfoque alternativo del mismo autor, sin LoRA | Realinea la edición después del render; pensado para ediciones que mueven algo | qwen-research-license | Repo del autor |

No se dispone de datos comparativos con otros adaptadores de consistencia para modelos de edición de imagen en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste del dataset: el adaptador ignora cambios de movimiento, como una pose nueva o una cabeza girada; el autor recomienda el workflow de realineación sin LoRA para esos casos.
- El checkpoint 2000 alinea más pero altera el estilo (papel más blanco, menos color en tinta y gouache); el 1500 es la opción equilibrada.
- Fuerzas inferiores a 1.0 en LoraLoaderModelOnly reintroducen parte de la deriva geométrica.
- El tamaño del latente debe coincidir con el de la imagen de entrada: un latente de otro tamaño provoca zoom por ratio de tamaño que ningún LoRA puede deshacer.
- Licencia qwen-research-license: conviene revisar las restricciones de uso comercial antes de integrarlo en producción.
- No se han documentado sesgos específicos del adaptador; hereda los del modelo base Qwen Image 2.1.
- Riesgo de alucinación visual: el adaptador reduce el repintado no solicitado, pero no lo elimina (7,5 % de píxeles alterados fuera del objeto frente al 2 % del suelo del VAE).
- El repo tiene 0 descargas en el momento de la consulta y el autor planea una v2; la versión actual puede quedar desactualizada.
- Idiomas soportados no documentados para el adaptador; las instrucciones de edición dependen del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Versión en Civitai: https://civitai.com/models/2969143/qwen-image-21-consistency-lora-edits-that-dont-move
- Nodos del autor en GitHub: https://github.com/ausboss/ComfyUI-AusBoss
- Workflow de edición con LoRA: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA/resolve/main/workflows/qwen-image-2.1-edit-consistency.json
- Workflow de realineación sin LoRA: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA/resolve/main/workflows/qwen-image-2.1-edit-realign.json
- Vídeo de demostración en YouTube: https://youtu.be/ZX7RrPFGL_4?t=178
- Vídeo comparativo con Qwen Image 2.1, FLUX 3 Klein y FIBO 2: https://youtu.be/GociGWQQDSs
