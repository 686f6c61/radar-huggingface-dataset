# mertefesensoy/SolGraph-38M-V2

## Resumen

SolGraph 38M V2 es un modelo de aprendizaje automático sobre grafos moleculares, desarrollado por mertefesensoy, que predice la solubilidad acuosa de compuestos químicos a partir de su representación SMILES. La salida es logS, el logaritmo en base 10 de la solubilidad en mol/L, de modo que una unidad de diferencia equivale a un factor diez en concentración. El modelo se enmarca en la categoría de graph transformers aplicados a química computacional y resuelve una tarea de regresión molecular concreta: estimar una propiedad fisicoquímica sin necesidad de ensayos experimentales.

La versión V2 introduce un esquema multi-tarea con cinco cabezas de salida que comparten un único codificador entrenado sobre un millón de grafos moleculares. La cabeza por defecto predice logS según AqSolDB; las cuatro cabezas auxiliares se alimentan de fuentes adicionales. Según el autor, las fuentes auxiliares mejoraron el MAE de validación pero no aportaron una ganancia clara en el conjunto de test, por lo que V2 debe entenderse como una exploración de aprendizaje multi-tarea más que como una mejora de precisión frente a versiones anteriores.

El modelo tiene 37.997.494 parámetros entrenables y un peso de 152,0 MB en safetensors, lo que lo sitúa en el rango compacto y permite inferencia en CPU. Se distribuye con licencia MIT y está pensado para investigación comparativa y docencia, no para decisiones farmacológicas, toxicológicas o de dosificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer con 12 bloques de atención y codificador compartido multi-cabeza |
| Parametros totales | 37.997.494 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada limitada a 1-128 átomos por molécula |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precisión original; no se documentan variantes GGUF u otras) |
| Idiomas soportados | zxx (sin contenido lingüístico; entrada SMILES) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de PyTorch) |

## Arquitectura y entrenamiento

SolGraph 38M V2 es un graph transformer: la molécula se representa como grafo (átomos como nodos, enlaces como aristas) y se procesa mediante 12 bloques transformer con atención sobre el grafo. El codificador es compartido y alimenta cinco cabezas de salida, una por tarea. La cabeza principal predice logS sobre AqSolDB; las cuatro auxiliares se entrenan con fuentes adicionales. El autor indica que el codificador se entrenó sobre un millón de grafos moleculares, con un componente de aprendizaje autosupervisado según las etiquetas del repositorio.

Los datos declarados incluyen AqSolDB (maomlab/AqSolDB), MOSES (katielink/moses) y openadmet/openadmet-expansionrx-challenge-train-data. La evaluación se realizó con una partición por scaffolds (split_seed 442, 505 grupos de scaffolds, 1.452 moléculas de test), lo que evita fuga de información entre estructuras emparentadas. No se documentan en la información disponible detalles sobre número exacto de tokens, composición porcentual del dataset ni uso de RLHF o DPO, que no aplican a una tarea de regresión. La innovación destacable es el esquema multi-tarea con validación cruzada por scaffolds.

## Capacidades

- Predicción de solubilidad acuosa (logS) a partir de una cadena SMILES válida de una sola estructura.
- Procesamiento de moléculas de 1 a 128 átomos; no admite comodines.
- Regresión multi-tarea: cinco cabezas de salida, con la cabeza AqSolDB como predeterminada.
- Inferencia en CPU y en GPU CUDA; el ejemplo de la model card funciona sin GPU ni token de Hugging Face.
- Integración con RDKit para la construcción de grafos a partir de SMILES.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto: la etiqueta de idioma es zxx.
- No procesa visión, audio ni modalidades distintas del grafo molecular.
- Descarta la estereoquímica y no acepta pH, temperatura ni forma sólida como entradas.

## Casos de uso

- Filtrado temprano en descubrimiento de fármacos: estimar logS de una biblioteca de candidatos antes de sintetizarlos, priorizando compuestos con solubilidad plausible y reduciendo el coste experimental.
- Enseñanza de química computacional: usar el modelo como ejemplo práctico de graph transformer y de partición por scaffolds, con el notebook de inicio rápido y el vídeo de demostración.
- Comparación de representaciones moleculares: evaluar cómo distintas codificaciones SMILES o estrategias de grafo afectan a la predicción, aprovechando que el modelo es compacto y ejecutable en CPU.
- Investigación en aprendizaje multi-tarea: estudiar el efecto de cabezas auxiliares sobre el MAE de validación frente al de test, dado que el autor documenta una mejora en validación sin ganancia clara en test.
- Prototipado de pipelines de quimioinformática: integrar `predict.py` y `graphs.py` en flujos que ya usan RDKit para generar grafos y consumir predicciones en formato JSON.
- Docencia y talleres: ejecutar inferencia en portátiles sin GPU gracias a los 38M de parámetros y al peso de 152 MB, con ejemplos verificables como etanol (0,6281 logS) y ácido acético (1,0228 logS).
- Validación de metodología de partición: reproducir la partición por scaffolds (505 grupos, 1.452 moléculas) para comparar modelos de solubilidad en condiciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de AqSolDB con partición por scaffolds (1.452 moléculas, 505 grupos, split_seed 442). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| MAE (logS) | 0,813448 |
| RMSE (logS) | 1,10984 |
| R² | 0,811863 |

