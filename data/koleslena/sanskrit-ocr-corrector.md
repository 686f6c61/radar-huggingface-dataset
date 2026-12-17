# koleslena/sanskrit-ocr-corrector

## Resumen

`sanskrit-ocr-corrector` es un modelo de correccion post-OCR para sanscrito escrito en devanagari, desarrollado por el usuario koleslena y publicado en Hugging Face bajo licencia GPL-3.0. Su funcion no es reescribir el texto, sino etiquetar caracteres concretos con una de cuatro operaciones (mantener, eliminar, sustituir o insertar despues), de modo que cada correccion queda localizada con su posicion y su nivel de confianza. Resuelve un problema muy especifico: los errores tipicos de los motores OCR sobre devanagari, como letras confundidas, espacios perdidos o sobrantes, y la confusion de la cifra `५` con la avagraha, el virama o el anusvara.

El repositorio (0,4 GB) incluye dos variantes de correccion: un denoiser (`denoiser.pth`) que predice en cada posicion el signo correcto y una cabeza de inserciones, y un etiquetador de ediciones (`edit_tagger.pth`) construido sobre un encoder transformer de 32,1 millones de parametros con tres cabezas. El encoder base (`encoder.pth`) es una modelo de lenguaje de caracteres preentrenada sobre sanscrito revisado (DCS, GRETIL y los estandares de la particion de entrenamiento del benchmark de Maheshwari et al., 2022) con 68 millones de caracteres. La libreria `sanskrit_tagger` (version 0.4.2 o superior para usar el denoiser) expone la API de carga y correccion.

Es relevante porque la digitalizacion de corpus sanscritos depende de pipelines OCR cuya tasa de error en devanagari sigue siendo alta; este modelo reduce el CER de un 4,22% a un 3,15% y el WER de un 31,64% a un 22,90% sobre 5000 frases de validacion del benchmark citado, manteniendo trazabilidad completa de cada edicion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (32,1 M de parametros en el etiquetador de ediciones) con cabezas de prediccion por caracter; denoiser con el mismo encoder y una cabeza de signo mas una cabeza de inserciones |
| Parametros totales | 32,1 millones (etiquetador de ediciones); el denoiser reutiliza el mismo encoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `.pth`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Sanscrito (`sa`), en escritura devanagari |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`.pth`); vocabulario en `vocab.json`; confusion en `confusion.json`; lexico en `lexicon.txt` (SLP1) |

## Arquitectura y entrenamiento

El nucleo es un encoder transformer de 32,1 millones de parametros que opera a nivel de caracter sobre texto en devanagari. Sobre ese encoder se montan dos cabezas de correccion: el etiquetador de ediciones (`edit_tagger.pth`), con tres cabezas que deciden mantener, eliminar o sustituir cada caracter e insertar despues; y el denoiser (`denoiser.pth`), con una cabeza que nombra en cada posicion el signo que deberia estar ahi (el mismo, otro o ninguno) mas una cabeza de inserciones. El denoiser es la variante por defecto en la libreria a partir de la version 0.4.2 y prescinde del hibrido con la matriz de confusion.

El preentrenamiento del encoder se hizo sobre sanscrito revisado procedente de DCS, GRETIL y los estandares de la particion de entrenamiento del benchmark de Maheshwari et al. (2022), con un total de 68 millones de caracteres; se elimino del corpus cualquier solapamiento con las particiones de validacion y test. Las cabezas de correccion se entrenaron con pares "reconocido - estandar" de la particion de entrenamiento del mismo benchmark. El repositorio incluye ademas `confusion.json`, una matriz de confusion que, combinada con el encoder, participa en la seleccion de sustituciones en la variante hibrida del etiquetador, y `lexicon.txt`, un lexico de aproximadamente un millon de formas verbales en SLP1 (DCS mas estandares del benchmark) que se usa para marcar palabras ausentes del sanscrito como aviso al revisor humano, no como correccion automatica.

## Capacidades

