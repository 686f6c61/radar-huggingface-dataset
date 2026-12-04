# koleslena/sanskrit-ocr-corrector

## Resumen

El modelo `koleslena/sanskrit-ocr-corrector` es un corrector de errores de reconocimiento optico de caracteres (OCR) para texto en sanscrito escrito en devanagari. Lo desarrolla el usuario koleslena y se publica bajo licencia GPL-3.0. A diferencia de un modelo generativo que reescribe el texto, este sistema actua como un etiquetador a nivel de caracter: para cada posicion decide si mantener, eliminar, sustituir o insertar un caracter, de modo que cada correccion queda registrada con su posicion y su nivel de confianza. Esto lo hace auditable y apto para pipelines de digitalizacion de corpus.

Tecnicamente se compone de un encoder transformer de 32,1 millones de parametros (preentrenado como modelo de lenguaje sobre 68 millones de caracteres de sanscrito revisado) y tres cabezas de edicion. Ademas incorpora un modo hibrido que combina las predicciones del etiquetador con una matriz de confusion de caracteres (`confusion.json`) para elegir la sustitucion mas probable.

Es relevante porque ataca un problema muy concreto de las humanidades digitales: la correccion posterior al OCR de textos sanscritos, donde errores tipicos como la confusion de la cifra `५` con la avagraha, la perdida de viramas o anusvaras y los espacios mal segmentados degradan la calidad del corpus. La model card reporta una reduccion del CER del 4,22 % al 3,39 % sobre la validacion del benchmark de Maheshwari et al. (2022).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con tres cabezas de edicion (tagger a nivel de caracter) |
| Parametros totales | 32,1 millones (encoder `edit_tagger.pth`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sanscrito (codigo `sa`), escritura devanagari |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`.pth`) mas `vocab.json` y `confusion.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de etiquetado de secuencias: un encoder transformer procesa la cadena de caracteres en devanagari y tres cabezas predicen, para cada posicion, la operacion de edicion correspondiente (mantener, eliminar, sustituir o insertar despues). El repositorio incluye dos checkpoints: `edit_tagger.pth`, con el encoder y las cabezas entrenadas sobre pares "texto reconocido - texto de referencia" de la particion de entrenamiento del benchmark, y `encoder.pth`, el mismo encoder antes del ajuste fino, que actua como modelo de lenguaje y, junto con la matriz de confusion, alimenta el modo hibrido de seleccion de sustituciones.

El preentrenamiento del encoder se realizo sobre 68 millones de caracteres de sanscrito revisado procedente de DCS, GRETIL y los textos de referencia de la particion de entrenamiento del benchmark, eliminando cualquier solapamiento con las particiones de validacion y test. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Correccion posterior al OCR de texto sanscrito en devanagari: letras confundidas, espacios perdidos o sobrantes, digitos `५` en lugar de avagraha, viramas y anusvaras ausentes.
- Etiquetado de ediciones explicito: cada cambio se devuelve con posicion de inicio y fin, caracter original, caracter nuevo y confianza.
- Modo hibrido que combina el etiquetador de ediciones con un modelo de lenguaje y una matriz de confusion para elegir la sustitucion.
- Procesamiento a nivel de caracter, sin reescritura libre del texto, lo que preserva la trazabilidad de cada cambio.
- Integracion mediante la libreria `sanskrit_tagger` (version 0.4.0 o superior) con la funcion `load_corrector`.

## Casos de uso

- Digitalizacion de manuscritos sanscritos: tras pasar un OCR sobre imagenes de textos en devanagari, el corrector reduce el CER del 4,22 % al 3,39 % segun la model card, lo que mejora la calidad del corpus antes de su publicacion.
- Construccion de corpus linguisticos anotados: al devolver ediciones con posicion y confianza, permite filtrar correcciones de alta confianza y revisar manualmente las dudosas, manteniendo un registro auditable.
- Edicion critica y filologia: los investigadores pueden aplicar el corrector como primera pasada y revisar unicamente las ediciones marcadas, reduciendo el trabajo manual sobre errores sistematicos como la confusion de `५` con avagraha.
- Limpieza de transcripciones de GRETIL o DCS: el encoder se preentreno sobre estos corpus, por lo que el modelo reconoce sus convenciones tipograficas y puede normalizar textos derivados de ellos.
- Preprocesamiento para busqueda y recuperacion: reducir errores de OCR mejora la coincidencia en motores de busqueda sobre corpus sanscritos, donde una sola letra mal reconocida impide encontrar un termino.
- Pipeline de publicacion digital de textos clasicos: integrado en un flujo de conversion de PDF o imagenes a texto estructurado, el corrector actua como etapa final antes de la revision humana.
- Analisis de errores de motores OCR: al comparar las ediciones propuestas con el texto de entrada se pueden identificar patrones de fallo del motor de reconocimiento utilizado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre la particion de validacion del benchmark de Maheshwari et al. (2022), 5000 frases:

| Sistema | CER | WER |
|---|---|---|
| Entrada del reconocedor (sin correccion) | 4,22 % | 31,64 % |
| Modelo `large_ft10` / `large_long`, modo hibrido | 3,39 % | 24,02 % |

La model card indica ademas que alrededor del 65 % de las ediciones realizadas son correctas y que el modelo elimina aproximadamente uno de cada cinco errores de entrada. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,1 millones de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1060, RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: la libreria `sanskrit_tagger` (version 0.4.0 o superior) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de correccion posterior al OCR para sanscrito con los que establecer una comparativa de parametros, contexto, rendimiento y licencia. El unico punto de referencia es el propio reconocedor de entrada del benchmark de Maheshwari et al. (2022), frente al cual el modelo mejora el CER en 0,83 puntos porcentuales y el WER en 7,62 puntos.

## Limitaciones y advertencias

- La entrada debe estar en devanagari; otras escrituras deben transliterarse fuera del modelo.
- El modelo esta especializado en los errores del reconocedor con el que se construyo el benchmark y puede generalizar peor a fallos de otros motores de OCR.
- Solo corrige aproximadamente uno de cada cinco errores de entrada, y alrededor del 35 % de las ediciones realizadas son incorrectas, por lo que no sustituye la revision humana.
- La tipografia que no puede inferirse del contexto (doble danda frente a danda simple, tipos de guion) apenas se corrige.
- Riesgo de sesgo hacia las convenciones de los corpus de entrenamiento (DCS, GRETIL y los textos de referencia del benchmark), que pueden no coincidir con las de otros textos.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial es posible, pero la distribucion de obras derivadas debe mantenerse bajo la misma licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koleslena/sanskrit-ocr-corrector
- Benchmark de referencia citado en la model card: Maheshwari et al. (2022) (no se proporciona URL directa en la informacion disponible)
- Libreria `sanskrit_tagger`: no disponible en la informacion proporcionada
