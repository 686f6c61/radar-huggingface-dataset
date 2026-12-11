# devikon/gesturepilot-asr-koyal-hi-ctc

## Resumen

GesturePilot ASR Koyal Hindi CTC es un modelo de reconocimiento automatico del habla (ASR) para hindi, distribuido por Devikon como exportacion ONNX cuantizada a int8 del cabezal CTC del modelo `adalat-ai/koyal-hi-120m-1.0`. Se trata de un modelo compacto de aproximadamente 120 millones de parametros, pensado para inferencia en dispositivo (on-device) y para ejecutarse con sherpa-onnx sin dependencias de GPU. Su proposito concreto es alimentar los comandos de voz del producto GesturePilot de Devikon, aunque su publicacion abierta permite reutilizarlo en cualquier pipeline de transcripcion en hindi de bajos recursos.

El modelo base es un hibrido TDT-CTC de tipo NeMo Conformer desarrollado por Adalat AI, cuyo encoder procede de MahaDhwani. Devikon ha tomado unicamente el cabezal CTC, lo ha exportado a ONNX y lo ha cuantizado a int8, manteniendo la licencia CC BY 4.0 del original. El resultado es un artefacto de unos 0,1 GB, compatible con la configuracion `OfflineNemoEncDecCtcModelConfig` de sherpa-onnx y acompanado de un vocabulario SentencePiece de 512 tokens.

La relevancia actual del modelo reside en su perfil de eficiencia: en la evaluacion del autor sobre FLEURS hindi (657 frases, 2 hilos de CPU en macOS) alcanza un 11,6 % de WER con un crecimiento de memoria pico de unos 285 MB, frente al 17,5 % de WER y 211 MB de IndicConformer hi int8, su predecesor en el mismo banco de pruebas. Es, por tanto, una opcion atractiva para ASR en hindi sobre hardware modesto, siempre que se acepten las limitaciones de un unico idioma y de un unico dominio de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer hibrido TDT-CTC (se exporta solo el cabezal CTC a ONNX) |
| Parametros totales | 120 M (modelo base koyal-hi-120m-1.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico artefacto publicado: `model.int8.onnx`) |
| Idiomas soportados | hindi (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8) + `tokens.txt` (SentencePiece, 512 tokens) |

## Arquitectura y entrenamiento

El modelo base `adalat-ai/koyal-hi-120m-1.0` es un NeMo Conformer hibrido que combina decodificacion TDT (Token-and-Duration Transducer) y CTC en una sola red, con un encoder heredado de MahaDhwani. Devikon no reentrena el modelo: parte de la revision `7f2cb579598ba607b7ebb78a1b523fbcb83f4cf9` del checkpoint original, extrae el cabezal CTC, lo exporta a ONNX mediante el script `export_nemo_hybrid_to_sherpa.py` incluido en el repositorio y lo cuantiza a int8. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica del artefacto es fundamentalmente de despliegue: al conservar solo la rama CTC se elimina la complejidad del decodificador TDT y se obtiene un grafo ONNX estatico y cuantizable, apto para sherpa-onnx en CPU. El vocabulario SentencePiece de 512 tokens y la cuantizacion int8 reducen el peso y el coste computacional a cambio de una perdida de precision que el autor cifra en un WER del 11,6 % sobre FLEURS hindi. No se mencionan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en hindi a partir de audio, con salida de transcripcion textual.
- Decodificacion CTC offline por lotes o por fichero, integrada en sherpa-onnx mediante `OfflineNemoEncDecCtcModelConfig`.
- Inferencia en CPU sin GPU, con un consumo de memoria pico medido de aproximadamente 285 MB.
- Ejecucion en dispositivo (on-device), adecuada para entornos con requisitos de privacidad o sin conectividad.
- Orientacion a comandos de voz: el caso de uso declarado es el control por voz de GesturePilot.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- Cobertura multilingue limitada exclusivamente al hindi.

## Casos de uso

- Control por voz de aplicaciones de escritorio o moviles: el modelo transcribe comandos cortos en hindi en local, sin enviar audio a la nube, lo que encaja con el escenario original de GesturePilot y con requisitos de privacidad.
- Subtitulado y transcripcion de reuniones en hindi: al ejecutarse en CPU con unos 285 MB de memoria pico, puede desplegarse en servidores modestos o en portatiles para procesar grabaciones por lotes.
- Asistentes de voz embebidos en dispositivos de bajo consumo (Raspberry Pi, mini-PC, telefonos): la cuantizacion int8 y el formato ONNX permiten integrarlo en runtimes ligeros sin acelerador dedicado.
- Accesibilidad: dictado por voz en hindi para personas con movilidad reducida, ejecutandose en el propio equipo del usuario.
- Preprocesado de pipelines de NLP en hindi: transcripcion previa a tareas de analisis de sentimiento, extraccion de entidades o indexacion de audio, donde un WER en torno al 11-12 % sobre habla limpia es aceptable para recuperacion de informacion.
- Prototipado e investigacion en ASR de bajos recursos: como linea base reproducible en sherpa-onnx para comparar con otros modelos hindi, dado su tamano reducido y su licencia permisiva.
- Automatizacion de atencion al cliente en hindi para transcribir llamadas grabadas y enrutarlas por palabras clave, siempre que el audio sea de calidad razonable.

