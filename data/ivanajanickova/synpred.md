# ivanajanickova/synpred

## Resumen

SYNPRED es un modelo de aprendizaje multimodal basado en un VAE (autoencoder variacional) diseñado para predicción clínica, concretamente para predecir respuesta patológica completa (pCR) en cáncer de mama a partir de imágenes DCE-MRI y datos de expresión génica. Lo desarrolla ivanajanickova y se publica bajo licencia MIT. No es un modelo de lenguaje: es un modelo de investigación clínica con pesos entrenados sobre las cohortes BreastDCEDL e I-SPY2.

La innovación principal es la partición del espacio latente de cada modalidad en tres componentes: latentes compartidos relevantes para la tarea (fusion), latentes específicos de modalidad relevantes para la tarea (uni) e latentes específicos de instancia (inst). Con la configuración del paper (z_dim=256, z_cls_dim=16), esos componentes son 16 + 16 + 224 dimensiones. Para la predicción, las posteriores relevantes para la tarea se combinan mediante producto de expertos, de forma que un mismo clasificador funciona con entrada solo de imagen, solo de RNA o multimodal.

El repositorio (2,3 GB) contiene código de entrenamiento, evaluación y fine-tuning, checkpoints preentrenados para cinco semillas (rep_0 a rep_4) y un notebook de demostración. El modelo es relevante para investigadores que trabajan en fusión multimodal con datos clínicos heterogéneos y con cohorts de tamaño limitado, donde el manejo explícito de modalidades ausentes es un requisito práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE multimodal con espacio latente particionado (fusion / uni / inst) y producto de expertos para predicción |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: model_best_auc.pt, model.pt) |
| Dimension latente total (z_dim) | 256 |
| Dimension latente de clase (z_cls_dim) | 16 (16 fusion + 16 uni + 224 inst) |
| Entradas | DCE-MRI (proyecciones MIP T0 early y late, 256x256, escala [0,1]) y expresión génica RNA (GEO GSE194040, 990 genes) |
| Salida | Probabilidad de pCR (clasificación binaria) |
| Cohorte | BreastDCEDL / I-SPY2 (I-SPY1 y Duke para la rama de imagen) |

## Arquitectura y entrenamiento

SYNPRED es un VAE multimodal en el que cada modalidad dispone de un encoder que devuelve `(mu, logvar)` y un decoder que reconstruye a partir de un tensor latente. El espacio latente se divide en tres bloques: latentes compartidos relevantes para la tarea (fusion), que se combinan entre modalidades mediante una mezcla de expertos; latentes específicos de modalidad relevantes para la tarea (uni); e latentes específicos de instancia (inst). La predicción se realiza combinando las posteriores relevantes para la tarea con un producto de expertos, lo que permite reutilizar el mismo clasificador con imagen sola, RNA solo o ambas modalidades.

El preentrenamiento se ejecuta durante 300 épocas por semilla y la selección de checkpoint se hace por AUROC de validación de una sonda lineal multimodal, seguida de una evaluación congelada sobre el test. Después se hace fine-tuning con cabezas MLP para predicción multimodal, solo imagen y solo RNA. El RNA se carga desde el fichero de expresión génica de GEO GSE194040, se transpone una vez, se imputan valores ausentes por media y se aplica log1p y z-scoring. Los pacientes sin RNA (I-SPY1 y Duke) se marcan con `rna_missing=True` y se usan solo en la rama de imagen. El repositorio incluye además una interfaz genérica (`generic/`) para entrenar con cualquier encoder/decoder de PyTorch que siga el contrato `(mu, logvar)`.

## Capacidades

