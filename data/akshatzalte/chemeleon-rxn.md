# akshatzalte/chemeleon-rxn

## Resumen

CheMeleon-Rxn es un codificador D-MPNN de Chemprop preentrenado sobre grafos condensados de reacción (Condensed-Graph-of-Reaction, CGR) para la predicción de propiedades de reacciones químicas. Lo desarrolla Akshat S. Zalte (MIT) como recodificación independiente de la receta del artículo "Descriptor-Based Pre-Training Improves Reaction Property Prediction" (ChemRxiv, 2026), y se distribuye bajo licencia MIT.

El modelo transforma un SMILES de reacción con mapeo atómico en un embedding de reacción de 2048 dimensiones que después se afina (fine-tuning) sobre datos propios de propiedades de reacción: alturas de barrera, energías de reacción, rendimientos o constantes de velocidad. Con 8,9 M de parámetros y una arquitectura de message passing de profundidad 6, está pensado para escenarios de pocos datos (low-data regimes), donde el preentrenamiento autosupervisado sobre descriptores de Mordred aporta una ventaja estadísticamente comparable a la reportada en el artículo original.

Su relevancia radica en que traslada el paradigma de los "foundation models" de moléculas a reacciones químicas, con un checkpoint ligero (8,9 M de parámetros) que cabe en cualquier GPU y que se integra directamente en el ecosistema Chemprop 2.3.1. El corpus de preentrenamiento procede en su mayor parte de la base comercial Pistachio (NextMove Software) y, por tanto, no es redistribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chemprop 2.3.1 `BondMessagePassing` (D-MPNN) con agregación por media, profundidad 6, LeakyReLU |
| Parametros totales | 8,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch, `chemeleon_rxn_mp.pt`) |
| Idiomas soportados | no disponible (entrada: SMILES de reacción con mapeo atómico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`chemeleon_rxn_mp.pt`, mismo formato que `chemeleon_mp.pt` de CheMeleon) |

## Arquitectura y entrenamiento

La arquitectura es un D-MPNN (Directed Message Passing Neural Network) de Chemprop 2.3.1 con `BondMessagePassing`, tamaño oculto de 2048, 6 capas de paso de mensajes y activación LeakyReLU. La entrada es un SMILES de reacción con mapeo atómico, featurizado con `CondensedGraphOfReactionFeaturizer` en modo `REAC_DIFF` y con hidrógenos explícitos (`keep_h=True`). El resultado es un embedding de reacción de 2048 dimensiones que se conecta a una cabeza de regresión durante el fine-tuning.

El preentrenamiento es autosupervisado: regresión sobre descriptores de Mordred de la reacción en la forma `[Σ reactivos ‖ (Σ productos − Σ reactivos)]`, con el 70 % de los objetivos enmascarados aleatoriamente en cada paso. El corpus contiene aproximadamente 2 M de reacciones con mapeo atómico, procedentes en su mayoría de Pistachio (base comercial de NextMove Software) y del resto de conjuntos públicos de reacciones. El checkpoint distribuido aquí es un reentrenamiento independiente realizado en MIT bajo su propia licencia de Pistachio, con rendimiento aguas abajo estadísticamente comparable al del artículo.

## Capacidades

- Codificación de reacciones químicas: convierte un SMILES de reacción con mapeo atómico en un embedding de 2048 dimensiones.
- Predicción de propiedades de reacción tras fine-tuning: alturas de barrera, energías de reacción, rendimientos, constantes de velocidad y otras propiedades escalares.
- Aprendizaje en régimen de pocos datos: el preentrenamiento sobre descriptores reduce la dependencia de grandes conjuntos etiquetados.
- Integración nativa con Chemprop 2.3.1 (`ReactionDatapoint`, `ReactionDataset`, `MPNN`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-turno, ni capacidades multilingües.
- No incluye modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Predicción de alturas de barrera en catálisis: se afina el encoder con un conjunto propio de energías de activación calculadas por DFT y se usa para priorizar candidatos antes de cálculos costosos.
- Estimación de energías de reacción para cribado de vías sintéticas: el embedding de 2048 dimensiones permite entrenar cabezas de regresión con cientos de reacciones etiquetadas.
- Predicción de rendimientos en química de flujo: útil para optimización de condiciones con datos experimentales escasos, aprovechando el preentrenamiento sobre ~2 M de reacciones.
- Modelado de constantes de velocidad en cinética química: regresión sobre datos experimentales o calculados para alimentar modelos cinéticos detallados.
- Priorización en descubrimiento de reacciones: ordenar grandes librerías de reacciones propuestas por probabilidad de ser favorables antes de validación experimental.
- Investigación metodológica en ML para química: punto de partida reproducible (licencia MIT, código público) para estudiar transferencia desde descriptores clásicos a propiedades de reacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el rendimiento aguas abajo de este checkpoint es estadísticamente comparable al reportado en el artículo de ChemRxiv, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 8,9 M de parámetros y el checkpoint en punto flotante ocupa del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere GPU de gama alta.
- Cabe holgadamente en GPU de consumo y también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch y Chemprop 2.3.1 (`torch.load` del checkpoint y `nn.BondMessagePassing`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CheMeleon-Rxn | 8,9 M | SMILES de reacción con mapeo atómico (CGR, `REAC_DIFF`) | no aplica | MIT | Hugging Face, código en GitHub |
| CheMeleon (moléculas) | no disponible | SMILES de molécula | no aplica | no disponible | Hugging Face |
| Chemprop D-MPNN desde cero | variable | SMILES de reacción o molécula | no aplica | MIT (Chemprop) | PyPI / GitHub |

CheMeleon-Rxn se distingue de CheMeleon por operar sobre reacciones (grafos condensados de reacción) en lugar de moléculas individuales, y de un Chemprop entrenado desde cero por incorporar preentrenamiento autosupervisado sobre ~2 M de reacciones, lo que mejora el rendimiento en regímenes de pocos datos según el artículo asociado.

## Limitaciones y advertencias

- Las reacciones deben estar con mapeadas atómicamente; sin mapeo atómico el modelo no es aplicable.
- La featurización debe coincidir exactamente con la del preentrenamiento: modo `REAC_DIFF` y `keep_h=True`.
- El fine-tuning debe hacerse con tasa de aprendizaje plana de 1e-4 (`init_lr = max_lr = final_lr = 1e-4`); el schedule Noam por defecto de Chemprop puede destruir los pesos preentrenados.
- Los datos de preentrenamiento provienen en su mayoría de Pistachio (base comercial) y no se redistribuyen; esto puede afectar a la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación en el sentido de extrapolación fuera de la distribución química del corpus de preentrenamiento: predicciones poco fiables para clases de reacción poco representadas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT del checkpoint no exime de las restricciones de la licencia de Pistachio sobre los datos de entrenamiento originales.
- El modelo no es un modelo de lenguaje: no debe usarse para generación de texto, agentes ni tareas fuera de la predicción de propiedades de reacción.

## Enlaces

- Hugging Face: https://huggingface.co/akshatzalte/chemeleon-rxn
- Código: https://github.com/MSDLLCpapers/chemeleon-rxn
- Artículo (ChemRxiv): https://chemrxiv.org/doi/full/10.26434/chemrxiv.15008692/v1
- Zenodo: https://doi.org/10.5281/zenodo.23923145
- Artículo de CheMeleon (J. Chem. Inf. Model.): https://doi.org/10.1021/acs.jcim.6c01546
