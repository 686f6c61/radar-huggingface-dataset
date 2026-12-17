# Min275/mRNAgent

## Resumen

mRNAgent<sup>PT</sup> es un modelo de lenguaje de secuencias de ARN mensajero (ARNm) desarrollado por Min275 (HanLab-HIM) como backbone preentrenado del pipeline de diseno de CDS y UTR llamado mRNAgent. Resuelve un problema muy especifico: la generacion condicionada por proteina de secuencias codificantes (CDS) y regiones no traducidas (UTR) de ARNm, un paso clave en el diseno de terapias de ARN y vacunas de ARNm.

Arquitectonicamente es un transformer causal de 6 capas, tamano oculto 1.024, 16 cabezas de atencion, 8.192 posiciones maximas y un vocabulario de solo 127 tokens (centrado en nucleotidos, aminoacidos y etiquetas estructurales). El checkpoint tiene 75.802.751 parametros y se distribuye en formato SafeTensors con codigo personalizado (`trust_remote_code=True`).

Es relevante porque expone de forma abierta un checkpoint intermedio de un pipeline de diseno biologico generativo, pero conviene subrayar que no es un modelo de chat ni de proposito general: es un componente de investigacion que requiere las etapas de generacion restringida y reinforcement learning del repositorio mRNAgent para producir ARNm funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal personalizado (`mrna_lm`) con cabeza de LM causal |
| Parametros totales | 75.802.751 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones maximas |
| Tipos de cuantizacion | No disponible (solo pesos SafeTensors en el repositorio) |
| Idiomas soportados | No aplica / no disponible (modelo de secuencias biologicas, vocabulario de 127 tokens) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors |
| Capas transformer | 6 |
| Tamano oculto | 1.024 |
| Cabezas de atencion | 16 |
| Vocabulario | 127 tokens |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 6 capas con dimension oculta de 1.024 y 16 cabezas de atencion, con una ventana maxima de 8.192 posiciones. El vocabulario es muy reducido (127 tokens): incluye nucleotidos, aminoacidos con prefijo `A_`, etiquetas de estructura como `<species>`, `<protein>`, `<generate_CDS>` y separadores `|`. La entrada se construye como una secuencia estructurada que indica especie, proteina objetivo y tarea de generacion.

El checkpoint se empaqueto para carga con AutoClass de Transformers anadiendo `auto_map` y cambiando la etiqueta de configuracion a `mrna_lm`; los pesos SafeTensors y el tokenizer se copiaron sin cambios desde el checkpoint original `ckpt/mRNA_LM`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en este checkpoint concreto. La model card indica explicitamente que se trata de un checkpoint de preentrenamiento y que el pipeline completo aplica etapas adicionales de generacion restringida y reinforcement learning (PPO) para CDS y UTR.

## Capacidades

- Generacion de texto sobre alfabeto biologico: predice el siguiente token en secuencias de ARNm, incluyendo nucleotidos y aminoacidos.
- Generacion condicionada por proteina: la secuencia de entrada incluye la proteina objetivo (tokens `A_<aa>`) y la especie, y el modelo genera tokens asociados a la tarea indicada (`<generate_CDS>`).
- Modelado de secuencias de ARNm con contexto de hasta 8.192 posiciones, adecuado para secuencias largas.
- Soporte de generacion autoregresiva estandar de Transformers (`model.generate`).
- No incluye tool calling, function calling ni capacidades de agentes.
- No incluye vision, audio ni modo de razonamiento explicito.
- No es un modelo multilingue en el sentido habitual: su "lenguaje" es el alfabeto de nucleotidos y aminoacidos.
- La model card advierte que la generacion sin restricciones no garantiza que los tokens generados codifiquen la proteina suministrada; para eso se necesita el pipeline mRNAgent con sus restricciones.

## Casos de uso

