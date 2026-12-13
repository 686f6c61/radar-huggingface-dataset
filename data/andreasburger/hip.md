# andreasburger/hip

## Resumen

HIP (Hessian Interatomic Potentials) es un modelo de potencial interatomico para simulacion molecular desarrollado por Andreas Burger y colaboradores de la Universidad de Toronto, el Technical University of Denmark y otros centros. El modelo predice directamente las fuerzas y los hessianos (matrices de segundas derivadas de la energia) de sistemas atomicos sin necesidad de calcular derivadas de forma explicita, lo que elimina una de las principales limitaciones computacionales de los potenciales interatomicos basados en redes neuronales.

El modelo se describe en el articulo "Shoot from the HIP: Hessian Interatomic Potentials without derivatives" (arXiv:2509.21624, 2025). La innovacion principal es que el modelo aprende a predecir directamente el hessiano, en lugar de obtenerlo mediante diferenciacion automatica de las fuerzas, lo que permite obtener propiedades vibracionales y termodinamicas con un coste computacional mucho menor.

El repositorio de Hugging Face contiene varios checkpoints entrenados con distintas configuraciones (hip_v2, hip_v3, hip_mace, hesspred_v1), con un tamano total de 8.1 GB. La model card se centra en las instrucciones de inferencia y en los ajustes de grafo necesarios para obtener resultados correctos en moleculas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de potencial interatomico basada en grafos (GNN) con cabeza de prediccion de hessianos; no se detalla la arquitectura interna exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo atomistico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo cientifico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.ckpt` (PyTorch); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

HIP es un potencial interatomico basado en redes neuronales de grafos que opera sobre la estructura atomica de moleculas y materiales. La innovacion central es la prediccion directa del hessiano: en lugar de calcular las segundas derivadas de la energia mediante diferenciacion automatica (lo que requiere multiples pasadas hacia atras), el modelo aprende una cabeza especifica que predice el hessiano directamente. Esto reduce el coste computacional de obtener propiedades vibracionales y permite escalar a sistemas de mayor tamano.

Segun la model card, los checkpoints `hip_v2` y `hip_v3` fueron entrenados de extremo a extremo; `hip_v3` utilizo el optimizador Muon y fuerzas directas. El checkpoint `hesspred_v1` se obtuvo por ajuste fino a partir de HORM EquiformerV2 para predecir hessianos. El entrenamiento utilizo un grafo de backbone de 5 A y la cabeza de hessiano vio pares atomicos de hasta aproximadamente 5-12 A (distancia maxima en el conjunto de entrenamiento: 12.21 A). No se especifican en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Prediccion de energias, fuerzas y hessianos de sistemas atomicos (moleculas y materiales).
- Calculo de propiedades vibracionales (frecuencias, modos normales) a partir de los hessianos predichos.
- Simulacion de dinamica molecular con fuerzas predichas directamente.
- Prediccion de hessianos para moleculas de 30-100 atomos (con la configuracion de grafo adecuada).
- Soporte de distintos checkpoints con configuraciones de grafo especificas (5 A o 6 A de corte para el hessiano).
- No dispone de tool calling, agentes, capacidades multilingues ni modos de razonamiento, al ser un modelo cientifico especializado.

## Casos de uso

- Calculo de frecuencias vibracionales: el modelo predice el hessiano directamente, lo que permite obtener modos normales y frecuencias de moleculas sin coste de diferenciacion automatica, adecuado para cribado de compuestos.
- Dinamica molecular acelerada: las fuerzas predichas permiten integrar trayectorias sin usar potenciales de campo de fuerza clasicos, util en estudios de estabilidad conformacional.
- Cribado de materiales: prediccion de propiedades termodinamicas y elasticas de candidatos en pipelines de descubrimiento de materiales, gracias a la prediccion directa de derivadas segundas.
- Analisis de estabilidad de moleculas: el hessiano permite identificar modos de frecuencia imaginaria y evaluar si una estructura es un minimo local o un estado de transicion.
- Simulacion de moleculas de tamano medio (30-100 atomos): con la configuracion de grafo de 5-7 A y sin limite de vecinos, el modelo mantiene precision en moleculas mayores, segun la model card.
- Investigacion en potenciales interatomicos: sirve como referencia para comparar metodos que predicen derivadas directamente frente a los que usan diferenciacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparacion cualitativa: usar un grafo de hessiano totalmente conectado en inferencia empeora los hessianos de moleculas grandes en aproximadamente 40 veces (en moleculas de PubChem de 30-100 atomos) frente a usar un grafo de 5-7 A. Los resultados del estudio de ablacion estan en el repositorio de GitHub, rama `natcompsci-rebuttal`, carpeta `results_cutoff_ablation`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 8.1 GB, por lo que la inferencia requiere al menos esa cantidad en memoria o en disco.
- GPU recomendadas: no especificadas en la informacion disponible; al ser un modelo de grafos atomisticos, es probable que funcione en GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: el codigo de referencia esta en https://github.com/BurgerAndreas/hip; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIP | Potencial interatomico GNN con hessiano directo | no disponible | no aplica | no disponible | Hugging Face + GitHub |
| HORM EquiformerV2 | Potencial interatomico (base de hesspred_v1) | no disponible | no aplica | no disponible | no disponible en la informacion |
| MACE | Potencial interatomico GNN | no disponible | no aplica | no disponible | no disponible en la informacion |

No se dispone de datos cuantitativos de rendimiento para establecer una comparativa numerica con alternativas.

## Limitaciones y advertencias

- La configuracion de grafo en inferencia es critica: usar un grafo de hessiano totalmente conectado con los checkpoints `hip_v2`/`hip_v3` empeora los hessianos de moleculas grandes en aproximadamente 40 veces. Deben usarse `hip_v3-1.ckpt` o `hip_v2-1.ckpt`, o el codigo posterior al 2026-11-11 con `hessian_graph_cutoff`.
- El modelo fue entrenado con pares atomicos de hasta 12.21 A; no se garantiza precision fuera de ese rango.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- No se detallan sesgos, riesgo de alucinacion (no aplica en el sentido linguistico) ni limitaciones de idioma, al ser un modelo cientifico.
- El checkpoint `hip_mace` no esta publicado y se uso para un repositorio externo.
- La model card advierte que los ajustes ideales para modelos nuevos son backbone de 5 A, grafo de hessiano de 5 A sin limite de vecinos y envolvente de arista suave (`configs/train_envelope.yaml`).

## Enlaces

- Hugging Face: https://huggingface.co/andreasburger/hip
- Codigo: https://github.com/BurgerAndreas/hip
- Articulo: https://arxiv.org/abs/2509.21624
- Repositorio hip-mace: https://github.com/BurgerAndreas/hip-mace
- Resultados de ablacion: https://github.com/BurgerAndreas/hip/tree/natcompsci-rebuttal/results_cutoff_ablation
