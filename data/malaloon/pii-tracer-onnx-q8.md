# malaloon/PII-Tracer-ONNX-Q8

## Resumen

PII-Tracer-ONNX-Q8 es una exportacion cuantizada a ONNX de 8 bits del modelo perplexity-ai/PII-Tracer, un modelo de etiquetado de tokens (token-classification) orientado a la deteccion y enmascarado de informacion personal identificable (PII). Lo publica el usuario malaloon (Malaloon Studio) bajo licencia MIT, manteniendo los pesos originales de Perplexity AI y sin reentrenar nada: el trabajo consiste en exportar a ONNX (opset 18) y cuantizar pesos y tabla de vocabulario.

El problema que resuelve es la redaccion local de datos sensibles antes de enviar texto a un modelo en la nube: la aplicacion de escritorio que motiva la publicacion oculta nombres, numeros de cuenta, mensajes SWIFT/FIX y similares en el propio equipo del usuario, sin depender de Python ni PyTorch en tiempo de ejecucion. El resultado ocupa 680 MB frente a los 2,4 GB del modelo fp32 original y se ejecuta con ONNX Runtime en CPU.

Es relevante porque demuestra que una cuantizacion agresiva (bloques de 32 bits para los pesos, 8 bits para el vocabulario) puede reducir el tamano mas de tres veces sin perder spans detectados frente al original en una evaluacion de 600 textos en ingles, frances y espanol. El modelo no incorpora arquitectura nueva: hereda la del PII-Tracer original, cuyos detalles tecnicos no se documentan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de etiquetado de tokens (heredada de perplexity-ai/PII-Tracer; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX Q8: pesos a 8 bits en bloques de 32 (`MatMulNBits`) con matematicas en fp32; vocabulario a 8 bits (`GatherBlockQuantized`) |
| Idiomas soportados | no disponibles oficialmente; evaluado en ingles, frances y espanol |
| Licencia | MIT (Copyright (c) 2026 Perplexity AI, Inc.) |
| Formato de pesos | ONNX (opset 18): `pii_tracer.onnx` y `pii_tracer.onnx.data`; tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una exportacion, no un entrenamiento nuevo: parte de los pesos de perplexity-ai/PII-Tracer (token-classification, MIT) y aplica tres pasos reproducibles documentados en el repositorio malaloon/pii-tracer-q8: exportacion de PyTorch a ONNX con opset 18, cuantizacion de los pesos a 8 bits en bloques de 32 mediante `MatMulNBits` manteniendo la aritmetica en fp32, y cuantizacion de la tabla de vocabulario a 8 bits con `GatherBlockQuantized`. Volver a ejecutar los scripts sobre la exportacion fp32 produce el archivo byte a byte, lo que da trazabilidad completa del proceso.

No se documentan en la informacion disponible datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas propias de esta version. La unica innovacion practica es el esquema de cuantizacion elegido, que comprime de 2,4 GB a 680 MB conservando los spans detectados en la evaluacion realizada.

## Capacidades

- Deteccion y enmascarado de informacion personal identificable (PII) mediante etiquetado de tokens, orientada a privacidad.
- Identificacion de entidades en textos con formatos financieros y de mensajeria, incluidos mensajes SWIFT y FIX (mencionados como casos con pequenas diferencias de limites de span).
- Funcionamiento multilingue evaluado en ingles, frances y espanol.
- Ejecucion local en CPU con ONNX Runtime 1.31, sin necesidad de Python ni PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni comportamiento de agente: es un modelo exclusivamente de clasificacion de tokens.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Redaccion local antes de consultar a un modelo en la nube: la aplicacion de escritorio que motiva la publicacion enmascara nombres, cuentas y datos personales en el equipo del usuario antes de enviar la pregunta a un LLM remoto; el formato ONNX permite integrarlo sin stack de Python.
- Cumplimiento de RGPD en formularios y correos: pasar el texto por el modelo para sustituir PII por marcadores antes de almacenarlo o reenviarlo a sistemas de terceros, con la ventaja de que el analisis no sale del dispositivo.
- Saneamiento de datos financieros: los mensajes SWIFT y FIX son formatos con campos sensibles; el modelo fue evaluado especificamente sobre ellos y sirve para preprocesar registros antes de analitica o comparticion.
- Anonimizacion de datasets sinteticos o de investigacion: en un flujo de preparacion de datos, aplicar el etiquetador para verificar o limpiar campos antes de publicar un corpus.
- Filtrado en pipelines de atencion al cliente: detectar datos personales en transcripciones o tickets antes de que entren en un sistema de analitica o de entrenamiento.
- Despliegue en entornos sin GPU ni Python: al ejecutarse con ONNX Runtime en CPU y ocupar 680 MB, es viable en portatiles, contenedores ligeros o aplicaciones de escritorio empaquetadas.
- Verificacion de calidad de redacciones: comparar los spans detectados en un documento anonimizado frente al original para auditar que no quedan datos expuestos.

## Benchmarks y rendimiento

Evaluacion documentada por el autor sobre 600 textos de gretelai/synthetic_pii_finance_multilingual (Apache-2.0), 200 por idioma (ingles, frances, espanol), comparando con el modelo fp32 original:

| Metrica | Resultado |
|---|---|
| Textos con spans identicos al fp32 | 544 de 600 (el resto difiere solo en limites de span, sobre todo en SWIFT y FIX) |
| PII ocultada (revision manual) | 97,7 % (1.797 de 1.840) |
| PII ocultada en ingles | 96,8 % |
| PII ocultada en frances | 98,5 % |
| PII ocultada en espanol | 97,6 % |
| Puntuacion automatica | 83,1 % (el dataset etiqueta saludos, encabezados y huecos de plantilla vacios como nombres) |
| Latencia en CPU (Intel i5-7600K, 4 nucleos) | 2,5 s para un texto de 1.300 caracteres |
| Latencia del fp32 original en PyTorch (misma CPU) | 1,5 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable en un modelo de etiquetado de tokens.

## Requisitos de hardware

- Almacenamiento: 680 MB para los archivos ONNX mas el tokenizador; el repo ocupa 0,7 GB.
- VRAM: no disponible; el despliegue documentado es en CPU con ONNX Runtime 1.31.
- GPU recomendadas: no aplica segun la documentacion; funciona en CPU.
- Cabe en cualquier equipo con CPU de escritorio o portatil moderno: la referencia medida es un Intel i5-7600K de 4 nucleos.
- Opciones de despliegue: ONNX Runtime (probado en version 1.31). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de tokens en ONNX.
- Latencia: 2,5 s por texto de 1.300 caracteres en el i5-7600K; el original fp32 en PyTorch tarda 1,5 s, es decir, la version cuantizada es mas pequena pero no mas rapida.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Cuantizacion | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| malaloon/PII-Tracer-ONNX-Q8 | ONNX, 680 MB | Q8 (bloques de 32) | MIT | 97,7 % de PII ocultada en 600 textos; 2,5 s/texto en i5-7600K |
| perplexity-ai/PII-Tracer (fp32) | PyTorch, 2,4 GB | fp32 | MIT | Referencia de la evaluacion; 1,5 s/texto en i5-7600K |
| Otros modelos de deteccion de PII | no disponible | no disponible | no disponible | no disponible |

La unica alternativa comparable documentada es el modelo base sin cuantizar; no se dispone de informacion sobre otros modelos de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Es una exportacion cuantizada, no un modelo nuevo: cualquier limitacion del PII-Tracer original se hereda integramente.
- Recall no perfecto: el 2,3 % de los datos personales del conjunto de evaluacion no se oculto, con el peor resultado en ingles (96,8 %). En produccion conviene combinar con reglas o revision humana para datos criticos.
- La puntuacion automatica (83,1 %) es notablemente inferior a la manual (97,7 %) por ruido en las etiquetas del dataset de evaluacion; no debe compararse directamente con metricas de otros modelos medidas sobre otros conjuntos.
- Diferencias de limites de span en SWIFT y FIX respecto al fp32: puede afectar a integraciones que dependan de offsets exactos.
- Mas lento que el original en PyTorch (2,5 s frente a 1,5 s en la CPU de referencia): la cuantizacion reduce tamano, no latencia.
- Idiomas: solo hay evaluacion en ingles, frances y espanol; no hay datos para otros idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el riesgo de falsos positivos que enmascaren texto legitimo; no se documenta su tasa.
- Licencia MIT con copyright de Perplexity AI, Inc.; permite uso comercial manteniendo el aviso de copyright.
- Dependencia de ONNX Runtime 1.31 (opset 18 y operadores `MatMulNBits` / `GatherBlockQuantized`): versiones antiguas del runtime pueden no soportar estos operadores.
- Publicado por un tercero (Malaloon Studio) sin descargas registradas en el momento de la consulta; conviene validar el modelo en el caso de uso propio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/malaloon/PII-Tracer-ONNX-Q8
- Modelo base: https://huggingface.co/perplexity-ai/PII-Tracer
- Repositorio con scripts de conversion y evaluacion: https://github.com/malaloon/pii-tracer-q8
- Dataset de evaluacion: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
