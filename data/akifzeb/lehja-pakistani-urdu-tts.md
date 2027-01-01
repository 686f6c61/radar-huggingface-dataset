# akifzeb/lehja-pakistani-urdu-tts

## Resumen

Lehja (لہجہ, "acento" en urdu) es un modelo de texto a voz (TTS) en urdu con acento paquistaní, desarrollado por Akif Zeb como proyecto independiente. Se construye mediante ajuste fino sobre Chatterbox Multilingual V3 de Resemble AI, un modelo TTS que originalmente no incluye el urdu entre sus 23 idiomas, y se ha especializado primero con las grabaciones de estudio en urdu de Rasa (AI4Bharat) y después con conversaciones en urdu grabadas en Pakistán para un pódcast del autor.

El proyecto busca cubrir un hueco: la síntesis de voz en urdu con pronunciación paquistaní y una licencia permisiva, orientada especialmente a la educación en urdu (audiolibros, apoyo a la lectura, aprendizaje del idioma). El autor despliega el modelo como una librería Python ligera sobre la base de Chatterbox, con soporte de clonación de voz a partir de unos 10 segundos de audio. El repositorio ocupa 1,0 GB y se publica bajo licencia MIT. La relevancia actual radica en que el urdu es un idioma con pocos recursos y baja representación en los sistemas TTS comerciales, y Lehja muestra que con 26,8 horas de datos etiquetados y ajuste fino se puede reducir el error de letras de aproximadamente un 44 % a un 3,1 %.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de Chatterbox Multilingual V3 (motor de texto a voz de Resemble AI); la model card indica que se modifica la parte de texto a habla y se mantiene la parte de síntesis de audio |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el modelo divide los textos largos en límites de frase automáticamente) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Urdu (código `ur`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el paquete se distribuye en la librería `chatterbox` y se carga con `UrduTTS`; el modelo base completo ronda los 3 GB) |

## Arquitectura y entrenamiento

Lehja no diseña una arquitectura desde cero: parte del modelo Chatterbox Multilingual V3 de Resemble AI y modifica la etapa que convierte el texto en representaciones de habla. Al no existir una ranura nativa para el urdu, el proyecto habilita una etiqueta de idioma para `ur`, fija reglas ortográficas para las letras y marcas vocálicas del urdu y añade un diccionario de excepciones de pronunciación (`SAY` en `urdu_tts.py`, con soporte para sobreescribirlo mediante `say={"palabra": "pronunciación"}`).

El entrenamiento se realizó en dos etapas: primero con 26,8 horas de voz de estudio en urdu procedentes del dataset Rasa de AI4Bharat (excluyendo emociones actuadas y comandos de voz), y después con conversaciones en urdu grabadas en Pakistán para el pódcast del autor, cortadas, transcritas y revisadas con el consentimiento de los hablantes. El código de entrenamiento está pensado para ejecutarse en una única sesión de GPU gratuita en Kaggle.

## Capacidades

