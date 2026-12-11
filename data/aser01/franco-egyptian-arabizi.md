# Aser01/franco-egyptian-arabizi

## Resumen

Franco-egyptian-arabizi es un sistema de transliteracion que convierte arabe egipcio escrito en alfabeto latino con digitos (franco-arabizi, por ejemplo `ana 3ayz aroo7 el gam3a`) a escritura arabe (`أنا عايز أروح الجامعة`), preservando el dialecto egipcio. Lo desarrolla Aser01 como proyecto de curso de la Universidad de El Cairo (asignatura de PLN, otono de 2026), y se publica en Hugging Face con el pipeline de traduccion.

El sistema no es un unico modelo, sino un conjunto de cinco sistemas entrenados desde inicializacion aleatoria exclusivamente con el dataset del curso, sin modelos preentrenados ni datos externos. El nucleo es un Transformer de caracteres de 46,7M de parametros (6+6 capas, anchura 512), acompanado de un encoder CTC de 10 capas y variantes promediadas de checkpoints. La salida final se obtiene por votacion a nivel de caracter tras alineamiento de Levenshtein.

Es relevante para tareas de normalizacion de texto dialectal arabe en redes sociales, mensajeria y foros, donde el franco-arabizi es la forma habitual de escritura. Su interes tecnico esta en el enfoque de votacion multi-modelo y en la evaluacion con intervalos de confianza bootstrap, aunque su alcance es limitado: un unico dialecto, un unico par de escrituras y un entrenamiento restringido a un dataset de curso no publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres (6+6 capas, anchura 512) y encoder CTC de 10 capas con self-attention; sistema de votacion de 5 modelos |
| Parametros totales | 46,7M en el modelo principal (`r4_char_big`); no disponible para el resto de componentes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada se divide en fragmentos de 224 caracteres |
| Tipos de cuantizacion | int8 (demo online del modelo `r4_tctc`); pesos completos en PyTorch (`best.pt`) |
| Idiomas soportados | arz (arabe egipcio) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`models/<name>/best.pt`), `config.json`, `tokenizer.json`, `pipeline.json` |

## Arquitectura y entrenamiento

El sistema combina cinco componentes: `avg_r4_char_big_beam4` (beam 4), `r4s_char_big`, `r4_char_big_beam4` (beam 4), `r4_tctc` y `avg_r4_tctc`. El modelo base `r4_char_big` es un Transformer de caracteres de 46,7M de parametros con 6 capas de encoder y 6 de decoder y anchura 512; sus pesos de la ronda 3 se entrenaron 60.000 pasos adicionales sobre los datos limpiados. `r4s_char_big` anade 9.000 pasos mas con objetivos solo en arabe. `r4_tctc` es un encoder de 10 capas con self-attention y salida CTC. Las variantes `avg_*` son la media de los ultimos checkpoints. La salida final se construye por votacion a nivel de caracter: alineamiento de Levenshtein contra la primera salida y mayoria por posicion.

Todo el entrenamiento parte de inicializacion aleatoria y usa exclusivamente el dataset del curso, sin modelos preentrenados ni datos externos. Se aplican dos filtros: `latin-only-v1`, que elimina el texto no latino de la entrada, y `arabic-only-v1`, que restringe la salida a letras arabes, digitos y puntuacion. Las palabras inglesas de la entrada se escriben en arabe como cualquier otra palabra. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transliteracion de franco-arabizi a escritura arabe egipcia, preservando el dialecto.
- Procesamiento de entrada con digitos usados como letras (3, 7, 5, etc.) y palabras inglesas intercaladas, que se transliteran al arabe.
- Eliminacion de texto no latino en la entrada antes de la transliteracion.
- Salida restringida a letras arabes, digitos y puntuacion.
- Procesamiento por fragmentos de 224 caracteres, lo que permite documentos largos.
- Modo rapido con un unico modelo (`r4_tctc`), ejecutable en el navegador con cuantizacion int8.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Normalizacion de redes sociales: convertir publicaciones y comentarios en franco-arabizi a escritura arabe para indexacion, busqueda o moderacion de contenido en plataformas egipcias.
- Preprocesamiento para PLN arabe: transformar corpus de mensajeria y foros a escritura arabe antes de alimentar modelos de analisis de sentimiento o clasificacion de dialecto.
- Atencion al cliente en dialecto egipcio: normalizar los mensajes de usuarios escritos en franco-arabizi para que un sistema posterior en escritura arabe los procese; el modo `r4_tctc` en int8 permite despliegue ligero.
- Transcripcion de chats y mensajeria: convertir historiales de conversacion a escritura arabe para archivo, auditoria o generacion de resumenes.
- Investigacion en transliteracion: el sistema y su evaluacion con intervalos bootstrap sirven como linea base reproducible para comparar metodos de transliteracion dialectal.
- Enriquecimiento de datasets: generar pares franco-arabizi/arabe para aumentar corpus de entrenamiento de otros modelos, dado el bajo coste computacional del sistema.
- Demos interactivas en navegador: el modelo `r4_tctc` en int8 permite transliteracion en el cliente sin backend, util para herramientas de escritura o validacion en tiempo real.

