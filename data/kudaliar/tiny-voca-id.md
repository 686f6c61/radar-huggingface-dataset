# kudaliar/tiny-voca-id

## Resumen

tiny-voca-id es un modelo de síntesis de voz (text-to-speech) en indonesio desarrollado por el usuario kudaliar, publicado en Hugging Face el 26 de diciembre de 2026. Se trata de un modelo extremadamente compacto: 4,5 millones de parámetros y 7,1 MB en disco (4,5 MB en la variante ligera), diseñado para ejecutarse en CPU sin conexión a internet ni tarjeta gráfica. Está disponible en formato ONNX y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: la ausencia de motores TTS abiertos y ligeros para indonesio que funcionen en portátiles y navegadores. Incluye un léxico de 3.946 lecturas para resolver ambigüedades del indonesio escrito (como la diferencia entre *e* en "pecel" y "lele") y reglas para expandir números, moneda (Rp12.500) y horas (08.15). Ofrece cuatro voces sintéticas (femenina, masculina, niña y niño), todas ficticias.

Su relevancia radica en la combinación de tamaño reducido, velocidad (32x tiempo real en un Ryzen 5 6600H y 5x en navegador con la versión estándar) y una evaluación reproducible publicada junto al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (no se especifica la arquitectura interna en la informacion disponible) |
| Parametros totales | 4,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | pesos en 4 y 8 bits (versiones estandar y ligera); se mencionan archivos 16-bit en las mediciones |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano en disco | 7,1 MB (estandar), 4,5 MB (ligera) |
| Voces | 4 (femenina, masculina, nina, nino) |
| Velocidad ajustable | factor de 0,5 a 2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, un diseño de TTS compacto entrenado desde cero. No se detalla en la informacion disponible si emplea un transformer, un codificador acustico con vocoder integrado u otra variante; lo unico confirmado es su ejecucion mediante ONNX Runtime y su tamano de 4,5 millones de parametros.

El entrenamiento utilizo 19.463 clips (17,3 horas de audio), todos generados sinteticamente: VoxCPM2 leia las frases y posteriormente Whisper junto con un alineador de fonemas descartaban las muestras erroneas. El proceso completo consumio 32,5 horas en una GPU alquilada, con un coste aproximado de 24 dolares, y los scripts y configuraciones estan publicados en el repositorio. No se menciona el uso de RLHF ni DPO. Como innovacion destacable, el proyecto separa el modelo de un lexicon externo de 3.946 entradas mas reglas de normalizacion de texto, lo que permite corregir pronunciaciones sin reentrenar el modelo.

## Capacidades

- Sintesis de voz en indonesio a partir de texto escrito.
- Cuatro voces distintas: femenina, masculina, nina y nino, todas ficticias.
- Control de velocidad de habla en un rango de 0,5 a 2 veces.
- Variante ligera (`ringan=True`) con la mitad de tamanos y el doble de velocidad.
- Salida en archivo WAV o como array de NumPy (`ucap`).
- Personalizacion de pronunciacion por palabra mediante el metodo `ajari` y el lexicon `kata.tsv`.
- Normalizacion de texto: expansion de cantidades monetarias (Rp12.500), horas (08.15), abreviaturas y mezcla con ingles.
- Ejecucion offline tras la primera descarga y verificacion SHA-256 del modelo.
- Ejecucion en navegador mediante ONNX (demo publicada).
- No se menciona soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de articulos y noticias en aplicaciones web: la demo en navegador demuestra que el modelo puede integrarse en una pagina para leer texto en voz alta sin servidor, con 5x tiempo real en portatil.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla en indonesio que funcione sin conexion a internet y sin GPU, ejecutable en portatiles modestos (150 MB de memoria en la version estandar).
- Asistentes de voz embebidos en dispositivos de bajo consumo: con 4,5 millones de parametros y ejecucion en CPU, puede desplegarse en Raspberry Pi o similar, aunque la velocidad en movil no ha sido medida.
- Aplicaciones educativas para aprendizaje de indonesio: las voces infantiles y múltiples registros permiten generar ejercicios de pronunciacion y dictados con velocidad ajustable.
- Sistemas de anuncios y avisos automatizados: la normalizacion de horas y cantidades (08.15, Rp12.500) hace al modelo adecuado para leer horarios y precios en transporte publico o comercio.
- Prototipado rapido de interfaces conversacionales: la API de Python sencilla (`Suara().simpan(...)`) permite generar clips en segundos durante desarrollo, con cuatro voces para distinguir interlocutores.
- Investigacion en TTS de bajos recursos: el modelo publica corpus sintetico, scripts de entrenamiento y benchmark reproducible, sirviendo como base para otros idiomas con pocos recursos.

## Benchmarks y rendimiento

Tabla de mediciones publicada por el autor (26-27 de diciembre de 2026):

| Metrica | VoxCPM2 (profesor) | Estandar | Ligera |
|---|---|---|---|
| Caracteres mal oidos por Whisper (480 clips) | 0,27% | 0,28% | 0,29% |
| Palabras mal oidas por Whisper (480 clips) | 1,8% | 2,0% | 2,0% |
| Caracteres mal oidos en frases dificiles (800 clips) | no evaluado | 0,7% | 0,7% |
| Tamano de archivo | no disponible | 7,1 MB | 4,5 MB |
| Velocidad en portatil (Ryzen 5 6600H) | no disponible | 32x tiempo real | 71x tiempo real |
| Velocidad en navegador (mismo portatil) | no disponible | 5x | 12x |
| Memoria en portatil | no disponible | 150 MB | 115 MB |
| UTMOS (220 frases) | no disponible | 2,95 | 2,78 |

