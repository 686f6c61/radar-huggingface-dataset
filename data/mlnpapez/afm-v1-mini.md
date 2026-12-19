# mlnpapez/afm-v1-mini

## Resumen

Arrow Flow Matching v1 (mini) es un modelo de generacion de mecanismos de reaccion quimica desarrollado por mlnpapez (Milan Papez y colaboradores). Predice un paso elemental de un mecanismo de reaccion y lo devuelve como una cadena corta de movimientos de pares de electrones, es decir, las flechas curvas que dibujaria un quimico. El checkpoint mini tiene 5,0 M de parametros y se distribuye bajo licencia MIT.

Su relevancia reside en que la conservacion de electrones de valencia, atomos pesados y protones, asi como la validez quimica de cada candidato, se garantizan por construccion y no se aprenden. Cada movimiento modifica tres entradas de la matriz de enlaces y electrones, con incrementos que se cancelan en electrones, y la cadena solo puede detenerse cuando todos los atomos se encuentran en una tabla enumerada de estados locales validos. Esto lo hace especialmente interesante para pipelines de quimica computacional que necesitan propuestas de mecanismos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arrow Flow Matching (v1), libreria `arrow-flow-matching` |
| Parametros totales | 5.0 M (4.997.064 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de quimica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

El modelo implementa Arrow Flow Matching, una formulacion que modela el paso elemental como una trayectoria de movimientos de pares de electrones sobre la matriz de enlaces y electrones de la molecula. Cada movimiento altera tres entradas de dicha matriz y sus incrementos se cancelan en electrones, de modo que la conservacion de electrones de valencia, atomos pesados y protones se cumple por construccion. Ademas, la trayectoria solo puede finalizar cuando todos los atomos ocupan estados locales presentes en una tabla enumerada de estados validos, lo que garantiza que todo candidato se pueda interpretar como una molecula. Ninguna de estas dos propiedades se aprende.

El entrenamiento se realizo durante 28 epocas sobre el conjunto de datos mecanisticos publicado con FlowER (Joung et al., *Nature* 645:115-123, 2025), que contiene 1.933.750 pasos de entrenamiento y 218.997 pasos de test. El modelo se construyo con `arrow-flow-matching` 1.0.0, PyTorch 2.10.0 y RDKit 2024.03.5; la tabla de validez viaja dentro de `model.safetensors`, de modo que la regla de parada no depende de la version de RDKit del usuario. La entrada es SMILES con atomos mapeados (numeros 1..N) e hidrogenos explicitos, y la salida son flechas numeradas en ese mismo mapeo.

## Capacidades

- Prediccion de un paso elemental de un mecanismo de reaccion a partir de un SMILES mapeado con hidrogenos explicitos.
- Generacion de flechas curvas (movimientos de pares de electrones) que acompanan a cada producto propuesto.
- Prediccion de productos rankeados (`predict_smiles`) y de productos con sus flechas (`predict_arrows`).
- Prediccion de trayectorias mecanisticas paso a paso (`predict_pathway`).
- Puntuacion de verosimilitud de un paso dado (`log_likelihood`).
- Decodificacion determinista por beam search (`decode="beam"`) o estocastica por muestreo (`decode="sample"`).
- Garantia por construccion de validez quimica y conservacion de electrones, atomos pesados y protones en todos los candidatos.
- Procesamiento por lotes: una llamada con 64 reactivos cuesta mucho menos que 64 llamadas individuales.
- Ejecucion en CPU; soporte de GPU mediante `model.to("cuda")`.
- Cobertura de moleculas formadas por los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`; elementos fuera de ese conjunto se rechazan en la fase de featurizacion.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes.

## Casos de uso

- Prediccion de mecanismos en sintesis organica: dado un SMILES con reactivos, sales y disolvente explicitos, el modelo propone el paso elemental y las flechas asociadas, que un quimico puede revisar antes de validar la ruta.
- Generacion de rutas mecanisticas completas: `predict_pathway` encadena pasos sucesivos, util para construir arboles de reaccion en herramientas de planificacion sintetica.
- Filtrado y priorizacion de candidatos: `log_likelihood` permite puntuar pasos ya propuestos por otros metodos y ordenarlos por verosimilitud bajo el modelo.
- Ensenanza y documentacion de mecanismos: `predict_arrows` devuelve las flechas numeradas con el mapeo de atomos, lo que facilita generar diagramas de flechas curvas para materiales didacticos.
- Analisis de reacciones con bases voluminosas: el modelo reproduce comportamientos conocidos como la eliminacion E2 concertada con terc-butoxido, util para comprobar coherencia mecanistica en estudios comparativos.
- Integracion en pipelines de quimica computacional: al cargar en CPU y admitir procesamiento por lotes, puede ejecutarse como paso de preprocesado en servidores sin GPU para cribar grandes conjuntos de reactivos.
- Exploracion de mecanismos en quimica organometalica: el entrenamiento cubre quimica organica y organometalica, por lo que sirve para proponer pasos en catalisis con metales de transicion dentro de los 64 elementos soportados.
- Validacion de mecanismos propuestos por otros modelos: la conservacion y validez garantizadas por construccion permiten usar el modelo como referencia para detectar propuestas fisicamente inconsistentes.

## Benchmarks y rendimiento

Resultados medidos sobre los 218.997 pasos de test del conjunto de FlowER:

| Protocolo | top-1 | top-5 | path@1 | validez | conservacion |
|---|---|---|---|---|---|
| Beam search, rankeado por probabilidad de trayectoria sumada | 0.8730 | 0.9915 | 0.9450 | 1.0000 | 1.0000 |
| Beam search, rankeado por la mejor trayectoria | 0.8710 | 0.9915 | 0.9420 | 1.0000 | 1.0000 |
| Muestreo, rankeado por frecuencia de producto alcanzado | 0.8717 | 0.9870 | 0.9457 | 1.0000 | 1.0000 |
| Muestreo, rankeado por la mejor trayectoria | 0.8709 | 0.9871 | 0.9420 | 1.0000 | 1.0000 |

`top-1` es la precision del paso, `path@1` es el roll-out recursivo sobre 3000 trayectorias de test, y `validez` y `conservacion` son la fraccion de candidatos que se interpretan como moleculas y que conservan electrones, atomos pesados y protones. El autor indica que los datos registran productos distintos para el mismo reactivo con suficiente frecuencia como para que ningun modelo determinista supere 0.8840 en k = 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,0 M de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo carga en CPU y puede moverse a GPU con `model.to("cuda")` para volumeres grandes de moleculas.
- Cabe en GPU consumer: si, dado el tamano de 5,0 M de parametros.
- Opciones de despliegue: paquete `arrow-flow-matching` instalado desde GitHub (`pip install git+https://github.com/mlnpapez/ArrowFlowMatching`), con carga mediante `load_afm("mlnpapez/afm-v1-mini")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor senala que conviene pasar listas completas en una sola llamada porque una llamada con 64 reactivos cuesta mucho menos que 64 llamadas individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afm-v1-nano | 1.3 M | no disponible | no disponible | MIT | Hugging Face (`mlnpapez/afm-v1-nano`) |
| afm-v1-micro | 2.9 M | no disponible | no disponible | MIT | Hugging Face (`mlnpapez/afm-v1-micro`) |
| afm-v1-mini | 5.0 M | no disponible | top-1 0.8730, top-5 0.9915, path@1 0.9450 | MIT | Hugging Face (`mlnpapez/afm-v1-mini`) |
| afm-v1-small | 11.1 M | no disponible | no disponible | MIT | Hugging Face (`mlnpapez/afm-v1-small`) |
| afm-v1-base | 19.7 M | no disponible | no disponible | MIT | Hugging Face (`mlnpapez/afm-v1-base`) |

No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena en un unico conjunto de datos mecanisticos de quimica organica y organometalica (FlowER), por lo que su cobertura se limita a ese dominio.
- Riesgo de alucinacion: el modelo propone un paso y sus flechas, pero que ese paso sea el que ocurriria en un matraz es una cuestion que debe verificar el quimico; el autor recomienda tratar la salida como una propuesta a revisar.
- Limitaciones de entrada: el modelo redistribuye electrones sobre los atomos que se le entregan y no puede anadir ni quitar atomos. Si falta una fuente de protones, un contraion o una molecula de disolvente que participa en el paso, el modelo no puede escribir el paso que los usa.
- Solo acepta moleculas formadas por los 64 elementos de `arrow_flow_matching.chem.ELEM_LIST`; cualquier elemento fuera de ese conjunto falla en la fase de featurizacion.
- La entrada debe ser SMILES con atomos mapeados (numeros 1..N) e hidrogenos explicitos; `remap_smiles` convierte cualquier SMILES a ese formato.
- Con `decode="sample"`, dos ejecuciones difieren salvo que se fije la semilla de torch; `decode="beam"` es determinista.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial.
- Caveat para produccion: el checkpoint se construyo con `arrow-flow-matching` 1.0.0, PyTorch 2.10.0 y RDKit 2024.03.5; la tabla de validez viaja dentro de `model.safetensors`, por lo que la regla de parada no depende de la version de RDKit del entorno.
- La arquitectura esta versionada (`v1`, registrada en `config.json`) y el paquete conserva todas las versiones publicadas para mantener la carga de checkpoints antiguos.
- No se dispone de datos sobre cuantizacion, contexto maximo ni idiomas, que no aplican o no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/mlnpapez/afm-v1-mini
- Codigo y resultados completos: https://github.com/mlnpapez/ArrowFlowMatching
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=4JKZDLeJC2
- Checkpoints de otras anchuras:
  - https://huggingface.co/mlnpapez/afm-v1-nano
  - https://huggingface.co/mlnpapez/afm-v1-micro
  - https://huggingface.co/mlnpapez/afm-v1-small
  - https://huggingface.co/mlnpapez/afm-v1-base
- Dataset de referencia: FlowER (Joung et al., *Nature* 645:115-123, 2025)