## Benchmarks y rendimiento

Evaluacion del autor sobre FLEURS hindi dev + test (657 frases), audio silencioso, sherpa-onnx 1.13.5, 2 hilos de CPU en macOS:

| Modelo | WER % | Crecimiento de memoria pico |
|---|---|---|
| Este modelo (Koyal Hindi 120M CTC int8) | 11,6 | unos 285 MB |
| IndicConformer hi int8 (anterior) | 17,5 | unos 211 MB |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El crecimiento de memoria pico medido es de aproximadamente 285 MB en inferencia con sherpa-onnx.
- GPU recomendadas: no se requieren. En caso de querer acelerar, sherpa-onnx puede ejecutarse sobre GPU, pero no se documentan configuraciones ni rendimientos en la informacion disponible.
- GPU de consumo: irrelevante para el caso de uso; el modelo cabe en cualquier equipo con CPU moderna y unos pocos cientos de MB de RAM libre.
- Opciones de despliegue: sherpa-onnx (runtime oficial del artefacto). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles. La unica metrica publicada es el WER y el consumo de memoria en la configuracion de evaluacion descrita (2 hilos de CPU en macOS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS hi | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| GesturePilot ASR Koyal Hindi CTC (este) | 120 M | no disponible | 11,6 % | CC BY 4.0 | ONNX int8, sherpa-onnx |
| IndicConformer hi int8 | no disponible | no disponible | 17,5 % | no disponible | int8, sherpa-onnx |
| Koyal Hindi 120M 1.0 (base, sin exportar) | 120 M | no disponible | no disponible | CC BY 4.0 | NeMo (TDT-CTC completo) |

La comparativa se limita a los datos publicados por el autor. No se dispone de informacion sobre otros modelos hindi comparables (por ejemplo, variantes de Whisper o de IndicWhisper) en la informacion proporcionada, por lo que no se incluyen cifras de esos sistemas.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma: solo hindi; no se ha evaluado su comportamiento en code-switching hindi-ingles ni en otros idiomas.
- Evaluacion restringida: el WER del 11,6 % procede de FLEURS hindi en condiciones de audio silencioso; el rendimiento en audio con ruido, microfonos lejanos o acentos no estandar no esta documentado.
- Al ser una exportacion del cabezal CTC, se pierde la rama TDT del modelo original; no se ha publicado una comparacion de WER entre el checkpoint NeMo completo y esta version int8.
- Riesgo de alucinacion y errores de transcripcion en nombres propios, cifras y terminos tecnicos, habitual en modelos ASR de este tamano.
- Sesgos: no se documentan sesgos demograficos, de genero o de acento en la informacion disponible; al entrenarse sobre corpus no descritos, no pueden descartarse.
- Licencia CC BY 4.0: permite uso comercial y modificaciones, pero exige atribucion a los autores originales (Adalat AI y MahaDhwani) y la indicacion de cambios (exportacion a ONNX y cuantizacion int8).
- El repositorio no incluye el checkpoint NeMo original ni los pesos sin cuantizar; solo se publica el artefacto int8, lo que limita la experimentacion con otras precisiones.
- Dependencia de sherpa-onnx 1.13.5 o compatible: el artefacto esta validado con esa version y la configuracion `OfflineNemoEncDecCtcModelConfig`; otras versiones o runtimes no estan verificados.
- Sin datos de latencia ni throughput: para planificar produccion en tiempo real sera necesario medir en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/devikon/gesturepilot-asr-koyal-hi-ctc
- Modelo base: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- Revision del modelo base usada en la exportacion: `7f2cb579598ba607b7ebb78a1b523fbcb83f4cf9`
- Script de exportacion incluido en el repositorio: `export_nemo_hybrid_to_sherpa.py`
- sherpa-onnx (runtime): no disponible en la informacion proporcionada
- Paper o blog de Adalat AI sobre Koyal: no disponible en la informacion proporcionada
- Paper o blog de MahaDhwani: no disponible en la informacion proporcionada