- Diseno de CDS condicionado por proteina: el modelo recibe la secuencia de aminoacidos de una proteina de interes y la especie, y genera candidatos de secuencia codificante; se usa como backbone dentro del pipeline mRNAgent para producir CDS que codifiquen la proteina objetivo tras aplicar las restricciones de generacion.
- Optimizacion de regiones UTR: combinado con la politica RL de UTR del mismo repositorio, sirve para proponer y refinar secuencias UTR que modulen la traduccion y la estabilidad del ARNm.
- Investigacion en modelos de lenguaje biologicos: al ser un checkpoint preentrenado abierto de 75,8 M de parametros, es util como punto de partida para fine-tuning en tareas de modelado de secuencias de ARN (clasificacion, prediccion de expresion, scoring de variantes).
- Generacion de candidatos para cribado experimental: el pipeline puede generar multiples CDS para una misma proteina y priorizarlos antes de sintesis y validacion en laboratorio, reduciendo el numero de construcciones a ensayar.
- Evaluacion de fidelidad proteica: el modelo permite estudiar hasta que punto un LM de secuencias respeta la restriccion de proteina sin optimizacion adicional, como linea base en experimentos de comparacion.
- Prototipado de pipelines de diseno de ARNm: con 0,3 GB de repositorio y 75,8 M de parametros, se puede cargar en una GPU consumer para desarrollar y depurar el flujo de tokenizacion, generacion y evaluacion antes de escalar a modelos o etapas mayores.
- Docencia y formacion: ejemplo practico de transformer causal con vocabulario reducido y codigo personalizado en Transformers para explicar modelado de secuencias biologicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 75,8 M de parametros, en FP32 ocupa aproximadamente 0,3 GB de pesos; en FP16/BF16 unos 0,15 GB. La VRAM real dependera de la longitud de la secuencia de entrada (hasta 8.192 posiciones) y de las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con soporte de PyTorch.
- Opciones de despliegue: carga mediante `transformers==4.56.1` con `trust_remote_code=True` y PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al usar codigo personalizado y un vocabulario no estandar, estas herramientas no son directamente aplicables sin adaptacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, la inferencia en GPU consumer deberia ser de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, existen modelos de lenguaje de secuencias biologicas como DNABERT, Nucleotide Transformer o Evo, pero no se han incluido sus parametros, contextos ni resultados en esta ficha, por lo que no se ofrece una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mRNAgent<sup>PT</sup> | 75,8 M | 8.192 | No disponible | Hugging Face (Min275/mRNAgent) |
| Alternativas (DNABERT, Nucleotide Transformer, Evo) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion: no es un modelo listo para produccion ni para generar ARNm funcional por si solo; requiere las etapas de generacion restringida y RL del repositorio mRNAgent.
- Fidelidad proteica no garantizada: la model card advierte que la generacion sin restricciones no asegura que la secuencia generada codifique la proteina suministrada.
- No incluye la politica PPO de CDS, la politica PPO de UTR, el modelo de recompensa de UTR ni funciones de sintesis como cap o cola poly(A).
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de cualquier uso comercial.
- Requiere `trust_remote_code=True`: se ejecuta codigo personalizado del repositorio, por lo que conviene revisar `modeling_mrna_lm.py` antes de habilitarlo.
- Vocabulario muy reducido (127 tokens) y dependencia de etiquetas estructurales: cualquier uso fuera del formato esperado (especie, proteina, tarea) puede producir resultados sin sentido.
- Sin datos de sesgos, alucinacion o evaluacion experimental publicados en la informacion disponible; la calidad de generacion, expresion y estabilidad del ARN dependen de validacion experimental posterior.
- El modelo no es multilingue ni de proposito general: no debe evaluarse con benchmarks de texto natural.

## Enlaces

- Hugging Face: https://huggingface.co/Min275/mRNAgent
- Coleccion de la familia de modelos: https://huggingface.co/collections/Min275/mrnagent-model-family-6b1fa8c33b1621cfd5e50391
- Actor RL de CDS GFP: https://huggingface.co/Min275/mRNAgent-GFP-CDS-RL
- Politica RL de UTR GFP: https://huggingface.co/Min275/mRNAgent-GFP-UTR-RL
- Repositorio de codigo y flujo completo: https://github.com/HanLab-HIM/mRNAgent
- Repositorio alternativo mencionado en la model card: https://github.com/zhimingzhang275/mRNAgent
