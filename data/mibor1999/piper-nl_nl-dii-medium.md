# Mibor1999/piper-nl_NL-dii-medium

## Resumen

piper-nl_NL-dii-medium es un modelo de sintesis de voz (text-to-speech) para neerlandes de Paises Bajos, empaquetado por Mibor1999 a partir del modelo original de TigreGotico Lda. Utiliza la arquitectura Piper VITS, una variante de VITS optimizada para inferencia ligera y en tiempo real, y se distribuye en formato ONNX con una unica hablante identificada como "Dii". El repositorio no contiene pesos nuevos: redistribuye los pesos originales sin modificar, ajustando unicamente nombres de fichero y estructura para que el modelo sea descubierto e instalado por el registro de Speaches.

El modelo resuelve la necesidad de disponer de una voz neerlandesa integrable en pipelines de TTS autoalojados con Speaches, una API compatible con OpenAI para servicios de voz. Su tamano de repositorio (0,1 GB) y su frecuencia de muestreo de 22.050 Hz lo sitúan en la gama "medium" de Piper, pensada para sintesis de calidad aceptable con requisitos de computo muy bajos, incluso en CPU.

Es relevante ahora porque el ecosistema Piper permite desplegar TTS en entornos sin GPU y con latencias bajas, y este empaquetado concreto resuelve la friccion de integracion con Speaches. No obstante, su licencia CC BY-NC-ND 4.0 restringe el uso comercial y la distribucion de versiones modificadas, lo que limita su adopcion en productos comerciales sin permiso expreso del titular de los derechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (variante de VITS para TTS ligero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin contexto de texto declarado) |
| Tipos de cuantizacion | no disponible (se distribuye modelo ONNX ya exportado) |
| Idiomas soportados | neerlandes (nl-NL) |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | ONNX (model.onnx) + config.json |
| Frecuencia de muestreo | 22.050 Hz |
| Hablantes | 1 (voz "Dii") |
| Tamano del repositorio | 0,1 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo emplea Piper VITS, una implementacion de VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) adaptada por el proyecto Piper para inferencia eficiente. VITS combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, lo que permite sintesis end-to-end sin necesidad de un modelo acustico y un vocoder separados. La variante Piper anade normalizacion de texto y fonemizacion especificas por idioma, y exporta el grafo a ONNX para ejecucion en CPU con latencias reducidas.

Segun la model card, el modelo fue entrenado por TigreGotico Lda y ajustado (fine-tuned) a partir de la voz base portuguesa "Dii". El dataset de entrenamiento es TigreGotico/tts-train-synthetic-dii_nl-NL, un conjunto sintetico en neerlandes. No se especifican en la informacion disponible el numero de horas de audio, el numero de pasos de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (habitualmente no aplicables a TTS). La innovacion principal del empaquetado es la compatibilidad con el registro de modelos de Speaches, no cambios en la arquitectura ni en los pesos.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes de Paises Bajos a partir de texto escrito.
- Voz unica femenina identificada como "Dii", con un unico hablante.
- Salida de audio a 22.050 Hz, adecuada para reproduccion en aplicaciones de escritorio, web y asistentes.
- Inferencia en CPU gracias al grafo ONNX exportado, sin requerir GPU.
- Integracion con la API de Speaches (compatible con el esquema de OpenAI para audio), incluyendo descubrimiento e instalacion automaticos del modelo.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modos de razonamiento: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al neerlandes; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz autoalojados en neerlandes: el modelo puede integrarse en un servidor Speaches para convertir respuestas de texto en audio en tiempo real, con requisitos de CPU modestos y sin dependencia de servicios en la nube.
- Lectura de articulos y documentos: util para aplicaciones de accesibilidad que lean contenido web o PDF en neerlandes, gracias a la salida a 22.050 Hz y a la baja huella de memoria del ONNX.
- Sistemas de megafonia y avisos automatizados: en entornos como estaciones, aeropuertos o comercios de Paises Bajos, el modelo puede generar locuciones pregrabadas o dinamicas con una voz consistente.
- Prototipado de interfaces conversacionales: desarrolladores que evaluan un pipeline de voz completo (ASR + LLM + TTS) pueden usar este modelo como capa TTS sin coste de API, siempre que el uso sea no comercial.
- Educacion de idiomas: generacion de ejemplos de pronunciacion neerlandesa para materiales didacticos, con la salvedad de que la voz es sintetica y puede no cubrir todos los registros.
- Investigacion en TTS: como linea base ligera para comparar calidad, latencia y naturalidad frente a otros modelos Piper o VITS en neerlandes.
- Integracion en domotica y asistentes locales (por ejemplo, Home Assistant con Piper): el formato ONNX y el tamano reducido permiten ejecutarlo en dispositivos de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (Mean Opinion Score), WER del texto sintetizado, latencia medida ni comparaciones con otras voces Piper. Tampoco se dispone de datos de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso base; el modelo esta pensado para CPU. En GPU, el consumo seria inferior a 1 GB, aunque no se declara oficialmente.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) podria ejecutarlo, pero no es el escenario objetivo.
- CPU: el modelo cabe holgadamente en cualquier CPU moderna; el repositorio completo ocupa 0,1 GB.
- Consumer GPU: si, cabe en cualquier GPU de consumo, aunque su diseno prioriza CPU.
- Opciones de despliegue: Speaches (verificado por el autor), Piper (piper-tts), ONNX Runtime y servidores compatibles con el registro de modelos de Speaches.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piper-nl_NL-dii-medium (este) | nl-NL | Piper VITS | ONNX | CC BY-NC-ND 4.0 | Hugging Face, 65 descargas |
| Phoonnx/pipertts_nl-NL_dii | nl-NL | Piper VITS | ONNX | no disponible en la informacion | Hugging Face (modelo original) |
| Otras voces Piper nl-NL (p. ej. nl_NL-mls-medium) | nl-NL | Piper VITS | ONNX | depende de cada modelo | Hugging Face / Piper voices |

La comparacion con otras voces Piper neerlandesas no puede completarse con datos de rendimiento porque no se han publicado benchmarks. El modelo original de Phoonnx comparte pesos con este repositorio; la diferencia principal es el empaquetado para Speaches.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohibido el uso comercial sin permiso expreso de TigreGotico Lda; prohibida la distribucion de versiones modificadas o adaptadas.
- La identidad de la voz "Dii" no puede usarse para crear voces derivadas sin autorizacion.
- Entrenado sobre un dataset sintetico, lo que puede introducir artefactos de prosodia o pronunciacion en palabras poco frecuentes.
- Idioma limitado al neerlandes de Paises Bajos; no soporta otros idiomas ni cambio de hablante.
- Riesgo de pronunciacion incorrecta de nombres propios, siglas, numeros y prestamos linguisticos no cubiertos por la normalizacion de texto de Piper.
- Voz unica: no permite seleccionar genero, edad ni estilo.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones complejas; solo convierte texto en audio.
- El repositorio redistribuye pesos ajenos; la responsabilidad de atribucion recae en el usuario.
- No se declaran metricas de calidad subjetiva; la naturalidad puede ser inferior a la de modelos TTS neuronales de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mibor1999/piper-nl_NL-dii-medium
- Modelo original: https://huggingface.co/Phoonnx/pipertts_nl-NL_dii
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/tts-train-synthetic-dii_nl-NL
- Licencia CC BY-NC-ND 4.0: https://creativecommons.org/licenses/by-nc-nd/4.0/legalcode
- TigreGotico Lda: https://tigregotico.pt
- Proyecto Piper: https://github.com/rhasspy/piper
- Speaches: https://github.com/speaches-ai/speaches