- Síntesis de voz en urdu con acento paquistaní a partir de texto escrito en alfabeto árabe-urdu.
- Clonación de voz mediante unos 10 segundos de audio de referencia con permiso de uso (`set_voice`).
- Pronunciación con marcas diacríticas (harakat) y sobreescritura manual de pronunciaciones por palabra.
- Segmentación automática de textos largos en límites de frase.
- Manejo de variantes conversacionales de urdu (registro coloquial procedente del pódcast), además del urdu de estudio.
- Capacidad de ejecutarse en CPU, aunque lentamente (no hay cifras de latencia publicadas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Educación en urdu: convertir apuntes, cuentos y pasajes de libros de texto en audio para que los profesores lleven lecciones grabadas a aulas sin conexión.
- Apoyo a la lectura: que estudiantes con dificultades de lectura o baja visión escuchen un texto mientras lo siguen.
- Aprendizaje de urdu: escuchar frases repetidamente y a voluntad para practicar pronunciación.
- Contenido sin internet: generar audios una vez y copiarlos a teléfonos, tarjetas de memoria o altavoces de aula.
- Narración de artículos y vídeos: lectura en voz alta de textos en urdu para boletines, canales de divulgación o audiolibros.
- Investigación en habla con pocos recursos: servir de ejemplo completo y reproducible de ajuste fino de un TTS para un idioma de baja representación.
- Proyectos educativos de estudiantes: el código de entrenamiento cabe en una sesión de Kaggle, lo que facilita que otros reproduzcan el proceso.

## Benchmarks y rendimiento

La model card informa del porcentaje de letras erróneas (transcripción con Whisper y comparación con el texto; menor es mejor):

| Modelo | Prueba | % de letras erróneas |
|---|---|---|
| Modelo base, texto en urdu, sin entrenamiento | 10 frases, una toma | 44 % |
| Lehja, voz incluida | 41 frases, dos tomas | 3,1 % |
| Etapa de pódcast a plena fuerza, misma voz | No disponible (la tabla dice: no disponible) | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- El modelo completo pesa aproximadamente 1,0 GB en el repositorio; el primer uso descarga además el modelo base (unos 3 GB).
- No hay cifras de VRAM publicadas en la model card; las opciones documentadas son GPU gratuitas de Colab o Kaggle, aunque el modelo también funciona en CPU (lentamente).
- GPU recomendadas: no disponible; la documentación menciona GPUs gratuitas de Colab y Kaggle y, opcionalmente, CPU.
- Opciones de despliegue: instalación de `transformers==5.27.1`, `librosa`, `s3tokenizer`, `diffusers`, `conformer`, `omegaconf`, `einops`, `resemble-perth`, `pykakasi`, `soundfile`, `"setuptools<80"` y `chatterbox-tts==0.1.7` (`--no-deps`), más `urdu_tts.py` descargado del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lehja (este modelo) | Urdu (ur) | Repo de 1,0 GB; modelo base ~3 GB | MIT | Hugging Face, uso mediante `UrduTTS` | Aíncus paquistaní y clonación de voz |
| Chatterbox Multilingual V3 (modelo base) | 23 idiomas, sin urdu listado | No disponible | No disponible en la información proporcionada | Hugging Face | Sin configuración para urdu; ~44 % de error de letras en la prueba del autor |
| Rasa (AI4Bharat) | Voces de estudio de hablantes de India | No disponible | No disponible | Hugging Face Datasets | Dataset de entrenamiento, no es un modelo TTS listo para usar |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue confundiendo algunas palabras; el autor pide que un docente escuche cada grabación antes de llevarla a clase y advierte de que no debe usarse como única guía de pronunciación ni para corregir el habla de estudiantes.
- Existe riesgo de alucinación o mal pronunciación en palabras con pocas marcas diacríticas; la recomendación del autor es escribir números con letras y añadir harakat a los términos problemáticos.
- La voz incluida está entrenada con hablantes de Pakistán; no se documenta cobertura de otros acentos del urdu ni de dialectos regionales.
- El autor advierte de que el modelo no se ha probado en un aula real; los usos educativos son sugerencias.
- Aviso de atribución: Lehja no está afiliado ni respaldado por Resemble AI, AI4Bharat ni Google; no debe confundirse con otras aplicaciones o proyectos con el nombre Lehja.
- Licencia MIT, por lo que en principio permite uso comercial; debe conservarse el aviso de copyright correspondiente.
- La compatibilidad de versiones concretas de dependencias (`transformers==5.27.1`, `setuptools<80`, `chatterbox-tts==0.1.7`) puede requerir ajustes si estas cambian.

## Enlaces

- Hugging Face: https://huggingface.co/akifzeb/lehja-pakistani-urdu-tts
- Autor: https://drakifkhan.com
- Modelo base Chatterbox Multilingual V3: https://huggingface.co/ResembleAI/chatterbox
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Artículo relacionado (arXiv): https://arxiv.org/abs/2408.06227
- Muestras de audio: https://huggingface.co/akifzeb/lehja-pakistani-urdu-tts/resolve/main/samples/sample_1.mp3