## Benchmarks y rendimiento

Resultados en caracter error rate (CER, menor es mejor) y word error rate (WER), sobre documentos sin arabe en la entrada y referencia solo en arabe:

| Evaluacion | CER | WER | CER ronda 3 | Ganancia (puntos) |
|---|---|---|---|---|
| Seleccion, dev (288 documentos) | 7,82% | 14,27% | 8,41% | 0,59 (0,39 a 0,92) |
| Auditoria, dev no usado (2.802 documentos) | 6,23% | 12,24% | 6,68% | 0,45 (0,42 a 0,48) |
| Test interno (3.145 documentos) | 6,20% | 12,25% | 6,64% | 0,44 (0,41 a 0,48) |

Sobre los 5.525 documentos del test interno con sus referencias originales (que aun contienen arabe copiado de la entrada y algo de ingles en letras latinas), el CER es del 12,89%. El modelo `r4_tctc` por si solo obtiene un 8,04% de CER en los documentos de seleccion y es mucho mas rapido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy reducida; el modelo principal tiene 46,7M de parametros (unos 187 MB en fp32 y unos 47 MB en int8). El sistema completo de cinco modelos requiere aproximadamente 1 GB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutar el sistema.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM; el modo `r4_tctc` en int8 funciona en navegador.
- Opciones de despliegue: PyTorch nativo (pesos `best.pt`), exportacion a ONNX o TorchScript para el modo int8; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que `r4_tctc` es "mucho mas rapido" que el sistema completo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los sistemas de transliteracion arabe suelen basarse en modelos seq2seq preentrenados multilingues (mT5, ByT5) o en reglas y diccionarios; este sistema se distingue por entrenarse desde cero, por su tamano reducido y por la votacion multi-modelo, pero no hay cifras comparativas publicadas.

| Modelo | Parametros | Contexto | CER | Licencia |
|---|---|---|---|---|
| franco-egyptian-arabizi | 46,7M (principal) | fragmentos de 224 caracteres | 6,20% (test interno) | no disponible |
| Alternativas seq2seq preentrenadas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance restringido a un unico dialecto (arabe egipcio) y a un unico par de escrituras (franco-arabizi a arabe).
- Entrenado solo con el dataset del curso, no publicado; el rendimiento fuera de esa distribucion (otros estilos de franco-arabizi, otros paises, jerga reciente) no esta validado.
- El CER sube al 12,89% cuando las referencias conservan arabe copiado de la entrada y palabras inglesas en latino, lo que indica sensibilidad a la definicion de la tarea.
- Riesgo de alucinacion y de transliteracion incorrecta en palabras ambiguas, nombres propios y digitos con multiples lecturas.
- Los filtros eliminan texto no latino de la entrada y restringen la salida, lo que puede descartar informacion util en documentos mixtos.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- El codigo de entrenamiento e inferencia y el dataset no estan publicados, lo que limita la reproducibilidad y la auditoria.
- La fecha de creacion del repositorio (2026) y el caracter de proyecto de curso sugieren que no ha pasado por un ciclo de mantenimiento ni de evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aser01/franco-egyptian-arabizi
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Aser01/franco-egyptian-arabizi-demo
