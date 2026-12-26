# deep1024/dimbench-drawing-to-cad-qwen3-vl-4b-lora

## Resumen

DimBench drawing-to-CAD (Qwen3-VL-4B, LoRA) es un adaptador LoRA de investigación publicado por el usuario deep1024 que convierte planos de mecanizado en programas de CadQuery. Se monta sobre el modelo base `deep1024/dimbench-rfq-qwen3-vl-4b-grpo`, un vision-language model de 4.000 millones de parámetros derivado de la familia Qwen3-VL, capacitado para leer planos pero con un rendimiento prácticamente nulo en la generación de código CAD. El adaptador corrige esa carencia y le enseña a escribir el programa que construye la pieza descrita.

La versión 3, publicada el 24 de diciembre de 2026, reconoce ocho tipos de pieza (bloque fresado, eje torneado, placa ranurada, brida, casquillo, escuadra en L, bloque escalonado y cubo pequeño) y acierta exactamente 235 de 360 planos sintéticos nuevos (65 %). El modelo no está listo para planos reales: en el único plano real probado (un cubo de polea) la construcción falla en la posición de cuatro taladros.

Su relevancia radica en que aborda una tarea poco cubierta —visión a código CAD ejecutable— con un modelo de 4B que cabe en GPUs de consumo, y en que publica una evaluación preregistrada con preguntas, planos y umbrales de aprobado fijados antes del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; tamaño del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el autor evalúa en fp16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en formato no especificado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `deep1024/dimbench-rfq-qwen3-vl-4b-grpo`, un Qwen3-VL de 4B de parámetros ajustado previamente con GRPO para lectura de planos. El adaptador añade la capacidad de generar código CadQuery a partir de la imagen del plano. La inferencia se realiza cargando el base con `AutoModelForImageTextToText` en fp16 y montando el adaptador con `PeftModel`.

El entrenamiento se apoya en planos sintéticos de 1400 px de ancho, siempre con dos vistas de la misma imagen (la original y una rotación de 90 grados para leer el texto lateral). La evaluación de la versión 3 es preregistrada: las preguntas, los planos de test y los umbrales de aprobado se fijaron antes del entrenamiento. Además de la métrica "exactamente correcto" (material erróneo inferior al 0,01 % de la pieza), se reporta una métrica de detalle (100 % para la pieza correcta, 0 % para el sólido en bruto). Se evaluó también una estrategia de ocho intentos seleccionando la primera respuesta cuyas líneas caen sobre el plano (219 de 320 frente a 202; p = 0,0076), que mejora bloques, ejes y cinco tipos nuevos pero empeora los bloques escalonados (17 de 40 frente a 20 de 40). Versiones anteriores tenían un error de vista superior espejada en bloques; la versión 3 se entrenó con hojas corregidas y obtiene 23 de 43 en bloques de primer diedro y 20 de 37 en tercer diedro.

## Capacidades

- Generación de código Python de CadQuery a partir de imágenes de planos de mecanizado, con la pieza almacenada en la variable `result`.
- Comprensión de vistas normalizadas (primer y tercer diedro) y lectura de texto lateral mediante la segunda imagen rotada 90 grados.
- Conversión de unidades: trabaja en milímetros y multiplica por 25,4 si el plano está en pulgadas.
- Convenciones de orientación definidas en el prompt: bloques, placas y escuadras con longitud en X, anchura en Y y altura en Z; ejes y casquillos con eje en X y extremo izquierdo en X = 0; bridas, cubos y collares con eje en Z y base en Z = 0.
- Reconocimiento de taladros roscados con el diámetro de broca.
- Cobertura de ocho tipos de pieza: bloque fresado, eje torneado, placa ranurada, brida, casquillo, escuadra en L, bloque escalonado y cubo pequeño.
- Capacidad fuera de distribución limitada: 0 aciertos exactos en 40 planos de tipo U-bracket no visto durante el entrenamiento.
- No se reportan capacidades de tool calling, agentes, audio ni modo de razonamiento.

## Casos de uso

- Prototipado de programas CAD a partir de planos sintéticos de mecanizado: el modelo genera un script CadQuery ejecutable que el ingeniero revisa antes de lanzarlo, útil como primer borrador en entornos de diseño paramétrico.
- Generación de catálogos de piezas estándar: para los ocho tipos entrenados (bridas, casquillos, ejes, escuadras) se pueden procesar lotes de planos y obtener programas con precisión del 65 % global y del 97,6 % en ejes torneados.
- Automatización de pipelines de fabricación a medida: los scripts generados pueden alimentar un sistema de CAM o un validador geometrico para comprobar volúmenes y taladros antes de enviar a máquina.
- Extracción de parámetros dimensionales de planos: un modelo que lee cotas y escribe código puede servir para poblar tablas de características (longitud, anchura, diámetros, posiciones de taladros) en un sistema PLM o de gestión de repuestos.
- Investigación en visión-lenguaje aplicada a ingeniería: el modelo y su protocolo de evaluación preregistrado sirven como referencia para medir avances en la tarea drawing-to-CAD con modelos pequeños (base de 4B).
- Asistencia en educación o formación técnica: el modelo puede generar ejemplos de código CadQuery a partir de planos de ejercicios, siempre con revisión humana antes de ejecutar.
- Validación de pipelines de evaluación geométrica: su métrica de detalle (pieza correcta frente a sólido en bruto) y su umbral de material erróneo (0,01 %) son reutilizables para evaluar otros modelos en tareas de reconstrucción CAD.

## Benchmarks y rendimiento