Comparativa de releases del propio autor sobre el mismo conjunto de test:

| Modelo | Caracteristica | MAE | RMSE | R² |
|---|---|---:|---:|---:|
| SolGraph 6.4M | Modelo compacto para CPU | 0,8039 | 1,0923 | 0,8178 |
| SolGraph 38M V1 | Menor RMSE de test | 0,8079 | 1,0728 | 0,8242 |
| SolGraph 38M V2 | Cinco cabezas y validación cruzada por scaffolds | 0,8134 | 1,1098 | 0,8119 |

El autor señala que los intervalos bootstrap pareados por scaffold al 95 % para las tres diferencias de MAE incluyen cero, por lo que las diferencias no establecen un ganador consistente. En el análisis de errores absolutos, 633 predicciones quedaron dentro de 0,5 logS y 111 fallaron por más de ese margen.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión original; el peso del checkpoint es de 152 MB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor menciona A-100 en el contexto de evaluación, pero no es necesaria para inferencia.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 1-2 GB de memoria; también funciona en CPU.
- Despliegue: PyTorch 2.9.1 con RDKit 2025.3.6, numpy 2.2.6 y safetensors 0.8.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor indica que el ejemplo en CPU produce una predicción por molécula y que el vídeo acelera los pasos de optimizador y ralentiza una pasada forward por los 12 bloques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MAE test (logS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolGraph 38M V2 | 37,997,494 | 1-128 átomos | 0,8134 | MIT | Hugging Face |
| SolGraph 38M V1 | no disponible en la información | 1-128 átomos (presumible) | 0,8079 | MIT | Hugging Face |
| SolGraph 6.4M | no disponible en la información | 1-128 átomos (presumible) | 0,8039 | MIT | Hugging Face |

No se dispone en la información proporcionada de comparaciones con modelos externos de predicción de solubilidad (por ejemplo, modelos basados en fingerprints o en transformers químicos de otros autores), por lo que esa comparación se considera no disponible.

## Limitaciones y advertencias

- El modelo no establece absorción, toxicidad, seguridad ni dosificación; el autor lo restringe explícitamente a comparaciones de investigación y docencia.
- Descarta la estereoquímica y no acepta pH, temperatura ni forma sólida, factores que afectan a la solubilidad real.
- Entrada limitada a SMILES válidos de una sola estructura con 1-128 átomos; no admite comodines.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas fuera del dominio de entrenamiento; el análisis de errores muestra 111 predicciones con error superior a 0,5 logS en el conjunto de test.
- Las diferencias frente a V1 y al modelo de 6,4M no son estadísticamente concluyentes según los intervalos bootstrap del autor.
- Sesgos conocidos: no documentados en la información disponible; la partición por scaffolds mitiga parte del sesgo de generalización, pero no se detallan sesgos por clase química.
- Licencia MIT permite uso comercial, pero la ausencia de validación independiente y las advertencias del autor desaconsejan su uso en producción regulada sin evaluación adicional.
- No hay soporte de tool calling, agentes ni multimodalidad, lo que limita su integración en pipelines conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-38M-V2
- Notebook de inicio rápido: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/blob/main/quickstart.ipynb
- Vídeo de demostración (88 s): https://huggingface.co/mertefesensoy/SolGraph-38M-V2/resolve/main/SolGraph-38M-V2.mp4
- Colección de releases SolGraph: https://huggingface.co/collections/mertefesensoy/solgraph-aqueous-solubility-from-smiles-6b1dc1d80a6b14db7fdc00b1
- Pesos: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/resolve/main/model.safetensors?download=true
- Evaluación JSON: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/blob/main/evaluation.json
- Instrucciones de entrenamiento: RUN.md (en el repositorio del modelo)
- Arquitectura (config.json): en el repositorio del modelo
- SolGraph 38M V1: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB
- SolGraph 6.4M: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB
- Colaborador: https://huggingface.co/Atilla-V-A
- Dataset AqSolDB: https://huggingface.co/datasets/maomlab/AqSolDB
- Dataset MOSES: https://huggingface.co/datasets/katielink/moses
- Dataset OpenADMET ExpansionRx: https://huggingface.co/datasets/openadmet/openadmet-expansionrx-challenge-train-data
