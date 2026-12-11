# DanielYoung0520/oridynamic_v0

## Resumen

OriDynamics es un modelo generativo de dinámica biomolecular desarrollado por LG FrontierAI (LG AI Research), orientado a la generación de ensembles conformacionales de proteínas y a la modelización de interacciones proteína-ligando. Se presenta como un "world model" para dinámica biomolecular: en lugar de predecir una única estructura estática, el modelo aprende a muestrear configuraciones tridimensionales plausibles que reflejan la flexibilidad intrínseca de las biomoléculas.

La distribución disponible bajo el identificador `DanielYoung0520/oridynamic_v0` es un espejo (mirror) del repositorio oficial `LG-FrontierAI/oridynamics`. Incluye dos checkpoints empaquetados: un autoencoder estructural (`ae.ckpt`) que codifica geometría 3D en un espacio latente, y un generador de ensembles (`oridynamics.ckpt`) que opera sobre dicho espacio. El repositorio ocupa 4,2 GB y está publicado bajo licencia Apache-2.0.

El modelo resulta relevante porque aborda un problema abierto en biología computacional: la predicción de estructura estática (tipo AlphaFold) no captura la plasticidad conformacional que determina función, unión de ligandos y estabilidad. OriDynamics se enmarca en la línea de modelos generativos de ensembles (junto a propuestas como BioEmu o distributional Graphormer), aunque la información pública disponible sobre su arquitectura interna y métricas es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (autoencoder estructural + generador de ensembles en espacio latente; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; opera sobre grafos/residuos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) |

## Arquitectura y entrenamiento

La model card describe dos componentes: un autoencoder estructural (`ae.ckpt`) y un generador de ensembles (`oridynamics.ckpt`). El autoencoder transforma coordenadas atómicas en una representación latente compacta, y el generador produce muestras de ensembles conformacionales en ese espacio latente. Se trata, por tanto, de un modelo generativo sobre geometría molecular, no de un transformer de lenguaje.

No se especifican en la información disponible el número de parámetros, la composición del dataset de entrenamiento, el número de estructuras utilizadas, ni si se emplearon técnicas de RLHF, DPO o entrenamiento por difusión/flujo. Tampoco se detalla la innovación técnica concreta más allá del planteamiento general de "world model" para dinámica biomolecular. El repositorio oficial (GitHub de LG-FrontierAI) es la fuente indicada para instalación y detalles adicionales.

## Capacidades

- Generación de ensembles conformacionales de proteínas: muestreo de múltiples conformaciones plausibles para una misma secuencia o estructura de partida.
- Modelización de interacciones proteína-ligando (tag `protein-ligand`).
- Codificación estructural en espacio latente mediante el autoencoder (`ae.ckpt`).
- Generación de estructuras 3D en formato de coordenadas atómicas (implícito en el pipeline de estructura proteica).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito.

## Casos de uso

- Predicción de ensembles conformacionales para docking: generar múltiples conformaciones de una proteína diana permite muestrear bolsillos de unión alternativos y mejorar el realismo del cribado virtual frente a usar una única estructura rígida.
- Estudio de plasticidad conformacional en enzimas: analizar la variabilidad de sitios activos para entender mecanismos catalíticos dependientes de flexibilidad.
- Modelización de unión proteína-ligando: evaluar cómo distintas conformaciones del receptor afectan a la complementariedad con ligandos candidatos en fases tempranas de descubrimiento.
- Análisis de estabilidad de mutantes: comparar la distribución de conformaciones generadas para variantes de una proteína e identificar mutaciones que alteran el paisaje conformacional.
- Generación de datos sintéticos para entrenamiento: producir ensembles etiquetados que alimenten modelos posteriores de scoring o de dinámica.
- Investigación en dinámica biomolecular: usar el modelo como aproximación generativa a simulaciones de dinámica molecular, reduciendo el coste computacional frente a MD explícita en exploraciones preliminares.
- Docencia y visualización estructural: generar ejemplos de flexibilidad proteica para materiales didácticos o análisis exploratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 4,2 GB en checkpoints, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead de activaciones y grafo de cómputo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del checkpoint, una GPU con 16-24 GB (RTX 4090, A5000, A100 40 GB) es un punto de partida razonable, aunque no confirmado.
- GPU de consumo: probablemente viable en GPUs consumer con 16 GB o más, sujeto a verificación empírica.
- Opciones de despliegue: el autor indica inferencia vía el repositorio GitHub de LG-FrontierAI (carga de checkpoints `.ckpt` en PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| OriDynamics | Generación de ensembles conformacionales + proteína-ligando | no disponible | Apache-2.0 | Hugging Face (checkpoints) |
| AlphaFold 3 | Predicción de estructura estática complejos biomoleculares | no disponible | Uso restringido (no comercial en código/parámetros) | Código abierto con restricciones |
| BioEmu (Microsoft) | Generación de ensembles conformacionales | no disponible | MIT (código) / pesos con términos | GitHub + Hugging Face |
| Distributional Graphormer | Predicción de distribuciones conformacionales | no disponible | no disponible | Publicación + código |

La comparación cuantitativa no es posible con la información disponible; los datos de parámetros y rendimiento de OriDynamics no están publicados en la model card.

## Limitaciones y advertencias

- Información técnica muy escasa: no se publican parámetros, dataset de entrenamiento, métricas ni detalles de arquitectura, lo que dificulta la evaluación rigurosa.
- El repositorio consultado es un espejo de terceros (`DanielYoung0520/oridynamic_v0`) con 0 descargas y 0 likes; se recomienda usar el repositorio oficial `LG-FrontierAI/oridynamics` para garantizar integridad de los pesos.
- Riesgo de alucinación estructural: como modelo generativo, puede producir conformaciones físicamente implausibles (clashes estéricos, geometrías no realistas) que requieren validación con herramientas de física o MD.
- Sesgos de dataset: al no documentarse la composición del entrenamiento, se desconoce la cobertura de familias proteicas, organismos o tipos de ligando; posible sesgo hacia proteínas sobrerrepresentadas en PDB.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan patentes ni términos adicionales en el NOTICE; conviene revisar el NOTICE del repositorio oficial antes de producción.
- No apto para tareas de lenguaje, código o agentes; su ámbito es exclusivamente estructural/biomolecular.
- Sin garantías de reproducibilidad: no se documentan semillas, versiones de dependencias ni protocolos de evaluación.

## Enlaces

- Hugging Face (espejo consultado): https://huggingface.co/DanielYoung0520/oridynamic_v0
- Repositorio oficial en Hugging Face: https://huggingface.co/LG-FrontierAI/oridynamics
- GitHub oficial: https://github.com/LG-FrontierAI/oridynamics
- Checkpoint autoencoder: https://huggingface.co/LG-FrontierAI/oridynamics/resolve/main/ae.ckpt
- Checkpoint generador: https://huggingface.co/LG-FrontierAI/oridynamics/resolve/main/oridynamics.ckpt
- Licencia: https://huggingface.co/LG-FrontierAI/oridynamics/blob/main/LICENSE
- NOTICE: https://huggingface.co/LG-FrontierAI/oridynamics/blob/main/NOTICE