Datos del autor en planos sintéticos nuevos, respuesta greedy única, en fp16. "Exactamente correcto": material erróneo (extra o faltante) inferior al 0,01 % de la pieza.

| Tipo de pieza | Planos | v3 exactamente correctos | v3 detalle | v2 exactamente correctos |
|---|---|---|---|---|
| Bloque fresado | 80 | 43 | 71,4 % | 37 |
| Eje torneado | 40 | 34 | 97,6 % | 32 |
| Placa ranurada | 40 | 19 | 63,7 % | 0 |
| Brida | 40 | 29 | 92,7 % | 0 |
| Casquillo | 40 | 29 | 85,6 % | 0 |
| Escuadra en L | 40 | 28 | 92,3 % | 0 |
| Bloque escalonado | 40 | 20 | 86,6 % | 0 |
| Cubo pequeño | 40 | 33 | 91,8 % | 0 |
| Todos los tipos entrenados | 360 | 235 (65 %; IC 95 %: 60–70) | — | 69 |
| U-bracket (no entrenado) | 40 | 0 | 53,7 % | 0 |

Otras mediciones reportadas:

| Prueba | Resultado |
|---|---|
| Ocho intentos con selección sin clave (bloques, ejes y cinco tipos nuevos) | 219 de 320 exactamente correctos frente a 202 en primera respuesta (p = 0,0076) |
| Ocho intentos en bloques escalonados | 17 de 40 frente a 20 de 40 en primera respuesta |
| Bloques en primer diedro | 23 de 43 exactamente correctos |
| Bloques en tercer diedro | 20 de 37 exactamente correctos |
| Plano real (cubo de polea) | Disco correcto, cuatro taladros en posición errónea |
| Planos antiguos (v2 sobre bloques y ejes) | 74 de 120 |

No hay resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 4B en fp16 ocupa aproximadamente 8 GB, pero no se ha verificado en esta ficha.
- GPU recomendadas: no disponibles. El modelo estaba pensado para ejecutarse en GPU de consumo por su tamaño de 4B según el autor, sin lista concreta de modelos.
- Capacidad en GPU consumer: no se indica específicamente; el tamaño de 4B sugiere que cabe en tarjetas de 8–16 GB, pero no hay datos confirmados.
- Opciones de despliegue: `transformers` + `peft` (carga del base con `AutoModelForImageTextToText` y el adaptador con `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Drawing-to-CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dimbench-drawing-to-cad-qwen3-vl-4b-lora (v3) | 4B (base) + LoRA | No disponible | 65 % exacto en 360 planos sintéticos; 0 % en tipo no entrenado | Apache 2.0 | Hugging Face (adaptador PEFT) |
| deep1024/dimbench-rfq-qwen3-vl-4b-grpo (base) | 4B | No disponible | ~0 (el autor lo describe como cercano a cero en escritura de CAD) | No disponible | Hugging Face |
| v2 del mismo adaptador | 4B | No disponible | 69 de 360 en tipos entrenados | Apache 2.0 | Carpeta `v2` del repo |
| Otras alternativas de image-to-CAD | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible modelos comparables de la misma categoría (visión a código CAD) aparte de las versiones previas del mismo trabajo.

## Limitaciones y advertencias

- No está listo para planos reales: en el único plano real probado (cubo de polea) coloca mal cuatro taladros, y el tipo "cubo pequeño" se modeló sobre ese mismo plano, por lo que un acierto no demostraría robustez real.
- Está entrenado y evaluado sobre planos sintéticos de 1400 px de ancho; el rendimiento en planos escaneados, con ruido o resolución distinta es desconocido.
- Cobertura limitada a ocho tipos de pieza; en el tipo no visto (U-bracket) no consigue ningún acierto exacto (0 de 40), solo un 53,7 % de detalle.
- La métrica de detalle puede ser engañosa: un 0 % de detalle no implica pieza inútil, y un detalle alto no garantiza dimensiones correctas.
- Requiere usar exactamente la pregunta y las dos vistas (original y rotada 90 grados) empleadas en entrenamiento; variaciones del prompt pueden degradar el resultado.
- Sesgos conocidos no reportados en la información disponible; el idioma de entrenamiento es solo inglés, por lo que planos con texto en otros idiomas no están cubiertos.
- Licencia Apache 2.0 del adaptador, pero la licencia del modelo base no se detalla en la información disponible; hay que verificarla antes de uso comercial.
- La salida es código Python ejecutable: debe revisarse antes de ejecutarlo y correrse en un sandbox. El demo online no ejecuta el programa como código.
- Riesgo de alucinación en cotas y en posición de características; el uso en producción exige validación geométrica automática además de revisión humana.
- El adaptador tiene 69 descargas y 0 likes a fecha de la ficha: es un modelo de investigación, no maduro.

## Enlaces

- Repositorio del modelo: https://huggingface.co/deep1024/dimbench-drawing-to-cad-qwen3-vl-4b-lora
- Modelo base: https://huggingface.co/deep1024/dimbench-rfq-qwen3-vl-4b-grpo
- Repositorio de código y evaluación: https://github.com/Deepesh1024/DimBench-RL
- Resultados y planos de la versión 3: https://github.com/Deepesh1024/DimBench-RL/tree/main/drawing_to_cad/version3
- Preregistro de la versión 3: https://github.com/Deepesh1024/DimBench-RL/blob/main/drawing_to_cad/version3/PREREG.md
- Demo online: https://deep1024-dimbench-rl-demo.hf.space/?tab=3d
- CadQuery (dependencia): https://github.com/CadQuery/cadquery
