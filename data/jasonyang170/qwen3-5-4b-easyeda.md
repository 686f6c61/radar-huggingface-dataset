# JasonYANG170/Qwen3.5-4B-EasyEDA

## Resumen

Qwen3.5-4B-EasyEDA es un ajuste fino multimodal de Qwen/Qwen3.5-4B desarrollado por JasonYANG170, especializado en tareas de lectura de documentos tecnicos de EasyEDA (EDA/PCB). El modelo recibe una imagen (simbolo de pines, huella de soldadura, dibujo mecanico o esquema de enrutado) junto con una instruccion de texto y devuelve una respuesta estructurada en JSON o una eleccion entre opciones, orientada a la extraccion de datos de diseno electronico.

El modelo tiene aproximadamente 4.000 millones de parametros segun la denominacion del autor (no verificado) y se distribuye como pesos completos BF16 fusionados en formato safetensors, con un repositorio de 9,4 GB. Se apoya en una arquitectura de lenguaje y vision (pipeline `image-text-to-text`) que combina un codificador visual congelado con un adaptador LoRA entrenado sobre la capa de lenguaje del modelo base.

Su relevancia reside en el nicho: automatiza la transcription de pines, dimensiones de pad, cotas mecanicas y seleccion de alternativas de enrutado para flujos de EasyEDA, tareas donde los modelos generalistas suelen fallar por falta de precision numerica. El autor publica variantes para CPU/GPU, ONNX, Intel NPU y plataformas RKNN/RKLLM para Rockchip RK3576/RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador visual congelado y LoRA en capa de lenguaje sobre Qwen3.5-4B |
| Parametros totales | Aproximadamente 4B (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos BF16 originales; variantes ONNX, Intel NPU y RKNN/RKLLM publicadas por el autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); directorio `lora/` con adaptadores extraidos para usar con el modelo base original |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica un ajuste fino multimodal conjunto sobre cuatro tareas de EasyEDA: identificacion de pines (`symbol`), extraccion de dimensiones de huella (`footprint`), lectura de cotas con callouts (`callouts`, `dual`, `quad`, `small`) y seleccion de alternativas de PCB (`layout`, `route`, `layer`, `pair`, `via`, `style`). El entrenamiento usa un LoRA conjunto sobre la capa de lenguaje mientras el codificador visual permanece congelado. Las imagenes se escalan manteniendo proporcion y se rellenan con margen hasta 448 x 448; el modo de pensamiento (etiquetas think) se desactiva durante el entrenamiento.

El conjunto de entrenamiento contiene 16.097 ejemplos e incluye, segun la model card, la misma imagen con distintas preguntas y muestras aumentadas. Cada variante de tamano (2B y 4B) se entrena de forma independiente a partir de su checkpoint Qwen3.5 correspondiente. La evaluacion del 4B se realizo en BF16 sobre 2.084 preguntas de test con decodificacion greedy y los mismos prompts que la base, comparando ambos modelos. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Identificacion de pines: a partir de la imagen de un simbolo de componentes devuelve un JSON de nombres de pin ordenado por numero de pin.
- Extraccion de geometria de huella: cuenta pads, pitch de misma fila, distancia entre filas, ancho y largo.
- Lectura de dimensiones con callouts: transcribe cotas etiquetadas y distingue distancia interna, externa y entre centros.
- Lectura de dibujos mecanicos (doble, cuadruple o pequeno): devuelve un JSON de dimensiones en milimetros; el ejemplo de la model card reporta una pata de 0,835 mm coincidente con la referencia.
- Seleccion de alternativas de PCB: compara candidatos A y B (o A, B y C si la tarea admite rechazo) en tareas de layout, ruteado, capas, pares, vias y estilo.
- Soporte de multiples tareas sobre los mismos pesos dentro de un modelo conversacional.
- Capacidad multilingue: no disponible (no se documentan idiomas soportados).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no documentado; el modelo responde en un unico turno con opciones o JSON.

## Casos de uso

- Extraccion masiva de mapas de pines: un script alimenta imagenes de simbolos de EasyEDA al modelo `--task symbol` para generar JSON de nombres de pin, sustituyendo la revision manual en la importacion de librerias de componentes.
- Generacion de fichas de huella: a partir de una imagen de pad layout (`--task footprint`) se obtienen pad count, pitch y dimensiones para poblar tablas de librerias de PCB de forma semiautomatica.
- Digitalizacion de dibujos mecanicos de encapsulados: la tarea `dual`, `quad` o `small` convierte cotas de un PDF rasterizado en JSON en milimetros, util como borrador antes de validar con el modelado CAD.
- Comparacion de opciones de ruteado: la familia `layout`/`route`/`layer`/`pair`/`via`/`style` permite filtrar alternativas A/B en un pipeline de revision y marcar candidatos sospechosos para que un ingeniero los valide.
- Auditoria de librerias existentes: procesar de forma por lotes simbolos y huellas ya publicados en EasyEDA y comprobar que las dimensiones extraidas coinciden con las fichas originales.
- Despliegue en hardware de borde: las variantes ONNX, Intel NPU y RKNN/RKLLM (RK3576/RK3588) permiten ejecutar la clasificacion de tareas dentro de una herramienta de escritorio o un dispositivo embebido junto al editor de PCB.
- Asistente local en el editor: la API `transformers` y las dependencias del repositorio (`requirements.txt`, `run.py`) permiten integrar el modelo en un plugin que ofrezca lectura de imagen a demanda sin salir del entorno de diseno.

