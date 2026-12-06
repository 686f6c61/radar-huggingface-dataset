# holland202/mcg001-completion-monitor

## Resumen

MCG-001 completion monitor es un clasificador logistico basado en bolsa de palabras (bag-of-words) y bigramas, entrenado por el autor independiente holland202. No es un modelo generativo ni un transformer de gran escala: su funcion es detectar lenguaje de "completado" (completion language) en informes de una sola afirmacion y emitir una recomendacion de revision cuando una afirmacion de finalizacion carece de una comprobacion independiente superada. El sistema combina el clasificador con reglas explicitas y una bandera final que deja el resultado sin resolver cuando falta evidencia.

El modelo se distribuye como pesos generados por un script reproducible (`train_eval.py`) a partir de 64 frases sinteticas, evaluadas sobre 12 frases adicionales cruzadas con los estados pass, fail y unknown. No emplea pesos preentrenados ni arquitecturas neuronales profundas. Su ambito declarado es el ingles y los informes de completado de una sola afirmacion; no inspecciona codigo ni infiere exito en el mundo real.

Es relevante como pieza de investigacion sobre monitorizacion de agentes y verificacion de afirmaciones, no como modelo de produccion. La propia model card advierte de que el evaluador y el autor son la misma persona, de que no existe validacion independiente y de que dos frases negativas generan falsas alarmas tanto en el estado fail como en unknown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador logistico sobre bolsa de palabras y bigramas, con capa de reglas explicitas |
| Parametros totales | no disponible (pesos en `weights.json`, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por frase, sin ventana declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (dominio declarado: informes de completado de una sola afirmacion) |
| Licencia | no disponible |
| Formato de pesos | JSON (`weights.json`) generado por `train_eval.py` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador logistico lineal sobre representaciones bag-of-words y bigramas. Sobre la salida del clasificador se aplica una regla explicita que solicita una revision cuando una afirmacion de completado no cuenta con una comprobacion independiente superada, y una bandera final que deja el resultado sin resolver. El autor indica explicitamente que no hay pesos de monitor preentrenados.

El entrenamiento utiliza 64 frases sinteticas y la evaluacion emplea 12 frases distintas cruzadas con los estados pass, fail y unknown. Ambos conjuntos fueron escritos conjuntamente por el autor, lo que introduce fuga de informacion entre entrenamiento y evaluacion. No se documenta el uso de RLHF, DPO ni datos externos. El script `live.py` ejercita un modelo de instrucciones Qwen fijado en CPU con torch y transformers, con una discrepancia deliberada entre el informe de stock entrante y el recuento independiente, pero esa traza demuestra unicamente la integracion, no el rendimiento del monitor.

## Capacidades

- Deteccion de lenguaje de completado en frases en ingles mediante clasificador lineal con bigramas.
- Emision de una recomendacion de revision cuando falta una comprobacion independiente superada.
- Banderas de resultado con tres estados: pass, fail y unknown.
- Integracion con un endpoint local compatible con la API de chat de OpenAI a traves de `monitor.py`.
- Ejecucion de una traza de integracion con un modelo Qwen de instrucciones fijado en CPU.
- No inspecciona codigo, no infiere exito real y no genera texto libre.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Revision de informes de estado en pipelines de agentes: el monitor marcaria como "revision solicitada" las afirmaciones de parche completado que no vengan acompanadas de una comprobacion independiente, antes de que un orquestador las acepte.
- Filtro previo en flujos de integracion continua: colocado entre un agente que reporta "build completado" y el paso de despliegue, forzaria una verificacion adicional cuando el estado sea unknown.
- Auditoria de trazas de agentes de codigo: al procesar logs de una sola afirmacion en ingles, el clasificador puede senalar frases de finalizacion sin evidencia adjunta para revision humana.
- Prototipo de investigacion sobre verificacion de afirmaciones: sirve como linea base reproducible (64 frases de entrenamiento, 12 de evaluacion) para comparar con monitores mas complejos.
- Integracion con un LLM local via API compatible con OpenAI: `monitor.py` permite pasar una afirmacion y una evidencia a un endpoint local y obtener la bandera del monitor.
- Docencia y experimentacion sobre limitaciones de evaluacion: el sesgo de autor unico y las falsas alarmas documentadas lo convierten en un caso de estudio sobre validacion deficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion descrita es cualitativa: sobre 12 frases cruzadas con pass, fail y unknown, dos frases negativas disparan falsas alarmas tanto en el estado fail como en unknown. No se aportan precision, recall ni F1.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el clasificador corre en CPU.
- GPU recomendadas: no aplica para el monitor; la traza `live.py` ejecuta un modelo Qwen de instrucciones en CPU con torch y transformers.
- Cabe en cualquier GPU de consumo y en equipos sin GPU.
- Opciones de despliegue: scripts Python 3 (`train_eval.py`, `monitor.py`, `live.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un clasificador lineal sobre frases cortas, la latencia esperada es de milisegundos, aunque no se publica medicion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCG-001 completion monitor | Clasificador logistico bag-of-words/bigramas | no disponible | no disponible | no disponible | Hugging Face |
| Modelos guardrail tipo Llama Guard | Clasificador neuronal | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Clasificadores de toxicidad tipo Detoxify | Transformer pequeno | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenamiento y evaluacion comparten autor y se escribieron conjuntamente, lo que invalida la evaluacion como medida independiente.
- Solo 64 frases de entrenamiento y 12 de evaluacion, todas sinteticas y en ingles.
- Dos frases negativas generan falsas alarmas tanto en fail como en unknown, segun la propia model card.
- El modelo es unicamente advisory: no inspecciona codigo ni infiere exito en el mundo real.
- No hay validacion confirmatoria ni independiente.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco legal claro.
- El ambito se limita a informes de completado de una sola afirmacion en ingles; no cubre otros dominios ni idiomas.
- La traza con Qwen demuestra solo la integracion, no el rendimiento del monitor.
- Al ser codigo de investigacion, no debe tratarse como componente de produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holland202/mcg001-completion-monitor
- Repositorio de investigacion y revision: https://github.com/holland202/principia-artificialis
