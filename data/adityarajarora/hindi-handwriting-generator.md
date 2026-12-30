# AdityaRajArora/hindi-handwriting-generator

## Resumen
Hindi handwriting generator es un modelo de generacion de escritura manuscrita en devanagari desarrollado por AdityaRajArora, publicado en Hugging Face con licencia CC BY 4.0. Su tarea es concreta y acotada: generar una palabra hindi aislada en formato de imagen en escala de grises de 64x256 pixeles imitando el estilo de uno de los 12 escritores presentes en el corpus de entrenamiento.

El modelo emplea flow matching sobre los latentes del VAE de Stable Diffusion (sd-vae-ft-mse) y condiciona la generacion con caracteristicas congeladas de CANINE (google/canine-c), lo que le permite operar con un generador U-Net de aproximadamente 47 millones de pesos. El repositorio incluye ademas un reconocedor CRNN con CTC de 6,4 millones de pesos que se usa como juez automatico de la calidad de las muestras generadas.

Su relevancia es de nicho pero clara para la investigacion en reconocimiento de escritura manuscrita indic: es un generador pequeno (repo de 0,2 GB), entrenable en 4 horas en una GPU de consumo (RTX 5070 Ti), con evaluacion reproducida y un paquete de codigo abierto (MIT) que permite generar datos sinteticos para auditar o aumentar entrenamientos de OCR en devanagari.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion con flow matching sobre latentes del VAE de Stable Diffusion; condicionamiento textual con CANINE congelado |
| Parametros totales | 47M (generador U-Net); 6,4M (reconocedor CRNN con CTC) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el condicionamiento es una palabra codificada con CANINE) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa/flotante; no se documentan recortes de precision) |
| Idiomas soportados | Hindi (devanagari); etiqueta `hi` |
| Licencia | CC BY 4.0 para pesos e imagenes de muestra; codigo bajo MIT |
| Formato de pesos | safetensors (`generator.safetensors`, `recogniser.safetensors`) mas `config.json` |

## Arquitectura y entrenamiento
El generador es un U-Net de 47 millones de pesos entrenado con flow matching sobre los latentes de la misma familia de VAE que usa Stable Diffusion (se descarga `stabilityai/sd-vae-ft-mse`, licencia MIT). La condicion textual entra como salida congelada de `google/canine-c` (Apache-2.0), un encoder caracter-a-caracter entrenado con CANINE, que se adapta mejor a scripts indic que tokenizadores BPE. El muestreo usa 30 pasos del metodo de Heun con guia (guidance) 3.

El entrenamiento se realizo sobre 74 923 imagenes de 7 503 grupos de palabras escritas por 12 escritores, procedentes de IIIT-INDIC-HW-WORDS-Hindi (IIIT Hyderabad). Se corrieron 60 000 pasos con tamano de lote 128, semilla 0, aproximadamente 4 horas en una RTX 5070 Ti. Los datos se preprocesaron recortando, redimensionando a 64x256 y convirtiendo a escala de grises; se corrigieron 11 etiquetas y se excluyeron imagenes en blanco, etiquetas malformadas e imagenes con lineas impresas del entrenamiento del generador. Los pesos publicados son la media de los pesos tras los 60 000 pasos.

## Capacidades
- Generacion de una palabra hindi aislada como imagen en escala de grises de 64x256.
- Control de estilo por escritor entre 12 identidades fijas mediante el parametro `writer`.
- Reproducibilidad por semilla (`seed`), lo que permite generar multiples variantes de la misma palabra.
- Reconocimiento integrado: el modelo CRNN con CTC actua como juez automatico para estimar calidad (palabras y caracteres mal leidos, WER/CER).
- API Python sencilla mediante el paquete `hhw` (`Handwriter.load(...).draw([...], writer=..., seed=...)`).
- Demo interactiva en navegador publicada en Hugging Face Spaces.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de frases o parrafos.
- No es un modelo multilingue: unicamente devanagari/hindi.

## Casos de uso
- Aumento de datos para OCR en devanagari: generar muestras sinteticas de palabras para ampliar corpora de entrenamiento de reconocedores, dado que el modelo produce imagenes con distribucion cercana a las reales (FID 7.5 frente a 6.6 de reales tras el VAE).
- Investigacion en evaluacion de reconocedores: usar el CRNN integrado como juez para medir la sensibilidad de un sistema OCR a escrituras con estilos controlados (12 escritores) y separar errores de modelo de errores de estilo.
- Educacion y divulgacion sobre modelos generativos: su tamano reducido (47M) y el entrenamiento reproducible (una sola ejecucion, semilla 0, 4 h en GPU de consumo) lo hacen util para explicar flow matching y condicionamiento textual en charla y talleres.
- Demostracion interactiva en producto: el Spaces permite ensenar la generacion de caligrafia por escritor a usuarios finales sin infraestructura propia.
- Auditoria de copia y memorizacion de datasets: su evaluacion de distancia a la imagen real mas cercana (mediana 0.40 frente a 0.37 entre copias reales) ofrece un protocolo reutilizable para comprobar si generadores pequenos memorizan datos.
- Prototipado de interfaces para la escritura manual indic: generar avatares o fichas ilustrativas de palabras en aplicaciones de aprendizaje de idioma, siempre que se cumpla la licencia CC BY 4.0 con atribucion.
- Estudio de estilos por escritor: el clasificador de escritor acierta en un 96,8% de imagenes generadas (97,0% en reales tras el VAE), lo que habilita estudios controlados de consistencia estilistica.

## Benchmarks y rendimiento

Test set: 9 540 imagenes de 947 palabras no vistas en entrenamiento. Las cifras son WER/CER en porcentaje, juzgadas por el CRNN con CTC entrenado solo con imagenes reales.