## Benchmarks y rendimiento

El autor publica comparativa de exactitud entre el modelo base Qwen3.5-4B y el 4B con ajuste conjunto sobre 2.084 preguntas de test, pero los valores numericos por tarea no aparecen en la informacion proporcionada. Criterios indicados: en lectura de imagenes se elimina solo el bloque de codigo externo o el array de un objeto; en dibujos mecanicos se exige numero de patas correcto y nueve dimensiones con error inferior a 0,1 mm; en PCB se evalua unicamente la eleccion de candidato. El autor advierte que las tres primeras tareas tienen pocas muestras y que los resultados son orientativos. En el ejemplo publicado, el modelo lee 0,835 mm para la longitud de la pata y logra las diez comprobaciones de ese dibujo mecanico; en todo el conjunto de prueba solo 5 imagenes alcanzan ese criterio.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,4 GB en BF16, por lo que la inferencia en precision nativa requiere aproximadamente 8-10 GB de VRAM considerando pesos, activaciones y KV cache.
- GPU recomendadas para BF16: RTX 4080/4090 (16-24 GB), A100 (40/80 GB), H100; cualquier GPU con soporte CUDA mayor o igual a 8 GB entra con margen ajustado y atencion a la memoria.
- Consumer GPU: si cabe en tarjetas con 12 GB o mas; la model card menciona ejecucion en CPU mediante `--device cpu` con calculo FP32 en el host.
- Opciones de despliegue: `transformers` es la via documentada (Python 3.11-3.13 y `run.py`). El autor publica variantes ONNX, Intel NPU y RKNN/RKLLM para Rockchip RK3576/RK3588. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-EasyEDA | ~4B (no verificado) | No disponible | EDA/PCB multimodal (4 tareas) | Apache-2.0 | Hugging Face, variantes ONNX/NPU/RKNN |
| Qwen3.5-2B-EasyEDA | ~2B (no verificado) | No disponible | EDA/PCB multimodal | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B (no verificado) | No disponible | VLM generalista | No disponible en la informacion | Hugging Face |
| Otros asistentes EDA especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria (asistentes de lectura de documentos EDA) en los datos proporcionados.

## Limitaciones y advertencias

- Las tareas de PCB solo comparan alternativas; el modelo no genera ficheros de PCB completos ni enruta de forma autonoma.
- Las cifras mecanicas son lecturas, no modelos 3D: el autor recomienda verificar valores y numeracion de pines contra la hoja de datos del fabricante y ejecutar DRC antes de fabricar.
- La evaluacion en la primera tarea y en las dos siguientes (`symbol`, `footprint`, `callouts`) tiene pocas muestras; solo 5 imagenes mecanicas del conjunto completo cumplen los diez criterios de exactitud, lo que sugiere un rendimiento heterogeneo.
- El repositorio publica pesos fusionados BF16 y a la vez el directorio `lora/` con adaptadores para el modelo base original; cargar los adaptadores sobre los pesos fusionados provoca una aplicacion duplicada, segun advierte el autor.
- No se documentan idiomas soportados; el modelo fue entrenado y evaluado con prompts en chino, por lo que la calidad en castellano no esta medida.
- Residuos de alucinacion en lecturas numericas: al tratarse de una tarea de extraccion (JSON o eleccion A/B/C), errores silenciosos en cotas son posibles y requieren validacion posterior.
- Licencia Apache-2.0 permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- El recuento de parametros no esta verificado y el tamano de 9,4 GB corresponde al repositorio, no a una medicion de pesos aislada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Variante 2B CPU/GPU: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA
- Variante 2B ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-ONNX
- Variante 2B Intel NPU: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-Intel-NPU
- Variante 2B RKNN/RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-2B-EasyEDA-RKNN-RKLLM
- Variante 4B ONNX: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-ONNX
- Variante 4B Intel NPU: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-Intel-NPU
- Variante 4B RKNN/RKLLM: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA-RKNN-RKLLM
- Adaptadores LoRA: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA/tree/main/lora
- Ejemplos de entrada y salida: https://huggingface.co/JasonYANG170/Qwen3.5-4B-EasyEDA/tree/main/examples
- Datos de entrenamiento por tarea: `training.json` en el repositorio del modelo
- Prompts de las tareas de PCB: `prompts.json` en el repositorio del modelo
