# Avaya03/understudy-gst-invoice-2b

## Resumen

Understudy GST invoice 2B es un modelo de lenguaje especializado en una única tarea: convertir el texto de una factura GST india en JSON estructurado con 11 campos. Lo desarrolla Avaya03 (proyecto Understudy), un kit open source que entrena modelos pequeños para sustituir a modelos grandes en tareas concretas. El modelo parte de Qwen/Qwen3.5-2B y se ajustó mediante LoRA con destilación de Qwen3.5-9B como profesor.

Es relevante porque demuestra que un modelo de 2B, ajustado con 1.673 ejemplos sintéticos validados por reglas, iguala en precisión a Gemini 3.1 Flash-Lite (99,3 % de facturas completamente correctas en un conjunto de prueba de 150 facturas) con un coste de inferencia muy inferior. El tamaño del repositorio es de 2,1 GB e incluye pesos en GGUF (Q8_0) y el adaptador LoRA.

La advertencia principal es metodológica: todos los datos de entrenamiento y prueba son sintéticos, generados por el mismo generador, y una de las tres maquetas del examen inicial se añadió después al entrenamiento, por lo que el resultado no es completamente ciego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste LoRA (rank 16) sobre Qwen/Qwen3.5-2B |
| Parametros totales | Prefijo del nombre indica 2B; recuento no verificado |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (pesos fusionados); adaptador LoRA sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) y adaptador LoRA; el repo incluye safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA de rango 16 sobre Qwen3.5-2B, entrenado durante 2 épocas con tasa de aprendizaje 2e-4 usando Unsloth sobre una única GPU L40S (unos 25 minutos en total, incluyendo etiquetado y pruebas). El objetivo es generar JSON con 11 campos a partir del texto de una factura GST india, con las etiquetas think desactivadas.

Los datos de entrenamiento son 1.673 ejemplos. Todas las respuestas las generó Qwen3.5-9B (Apache 2.0) y solo se conservaron las que pasaron las reglas de validación del proyecto (carácter de control del GSTIN, aritmética de impuestos y concordancia de todos los valores impresos en la página). No se usó salida de Gemini ni de otros modelos cerrados. Los artefactos publicados son el modelo fusionado en GGUF Q8_0 y el adaptador LoRA en `lora/`.

## Capacidades

- Extracción de información: convierte texto de facturas GST indias en JSON con 11 campos.
- Generación de texto condicionada a un prompt exacto documentado en `system_prompt.txt`.
- Ejecución con razonamiento desactivado (etiquetas think desactivadas), requisito para el uso previsto.
- Compatible con la API de Ollama y su interfaz compatible con OpenAI.
- No soporta visión: no lee PDFs, escaneos ni fotos.
- Capacidades multilingües limitadas al inglés en los datos de entrenamiento; el dominio es específico de facturas indias.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas GST en formato texto: enviar el texto extraído previamente (OCR) de una factura al modelo con el prompt documentado para obtener JSON estructurado con los 11 campos, apto para carga en sistemas contables.
- Prevalidación en pipelines de cuentas a pagar: usar el modelo como primer filtro para parsear facturas y aplicar después las reglas de validación del proyecto (GSTIN, aritmética de impuestos), escalando a un modelo mayor solo los casos que fallan.
- Clasificación y registro de proveedores: extraer GSTIN y datos del emisor para dar de alta o verificar proveedores en un ERP, siempre que la factura siga una de las 12 maquetas conocidas.
- Automatización de conciliación fiscal: generar los campos de base imponible, impuesto y total para cruzarlos con declaraciones internas antes de la revisión humana.
- Prototipado de aplicaciones de facturación: el modelo es pequeño (GGUF Q8_0) y puede ejecutarse en local para iterar sobre pipelines de extracción sin coste de API.
- Extracción en segundo plano con Ollama: desplegar el modelo con `ollama create understudy-student-v3 -f Modelfile` y exponer la API compatible con OpenAI con `reasoning_effort: none` y `temperature: 0` para procesos por lotes.

