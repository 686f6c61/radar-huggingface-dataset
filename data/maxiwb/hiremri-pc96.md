# MaxiWb/HiReMRI-PC96

## Resumen

HiReMRI-PC96 es un conjunto de pesos neuronales para compresión de resonancia magnética cerebral 3D con cuatro contrastes co-registrados (t1n, t1c, t2w, t2f), desarrollado por MaxiWb a partir del proyecto HiReMRI (Hierarchical Residual MRI Compression). El sistema combina un modelo hiperprior 3D que reconstruye un volumen base con dos transformadas residuales que corrigen el error a escalas progresivamente más finas (rejillas latentes de cuarto y medio de resolución).

El repositorio publica únicamente los pesos evaluados (11.442.228 parámetros aprendidos más 206.855 elementos en 12 buffers persistentes, 11.649.083 valores almacenados en total) y los buffers de entropía base en un único archivo Safetensors. No es un modelo de lenguaje ni un pipeline de Hugging Face ejecutable: es un componente de un códec de imagen médica cuyo flujo completo de codificación y decodificación requiere código y artefactos externos (perfiles de cuantización residual, tablas de probabilidad, búsqueda de símbolos, workers productor/receptor, etc.).

Su relevancia radica en que documenta un resultado medido de compresión con pérdida sobre 189 exploraciones de 170 pacientes del dataset BraTS 2023: 0,2083 bits por escalar original, 40,03 dB de Full PSNR y 0,9896 de Full SSIM en la configuración central. Es un caso de estudio útil para investigadores en compresión de imagen médica y modelos generativos 3D, no para despliegue clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo hiperprior 3D con transformadas residuales jerárquicas (parent, side4, side2, head) |
| Parametros totales | 11.442.228 parámetros aprendidos (11.649.083 valores almacenados, incluyendo 206.855 en 12 buffers) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre volúmenes 3D) |
| Tipos de cuantizacion | Cuantización dura en el modelo base y latentes continuos en las transformadas residuales (según el ejemplo); no se documentan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible (no aplica; entrada de imagen médica) |
| Licencia | Pesos sin licencia de reutilización separada, cedidos para investigación no comercial; el software fuente es Apache 2.0; los datos BraTS son CC BY-NC 4.0 |
| Formato de pesos | Safetensors (archivo único `model.safetensors`) con `config.json` de mapeo de prefijos |

Desglose de parámetros por módulo:

| Prefijo | Rol | Parámetros |
|---|---|---:|
| `parent.` | Análisis conjunto, hiperprior, modelos de entropía y síntesis | 11.243.652 |
| `side4.` | Primera corrección sobre rejilla latente a cuarto de resolución | 43.328 |
| `side2.` | Segunda corrección sobre rejilla latente a media resolución | 29.376 |
| `head.` | Predicción de probabilidad condicional para el segundo residual | 125.872 |

## Arquitectura y entrenamiento

La arquitectura es un códec de compresión neuronal de imagen 3D basado en hiperprior. Un módulo `parent` realiza el análisis conjunto de los cuatro contrastes, modela el hiperprior y las distribuciones de entropía, y sintetiza un volumen base. Sobre ese volumen actúan dos transformadas residuales: `side4` corrige a resolución de cuarto sobre una rejilla latente de 8³ con 16 canales, y `side2` corrige a media resolución sobre una rejilla de 16³ con 16 canales. Un módulo `head` predice la probabilidad condicional del segundo residual a partir de un contexto de 113 canales en la primera pasada de codificación. Las entradas del ejemplo tienen forma `1 × 4 × 32 × 32 × 32` (batch, canal, profundidad, altura, anchura).

El entrenamiento utilizó la release de entrenamiento de glioma adulto de BraTS 2023. La variante PC96 empareja el codificador del segundo residual en el update 96 con la transformada de síntesis original; la configuración central emplea un factor de paso final de 1.0 y comparte pesos entre las cuatro tasas medidas. No se documentan el número de tokens ni la composición detallada del dataset, ni si hubo RLHF/DPO (no aplica a este tipo de modelo). El autor advierte que algunos componentes heredados tienen registros de exposición de entrenamiento incompletos, por lo que no puede certificarse la independencia de la cohorte.

## Capacidades

