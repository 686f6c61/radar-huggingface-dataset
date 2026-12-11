# dehanns/whisper-small-lora-codeswitch

## Resumen

Whisper-small-lora-codeswitch es un adaptador LoRA de rango 16 entrenado sobre el modelo base openai/whisper-small para reconocimiento automatico del habla (ASR) en escenarios de cambio de codigo (code-switching) entre singales y ingles. Lo desarrolla el usuario dehanns y se distribuye como un adaptador independiente PEFT, no como un modelo completo: los pesos del modelo base permanecen congelados y el adaptador se carga encima de openai/whisper-small en tiempo de inferencia. El repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors.

El modelo aborda un problema concreto: la transcripcion de audio en el que los hablantes alternan entre singales e ingles dentro de una misma intervencion, un fenomeno frecuente en contextos bilingues de Sri Lanka. El autor indica que el adaptador se entreno directamente desde el modelo base congelado usando el split rich-codeswitched/train.csv, sin cargar ni modificar un adaptador previo de rango 32 para singales. La seleccion de la mejor epoca se hizo exclusivamente por WER de validacion y el split de test se evaluo una sola vez tras la seleccion.

El interes practico del modelo es limitado pero especifico: sirve como pieza de un experimento de combinacion de adaptadores (este de rango 16 para code-switching y otro de rango 32 para singales) con pesos alpha/beta seleccionados en validacion. No es un modelo listo para produccion general, sino un artefacto de investigacion con metricas publicadas sobre un conjunto de test muy pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con adaptador LoRA de rango 16 |
| Parametros totales | no disponible para el adaptador; el modelo base openai/whisper-small tiene 244 millones de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion en GGUF/INT8 mediante herramientas externas |
| Idiomas soportados | singales (si) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/whisper-small, un transformer encoder-decoder de tipo Whisper con 244 millones de parametros, disenado originalmente para transcripcion multilingue y traduccion de voz. El adaptador es un LoRA de rango 16 entrenado con PEFT sobre el modelo base congelado, por lo que no modifica los pesos originales y anade un numero reducido de parametros entrenables en las capas de atencion y proyeccion.

El entrenamiento utiliza el split rich-codeswitched/train.csv de un corpus de code-switching singales-ingles. El autor declara que la mejor epoca se selecciono unicamente por WER de validacion y que el split de test no se toco hasta la evaluacion final, lo que reduce el riesgo de fuga de datos en las metricas reportadas. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o RLHF (no aplicable en ASR). Tampoco se detalla la configuracion de entrenamiento (learning rate, batch size, numero de epocas).

## Capacidades

- Reconocimiento automatico del habla para audio con cambio de codigo entre singales e ingles.
- Transcripcion de intervenciones bilingues en las que se alternan ambos idiomas dentro de una misma frase.
- Integracion como adaptador PEFT cargable sobre openai/whisper-small sin duplicar el modelo base.
- Combinacion en tiempo de inferencia con un adaptador separado de rango 32 para singales, ponderando con pesos alpha/beta seleccionados en validacion.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento explicito; es exclusivamente un modelo ASR.
- Capacidades multilingues limitadas a los dos idiomas del corpus de entrenamiento.

## Casos de uso

- Transcripcion de reuniones bilingues en Sri Lanka: el adaptador puede procesar audio en el que los participantes alternan singales e ingles, un escenario frecuente en entornos corporativos y academicos donde el vocabulario tecnico se dice en ingles.
- Subtitulado de contenido audiovisual local: util para medios que producen programas con habla mixta y necesitan subtitulos en texto latino y singales.
- Investigacion sobre code-switching en ASR: sirve como punto de partida reproducible para comparar estrategias de adaptadores (rango 16 frente a rango 32) y esquemas de ponderacion en inferencia.
- Atencion al cliente en centros de contacto bilingues: permite transcribir llamadas donde el cliente mezcla idiomas, siempre que se valide el WER en el dominio concreto antes de desplegar.
- Documentacion clinica o legal dictada: en contextos donde el profesional alterna terminologia en ingles y explicaciones en singales, el adaptador puede generar borradores de transcripcion para revision humana.
- Experimentos de combinacion de adaptadores: el propio autor lo plantea como componente de un montaje con el adaptador de singales de rango 32, util para estudiar el equilibrio entre especializacion por idioma y robustez ante el cambio de codigo.
- Generacion de datos de entrenamiento: las transcripciones pueden usarse para etiquetar audio adicional y ampliar corpus de code-switching, con supervision humana obligatoria.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| WER | 25,6550 % | Rich code-switched test (62 muestras) |
| CER | 11,5635 % | Rich code-switched test (62 muestras) |

No se han publicado resultados comparativos con otros modelos ni metricas sobre el split de validacion en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB, por lo que el requisito real lo marca el modelo base whisper-small (244 millones de parametros).
- Inferencia en FP16 del modelo base: alrededor de 1 GB de VRAM, sumando el adaptador.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- GPU recomendadas para lotes grandes o baja latencia: RTX 4090, A100 o H100, aunque para whisper-small son sobredimensionadas salvo que se procesen muchos flujos en paralelo.
- Despliegue mediante la libreria transformers con PEFT, o exportando el modelo fusionado a CTranslate2 (faster-whisper) para inferencia optimizada en CPU y GPU.
- Tambien es posible convertir el modelo fusionado a GGUF para whisper.cpp, aunque la informacion disponible no confirma que se haya probado.
- No se dispone de datos de latencia ni throughput medidos para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dehanns/whisper-small-lora-codeswitch | 244 M (base) + LoRA rango 16 | si, en | ventanas de 30 s | no disponible | Hugging Face, 4 descargas |
| openai/whisper-small | 244 M | multilingue (99 idiomas) | ventanas de 30 s | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptador de singales de rango 32 (mismo autor) | 244 M (base) + LoRA rango 32 | si | ventanas de 30 s | no disponible | Referenciado en la model card, no verificado |
| whisper-medium | 769 M | multilingue | ventanas de 30 s | Apache 2.0 | Hugging Face |

La comparacion directa de rendimiento no es posible porque solo se dispone del WER y CER de este adaptador sobre 62 muestras y no hay cifras equivalentes para las alternativas en el mismo conjunto de test.

## Limitaciones y advertencias

- El conjunto de evaluacion tiene solo 62 muestras, por lo que el WER de 25,6550 % tiene un intervalo de confianza amplio y no debe extrapolarse a produccion sin validacion adicional.
- El modelo solo cubre singales e ingles; cualquier otro idioma producira transcripciones degradadas.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de desplegarlo en productos.
- Al ser un adaptador PEFT, requiere cargar openai/whisper-small como base; no es un modelo autonomo y hereda las limitaciones y sesgos del modelo base.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla solapada, especialmente en segmentos donde el cambio de idioma no esta bien representado en entrenamiento.
- El autor no documenta la composicion del corpus ni el origen de los datos, por lo que no se puede evaluar el sesgo demografico ni la representatividad de acentos y registros.
- La combinacion con el adaptador de singales de rango 32 se plantea solo como experimento de inferencia con pesos alpha/beta; no hay guia publicada sobre valores recomendados ni sobre estabilidad de la mezcla.
- El numero de descargas (4) y la ausencia de likes indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dehanns/whisper-small-lora-codeswitch
- Modelo base: https://huggingface.co/openai/whisper-small
- Libreria PEFT: https://huggingface.co/docs/peft
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
