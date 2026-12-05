# altslate/indic-tts-normalizer-small

## Resumen

Indic TTS Normalizer (small) es un modelo de normalización de texto para síntesis de voz (TTS) en diez idiomas de la India. Lo desarrolla el usuario independiente altslate y se construye sobre google/byt5-small, un transformer encoder-decoder de 299.637.760 parámetros. Su función es convertir texto escrito con dígitos y símbolos (cantidades en rupias, horas, fechas, años, porcentajes, decimales, números de teléfono, unidades, ordinales, rangos y marcadores de críquet) en su forma hablada dentro del alfabeto nativo, de modo que un motor TTS pueda leerlo correctamente.

El problema que resuelve es concreto: muchos modelos TTS para lenguas índicas leen mal los dígitos o los omiten. Colocar este normalizador delante del sintetizador evita esos fallos sin necesidad de reglas artesanales por idioma. Cubre hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar y punyabí, además de urdu.

La relevancia actual del modelo está en su enfoque de preprocesado ligero: con 300 millones de parámetros y licencia Apache 2.0, puede ejecutarse en local (incluso en el navegador mediante transformers.js) y encadenarse a cualquier pipeline TTS existente. La revisión v6, de noviembre de 2026, corrige errores de normalización Unicode (NFC), nombres de unidades ausentes en CLDR y ordinales con sufijos alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, basado en google/byt5-small) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de ByT5-small, una variante de T5 que opera directamente sobre bytes en lugar de tokens de subpalabra. Esta elección es coherente con la tarea: al trabajar a nivel de byte, el modelo maneja sin problemas los alfabetos índicos, los signos diacríticos combinados y los símbolos monetarios, sin depender de un vocabulario de subpalabras que podría fragmentar grafemas complejos. El pipeline declarado es text2text-generation y la tarea, text-normalization (verbalization).

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición exacta, uso de RLHF o DPO). La model card sí indica que los conjuntos de evaluación A y B no se usaron para entrenar ni para elegir hiperparámetros, y que las pruebas programáticas se generan con el mismo generador que los datos de entrenamiento, por lo que miden cobertura de patrones y no robustez ante texto real. La revisión v5 se reentrenó sobre los mismos datos en forma Unicode NFC, y la v6 incorpora correcciones derivadas de una auditoría de errores: unidades ausentes en CLDR (km, m, cm, litro, hora y minuto en urdu; milímetros en todos los idiomas), ordinales con sufijos alternativos y el dígito cero canarés/malabar escrito en lugar del anusvara dentro de palabras.

## Capacidades

- Normalización de números cardinales a palabras en el alfabeto nativo de cada idioma.
- Verbalización de cantidades monetarias en rupias, incluyendo parte decimal (p. ej. «₹1,250.50» → «mil doscientos cincuenta rupias y cincuenta paise»).
- Lectura de horas y expresiones temporales («4:30 PM» → «cuatro y media de la tarde»).
- Conversión de fechas y años a forma hablada.
- Porcentajes, decimales y números de teléfono.
- Unidades de medida (km, GB, litros, etc.) con el nombre correcto en cada idioma.
- Ordinales y rangos numéricos.
- Marcadores de críquet.
- Soporte multilingüe para diez lenguas índicas en un único modelo.
- Salida en Unicode NFC, apta para motores TTS y comparación de cadenas.
- Ejecución local en navegador mediante transformers.js (sin enviar el texto a un servidor).

## Casos de uso

- Preprocesado de pipelines TTS comerciales: insertar el modelo antes del sintetizador para que lea correctamente precios, fechas y horas en asistentes de voz, audiolibros o sistemas de megafonía en lenguas índicas.
- Accesibilidad y lectura de pantalla: convertir el contenido de interfaces, facturas o notificaciones con cifras en texto hablado inteligible para usuarios con discapacidad visual.
- Atención al cliente por voz: normalizar mensajes con importes, plazos y números de referencia antes de sintetizarlos, evitando que el TTS omita o deforme los dígitos.
- Generación de contenido educativo en audio: verbalizar ejercicios de matemáticas, datos históricos o unidades científicas en el idioma nativo del estudiante.
- Difusión de información financiera: leer cotizaciones, tipos de cambio y porcentajes de variación en boletines de voz o pódcast automatizados.
- Integración en el navegador: usar la versión ONNX con transformers.js para normalizar texto en aplicaciones web sin infraestructura de servidor, manteniendo la privacidad del texto del usuario.
- Localización de productos: adaptar la verbalización de cifras a cada una de las diez lenguas sin mantener reglas manuales por idioma.

