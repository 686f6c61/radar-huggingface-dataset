# cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43

## Resumen
`cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) basado en una red neuronal convolucional recurrente (CRNN) con cabeza CTC, entrenado para leer lineas de escritura hebrea sefardi del siglo XV. Lo publica el usuario `cyttic` en Hugging Face como parte del experimento `exp44`, en su variante `a_f1_pre_s43`: preentrenamiento desde cero, semilla 43 y fold 1 de validacion cruzada.

El modelo se ha entrenado con 50.000 lineas sinteticas (conjunto local `mt_glyph_a_f1_50k`) y se evalua sobre dos paginas del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037). Con 5.329.926 parametros, es un modelo pequeno orientado a un dominio muy especifico: la transcripcion automatica de manuscritos hebreos medievales.

Su relevancia es acotada pero clara para la comunidad de humanidades digitales: documenta un metodo de entrenamiento con paginas sin etiquetar que obtiene un CER de 0,3113 y un WER de 0,9333 en modo greedy sobre 152 lineas de desarrollo, cifras que sirven como referencia reproducible para futuros experimentos de HTR en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito, escritura sefardi del siglo XV) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una CRNN clasica para HTR: capas convolucionales que extraen caracteristicas visuales de la imagen de la linea, seguidas de capas recurrentes que modelan la secuencia y una cabeza CTC que permite alinear la salida sin segmentacion a nivel de caracter. El modelo tiene 5.329.926 parametros, un tamano propio de un experimento academico reproducible en hardware modesto.

El entrenamiento se realizo desde cero (sin preentrenamiento sobre pesos externos) con 50.000 lineas sinteticas generadas localmente (`mt_glyph_a_f1_50k`), dentro de un metodo de entrenamiento con paginas sin etiquetar. La ejecucion corresponde a la semilla 43 y al fold 1 de una validacion cruzada, lo que indica que forma parte de una serie de experimentos comparativos. Las transcripciones de referencia proceden del HTR Winter School 2025 (grupo de hebreo, liderado por Bianca Plattner) bajo licencia CC BY-SA 4.0, y las imagenes del proyecto Ktiv de la British Library y la National Library of Israel.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre imagenes de manuscritos hebreos.
- Transcripcion de escritura sefardi del siglo XV, especificamente del manuscrito *Mishneh Torah* (British Library, Or. 10037).
- Salida de secuencia de caracteres mediante decodificacion CTC en modo greedy.
- Entrenamiento y evaluacion sobre lineas sinteticas generadas para el dominio.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling ni capacidades de agente.
- No se documenta soporte multilingue fuera del hebreo manuscrito del dominio de entrenamiento.

## Casos de uso
- Transcripcion asistida de manuscritos hebreos medievales: el modelo procesa imagenes de linea y devuelve una transcripcion candidata que un paleografo revisa y corrige, reduciendo el trabajo manual en documentos de escritura sefardi.
- Investigacion en HTR academico: sirve como linea base reproducible (semilla 43, fold 1) para comparar metodos de entrenamiento con paginas sin etiquetar frente a enfoques supervisados.
- Generacion de datos sinteticos para dominios de baja资源: su entrenamiento sobre 50.000 lineas sinteticas demuestra un flujo de trabajo replicable para otros manuscritos con pocas transcripciones disponibles.
- Digitalizacion de fondos de bibliotecas: integrado en pipelines de procesamiento por lotes de imagenes de linea de la coleccion Ktiv para obtener transcripciones preliminares indexables.
- Evaluacion de calidad de modelos HTR: las metricas publicadas (CER 0,3113 y WER 0,9333 sobre 152 lineas) permiten calibrar expectativas y comparar arquitecturas CRNN-CTC en hebreo.
- Formacion y docencia: el modelo, con 5,3 millones de parametros y licencia MIT, es adecuado como ejemplo practico en cursos de humanidades digitales sobre reconocimiento de escritura manuscrita.

## Benchmarks y rendimiento
Los unicos resultados publicados en la informacion disponible son del conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3113 |
| WER (Word Error Rate) | 0,9333 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo HTR, ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 5,3 millones de parametros en precision completa el modelo ocupa del orden de decenas de megabytes, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (por ejemplo, una RTX 3060 o superior) es suficiente, e incluso es viable la inferencia en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: no se documentan en la informacion disponible; al publicarse en safetensors, requiere cargar los pesos con la implementacion CRNN-CTC del autor (no se proporciona codigo en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se han encontrado en la informacion proporcionada modelos comparables de HTR en hebreo con los que establecer una comparativa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Rendimiento bajo en el conjunto de desarrollo: CER de 0,3113 y WER de 0,9333 indican que la transcripcion requiere revision humana sistematica.
- Dominio muy restringido: entrenado para lineas de un unico manuscrito (Mishneh Torah, Or. 10037) con escritura sefardi del siglo XV; no hay evidencia de generalizacion a otros manuscritos, epocas o estilos.
- Las imagenes de linea y los conjuntos sinteticos no estan publicados en el repositorio, lo que dificulta reproducir el entrenamiento y la evaluacion.
- Licencia MIT para los pesos, pero las transcripciones de referencia proceden del HTR Winter School 2025 bajo CC BY-SA 4.0 y las imagenes del proyecto Ktiv; cualquier uso derivado debe respetar esas condiciones de atribucion y comparticion.
- No hay informacion sobre sesgos, comportamiento fuera del dominio o robustez ante imagenes con ruido, manchas o resolucion distinta.
- El repositorio tiene 0 descargas y 0 likes y no incluye pipeline declarado, por lo que se desconoce el codigo de inferencia exacto y la tokenizacion/alfabeto de salida.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1-seed43
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
