# euto-pia/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un modelo de politica entrenado con Unity ML-Agents 0.30.0 sobre el entorno de investigacion SoccerTwos (un escenario de futbol 2 contra 2). Se ha entrenado con el algoritmo MA-POCA (Multi-Agent POsthumous Credit Assignment) en modo self-play, utilizando la configuracion poca/SoccerTwos.yaml durante 5.000.000 de pasos. Segun la model card, el proceso parte de un ELO inicial de 1200 y alcanza aproximadamente 1590 al final.

Es relevante en el contexto de entrenamiento de agentes cooperativos y competitivos con aprendizaje por refuerzo multiagente: MA-POCA esta disenado para asignar credito entre agentes que actuan en equipo y desaparecen o se recompensan conjuntamente. El artefacto publicado es un fichero ONNX (SoccerTwos.onnx) pensado para ser ejecutado por entornos Unity/ML-Agents, no como un modelo de lenguaje o vision generalista.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y ocupa 0,0 GB, lo que sugiere un artefacto pequeno de politica de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para RL multiagente (Unity ML-Agents, algoritmo MA-POCA); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un agente RL) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero SoccerTwos.onnx) |

## Arquitectura y entrenamiento

El modelo es una politica neuronal entrenada con Unity ML-Agents 0.30.0 sobre el entorno SoccerTwos. El entrenamiento emplea MA-POCA en self-play, con la configuracion poca/SoccerTwos.yaml y un presupuesto de 5.000.000 de pasos. El algoritmo MA-POCA esta orientado a entornos multiagente donde varios agentes comparten recompensa y actuan de forma cooperativa; en SoccerTwos cada equipo coordina dos agentes para marcar goles.

La model card reporta un ELO de partida de 1200 y un ELO final aproximado de 1590, lo que indica una mejora sustancial respecto al agente inicial. No se detallan en la informacion disponible la naturaleza exacta de la red (MLP, recurrente, atencion), el tamano de las capas, la composicion de observaciones, ni si hubo etapas adicionales de ajuste.

## Capacidades

- Control de politicas para el entorno SoccerTwos (partidas 2 contra 2) bajo ML-Agents.
- Coordinacion cooperativa entre dos agentes por equipo mediante MA-POCA.
- Inferencia en formato ONNX, ejecutable por Unity Barracuda/Sentis o runtimes ONNX.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision.
- Sin soporte de tool calling ni de agentes conversacionales.
- Sin capacidades multilingues.

## Casos de uso

- Investigacion en RL multiagente cooperativo: usar el modelo como politica de referencia o baseline en SoccerTwos para comparar nuevos algoritmos contra un ELO aproximado de 1590.
- Estudio del algoritmo MA-POCA: reproducir o inspeccionar la configuracion poca/SoccerTwos.yaml para entender como se asigna credito entre dos agentes cooperantes.
- Evaluacion de self-play: emplear el ONNX como oponente fijo en partidas contra politicas nuevas para medir progreso por ELO.
- Demos interactivas en Unity: integrar SoccerTwos.onnx en un proyecto de Unity ML-Agents para ejecutar agentes entrenados en tiempo real.
- Analisis de transferencia de politicas: exportar a ONNX e importar en otros runtimes (ONNX Runtime, Barracuda) para medir latencia y comportamiento en inferencia.
- Docencia en cursos de RL: servir como ejemplo minimo y reproducible de un entrenamiento MA-POCA con presupuesto de 5M de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo reportado por la model card es el ELO del proceso de entrenamiento: 1200 inicial, aproximadamente 1590 final, tras 5.000.000 de pasos.

## Requisitos de hardware

- Tamanio de VRAM estimado: no disponible; el repositorio ocupa 0,0 GB, por lo que la politica es muy pequena y deberia ejecutarse en CPU o cualquier GPU consumer.
- GPU recomendadas: no especificadas; por tamanio, cualquier GPU con soporte ONNX (o incluso CPU) es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna y en CPU, aunque el dato no esta publicado.
- Opciones de despliegue: Unity ML-Agents (Barracuda/Sentis), ONNX Runtime; vLLM, llama.cpp, Ollama y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dominio | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos | RL multiagente (SoccerTwos 2v2) | no disponible | no aplica | no disponible | Hugging Face (euto-pia/poca-SoccerTwos) |
| Politicas ML-Agents SoccerTwos por defecto (Unity) | RL multiagente (SoccerTwos) | no disponible | no aplica | licencia Unity ML-Agents (no verificada en esta ficha) | Repositorio ML-Agents |
| Otros modelos POCA de euto-pia | no disponible | no disponible | no aplica | no disponible | no disponibles |

No se han identificado en la informacion disponible modelos directamente comparables con metricas publicadas; la comparativa queda limitada a la existencia de otras politicas de SoccerTwos en el ecosistema ML-Agents.

## Limitaciones y advertencias

- El modelo solo es utilizable en el entorno SoccerTwos de Unity ML-Agents; no es un modelo generalista.
- No se especifica la licencia, por lo que no puede asumirse permisividad para uso comercial.
- Tampoco se indican los terminos de la configuracion poca/SoccerTwos.yaml ni la procedencia de los datos de entrenamiento (solo self-play).
- El ELO reportado (aproximadamente 1590) se mide frente a la propia poblacion de entrenamiento; no hay garantias de rendimiento frente a agentes externos.
- Riesgo de sobreajuste al entorno concreto (5M de pasos, un solo escenario) y ausencia de validacion en variantes del juego.
- No se declara si el ONNX incluye normalizacion de observaciones o si depende de la configuracion original de ML-Agents para inferir.

## Enlaces

- Hugging Face: https://huggingface.co/euto-pia/poca-SoccerTwos
- Repositorio Unity ML-Agents: no se proporciona enlace en la informacion disponible
- Configuracion poca/SoccerTwos.yaml: no se proporciona enlace
- Paper de MA-POCA y SoccerTwos: no se proporciona enlace en la informacion disponible
