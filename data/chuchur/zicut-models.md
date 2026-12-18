# chuchur/zicut-models

## Resumen

ZiCut-models es un repositorio de recursos ONNX publicado por el usuario chuchur para la herramienta ZiCut, orientada al procesado offline de audio y, en concreto, a la separacion de fuentes y a la alineacion forzada de canto en mandarin. No se trata de un modelo de lenguaje generativo, sino de un paquete de pesos especializados: un separador de audio derivado de HT Demucs y una red de alineacion fonetica para canto en mandarin basada en el checkpoint SOFA.

El separador acepta audio estereo a 44,1 kHz y separa pistas (por ejemplo, voz frente a acompanamiento). La red de alineacion recibe caracteristicas mel normalizadas con forma [1, 128, T] preparadas por ZiCut y devuelve logits de fonemas y de fronteras. Los pesos convolucionales se almacenan en INT8 simetrico y se desquantizan durante la inferencia en coma flotante.

El repositorio ocupa 0,3 GB y esta etiquetado con `onnxruntime`, `onnx`, `singing` y `forced-alignment`, con idioma `zh`. Su relevancia radica en ofrecer un pipeline de alineacion de canto en mandarin ejecutable en local sin dependencias de servicios en la nube, aunque la documentacion publica es minima y no incluye ficha de modelo convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales ONNX: separador de audio (HT Demucs) y red de alineacion de canto (SOFA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; entrada mel [1, 128, T] con T variable) |
| Tipos de cuantizacion | Pesos convolucionales en INT8 simetrico con desquantizacion en inferencia |
| Idiomas soportados | Chino mandarin (canto); pistas de pronunciacion en ingles via CMUdict |
| Licencia | no disponible en la ficha de Hugging Face; el README remite a licencias de terceros (vocal-separator/LICENSE, singing-aligner/LICENSE, CMUDICT-LICENSE) |
| Formato de pesos | ONNX (ejecutado con onnxruntime) |

## Arquitectura y entrenamiento

El repositorio agrupa dos componentes. El primero es un separador de audio estereo a 44,1 kHz derivado de HT Demucs, obtenido a traves de la conversion ONNX publicada por StemSplitio. El segundo es una red de alineacion forzada para canto en mandarin, convertida a partir del checkpoint SOFA v1.0.1 con el diccionario extendido OpenCpop. La red de alineacion consume caracteristicas mel normalizadas con forma [1, 128, T] y emite dos cabezas de logits: fronteras y fonemas.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino especificas. La innovacion practica del paquete es la conversion a ONNX con cuantizacion INT8 simetrica de los pesos convolucionales, lo que permite ejecutar la inferencia en local con desquantizacion en tiempo de ejecucion. El README indica que el modelo de alineacion esta orientado al canto en mandarin y que los resultados en otros idiomas son aproximados. Se incluye el diccionario CMU Pronouncing Dictionary como apoyo para pistas de pronunciacion en ingles.

## Capacidades