| Subconjunto | Reales | Reales tras el VAE | Generadas |
|---|---|---|---|
| Todas las palabras no vistas | 12,4 / 2,96 | 13,8 / 3,36 | 10,2 / 2,70 |
| Todos los aksharas presentes en entrenamiento | 10,2 / 2,34 | 11,7 / 2,72 | 7,8 / 1,87 |
| Con algun akshara no visto en entrenamiento | 33,4 / 7,55 | 33,4 / 8,13 | 33,4 / 8,90 |
| Palabras vistas en entrenamiento (2 000 imagenes) | 7,5 / 1,65 | 8,4 / 1,93 | 4,6 / 1,11 |

Otras metricas publicadas:

| Metrica | Valor |
|---|---|
| Identificacion de escritor por clasificador externo | 96,8% generadas; 97,0% reales tras el VAE |
| FID frente a imagenes reales de test | 7,5 (reales: 3,0; reales tras VAE: 6,6) |
| Distancia a la imagen real mas cercana (400 pares palabra-escritor) | mediana 0,40 frente a 0,37 entre copias reales; 1 = identico |
| Copia literal detectada | sin indicios |

Nota: el autor advierte que FID usa una red entrenada con fotos, por lo que no es comparable con los valores de otros articulos, y que un WER mejor que el real no implica mas realismo (las imagenes reales incluyen letra descuidada y etiquetas raras). Todos los resultados provienen de una unica ejecucion con una unica semilla.

## Requisitos de hardware
- Generador de 47M parametros; el repositorio completo ocupa 0,2 GB, por lo que el uso de VRAM en inferencia es muy bajo (orden de 1-2 GB con el VAE y CANINE cargados; cifra no publicada por el autor).
- Cabe con holgura en GPU de consumo: el propio entrenamiento se completo en unas 4 horas en una RTX 5070 Ti, por lo que una RTX 3060/4060 o superior es suficiente para inferencia.
- No se publican valores de latencia ni throughput; con 30 pasos de Heun por imagen la generacion de una palabra es rapida pero no cuantificada en la model card.
- Despliegue: paquete Python `hhw` del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje y los pesos no son GGUF).
- Descargas en el primer uso: `stabilityai/sd-vae-ft-mse` (MIT) y `google/canine-c` (Apache-2.0); requiere acceso a red o precarga local.

## Comparativa con modelos similares
No se han proporcionado datos de benchmarks ni referencias a modelos comparables en la informacion disponible. No disponible.

## Limitaciones y advertencias
- Solo genera palabras sueltas en imagenes de 64x256 en escala de grises; no genera frases ni parrafos.
- Solo puede imitar los 12 escritores del dataset; no es transferible a estilos nuevos. Los escritores 9 y 11 se imitan peor (en torno al 80% reconocidos).
- Las palabras muy largas fallan con frecuencia: dos palabras de test con 8 o mas aksharas no produjeron ninguna copia generada correctamente leida; con 6-7 aksharas el resultado es correcto si todos los aksharas existen en entrenamiento, pero el 70% se mal lee si falta uno (30 imagenes).
- Conjunciones raras pueden perder o fusionar partes; el chandrabindu es debil (36% de aksharas mal leidos frente a 38% en reales).
- La evaluacion depende de un unico reconocedor, que segun las pruebas del autor pasa por alto entre el 7 y el 9% de puntos ausentes; una revision visual de 96 imagenes generadas leidas como correctas no encontro puntos faltantes.
- Riesgo de alucinacion no aplica en el sentido de modelo de lenguaje, pero si hay riesgo de caracteres o aksharas deformados en palabras con aksharas raros o fuera del vocabulario de entrenamiento.
- Sesgos: el modelo hereda los estilos y la distribucion de 12 escritores anonimos del dataset IIIT-INDIC-HW-WORDS-Hindi; no se cubre variabilidad demografica ni estilos fuera de esa muestra.
- Uso etico: el autor indica explicitamente que no esta pensado para suplantar la escritura de una persona ni para falsificacion. Las 12 identidades provienen de personas anonimas reales del dataset.
- Licencia: pesos e imagenes de muestra bajo CC BY 4.0 (atribucion obligatoria); codigo MIT; los componentes de terceros (SD VAE MIT, CANINE Apache-2.0) mantienen sus condiciones. El dataset original es CC BY 4.0 y sus autores no han avalado el proyecto.
- Caveat de produccion: los resultados provienen de una unica ejecucion con una unica semilla, sin intervalos de confianza; el autor no ha probado si el uso de muestras sinteticas mejora realmente el reconocimiento de escritura manuscrita.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AdityaRajArora/hindi-handwriting-generator
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AdityaRajArora/hindi-handwriting-generator
- Codigo, demo y entrenamiento: https://github.com/aditya-raj-arora/hindi-handwriting-generator
- Dataset IIIT-INDIC-HW-WORDS-Hindi: https://ilocr.iiit.ac.in/dataset/18/
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- CANINE: https://huggingface.co/google/canine-c
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia: S. Gongidi y C. V. Jawahar, "IIIT-INDIC-HW-WORDS: A Dataset for Indic Handwritten Text Recognition", ICDAR 2021, pp. 444-459.
- Referencia: K. Dutta, P. Krishnan, M. Mathew y C. V. Jawahar, "Offline Handwriting Recognition on Devanagari Using a New Benchmark Dataset", DAS 2018.
- Referencia: K. Dutta, P. Krishnan, M. Mathew y C. V. Jawahar, "Towards Spotting and Recognition of Handwritten Words in Indic Scripts", ICFHR 2018.