- Correccion post-OCR de texto sanscrito en devanagari: letras confundidas, espacios perdidos o sobrantes, y confusion de la cifra `५` con avagraha, virama o anusvara.
- Salida con trazabilidad completa: cada edicion se expone como tupla `(start, end, was, now)` con posicion y confianza, sin reescritura silenciosa del texto.
- Dos modos de correccion: denoiser (por defecto en `sanskrit_tagger >= 0.4.2`) y etiquetador de ediciones (`model="tagger"`), este ultimo con variante hibrida que incorpora la matriz de confusion.
- Marcado de palabras fuera de lexico mediante `lexicon.txt` (aviso para revision humana).
- Procesamiento a nivel de caracter, lo que permite corregir sin alterar la estructura del texto original.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Digitalizacion de manuscritos y ediciones impresas en devanagari: el modelo se inserta como etapa posterior al OCR para reducir el CER de un 4,22% a un 3,15% y el WER de un 31,64% a un 22,90% sobre el benchmark de Maheshwari et al., manteniendo cada edicion registrada para auditoria filologica.
- Revision academica asistida de corpus sanscritos: las ediciones etiquetadas con posicion y confianza permiten a un filologo aceptar o rechazar cada cambio individualmente en lugar de revisar el texto completo.
- Limpieza de corpus para entrenamiento de modelos de lenguaje en sanscrito: el marcado de palabras ausentes del lexico (`lexicon.txt`) sirve para filtrar o priorizar fragmentos antes de incorporarlos a un corpus de preentrenamiento.
- Normalizacion de confusiones tipicas de OCR en devanagari: la confusion sistematica de `५` con avagraha, virama o anusvara se corrige de forma dirigida sin tocar el resto del texto.
- Integracion en pipelines de publicacion digital de textos clasicos: la API de `sanskrit_tagger` permite encadenar OCR, correccion y exportacion a SLP1 o a otros formatos de transcripcion.
- Control de calidad en proyectos de digitalizacion masiva: la tasa de ediciones aplicadas y su confianza sirven como metrica de calidad por lote y permiten detectar documentos con OCR especialmente degradado.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion del benchmark de Maheshwari et al. (2022), 5000 frases, medida por corpus:

| Sistema | CER | WER |
|---|---|---|
| Entrada del reconocedor | 4,22% | 31,64% |
| Modelo de ediciones, hibrido | 3,39% | 24,02% |
| Denoiser | 3,15% | 22,90% |

Datos adicionales declarados por el autor: entre las ediciones realizadas, el 62-65% son correctas; el modelo elimina aproximadamente una de cada cinco errores de la entrada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,1 millones de parametros en precision completa (fp32) el modelo ocupa del orden de 130 MB, y el repositorio completo pesa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se requieren A100 ni H100. Cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Tambien es viable en CPU, dado el tamano del modelo, aunque no se publican cifras de latencia.
- Opciones de despliegue: la via documentada es la libreria `sanskrit_tagger` (version 0.4.0 o superior; 0.4.2 o superior para el denoiser). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de correccion post-OCR para sanscrito ni de etiquetado de errores en devanagari.

## Limitaciones y advertencias

- La entrada debe estar en devanagari; otras escrituras deben convertirse fuera del modelo.
- El modelo conoce mejor los errores del reconocedor con el que se construyo el benchmark que los de otros motores OCR, por lo que su rendimiento puede degradarse con motores distintos.
- La tipografia que no puede inferirse del contexto (danda doble frente a simple, tipos de guion) apenas se corrige.
- Solo se corrige aproximadamente una de cada cinco errores de la entrada, y solo el 62-65% de las ediciones aplicadas son correctas; el modelo esta pensado como asistencia con trazabilidad, no como correccion automatica ciega.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y redistribucion; conviene revisar la compatibilidad con el producto o pipeline donde se integre.
- El marcado de palabras fuera de lexico es una sugerencia para revision humana, no una correccion.
- No se documentan sesgos especificos ni tasas de alucinacion; el modelo no genera texto libre, solo etiqueta ediciones sobre la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/koleslena/sanskrit-ocr-corrector
- Benchmark citado (Maheshwari et al., 2022): no se proporciona enlace en la informacion disponible.
- Repositorio de la libreria `sanskrit_tagger`: no se proporciona enlace en la informacion disponible.
- Paper, blog o demo adicionales: no disponibles.