## Benchmarks y rendimiento

Evaluación sobre 150 facturas sintéticas en tres maquetas que no aparecen en entrenamiento. "Completamente correcto" significa que los 11 campos coinciden con la clave de respuestas.

| Modelo | Completamente correcto | Completamente correcto en el primer examen |
|---|---:|---:|
| Este modelo (v3) | 99,3 % | 98,7 % |
| Gemini 3.1 Flash-Lite | 99,3 % | 99,3 % |
| Qwen3.5-9B (profesor) | 93,3 % | 81,3 % |
| Qwen3.5-2B (sin entrenar) | 60,0 % | 46,0 % |

Notas del autor: es la tercera versión (la segunda falló sus pruebas y se cambiaron las maquetas de entrenamiento y una regla de comprobación tras analizar los errores); una maqueta del primer examen se añadió posteriormente al entrenamiento, aunque no las facturas de prueba.

## Requisitos de hardware

- Tamaño de pesos: el repositorio ocupa 2,1 GB; el GGUF Q8_0 correspondiente a un modelo de 2B cabe holgadamente en VRAM de consumo.
- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con Q8_0 para un modelo de prefijo 2B, el orden de magnitud es de unos 2-3 GB de VRAM más overhead de contexto; el autor no publica cifras verificadas.
- GPU recomendadas: el entrenamiento se hizo en una L40S. Para inferencia, cualquier GPU con unos 4-6 GB de VRAM debería bastar, pero no hay cifras publicadas.
- GPU de consumo: previsiblemente cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no confirmado por el autor.
- Despliegue: Ollama (`Modelfile` incluido en el repo) con API compatible con OpenAI; también es posible usar el GGUF con llama.cpp, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Understudy GST invoice 2B (v3) | 2B | No disponible | 99,3 % completamente correcto | Apache 2.0 | Hugging Face (363 descargas) |
| Qwen3.5-2B base | 2B | No disponible | 60,0 % completamente correcto | No disponible en esta ficha | Hugging Face |
| Qwen3.5-9B (profesor) | 9B | No disponible | 93,3 % completamente correcto | Apache 2.0 | Hugging Face |
| Gemini 3.1 Flash-Lite | Cerrado | No disponible | 99,3 % completamente correcto | Propietaria | API de Google |

La comparativa se limita a la tarea de extracción de facturas GST india; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y prueba son sintéticos, generados por un único generador; los productos, nombres y estilos de numeración provienen de las mismas listas. No se ha probado con facturas reales.
- El resultado de 99,3 % no es completamente ciego: es la tercera versión, las maquetas de entrenamiento y una regla de comprobación se ajustaron tras fallar la v2, y una maqueta del primer examen se incorporó después al entrenamiento.
- Solo procesa texto: no lee PDFs, escaneos ni fotos.
- Específico de facturas GST indias; conoce 12 maquetas de entrenamiento y se esperan más errores en formatos alejados de ellas.
- Error sistemático en facturas con descuento por volumen (precio de lista, descuento y precio neto): falló 66 de 80 facturas sintéticas de este tipo al usar la columna de precio equivocada. Comprobar que cantidad × precio unitario coincide con la base imponible.
- El autor recomienda validar cada respuesta con reglas (carácter de control del GSTIN, aritmética de impuestos, valores impresos en la página) y escalar a un modelo mayor las que fallan; usar el modelo sin esas comprobaciones es responsabilidad del usuario.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no constituye asesoramiento contable ni fiscal.
- Riesgo de alucinación en campos numéricos y de identificación fuera de los formatos entrenados; no hay datos sobre sesgos.
- Idiomas: solo inglés en los datos de entrenamiento; no hay evidencia de calidad en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Avaya03/understudy-gst-invoice-2b
- Repositorio Understudy: https://github.com/Avaya02/understudy
- Ollama: https://ollama.com
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
