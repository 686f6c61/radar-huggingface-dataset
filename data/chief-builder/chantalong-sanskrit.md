# chief-builder/chantalong-sanskrit

## Resumen

ChantAlong Sanskrit es un modelo de reconocimiento automático del habla (ASR) especializado en canto y recitación en sánscrito, publicado por el usuario `chief-builder` en Hugging Face. Deriva del modelo IndicConformer de AI4Bharat (IIT Madras) para la lengua `sa` y ha sido reentrenado sobre el dataset público Su-śrotā Sanskrit ASR Data y exportado a ONNX en cuantización int8, conservando únicamente la rama CTC del modelo híbrido original. El objetivo es ofrecer reconocimiento de habla en sánscrito ejecutable en dispositivos móviles sin conexión, para seguir una oración línea a línea dentro de la app ChantAlong.

El repositorio ocupa 0,2 GB y contiene un único checkpoint `model.int8.onnx` de 165 MB, junto con `tokens.json` y `frontend.json`. Según la model card, sobre 327 clips públicos de test excluidos del entrenamiento la tasa de error a nivel de carácter es del 3,3 %, frente al 9,6 % del modelo base antes de este ajuste.

Es relevante por su enfoque de despliegue: un ASR multilingüe de gran tamaño reducido a int8, sin dependencia de la rama RNNT y orientado a inferencia local en móvil, un nicho poco cubierto para sánscrito y para recitación litúrgica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido CTC/RNNT (IndicConformer); en esta versión solo se conserva la cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio definida por `frontend.json`) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | sánscrito (`sa`); la model card indica que puede seguir algunas oraciones en hindi con peor resultado |
| Licencia | CC BY 4.0 (modelo derivado); el modelo base IndicConformer es MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 165 MB) |

## Arquitectura y entrenamiento

El modelo parte de `ai4bharat/indicconformer_stt_sa_hybrid_ctc_rnnt_large`, un Conformer híbrido con decodificación CTC y RNNT desarrollado por AI4Bharat en el IIT Madras. La versión publicada aquí elimina la rama RNNT y mantiene únicamente la salida CTC, lo que reduce el tamaño y simplifica la inferencia en dispositivos. Los pesos se exportan a ONNX con cuantización int8 y se acompañan de `tokens.json` (vocabulario de salida) y `frontend.json` (configuración de preprocesado del audio).

El ajuste se realizó sobre el dataset Su-śrotā Sanskrit ASR Data, atribuido a Prathosh A P (Indian Institute of Science, Bengaluru) y a los recitadores que cedieron sus voces, bajo licencia CC BY 4.0. La model card indica que se descartaron los clips cuyo texto terminaba antes de lo debido. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se empleó RLHF o DPO; al tratarse de un modelo ASR, esos métodos no son el mecanismo habitual de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en sánscrito con salida de texto a nivel de carácter.
- Decodificación CTC sin rama RNNT, adecuada para inferencia de baja latencia en móvil.
- Ejecución offline mediante ONNX Runtime, sin acceso a red.
- Cuantización int8 incluida de serie en el artefacto distribuido.
- Reconocimiento parcial de oraciones en hindi, con menor precisión según la model card.
- No dispone de tool calling, capacidades de agente, visión ni audio bidireccional.

## Casos de uso

- Seguimiento de oraciones en una app móvil: ChantAlong usa el modelo para transcribir la recitación del usuario y resaltar la línea correspondiente en la pantalla, aprovechando el tamaño de 165 MB y la ejecución offline.
- Aplicaciones devocionales sin conexión: templos, retiros o zonas rurales sin cobertura donde se necesita transcripción en local sin enviar audio a la nube.
- Transcripción y catalogación de grabaciones de recitación: archivos de audio de recitadores pueden transcribirse por lotes con ONNX Runtime para indexar o buscar pasajes.
- Subtitulado o alineación de audio litúrgico: la salida a nivel de carácter facilita alinear el texto con el audio para generar subtítulos o guías de canto.
- Herramientas de aprendizaje de sánscrito: un estudiante recita y obtiene transcripción inmediata para comparar con el texto de referencia, con una tasa de error de carácter del 3,3 % sobre el conjunto de test descrito.
- Investigación en ASR de bajos recursos: punto de partida cuantizado y ligero para experimentos con el dataset Su-śrotā o para fine-tuning adicional en otras tradiciones recitativas.
- Evaluación comparativa en dispositivo: referencia práctica para medir el impacto de la cuantización int8 y de la eliminación de la rama RNNT frente al IndicConformer completo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la tasa de error a nivel de carácter sobre 327 clips públicos de test:

| Metrica | Valor |
|---|---|
| Tasa de error de caracter sobre 327 clips de test, modelo publicado | 3,3 % |
| Tasa de error de caracter sobre los mismos 327 clips, modelo base antes del ajuste | 9,6 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 165 MB para los pesos int8, más las activaciones y buffers de audio del frontend; el consumo real no está cuantificado en la documentación.
- GPU recomendadas: no disponible. Al ser un modelo de 165 MB en int8, no requiere GPU de centro de datos.
- Cabe en cualquier GPU de consumo (además de CPU y móvil); ejecuta en dispositivos de gama media mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (incluida su versión para móvil) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChantAlong Sanskrit (este) | no disponible; checkpoint ONNX int8 de 165 MB | audio configurado por `frontend.json` | 3,3 % CER sobre 327 clips de test | CC BY 4.0 (base MIT) | ONNX, solo sánscrito (algo de hindi) |
| ai4bharat/indicconformer_stt_sa_hybrid_ctc_rnnt_large | no disponible | arquitectura híbrida CTC/RNNT | 9,6 % CER sobre los mismos clips antes del ajuste | MIT | Modelo base en Hugging Face |
| Otros modelos ASR de bajo consumo para sánscrito | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se apoya en grabaciones de recitadores concretos del dataset Su-śrotā, por lo que la precisión puede degradarse ante voces, estilos de canto o dialectos no representados.
- Riesgo de alucinación: en ASR CTC pueden aparecer transcripciones plausibles pero incorrectas ante ruido, música de fondo o recitación solapada con otras voces.
- Limitaciones de idioma y contexto: la model card indica que conoce sánscrito y solo sigue algunas oraciones en hindi con peor resultado; no debe usarse para otras lenguas. No se especifican límites de duración de audio.
- Restricciones de licencia: el modelo se publica bajo CC BY 4.0, lo que permite uso comercial con atribución a `chief-builder`, al dataset Su-śrotā (CC BY 4.0) y a IndicConformer (MIT, con aviso en `LICENSE-IndicConformer`). En la información disponible no aparece el archivo de licencia dentro del repo, por lo que conviene verificar su presencia al integrarlo.
- Proyecto sin tracción: 0 descargas y 0 likes, sin tests independientes ni validación de terceros; el único dato de calidad es el CER autorreportado sobre 327 clips.
- Ausencia de la rama RNNT: al conservar solo CTC se pierde el potencial de precisión adicional que aporta la decodificación conjunta del modelo base.
- Falta de información sobre el preprocesado: la latencia, el formato de audio esperado y los requisitos de duración dependen de `frontend.json`, no documentados en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chief-builder/chantalong-sanskrit
- Modelo base IndicConformer: https://huggingface.co/ai4bharat/indicconformer_stt_sa_hybrid_ctc_rnnt_large
- Dataset Su-śrotā Sanskrit ASR Data: https://huggingface.co/datasets/prathoshap/sushrota-sanskrit-asr-data