- Compresión con pérdida de volúmenes de resonancia magnética cerebral 3D con cuatro contrastes co-registrados en el orden t1n, t1c, t2w, t2f.
- Reconstrucción de un volumen base mediante modelo hiperprior 3D con cuantización dura.
- Corrección jerárquica del error mediante dos transformadas residuales a escalas de cuarto y medio de resolución.
- Predicción de probabilidad condicional para el segundo residual mediante un módulo `head` con contexto de 113 canales.
- Ejecución en CPU con PyTorch 2.9.1+cpu, torchvision 0.24.1+cpu, NumPy 1.26.4, compressai 1.2.8 y safetensors 0.8.0.
- Carga estricta de los cuatro módulos con verificación de digest de pesos, eliminación de prefijos, restauración de la tabla de escalas y dimensionado de los buffers de entropía.
- Modo `--residual-only` para ejecutar solo las dos transformadas residuales con PyTorch, NumPy y Safetensors.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en compresión de imagen médica: el modelo sirve como referencia reproducible para comparar tasas de bits y métricas de reconstrucción (bits por escalar, Full PSNR, Full SSIM) frente a otros códecs neuronales sobre BraTS 2023.
- Prototipado de códecs jerárquicos: los cuatro módulos permiten estudiar el efecto de las transformadas residuales a distintas resoluciones latentes sin necesidad de datos reales, usando tensores sintéticos como en el ejemplo.
- Evaluación de modelos de entropía: el módulo `head` con contexto de 113 canales permite experimentar con predicción de probabilidad condicional en la primera pasada de codificación.
- Docencia y formación en compresión neuronal: el ejemplo en CPU, sin dependencia de GPU ni de datos clínicos, facilita explicar hiperpriors, cuantización y residuales en un entorno controlado.
- Base para pipelines de almacenamiento de estudios de neuroimagen: en un entorno de investigación no comercial, los pesos podrían integrarse en un flujo de compresión de estudios multicontraste, siempre que se implementen los artefactos externos de codificación.
- Validación de reproducibilidad: el repositorio incluye `SHA256SUMS` y un procedimiento de instalación fijado a una revisión concreta del código fuente, útil para auditorías de resultados publicados.
- Estudio de transferencia a otros contrastes o modalidades: al estar los módulos separados por prefijo, es posible analizar qué componente concentra la capacidad (el `parent` con 11,24 M de parámetros frente a los 43,3 K y 29,4 K de los residuales).

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 189 exploraciones de 170 pacientes (configuración central, factor de paso final 1.0):

| Metrica | Valor |
|---|---:|
| Bits por escalar original | 0,2083 |
| Full PSNR | 40,03 dB |
| Full SSIM | 0,9896 |

No se han publicado resultados comparativos frente a otros códecs en la información disponible. El autor advierte que estas son mediciones históricas del sistema completo y que el ejemplo de componentes no puede reproducirlas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,44 M de parámetros en fp32 el modelo ocupa aproximadamente 46 MB en memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo oficial está pensado para CPU (ruedas `torch==2.9.1+cpu` y `torchvision==0.24.1+cpu`).
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se documentan requisitos de VRAM para volúmenes completos.
- Opciones de despliegue: carga directa con PyTorch y Safetensors mediante `load_components(checkout)` del `example.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Entorno probado: Linux x86-64 con glibc 2.34 o superior, Python 3.12 con `venv` y pip, Git, curl y `sha256sum`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los códecs neuronales de imagen médica con hiperprior (familia compressai y derivados) son la categoría natural de comparación, pero no se incluyen métricas de terceros en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiReMRI-PC96 | 11,44 M aprendidos | No aplica (volumen 3D) | 0,2083 bpp-escalar, 40,03 dB PSNR, 0,9896 SSIM | Pesos para investigación no comercial; software Apache 2.0 | Hugging Face + GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El método es con pérdida; no se ha evaluado la seguridad diagnóstica ni la equivalencia clínica.
- Los pesos se ceden para investigación no comercial y no se concede una licencia de reutilización separada; el software fuente es Apache 2.0 y los datos BraTS están sujetos a CC BY-NC 4.0.
- El repositorio no incluye exploraciones, máscaras, flujos de examen ni registros de pacientes.
- La codificación completa y la decodificación independiente requieren artefactos y código externos: perfiles de cuantización residual, asignaciones y tablas de probabilidad, búsqueda de símbolos del codificador y selección de bitstream, helpers de codificación nativa y máscaras de soporte, workers productor y receptor, paquete receptor compartido, constructor de contexto causal, registros de admisión de entrada y runtime numérico fijado.
- Algunos componentes heredados tienen registros de exposición de entrenamiento incompletos, por lo que no puede certificarse la independencia de la cohorte de evaluación.
- El ejemplo incluido no produce ningún archivo comprimido ni requiere datos de RM; solo imprime formas y valores absolutos medios.
- El pipeline de Hugging Face no está disponible y la model card marca `inference: false`.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el modelo no genera texto.
- El tamaño del repo figura como 0.0 GB en los metadatos del Hub, aunque el archivo Safetensors contiene 11.649.083 valores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MaxiWb/HiReMRI-PC96
- Pesos: https://huggingface.co/MaxiWb/HiReMRI-PC96/blob/main/model.safetensors
- Configuración: https://huggingface.co/MaxiWb/HiReMRI-PC96/blob/main/config.json
- Ejemplo en CPU: https://huggingface.co/MaxiWb/HiReMRI-PC96/blob/main/example.py
- Código fuente (revisión fijada): https://github.com/AliSajedifar/HiReMRI/tree/eb0e7b81d76447ee6d66a9a1725c8d5052e78413
- Documentación de método: https://github.com/AliSajedifar/HiReMRI/blob/eb0e7b81d76447ee6d66a9a1725c8d5052e78413/docs/METHOD.md
- Benchmarks: https://github.com/AliSajedifar/HiReMRI/blob/eb0e7b81d76447ee6d66a9a1725c8d5052e78413/docs/BENCHMARKS.md
- Licencia del software: https://github.com/AliSajedifar/HiReMRI/blob/eb0e7b81d76447ee6d66a9a1725c8d5052e78413/LICENSE
- Release v0.1.0: https://github.com/AliSajedifar/HiReMRI/releases/tag/v0.1.0
- BraTS 2023 (Synapse): https://www.synapse.org/Synapse:syn51514132.1
- Términos de acceso BraTS: https://www.synapse.org/Synapse:syn51156910/wiki/627000
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- BraTS 2023 Cluster of Challenges (Zenodo): https://zenodo.org/records/7837974
- MedPerf (2023): https://doi.org/10.1038/s42256-023-00652-2