- Predicción binaria de respuesta patológica completa (pCR) en cáncer de mama a partir de imagen DCE-MRI y/o expresión génica.
- Fusión multimodal con manejo explícito de modalidades ausentes: el mismo clasificador opera con imagen sola, RNA solo o ambas.
- Extracción de representaciones latentes desentangled (compartidas, específicas de modalidad y específicas de instancia) útiles para análisis y ablaciones.
- Reconstrucción de entradas a través del decoder del VAE.
- Evaluación congelada mediante sonda lineal sobre el espacio latente.
- Fine-tuning de cabezas MLP específicas por configuración de modalidad.
- Interfaz genérica para adaptar la arquitectura a otros encoders/decoders de PyTorch y otras tareas de clasificación.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de pCR en ensayos clínicos: dado un paciente con DCE-MRI y perfil de expresión génica, el modelo estima la probabilidad de respuesta patológica completa antes del tratamiento, lo que puede apoyar la estratificación de cohortes en estudios de neoadyuvancia.
- Investigación en fusión multimodal con cohorts pequeñas: el diseño de latentes compartidos y específicos permite estudiar cuánta información aporta cada modalidad y qué parte de la señal es común, mediante las ablaciones de `model.latents` (style_cls, mm_cls, style_mm, none).
- Análisis de pacientes con modalidad incompleta: en cohortes donde el RNA no está disponible (I-SPY1, Duke), la rama de imagen con `rna_missing=True` permite obtener predicciones sin descartar pacientes.
- Reproducción de resultados académicos: los scripts `pretrain.py`, `evaluate.py`, `finetune.py` y `summarize.py` permiten reproducir la Tabla 1 del paper con cinco semillas y obtener intervalos de confianza bootstrap sobre AUROC.
- Desarrollo de pipelines de investigación clínica: el notebook `demo_breastdcedl.ipynb` sirve como plantilla para inspeccionar dataloaders, reconstrucciones, curvas ROC y predicciones sobre imágenes de test.
- Adaptación a otras tareas de clasificación clínica: la interfaz `generic/` permite reutilizar el esquema de latentes particionados con otros encoders (por ejemplo, MLP sobre variables tabulares) y otras etiquetas binarias.
- Evaluación comparativa de checkpoints: la selección por AUROC de validación y la evaluación congelada facilitan comparar el checkpoint de mejor AUROC frente al de última época con un protocolo fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la Tabla 1 (AUROC medio de test con intervalo de confianza bootstrap al 95 % sobre cinco semillas) y la Tabla 2 (ablaciones de latentes), pero no incluye los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo opera sobre proyecciones 2D de 256x256 y vectores de expresión de 990 genes, por lo que la huella es muy inferior a la de un modelo de lenguaje; el tamaño del repo (2,3 GB) incluye checkpoints de cinco semillas, no un único modelo.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño de las entradas, una GPU consumer con suficiente memoria para PyTorch debería bastar; el autor no publica requisitos mínimos.
- Cabe en GPU consumer: previsiblemente sí, aunque no hay confirmación explícita en la documentación.
- Opciones de despliegue: scripts de PyTorch del propio repositorio (`pretrain.py`, `evaluate.py`, `finetune.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor incluye un modo de comprobación rápida del entorno con `--epochs 2 --device cpu`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VAE multimodal para predicción clínica con DCE-MRI y expresión génica) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación clínica: no está validado para uso diagnóstico ni para toma de decisiones clínicas; requiere validación externa antes de cualquier aplicación real.
- Los datos de pacientes no se redistribuyen; es necesario obtenerlos bajo los términos de uso aplicables (BreastDCEDL / I-SPY2, GEO GSE194040), lo que condiciona la reproducibilidad.
- Dependencia de la correspondencia de identificadores de paciente: si los IDs de RNA no coinciden con los de imagen, el número de pacientes con RNA por split puede ser 0 y el entrenamiento multimodal queda inválido; el propio autor advierte de este fallo silencioso.
- El RNA se imputa por media y se normaliza con log1p y z-scoring, lo que introduce supuestos sobre la distribución de los datos y puede sesgar la rama génica en cohortes con valores ausentes.
- Cohorte limitada y heterogénea (I-SPY2 con RNA; I-SPY1 y Duke solo imagen), lo que restringe la generalización a otras poblaciones y protocolos de adquisición.
- Riesgo de sobreajuste en cohorts pequeñas: el autor usa cinco semillas e intervalos bootstrap precisamente por la variabilidad entre ejecuciones.
- No es un modelo generativo de texto: no dispone de capacidades de razonamiento lingüístico, tool calling ni agentes, y no debe evaluarse con benchmarks de lenguaje.
- Licencia MIT para el código y los pesos, sin restricciones comerciales explícitas en la documentación, pero el uso sobre datos clínicos queda sujeto a la normativa aplicable de protección de datos y a los términos de las cohorts originales.

## Enlaces

- Hugging Face: https://huggingface.co/ivanajanickova/synpred
- Repositorio de código y checkpoints: incluido en el propio repo de Hugging Face (carpetas `scripts/`, `configs/`, `splits/`, `generic/`, `examples/`, `pretrained_checkpoints/`, notebook `demo_breastdcedl.ipynb`)
- Dataset de expresión génica: GEO GSE194040 (https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040)
- Cohorte BreastDCEDL / I-SPY2: no disponible en la información proporcionada (el autor remite a los términos de uso de los datos originales)