- Separacion de audio estereo a 44,1 kHz mediante el separador derivado de HT Demucs.
- Alineacion forzada de canto en mandarin: la red recibe caracteristicas mel [1, 128, T] y devuelve logits de fonemas y de fronteras.
- Extraccion de fronteras temporales por fonema, util para sincronizacion de letra y audio.
- Ejecucion offline mediante onnxruntime, sin llamadas a servicios externos.
- Uso de diccionarios de pronunciacion: OpenCpop extendido para mandarin y CMUdict para pistas en ingles.
- Verificacion de integridad mediante `manifest.json` con tamanos de archivo y sumas SHA-256.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Sincronizacion de letras en karaoke: la red de alineacion devuelve logits de fonemas y fronteras que permiten ubicar cada silaba en la linea de tiempo del audio, con la ventaja de funcionar offline y sobre canto en mandarin.
- Generacion de subtitulos temporizados para videos musicales: combinando el separador de voz con la alineacion forzada se obtiene una pista vocal limpia y marcas temporales por fonema para subtitular.
- Edicion de audio en produccion musical: el separador HT Demucs en ONNX permite aislar la voz del acompanamiento en local para remezclas o para reducir ruido antes de la alineacion.
- Herramientas de aprendizaje de idiomas: al alinear fonemas de mandarin con el audio del alumno o de una grabacion de referencia se pueden generar ejercicios de pronunciacion con marcas temporales.
- Analisis musicologico y transcripcion asistida: extraer fronteras de fonemas permite estudiar la correspondencia entre letra y melodia en un corpus de canciones en mandarin.
- Pipeline de anotacion de datasets de canto: el modelo sirve para preanotar fronteras foneticas en grabaciones nuevas antes de una revision humana, reduciendo el coste de etiquetado manual.
- Integracion en aplicaciones de escritorio offline: al distribuirse como ONNX con onnxruntime, puede empaquetarse en herramientas locales sin GPU ni conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,3 GB, por lo que el almacenamiento necesario es reducido.
- VRAM estimada para inferencia: no disponible; al ejecutarse con onnxruntime y usar pesos convolucionales en INT8, es plausible su ejecucion en CPU, aunque no se documenta el consumo.
- GPU recomendadas: no disponible; no se especifican modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no documentada; el paquete esta pensado para ejecucion offline y no requiere GPU segun la informacion disponible.
- Opciones de despliegue: onnxruntime (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZiCut-models (este) | Separador de audio + alineacion de canto ONNX | no disponible | no aplica (audio) | no disponible | no disponible en la ficha; licencias de terceros en el repo | Hugging Face, 0,3 GB |
| HT Demucs (Facebook Research) | Separador de audio | no disponible | no aplica | no disponible | licencia del proyecto original | GitHub y conversiones ONNX (StemSplitio) |
| SOFA (qiuqiao) | Alineacion forzada de canto en mandarin | no disponible | no aplica | no disponible | licencia del proyecto original | GitHub (release v1.0.1) |
| Whisper (OpenAI) | Reconocimiento de voz | 39M a 1,5B | 30 s de audio | benchmarks publicados en la model card de Whisper | MIT | Hugging Face y multiples formatos |

La comparativa se limita a los proyectos de origen citados en el README, ya que no se dispone de datos de rendimiento del paquete ZiCut ni de sus componentes convertidos.

## Limitaciones y advertencias

- La alineacion esta orientada al canto en mandarin; el propio README advierte de que los resultados en otros idiomas son aproximados.
- No se dispone de licencia declarada en la ficha de Hugging Face; es necesario revisar las licencias de terceros incluidas en el repositorio (vocal-separator/LICENSE, singing-aligner/LICENSE y CMUDICT-LICENSE) antes de un uso comercial.
- No hay informacion sobre sesgos, tasa de alucinacion ni evaluacion cuantitativa del rendimiento.
- El paquete depende de que las caracteristicas mel se preparen exactamente como espera ZiCut (forma [1, 128, T] normalizada); un preprocesado distinto puede degradar los resultados.
- Es necesario usar la configuracion y los diccionarios correspondientes; el README remite a `manifest.json` para tamanos y sumas SHA-256, pero no se detalla el procedimiento de carga.
- Al ser un paquete de pesos ONNX y no un modelo de lenguaje, no ofrece generacion de texto, razonamiento ni tool calling.
- La cuantizacion INT8 simetrica de los pesos convolucionales con desquantizacion en inferencia puede introducir pequenas diferencias numericas frente a los pesos originales en coma flotante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chuchur/zicut-models
- HT Demucs (Facebook Research): https://github.com/facebookresearch/demucs
- Conversion ONNX de HT Demucs (StemSplitio): https://huggingface.co/StemSplitio/htdemucs-onnx/tree/d54ed9eb60e258ea82131c6ee14578628816456a
- SOFA (release v1.0.1): https://github.com/qiuqiao/SOFA/releases/tag/v1.0.1
- Diccionario OpenCpop de SOFA: https://github.com/qiuqiao/SOFA/tree/9549c6a86d16019c817eefe4bb8183405da524cc/dictionary
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
