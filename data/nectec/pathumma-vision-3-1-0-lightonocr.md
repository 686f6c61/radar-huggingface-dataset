# nectec/Pathumma-vision-3.1.0-LightOnOCR

## Resumen

Pathumma-vision-3.1.0-LightOnOCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en documentos tailandeses, desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia). Se trata de un fine-tuning completo del modelo base lightonai/LightOnOCR-3-0.8B, un modelo de vision-lenguaje de aproximadamente 0,85 mil millones de parametros construido sobre la arquitectura Qwen3.5. El modelo recibe una imagen de una pagina y devuelve Markdown estructurado, con el texto en orden de lectura, encabezados y tablas representadas como HTML conservando las celdas combinadas.

El problema que resuelve es concreto: la digitalizacion fiable de documentos tailandeses, un idioma con escasa representacion en modelos OCR generalistas. Frente al modelo base, este fine-tuning mejora la precision en tablas y adapta el reconocimiento a las particularidades del tailandes, incluyendo la normalizacion de caracteres como sara am. Es relevante porque combina un tamano reducido (apto para GPU de consumo) con una licencia Apache-2.0 permisiva y un rendimiento competitivo en benchmarks internos frente a alternativas como OpenThai2.2-OCR-Markdown.

El modelo forma parte de la familia Pathumma-vision y tiene un hermano, nectec/Pathumma-vision-3.1.0, entrenado sobre los mismos datos desde otro modelo base, que obtiene puntuaciones ligeramente superiores en la mayoria de pruebas, es entre 2 y 4 veces mas rapido y ademas devuelve cajas delimitadoras por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (qwen3_5), image-text-to-text |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de salida maxima por pagina |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | Tailandes (th) con ingles mezclado (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lightonai/LightOnOCR-3-0.8B |
| Tamano del repo | 3,4 GB |
| Libreria | transformers (>=5.19) |

## Arquitectura y entrenamiento

El modelo parte de lightonai/LightOnOCR-3-0.8B, una arquitectura de tipo qwen3_5 para entrada imagen-texto y salida de texto. El entrenamiento consistio en un fine-tuning completo de todos los pesos durante 3 epocas con una tasa de aprendizaje de 2e-5 (la torre de vision a la mitad), con una pagina por paso de GPU en 4 GPUs y acumulacion de 2 pasos. El conjunto de entrenamiento consta de 83.547 paginas: 72.090 paginas de documentos tailandeses con objetivos Markdown/HTML y 11.457 paginas sinteticas con objetivos de cajas (el formato `grounding` del modelo base).

Los objetivos se limpiaron antes del entrenamiento: los rellenos de puntos se acortaron a `...`, se eliminaron los atributos de estilo en linea de las etiquetas de tabla, se quitaron caracteres invisibles y se descartaron dos fuentes de baja calidad. Los pesos publicados son una mezcla del 70% de los pesos afinados y el 30% de los pesos base (promedio simple), combinacion que puntuo mejor en tablas que los pesos afinados solos. El prompt `grounding` del modelo base formo parte del entrenamiento solo con paginas sinteticas, aunque la salida de cajas no se ha evaluado para este modelo.

Una innovacion practica destacable es el uso de `flash-linear-attention`, que habilita la ruta rapida de la arquitectura base. Ademas, el script incluido aplica un guardia de bucle durante la decodificacion que prohibe el token que continuaria una secuencia repetitiva, problema que aparece en paginas con lineas de puntos guia o tablas largas.

## Capacidades

- OCR de documentos tailandeses: lee una imagen de pagina (escaneo, foto o pagina PDF renderizada) y devuelve Markdown con el texto en orden de lectura.
- Reconocimiento de tablas: genera tablas como HTML conservando las celdas combinadas.
- Deteccion de encabezados y estructura del documento.
- Mezcla de tailandes e ingles en el mismo documento.
- Normalizacion de caracteres tailandeses, incluida la conversion de sara am al caracter unico.
- Guardia de bucle integrada en el script de inferencia para evitar repeticiones degeneradas.
- Capacidad de grounding (cajas delimitadoras) heredada del modelo base, aunque no evaluada en este fine-tuning.
- Decodificacion greedy con `use_cache=True` y plantilla de chat con las etiquetas think desactivadas y turno de usuario solo con imagen.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion masiva de archivos administrativos tailandeses: el modelo convierte lotes de escaneos en Markdown estructurado listo para indexar en un motor de busqueda o base de datos documental, gracias a su salida en orden de lectura y a la conservacion de encabezados.
- Extraccion de tablas financieras y contables: al devolver tablas en HTML con celdas combinadas, permite reconstruir balances y facturas tailandesas en hojas de calculo o bases de datos relacionales sin perder la estructura.
- Procesamiento de facturas y recibos: integrado en un pipeline de cuentas por pagar, extrae lineas de concepto, importes e impuestos de documentos tailandeses escaneados para su validacion automatica.
- Construccion de corpus para entrenamiento de modelos: genera texto limpio y normalizado (sara am unificado, rellenos colapsados) a partir de PDF renderizados, util para crear datasets de PLN en tailandes.
- Digitalizacion de documentacion regulatoria y legal: paginas con texto denso y tablas de referencia se convierten en Markdown navegable para sistemas de gestion documental o de consulta interna.
- Accesibilidad y lectura asistida: conversion de imagenes de documentos a texto estructurado que puede reproducirse con lectores de pantalla o traducirse posteriormente.
- Automatizacion de back office con GPU de consumo: al tratarse de un modelo de 0,85B, puede desplegarse en una unica GPU consumer para procesar colas de documentos sin depender de infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor sobre cuatro conjuntos de prueba tailandeses. La puntuacion de texto es 100 x (1 - distancia de edicion total / caracteres de referencia totales) con las tablas eliminadas de ambos lados. La puntuacion de tabla es TEDS. Mayor es mejor.

| Conjunto de prueba | Metrica | Tamano | Este modelo | Pathumma-vision-3.1.0 | OpenThai2.2-OCR-Markdown |
|---|---|---|---|---|---|
| ThaiOCRBench, document parsing | texto | 211 paginas | 88,9 | **91,3** | 88,8 |
| ThaiOCRBench, document parsing | tabla | 144 tablas | **79,8** | 78,2 | 73,9 |
| ThaiOCRBench, tables | tabla | 217 tablas | 71,5 | **74,3** | 70,8 |
| Pathumma DocBench | texto | 299 paginas | 93,8 | **95,4** | 95,0 |
| Pathumma TableBench | tabla | 360 tablas | 81,6 | **83,9** | 79,4 |

El autor advierte de que estas cifras no son las oficiales de los benchmarks y no son comparables con numeros publicados, incluidos los de la model card del modelo base. El aumento de imagen pequena a 1.540 pixeles elevo la precision media de texto por pagina de 77,0 a 90,0 en ThaiOCRBench document parsing y redujo las paginas con puntuacion inferior a 50 de 32 de 211 a 6.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de ~0,85B en precision completa, el modelo ocupa alrededor de 1,7 GB en fp16; el repo completo pesa 3,4 GB. En cuantizacion de 8 bits o 4 bits cabria holgadamente en GPU de 8 GB o menos, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: el autor midio en una A100 con transformers estandar, con un tiempo de 15 a 35 segundos por pagina (mas en tablas densas). Tambien es viable en RTX 4090, RTX 3090 y GPUs consumer de gama media-alta.
- Cabe en GPU de consumo: si, dado el tamano de 0,85B; una RTX 3060 de 12 GB o superior es suficiente en fp16.
- Opciones de despliegue: transformers >=5.19 con el script `thai_ocr.py` incluido; se recomienda instalar `flash-linear-attention` para activar la ruta rapida de la arquitectura base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 15 a 35 segundos por pagina en una A100 con transformers; no se proporcionan cifras de throughput por lote ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma-vision-3.1.0-LightOnOCR (este) | ~0,85B | 8.192 tokens | OCR tailandes, Markdown + tablas HTML | Apache-2.0 | Hugging Face |
| Pathumma-vision-3.1.0 | no disponible | no disponible | OCR tailandes, Markdown + cajas por bloque; 2-4x mas rapido | no disponible | Hugging Face |
| OpenThai2.2-OCR-Markdown | no disponible | no disponible | OCR tailandes a Markdown | no disponible | no disponible |
| lightonai/LightOnOCR-3-0.8B (base) | ~0,9B | no disponible | OCR generalista | no disponible | Hugging Face |

Frente a su hermano Pathumma-vision-3.1.0, este modelo gana en la metrica de tabla de ThaiOCRBench document parsing (79,8 frente a 78,2) pero pierde en el resto de pruebas y es entre 2 y 4 veces mas lento. Frente a OpenThai2.2-OCR-Markdown, supera en todas las metricas de tabla y queda practicamente empatado o ligeramente por debajo en texto.

## Limitaciones y advertencias

- Riesgo de alucinacion en imagenes pequenas: si el lado mayor de la pagina esta por debajo de 1.540 pixeles, el modelo puede malinterpretar e inventar texto; es imprescindible ampliar la imagen antes de la inferencia.
- Bucles de repeticion: en paginas con lineas de puntos guia o tablas largas puede repetir una secuencia corta hasta agotar el limite de tokens; el script incluye un guardia de bucle que debe mantenerse activo.
- Truncamiento: las paginas que superan los 8.192 tokens de salida se truncan, lo que puede perder contenido en documentos muy densos.
- Cobertura limitada de idiomas: solo tailandes con ingles mezclado; no es un modelo OCR multilingue general.
- Salida de cajas no evaluada: aunque el entrenamiento incluyo el formato `grounding`, la salida de cajas delimitadoras no se ha evaluado para este modelo; para cajas se recomienda el modelo hermano.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre documentos tailandeses puede tener un rendimiento inferior en otros dominios o variantes regionales.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del modelo base lightonai/LightOnOCR-3-0.8B, cuyos terminos conviene revisar.
- Benchmarks no oficiales: las cifras de evaluacion son internas del autor y no comparables con resultados publicados de otros modelos.
- Normalizacion obligatoria: si no se usa `thai_ocr.py`, hay que aplicar `text.replace("ํา", "ำ")` para unificar sara am.
- Dependencia de transformers >=5.19: versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-vision-3.1.0-LightOnOCR
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Modelo hermano: https://huggingface.co/nectec/Pathumma-vision-3.1.0
- Script de inferencia: `thai_ocr.py` incluido en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