Comparativa con otros motores TTS indonesios (220 frases, mismo portatil, medicion del propio autor):

| Motor | Tamano | Palabras malas, frases dificiles | Palabras malas, frases noticia | UTMOS | Diferencia fonemica vs humano | Velocidad (1 hilo) | Memoria | Voces |
|---|---|---|---|---|---|---|---|---|
| tiny-voca-id | 7,1 MB | 5,0% | 2,4% | 2,95 | 36% | 17x | 174 MB | 4 |
| tiny-voca-id ligera | 4,5 MB | 5,3% | 2,1% | 2,78 | 35% | 34x | 131 MB | 4 |
| Tutur | no disponible en el fragmento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas del autor: los pesos finales se almacenan en 4 y 8 bits; en 120 clips, Whisper confundio el 1,4% de palabras en la version estandar (1,3% con archivos 16-bit), con UTMOS identico. En la version ligera, la voz masculina obtiene UTMOS 2,5 frente a 3,4 en la estandar. El UTMOS no fue disenado para indonesio, por lo que los valores son aproximados.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU; el modelo ocupa 7,1 MB (estandar) o 4,5 MB (ligera) en disco y consume 150 MB (estandar) o 115 MB (ligera) de memoria en un Ryzen 5 6600H.
- Velocidad: 32x tiempo real (estandar) y 71x (ligera) en CPU de portatil; en navegador con ONNX, 5x y 12x respectivamente; 17x y 34x con un solo hilo de CPU.
- GPU: no necesaria; no se documentan requisitos ni mejoras con GPU.
- Despliegue: ONNX Runtime (Python >= 3.10) mediante el paquete `tiny-voca-id`; ejecucion en navegador mediante la demo publicada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Movil y Safari: no medido.
- Latencia: no se publica un valor absoluto en milisegundos; solo los factores de tiempo real anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-id | 4,5 M | no aplica (TTS) | 2,95 UTMOS; 5,0% palabras malas en frases dificiles | Apache 2.0 | Hugging Face y GitHub |
| tiny-voca-id ligera | 4,5 M (pesos 4-bit) | no aplica | 2,78 UTMOS; 5,3% palabras malas | Apache 2.0 | Hugging Face y GitHub |
| Tutur | no disponible | no aplica | no disponible en el fragmento | no disponible | Hugging Face (referenciado) |
| VoxCPM2 | no disponible | no aplica | 1,8% palabras malas (evaluacion contaminada por filtro Whisper) | no disponible | usado como profesor de datos |

Los datos de Tutur y VoxCPM2 no estan completos en la informacion proporcionada; solo se confirma que Tutur es un motor TTS indonesio comparable en el benchmark del autor.

## Limitaciones y advertencias

- Idiomas: solo indonesio; no soporta otros idiomas aunque acepta textos con palabras sueltas en ingles.
- Datos sinteticos: todo el corpus de entrenamiento es generado por VoxCPM2, por lo que el modelo puede heredar sesgos o artefactos del profesor.
- Calidad de la voz masculina en la variante ligera: UTMOS 2,5 frente a 3,4 en la estandar; las otras tres voces son casi identicas.
- UTMOS no es una metrica disenada para indonesio; los valores son una aproximacion y no sustituyen la evaluación de hablantes nativos, que no se ha realizado.
- No se ha medido la velocidad en moviles ni la compatibilidad con Safari.
- El lexicon cubre 3.946 lecturas; palabras fuera de el pueden pronunciarse de forma incorrecta y requieren anadir entradas manualmente.
- ONNX Runtime envia telemetria a Microsoft por defecto; el paquete la desactiva, pero si el programa importa `onnxruntime` antes, hay que definir `ORT_DISABLE_TELEMETRY=1`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset y del modelo profesor (VoxCPM2), cuyas licencias no se detallan.
- El benchmark comparativo fue realizado por los propios autores del modelo, lo que introduce un posible sesgo de medicion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kudaliar/tiny-voca-id
- Hugging Face del dataset: https://huggingface.co/datasets/kudaliar/tiny-voca-id
- Repositorio GitHub: https://github.com/0xNoramiya/tiny-voca-id
- Licencia: https://github.com/0xNoramiya/tiny-voca-id/blob/main/LICENSE
- README en ingles: https://github.com/0xNoramiya/tiny-voca-id/blob/main/README.en.md
- Guia de contribucion: https://github.com/0xNoramiya/tiny-voca-id/blob/main/KONTRIBUSI.md
- Demo en navegador: https://kudaliar-tiny-voca-id.static.hf.space/
- Evaluacion auditiva: https://kudaliar-tiny-voca-id.static.hf.space/dengar/
- Scripts de entrenamiento (runpod): https://github.com/0xNoramiya/tiny-voca-id/tree/9a87a229115ce13e796abe49d5ce7091a849cda4/runpod
- Benchmark TTS indonesio: https://github.com/0xNoramiya/indonesian-tiny-tts-benchmark
- Arquitectura tiny-voca (referencia): https://github.com/n4ze3m/tiny-voca
- Flujo CI de tests: https://github.com/0xNoramiya/tiny-voca-id/actions/workflows/tes.yml
