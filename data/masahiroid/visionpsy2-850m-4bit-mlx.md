# masahiroid/VisionPsy2-850M-4bit-mlx

## Resumen

VisionPsy2-850M-4bit-mlx es una conversión no oficial al formato MLX con cuantización de 4 bits del modelo multimodal `qvac/VisionPsy2-850M`, orientada a su ejecución en Macs con Apple Silicon. El trabajo lo firma el usuario masahiroid y no introduce ningún ajuste fino ni modificación de pesos más allá de la conversión de formato y la cuantización; todo el mérito del modelo original corresponde a sus autores. El resultado es un artefacto de 852.985.920 parámetros y 0,645 GB en disco, empaquetado en safetensors y consumible mediante la librería `mlx-vlm`.

El modelo cubre la tarea image-text-to-text, es decir, recibe una imagen y un prompt textual y genera una respuesta en lenguaje natural, incluyendo lectura de texto presente en la imagen y descripción de elementos visuales. Su tamaño contenido (menos de mil millones de parámetros) y su cuantización a 4 bits lo sitúan en la franja de modelos ligeros ejecutables en hardware de consumo, en este caso específicamente el ecosistema Apple.

La relevancia de esta ficha es doble: por un lado documenta una alternativa práctica para probar visión-lenguaje en local sobre macOS sin GPU dedicada; por otro, advierte de que se trata de una conversión de terceros cuya validación se limita a una prueba de humo de carga y generación, no a una medición de paridad frente al modelo original. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como qwen3_5; detalles no publicados en la informacion disponible) |
| Parametros totales | 852.985.920 (853M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (variante unica publicada); el modelo base sin cuantizar esta en qvac/VisionPsy2-850M |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; los ejemplos de validacion usan ingles y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, cuantizado a 4 bits) |
| Tamano en disco | 0,645 GB (repo de 0,6 GB) |
| Libreria de inferencia | mlx-vlm (convertido con mlx-vlm 0.7.3, mlx 0.32.4) |
| Pipeline | image-text-to-text |
| Revision del modelo base | b7281d837ca9cc9e76c956cdb37ee050ad0fffe8 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original en la documentacion proporcionada. La etiqueta `qwen3_5` en Hugging Face sugiere una familia derivada de Qwen 3.5, y el pipeline image-text-to-text implica un componente de vision acoplado a un decodificador de lenguaje, pero no se detallan la naturaleza del encoder visual, el mecanismo de proyeccion ni el esquema de atencion. Tampoco se especifican la longitud de contexto, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo que si esta documentado es el proceso de esta variante concreta: una conversion de formato a MLX seguida de cuantizacion a 4 bits, realizada sin fine-tuning y sin alterar los pesos mas alla de la propia cuantizacion. La validacion consistio en una prueba de carga y generacion en Apple Silicon con macOS 27.2.1, con un pico de memoria de 1,03 GB. El autor advierte explicitamente de que se trata de una comprobacion de cordura y no de un benchmark ni de una medida de paridad respecto al modelo original, y que las variantes cuantizadas pueden diferir en calidad.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de escenas, objetos, formas y colores.
- Reconocimiento de texto en imagen (OCR) a nivel de lectura directa, segun el ejemplo de validacion con la cadena "MLX 2026".
- Conversacion multimodal de un solo turno con plantilla de chat aplicada mediante `apply_chat_template`.
- Generacion multilingue en la practica: los ejemplos documentados producen salida en ingles y en japones, aunque no se declara una lista oficial de idiomas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, audio ni video.
- No se documenta capacidad de codigo o matematicas mas alla de lo que permita el modelo de lenguaje subyacente.

## Casos de uso

