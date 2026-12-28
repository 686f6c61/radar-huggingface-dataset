# cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44

## Resumen
`exp44-crnn-mishneh-pre-k2-f2-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en el marco del experimento `exp44` sobre el "metodo de paginas sin etiquetar". Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC entrenada desde cero para leer lineas manuscritas en escritura sefardi del siglo XV.

El modelo forma parte de la prueba `a_f2_pre_s44` (pretrain from scratch, semilla 44, fold 2) sobre el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037). Su conjunto de entrenamiento son 50.000 lineas sinteticas generadas localmente (`mt_glyph_a_f2_50k`), un enfoque habitual en HTR cuando no hay transcripciones humanas suficientes.

Es relevante como evidencia reproducible de una metodologia de bajo coste: pese a contar con solo 5.329.926 parametros, alcanza un CER de 0,3559 y un WER de 0,9619 en dos paginas de desarrollo (152 lineas, decodificacion greedy). El resultado refleja una tarea dificil (manuscrito historico sin trascripciones) y sirve como linea base para iteraciones posteriores del metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (CNN + capas recurrentes + salida CTC) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por linea, sin contexto textual) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el Hub) |
| Idiomas soportados | No disponible (escritura hebrea sefardi del manuscrito; el campo del Hub no lo declara) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un lector CRNN-CTC: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea y una parte recurrente modela la secuencia antes de una capa de salida CTC, que permite entrenar sin alineaciones caracter a caracter. El entrenamiento se realizo desde cero (sin inicializacion desde un modelo preexistente) con la semilla 44 y el pliegue de validacion 2.

Los datos de entrenamiento son 50.000 lineas sinteticas producidas con el conjunto local `mt_glyph_a_f2_50k`, no publicadas en el Hub. La validacion se realizo sobre dos paginas reales (152 lineas) del manuscrito *Mishneh Torah* (British Library, Or. 10037), con transcripciones del grupo hebreo de la HTR Winter School 2025 (CC BY-SA 4.0) e imagenes del proyecto Ktiv. No hay datos sobre RLHF, DPO, numero de tokens equivalentes ni composicion detallada del dataset sintetico.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes.
- Transcripcion en escritura hebrea sefardi del siglo XV, limitada a los glifos presentes en el corpus sintetico.
- Decodificacion CTC (greedy) sobre secuencias de caracteres.
- No dispone de: generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, capacidad de agentes ni modo de pensamiento.

## Casos de uso
- Plataforma de transcripcion asistida de manuscritos sefardies: el CRNN CTC de 5,3 M de parametros puede integrarse como primer lote de lectura automatica y usarse para priorizar las lineas que necesita revisar un paleografo.
- Busqueda por palabras clave en fondos digitalizados: las salidas CTC permiten indexar parcialmente lineas de portales como Ktiv sin una transcripcion completa previa.
- Evaluacion de pipelines de generacion de datos sinteticos: sirve para medir si un conjunto sintetico (como el `mt_glyph_a_f2_50k`) transfiere a manuscritos reales, usando CER y WER sobre pliegues concretos.
- Investigacion metodologica: linea base reproducible en semilla 44 y pliegue 2 para comparar variantes del metodo `exp44` (distintas semillas, pliegues o fuentes sinteticas).
- Prototipado local: al ocupar solo unos pocos megabytes, se puede ejecutar en CPU para pruebas de concepto en instituciones pequenas sin infraestructura GPU.
- Extraccion de texto para humanidades digitales: primera etapa de un flujo CRNN + correccion humana en proyectos sobre el patrimonio hebreo de la British Library o la National Library of Israel.

## Benchmarks y rendimiento
Resultados publicados en la model card (dos paginas de desarrollo, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0.3559 |
| WER | 0.9619 |

No se han publicado comparativas con otros modelos en la informacion disponible; el autor no incluye tablas de benchmarks frente a alternativas.

## Requisitos de hardware
- VRAM estimada: por debajo de 1 GB para inferencia; 5.329.926 parametros en FP32 ocupan unos 21 MB, y en safetensors el repositorio figura como 0.0 GB.
- GPU recomendadas: cualquiera con soporte CUDA moderno (RTX 30xx/40xx, A100, H100) resulta ampliamente suficiente; tambien es viable en CPU.
- Cabe en GPU de consumo: si, incluida cualquier RTX, GTX o incluso Raspberry Pi con inferencia en CPU.
- Opciones de despliegue: no consta integracion con vLLM, llama.cpp, Ollama ni TGI (no es un LLM); se usaria en un script PyTorch propio con `safetensors` y una libreria de lectura HTR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no menciona modelos comparables de la misma tarea o categoria; no se dispone de cifras de alternativas como modelos HTR entrenados con PALM/PERO o herramientas de Kraken para comparar.

## Limitaciones y advertencias
- Metrica de calidad muy baja para uso automatico: CER 0,3559 y WER 0,9619 en validacion implican la revision humana del 100 % del texto.
- Entrenado sobre un unico manuscrito (Mishneh Torah, Or. 10037) con datos sinteticos; la transferencia a otros fondos, letras o manos no esta evaluada.
- No hay informacion sobre sesgos: el modelo solo lee glifos sefardies sinteticos y puede fallar sistematicamente fuera de ese repertorio.
- Riesgo de alucinacion de secuencias: en CTC-CTC sobre imagenes con ruido, el modelo puede emitir caracteres con alta confianza que no existen en el original.
- Licencia MIT permite uso comercial, pero las transcripciones de referencia de la HTR Winter School 2025 estan bajo CC BY-SA 4.0 y las imagenes provienen de la British Library y el proyecto Ktiv, con sus propias condiciones.
- Las imagenes, los PNG de lineas y el conjunto sintetico no se publican en el Hub; sin ellos no se puede reproducir exactamente el entrenamiento ni la validacion.
- Sin cuantizacion verificada ni servidor de inferencia disponible: su integracion en produccion requiere escribir y mantener el codigo de lectura.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44
- Transcripciones HTR Winter School 2025 (grupo hebreo, CC BY-SA 4.0): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (Biblioteca Nacional de Israel, imagenes): no disponible en la informacion proporcionada
- British Library, manuscrito Or. 10037 (referencia): no disponible en la informacion proporcionada
