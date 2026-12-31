# deep1024/DimReader-CAD-4B

## Resumen

DimReader-CAD-4B es un adaptador LoRA de investigación, publicado por el autor independiente deep1024, que convierte el modelo vision-language deep1024/DimReader-4B en un generador de programas CadQuery a partir de planos de mecanizado. El problema que aborda es la traducción automática de dibujos técnicos con cotas a código CAD ejecutable, una tarea de interés creciente para fabricación, inspección y documentación técnica.

La versión v3, publicada el 24 de diciembre de 2026, reconoce ocho tipos de pieza y acierta exactamente en 235 de 360 dibujos sintéticos nuevos (65%). Es un adaptador de bajo rango (repo de 0,1 GB) sobre una base de 4B parámetros de la familia Qwen3-VL. El modelo no está listo para planos reales: en el único plano real probado (un cubo de polea) construye el disco correcto pero coloca cuatro agujeros en la posición equivocada.

Su relevancia ahora radica en que demuestra un flujo completo y reproducible (preregistro de preguntas y umbrales, banco de pruebas abierto y demo con ejecución simbólica segura) para una tarea de visión-código poco explorada, con licencia Apache 2.0 y pesos en formato safetensors/PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL) con adaptador LoRA (PEFT) |
| Parámetros totales | 4B en el modelo base; tamaño del adaptador no disponible (repo de 0,1 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada; la evaluación se hizo en fp16 |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre deep1024/DimReader-4B, un modelo base de 4B parámetros de la familia Qwen3-VL entrenado para leer planos y que, según el autor, obtiene puntuaciones cercanas a cero al escribir programas CAD. El adaptador añade la capacidad de generar código CadQuery a partir de la imagen del plano. La entrada es multimodal: dos imágenes (el dibujo y el mismo dibujo rotado 90 grados para leer texto lateral) más una pregunta fija con convenciones geométricas (unidades en mm, ejes X/Y/Z, origen, diámetros de broca para roscados y variable `result`).

El entrenamiento se realizó sobre dibujos sintéticos de ocho tipos de pieza (bloque fresado, eje torneado, placa ranurada, brida, casquillo, escuadra en L, bloque escalonado y cubo pequeño), con planos de 1400 px de ancho. El autor indica que las preguntas, dibujos de test y umbrales de aprobado se fijaron antes del entrenamiento mediante un documento de preregistro público. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se usó RLHF o DPO. La versión v3 corrigió el problema de v1 y v2, que aprendían una vista superior espejada en dibujos de primer diedro; v3 obtiene 23 de 43 aciertos en bloques de primer diedro y 20 de 37 en tercer diedro.

## Capacidades

- Generación de código CadQuery (Python) a partir de imágenes de planos de mecanizado.
- Interpretación de vistas ortogonales y texto lateral mediante doble imagen rotada.
- Reconocimiento de ocho tipos de pieza entrenados: bloque fresado, eje torneado, placa ranurada, brida, casquillo, escuadra en L, bloque escalonado y cubo pequeño.
- Conversión de unidades: si el plano está en pulgadas, multiplica por 25,4.
- Aplicación de convenciones geométricas fijas (ejes, origen, roscados a diámetro de broca).
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo de pensamiento o visión/audio adicional: no disponible.
- Generalización a tipos de pieza no entrenados: nula (0 de 40 aciertos exactos en escuadra en U no entrenada, 53,7% de detalle).

## Casos de uso

- Prototipado rápido de piezas de mecanizado a partir de planos sintéticos o internos: el modelo genera un programa CadQuery que construye el sólido, útil en taller para obtener un primer modelo 3D sin modelar a mano.
- Generación de código CAD en pipelines de fabricación: la salida es Python ejecutable sobre CadQuery, por lo que puede integrarse en flujos que exporten STEP/STL para preparar mecanizado o impresión 3D.
- Validación de planos y detección de información faltante: el porcentaje de "detalle" (92,7% en bridas, 97,6% en ejes) permite detectar qué características de la pieza ya se capturan y cuáles se pierden.
- Investigación en visión-código para ingeniería: el repositorio DimBench-RL incluye preregistro, dibujos de test y todas las respuestas, lo que permite reproducir y comparar métodos de drawing-to-CAD.
- Demo interactiva para educación o demostración: la demo en HF Spaces ejecuta un intérprete simbólico limitado en lugar de Python real, adecuado para mostrar el flujo sin riesgo de ejecución.
- Aprendizaje de convenciones CAD: la pregunta fija y las convenciones de ejes y roscados sirven como plantilla para otros adaptadores que quieran seguir el mismo esquema de instrucción.
- Filtrado previo en bases de planos: entrenado para distinguir tipos de pieza y extraer cotas, puede usarse como primer paso de clasificación antes de modelado manual.

## Benchmarks y rendimiento

Resultados de la model card: 360 dibujos sintéticos nuevos, una respuesta greedy por dibujo, fp16, umbral "exactamente correcto" de menos del 0,01% de volumen erróneo respecto a la pieza.

| Tipo de pieza | Dibujos | v3 exactos | v3 detalle | v2 exactos |
|---|---|---|---|---|
| Bloque fresado | 80 | 43 | 71,4% | 37 |
| Eje torneado | 40 | 34 | 97,6% | 32 |
| Placa ranurada | 40 | 19 | 63,7% | 0 |
| Brida | 40 | 29 | 92,7% | 0 |
| Casquillo | 40 | 29 | 85,6% | 0 |
| Escuadra en L | 40 | 28 | 92,3% | 0 |
| Bloque escalonado | 40 | 20 | 86,6% | 0 |
| Cubo pequeño | 40 | 33 | 91,8% | 0 |
| Todos los tipos entrenados | 360 | 235 (65%, IC95% 60-70%) | - | 69 |
| Escuadra en U (no entrenada) | 40 | 0 | 53,7% | 0 |

Otros resultados reportados:
- Estrategia de ocho intentos, tomando la primera respuesta cuyas líneas caen sobre el plano: 219 de 320 exactos frente a 202 (p = 0,0076) en bloques, ejes y cinco tipos nuevos; los bloques escalonados empeoran (17 de 40 frente a 20).
- Primer diedro: 23 de 43 bloques exactos; tercer diedro: 20 de 37.
- Un plano real (cubo de polea): construye el disco correcto pero coloca cuatro agujeros en posición incorrecta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con base de 4B parámetros en fp16 se estima del orden de 8-10 GB para pesos más estado de inferencia, pero el autor no lo publica.
- GPU recomendadas: no disponible; la inferencia de referencia usa `device_map="auto"` y `dtype=torch.float16`.
- Cabe en GPU de consumo: probable en tarjetas de 12-16 GB en fp16; cuantizaciones GGUF/4-bit no están publicadas en la información disponible.
- Opciones de despliegue: Transformers + PEFT (código de referencia del autor), vLLM, TGI, llama.cpp u Ollama no están confirmados como soportados en la información disponible.
- Latencia y throughput: no disponible; el autor limita la generación a 640 tokens nuevos con decodificación greedy.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoría en la información disponible. El único punto de referencia interno es la versión anterior v2, que obtiene 69 de 360 aciertos exactos frente a los 235 de v3.

| Modelo | Relación | Exactos en 360 sintéticos | Licencia |
|---|---|---|---|
| DimReader-CAD-4B v3 | Adaptador LoRA sobre DimReader-4B | 235 (65%) | Apache 2.0 |
| DimReader-CAD-4B v2 | Misma base, entrenado solo en bloques y ejes | 69 | Apache 2.0 |
| Modelos drawing-to-CAD alternativos | No disponibles en la información | no disponible | no disponible |

## Limitaciones y advertencias

- No está listo para planos reales: en el único plano real probado falla.
- No generaliza a tipos de pieza no entrenados: 0 de 40 exactos en la escuadra en U.
- Solo inglés; no hay evidencia de soporte multilingüe.
- La salida es código Python: debe revisarse antes de ejecutarse y ejecutarse en sandbox; la demo online evita ejecución real de Python.
- Requiere usar exactamente la pregunta fija y las dos vistas (dibujo y dibujo rotado 90 grados); desviarse puede degradar la calidad.
- Depende de planos de 1400 px de ancho como los de entrenamiento.
- Sesgos conocidos no están documentados en la información disponible.
- Riesgo de alucinación de cotas y características geométricas no presentes en el plano; el procentaje de detalle inferior al 100% en varios tipos indica omisión de características.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigación los resultados en producción no están garantizados.
- Descargas: 99; likes: 2; repo creado el 23 de diciembre de 2026 y actualizado el 29 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deep1024/DimReader-CAD-4B
- Modelo base: https://huggingface.co/deep1024/DimReader-4B
- Repositorio DimBench-RL: https://github.com/Deepesh1024/DimBench-RL
- Preregistro v3: https://github.com/Deepesh1024/DimBench-RL/blob/main/drawing_to_cad/version3/PREREG.md
- Resultados v3: https://github.com/Deepesh1024/DimBench-RL/tree/main/drawing_to_cad/version3
- Demo online: https://deep1024-dimbench-rl-demo.hf.space/?tab=3d
- CadQuery: https://github.com/CadQuery/cadquery