- Descripcion automatica de imagenes en local sobre Mac: el modelo se ejecuta con `mlx_vlm.generate` pasando una ruta de imagen y un prompt, con un consumo de memoria en torno a 1 GB, lo que permite procesar lotes pequenos de imagenes en un portatil Apple Silicon sin GPU dedicada.
- Extraccion de texto de capturas y documentos escaneados: la validacion muestra lectura directa de texto en imagen, util para digitalizar tickets, etiquetas o capturas de pantalla en un pipeline ligero.
- Prototipado rapido de interfaces de vision-lenguaje: al pesar 0,645 GB y cargarse con dos lineas de Python, sirve para validar ideas de producto antes de invertir en modelos mayores.
- Asistencia a la accesibilidad: generacion de descripciones de imagenes en castellano o japones para lectores de pantalla, con la salvedad de que la calidad multilingue no esta evaluada formalmente.
- Clasificacion y anotacion asistida de imagenes: uso del modelo como primer paso para generar descripciones que luego se revisan manualmente en tareas de etiquetado.
- Educacion y demostraciones: ejecucion de un ejemplo completo de vision-lenguaje en un taller o clase sin necesidad de infraestructura cloud, gracias a la licencia Apache 2.0 y al tamano reducido.
- Filtrado previo en pipelines de moderacion de contenido: descripcion de imagenes para un primer triaje antes de enviar los casos dudosos a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion documentada es la prueba de humo de la conversion: carga y generacion correctas en Apple Silicon con macOS 27.2.1 y un pico de memoria de 1,03 GB. El autor indica expresamente que no es un benchmark ni una medida de paridad frente al modelo original.

| Prueba | Resultado |
|---|---|
| Carga y generacion (smoke test) | Correcta en Apple Silicon, macOS 27.2.1 |
| Pico de memoria durante la prueba | 1,03 GB |
| MMLU, HumanEval, GSM8K, MMMU u otros | no disponible |

## Requisitos de hardware

- VRAM o memoria unificada estimada: en torno a 1,03 GB de pico segun la prueba de validacion del autor, coherente con un artefacto de 0,645 GB en disco cuantizado a 4 bits.
- Hardware objetivo: Apple Silicon (Macs con chip M1, M2, M3, M4 o posteriores). El formato MLX no esta pensado para GPU NVIDIA.
- GPU dedicadas: no aplica; para CUDA seria necesario recurrir al modelo base `qvac/VisionPsy2-850M` en otro formato.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- Despliegue: `mlx-vlm` (version 0.7.3 o superior) con `mlx` 0.32.4 o superior, tanto por linea de comandos como por API de Python.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de esta conversion, por lo que la comparativa se limita a aspectos estructurales y de licencia.

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M-4bit-mlx (esta ficha) | 853M | no disponible | MLX 4 bits, Apple Silicon | Apache 2.0 | Conversion no oficial, validacion solo por smoke test |
| qvac/VisionPsy2-850M | 853M | no disponible | Formato original del autor | Apache 2.0 | Modelo base, sin cuantizar; referencia para paridad |
| Alternativas de vision-lenguaje de tamano similar | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- Conversion no oficial: el artefacto lo publica un tercero (masahiroid) y no los autores originales; no hay garantia de soporte ni de actualizaciones.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; el autor lo advierte de forma explicita y no aporta mediciones de paridad.
- Validacion insuficiente: solo se documento una prueba de humo con dos prompts; no hay evaluacion sistematica de OCR, descripcion o multilingue.
- Sesgos: no disponibles; la model card no documenta analisis de sesgos y el modelo base tampoco los detalla en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de OCR y descripcion puede inventar texto o elementos no presentes, sin que se haya medido la tasa.
- Idiomas: no se declara lista oficial; los ejemplos usan ingles y japones, y el comportamiento en castellano no esta verificado.
- Contexto: se desconoce la longitud maxima soportada, lo que impide garantizar conversaciones largas o imagenes de alta resolucion con prompts extensos.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversion de terceros conviene conservar la atribucion al modelo base y revisar la model card original para condiciones adicionales de uso previsto.
- Ecosistema restringido: al estar en formato MLX, no es directamente utilizable en vLLM, TGI, llama.cpp ni Ollama sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/VisionPsy2-850M-4bit-mlx
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Revision concreta del modelo base usada en la conversion: https://huggingface.co/qvac/VisionPsy2-850M/tree/b7281d837ca9cc9e76c956cdb37ee050ad0fffe8
- README en japones: https://huggingface.co/masahiroid/VisionPsy2-850M-4bit-mlx/blob/main/README.ja.md
- Resumen de la auditoria de la conversion: https://huggingface.co/masahiroid/VisionPsy2-850M-4bit-mlx/blob/main/audit/summary.json
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Libreria MLX de Apple: https://github.com/ml-explore/mlx
