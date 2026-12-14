# denBelka/ailfish-adam01-neural-schur

## Resumen

`NeuralSchurCascadeReceiver` es un modelo de aprendizaje de operadores desarrollado por el autor independiente denBelka dentro del proyecto AILFISH, concretamente en el benchmark relacional ADAM01 (familia 4: cascada de transmision causal de Schur en dos etapas con oclusion de modo debil y portadora al 20%). No es un modelo de lenguaje: es un transformer de operadores espectrales complejos, invariante a permutaciones de puertos, disenado como receptor entrenado para resolver un problema inverso de identificacion de sistemas sobre funciones de transferencia multipuerto.

El modelo tiene 3.327.371 parametros y combina paso de mensajes equivariante sobre un grafo de puertos con trayectorias de subespacios singulares unitarios con gauge fijado, sobre los que aplica un transformer relacional de 3 capas que opera sobre las etapas (stage_A, stage_B, stage_C) de la cascada. Se entrena de extremo a extremo con entropia cruzada sobre motivos de 3 y 4 puertos y se evalua zero-shot sobre motivos de 5 puertos no vistos.

Su relevancia actual es metodologica: demuestra generalizacion out-of-distribution en dimension (de p=3,4 a p=5) sin ajuste de polos codificado a mano, y supera a un solucionador SVD analitico en regimen de ruido alto. Es un artefacto de investigacion con licencia Apache 2.0, sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer relacional de operadores espectrales complejos, equivariante a permutaciones de puertos (S_p), con paso de mensajes sobre grafo de puertos y 3 capas relacionales sobre etapas de cascada |
| Parametros totales | 3.327.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre motivos de 3 a 5 puertos y 3 etapas de cascada, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria PyTorch; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura parte de la diferencia espectral ΔW(ω) = W(ω) − W(0) y aplica paso de mensajes equivariante sobre el grafo de puertos, garantizando invariancia estricta a permutaciones de la forma P W(ω) Pᵀ. Sobre esa representacion se extraen trayectorias de frecuencia de subespacios singulares unitarios con gauge fijado, tanto para el modo dominante (100%) como para el subdominante (20%), y un transformer relacional de 3 capas procesa la secuencia de etapas (stage_A, stage_B, stage_C). El modelo es de valores complejos y no incorpora ningun ajuste de polos codificado a mano: aprende el mapeo de extremo a extremo.

El entrenamiento se realizo con entropia cruzada sobre 307.200 cascadas de entrenamiento, con motivos de 3 y 4 puertos, en una Tesla T4 de Colab Pro con un tiempo de 35,5 segundos. El dataset canonico es `denBelka/ailfish-adam01-reef`. La evaluacion incluye pruebas de generalizacion de dimension (p=5 no visto), estres de ruido (σ = 0,030) y una ablacion causal de red-team que enmascara la etapa intermedia stage_B para verificar que no hay atajos. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion e identificacion de sistemas sobre funciones de transferencia multipuerto en el dominio de la frecuencia.
- Invariancia estricta a permutaciones de puertos (S_p), lo que permite procesar motivos con orden de puertos arbitrario.
- Generalizacion zero-shot a un numero de puertos no visto en entrenamiento (de p=3,4 a p=5).
- Representacion de modos dinamicos dominantes y subdominantes (100% y 20% de peso relativo).
- Robustez frente a ruido aditivo en la senal de entrada (evaluado hasta σ = 0,030).
- Razonamiento relacional multi-etapa sobre cascadas de tres etapas (stage_A, stage_B, stage_C).
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de proposito general.

## Casos de uso

- Identificacion de sistemas en ingenieria de control: dado un conjunto de funciones de transferencia medidas en varios puertos, el modelo infiere la estructura de la cascada subyacente sin ajuste manual de polos, adecuado por su invariancia a permutaciones.
- Caracterizacion de redes de microondas y filtros multipuerto: permite clasificar topologias a partir de parametros S ruidosos, con generalizacion a dispositivos con mas puertos de los vistos en entrenamiento.
- Diagnostico de fallos en redes de transmision: la ablacion causal sobre stage_B sugiere que el modelo puede localizar que etapa de una cascada es responsable de una respuesta anomalа.
- Analisis de redes de reef (dominio del dataset AILFISH): clasificacion de motivos en datos de arrecife con generalizacion a lotes no vistos (L46..L62), util en pipelines de monitorizacion biologica automatizada.
- Benchmarking de solvers analiticos: el modelo sirve como referencia para medir cuando un metodo numerico clasico (SVD) degrada frente a ruido alto; en σ = 0,030 lo supera en 9,35 puntos.
- Investigacion en aprendizaje de operadores equivariantes: util como caso de estudio reproducible de generalizacion OOD en dimension con arquitecturas de valores complejos.
- Prototipado de receptores para problemas inversos: su tamano reducido (3,3 M de parametros) permite iterar rapidamente en entornos con GPU modesta.

## Benchmarks y rendimiento

| Evaluacion | Puertos vistos en entrenamiento | Evaluacion | Precision |
|---|---|---|---|
| Held-out in-distribution | p ∈ {3, 4} | p ∈ {3, 4}, σ = 0,005 | 100,00% (1000/1000) |
| Generalizacion OOD de dimension | p ∈ {3, 4} | p = 5 no visto, σ = 0,010 | 99,20% |
| Estres de ruido alto OOD | p ∈ {3, 4} | p = 5 no visto, σ = 0,030 | 66,60% (solucionador SVD analitico: 57,25%) |
| Ablacion causal red-team (drop-B) | p ∈ {3, 4} | Enmascarar stage_B | 48,70% (suelo teorico de azar: 50%) |
| ReefLiveSeamNet OOD real | L1..L45 (423 polipos) | L46..L62 no visto (132 polipos) | 98,48% (+ 8/8 = 100% en lote L55) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (3,3 M de parametros); cabe holgadamente en cualquier GPU consumer con varios GB de VRAM, aunque no se publica una cifra exacta.
- GPU recomendadas: el autor reporta entrenamiento en una Tesla T4 de Colab Pro en 35,5 s; cualquier GPU con soporte PyTorch es suficiente para inferencia.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama baja y probablemente CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralSchurCascadeReceiver | 3,33 M | no aplica | 99,20% OOD p=5; 66,60% con σ = 0,030 | Apache 2.0 | Hugging Face |
| Solucionador SVD analitico (referencia del autor) | no aplica | no aplica | 57,25% con σ = 0,030 | no disponible | no disponible |
| Otros modelos de aprendizaje de operadores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion muy especializado: no es un modelo de lenguaje ni de proposito general; no sirve para generacion de texto, codigo ni dialogos.
- Cero descargas y cero likes en el momento de la consulta, lo que limita la validacion externa independiente.
- El rendimiento cae notablemente con ruido alto: 66,60% con σ = 0,030 frente al 99,20% con σ = 0,010.
- La ablacion drop-B da 48,70%, ligeramente por debajo del 50% teorico, lo que el autor interpreta como ausencia de atajos; conviene leerlo con cautela al no haber replicas independientes.
- No se documentan sesgos, pero al ser un modelo de dominio tecnico y biologico (arrecifes) podria heredar sesgos del dataset `ailfish-adam01-reef`.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de clasificacion erronea fuera de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni garantias del autor.
- No hay informacion sobre cuantizacion, formatos de pesos ni latencia, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset canonico: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Codigo y verificadores (GitHub): https://github.com/dennis972544999450-prog/ailfish-adam01
- Showcase del proyecto: https://ailfish.org/adam01/