## Benchmarks y rendimiento

La model card reporta resultados de tres tipos de prueba. «Judge-ok» indica la proporción de salidas validadas por un modelo juez (Qwen3.8-27B) que consideran cada número y símbolo leído correctamente y sin cambios adicionales; mayor es mejor.

| Sistema | test A (Wikipedia) | test B (mensajes) |
|---|---|---|
| Este modelo (v6) | 0.807 | 0.762 |
| Reglas: indic-numtowords (NFC) | 0.647 | 0.428 |
| indic-tts-preprocess 0.1.1 | 0.157 | 0.102 |
| Qwen3-4B-Instruct con prompt | 0.068 | 0.068 |
| Entrada sin cambios | 0 | 0 |

Resultados por idioma (modelo / reglas):

| | hi | bn | ta | te | mr | gu | kn | ml | pa | ur |
|---|---|---|---|---|---|---|---|---|---|---|
| A | .87/.80 | .93/.50 | .62/.58 | .92/.60 | .88/.60 | .82/.68 | .75/.57 | .77/.75 | .73/.75 | .78/.63 |
| B | .87/.57 | .68/.42 | .88/.50 | .78/.47 | .65/.40 | .70/.37 | .72/.28 | .73/.52 | .80/.35 | .80/.42 |

Coincidencia exacta en pruebas programáticas (v6): test-prog 0.991, test-multi 0.979, test-pair 0.998. Por tipo en test-prog: ordinales 0.90, teléfonos 0.99, resto entre 0.99 y 1.00. El autor advierte que el juez es pesimista: de 254 salidas rechazadas de la v5, retiró 160 rechazos al pedirle que nombrara el error, por lo que las puntuaciones subestiman el modelo.

## Requisitos de hardware

- Con 299,6 millones de parámetros, la inferencia en fp32 requiere aproximadamente 1,2 GB de pesos; en fp16, unos 0,6 GB; en int8, alrededor de 0,3 GB (estimación a partir del recuento de parámetros, no publicada por el autor).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU para uso por lotes.
- Despliegue posible con transformers (PyTorch), ONNX Runtime, transformers.js en navegador y, por la etiqueta text-generation-inference, potencialmente en TGI; no se confirma soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput no disponibles.
- El tamaño del repositorio es de 10,5 GB, lo que incluye pesos en safetensors y ONNX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indic-tts-normalizer-small | 299,6 M | no disponible | Normalización TTS neuronal (ByT5) | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| indic-numtowords (reglas) | no aplica | no aplica | Conversión número-palabra basada en reglas | no disponible | GitHub (AI4Bharat) |
| indic-tts-preprocess 0.1.1 | no aplica | no aplica | Preprocesado TTS (solo hindi y maratí) | no disponible | PyPI |
| Qwen3-4B-Instruct (con prompt) | 4 B | no disponible | LLM generalista usado como normalizador | no disponible | Hugging Face |

El modelo supera a las reglas en todos los idiomas en test B y en todos menos punyabí en test A, y supera ampliamente a indic-tts-preprocess y a un LLM generalista con prompt.

## Limitaciones y advertencias

- El juez automático es pesimista y comete errores propios sobre palabras numéricas, por lo que las métricas subestiman el rendimiento real; aun así, son la referencia comparable entre sistemas.
- En punyabí, test A queda por debajo de las reglas (0.73 frente a 0.75), con 60 frases por idioma y un margen de una frase de aproximadamente 0,017.
- Las pruebas programáticas usan el mismo generador que los datos de entrenamiento y miden cobertura de patrones, no robustez ante texto real.
- Riesgo de alucinación o de reescritura no deseada: el modelo podría alterar texto sin cifras o introducir cambios no solicitados; la validación del juez exige que nada más cambie, pero no hay garantía absoluta.
- Cobertura limitada a los diez idiomas listados; no se declaran otros idiomas.
- La longitud de contexto no está publicada, lo que dificulta planificar entradas largas.
- No se documentan sesgos específicos ni evaluación de sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- El modelo es un componente de preprocesado, no un TTS completo: requiere integrarse con un sintetizador posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-tts-normalizer-small
- Demo en el navegador (Space): https://huggingface.co/spaces/altslate/indic-tts-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
- indic-numtowords (reglas de referencia): https://github.com/AI4Bharat/indic-numtowords
- indic-tts-preprocess en PyPI: https://pypi.org/project/indic-tts-preprocess/
