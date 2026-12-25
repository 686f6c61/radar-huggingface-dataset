# enscanipek/ANKA-Bilge-9B-Collapse-M1

## Resumen

ANKA-Bilge-9B-Collapse-M1 es un adaptador LoRA de investigación publicado por el usuario enscanipek sobre el modelo base Bilge-9B (sucesor en la cadena de checkpoints identificada como enscanipek/ANKA-Bilge-9B-M0). No es un modelo desplegable para producción: es el brazo de control de un estudio experimental sobre colapso de modelo en entrenamiento recursivo, en el que cada generación de estudiantes se entrena únicamente con las continuaciones sintéticas generadas por la generación anterior.

El adaptador entrena con entropía cruzada sobre 8.192 continuaciones sintéticas en turco derivadas de Wiki-40B, partiendo de prefijos humanos de 48 tokens. El resultado medido es un deterioro de la perplejidad de validación sobre texto humano de 18,90 (referencia M0) a 27,48 (Collapse M1), frente a 23,20 del brazo Guard M1, que añade una penalización KL hacia el profesor fijo M0.

Es relevante ahora porque documenta de forma cuantitativa cómo la deriva acumulativa degrada el modelado de lenguaje en solo una generación y ofrece artefactos reproducibles (configuración LoRA, hashes y script de carga) para estudiar mitigaciones del colapso. Solo admite continuación de texto en turco; el propio autor advierte de que no es un modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3 (Bilge-9B), 36 capas |
| Parametros totales | 47.185.920 parametros de adaptador LoRA (ranks 16, alpha 32, dropout 0) sobre el modelo base Bilge-9B |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento usó prefijos de 48 tokens y objetivos de hasta 128 tokens |
| Tipos de cuantizacion | no disponible (adaptador en FP32; base en FP16) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (licencia "other", con enlace a LICENSE y a los términos oficiales del base Bilge-9B) |
| Formato de pesos | safetensors (adapter_model.safetensors, 180,06 MiB, 504 tensores en FP32) más adapter_config.json y export.json con hashes; repo de 0,4 GB |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32, sin dropout, sobre las proyecciones q, k, v, o, gate, up y down de las 36 capas del transformer Qwen3 subyacente. El orden de carga es estricto: primero se fusiona Reference M0 sobre el base Bilge-9B fijado en FP16 y después se adjunta únicamente este estudiante desde `student/`; la configuración del estudiante deja intencionadamente sin fijar el base crudo. Cargarlo sobre Bilge sin adaptar o apilar estudiantes previos invalida el experimento.

El entrenamiento usa 8.192 continuaciones sintéticas con prefijos humanos de 48 tokens y objetivos de hasta 128 tokens (1.048.576 tokens puntuados, ninguno puntuado por el profesor). La función objetivo es entropía cruzada con tasa de aprendizaje 1 × 10⁻⁴, optimizador AdamW con weight decay 0,01, recorte de gradiente 1,0, 512 actualizaciones, batch 16 y microbatch 2, semilla 2204, en precisión FP16 para el base y FP32 para el LoRA, sobre dos GPU Tesla T4. El muestreo de las continuaciones usó temperatura 0,8, top-p 0,9 y sin penalización de repetición. Los datos humanos proceden de Turkish Wiki-40B. El bucle de entrenamiento R1 empleó el paquete anka-guard 0.1.1 para enrutado de objetivos, entropía cruzada, KL forward muestreada y el objetivo combinado. La revisión R1 reconstruyó el panel turco y reentrenó M0 y los seis estudiantes tras detectar un error de decodificación de texto en la ejecución anterior.

## Capacidades

- Continuación de texto en turco: el modelo genera continuaciones a partir de prefijos, entrenado específicamente para esa tarea.
- Modelado de lenguaje causal (causal-lm) con salida de logits y cálculo de entropía cruzada por token.
- Uso como artefacto de investigación: permite medir perplejidad y NLL sobre paneles de validación en turco y comparar la deriva frente a los brazos Guard y Collapse de generaciones M1-M3.
- Reproducibilidad experimental: incluye configuración LoRA, hashes de ficheros y script de carga (load_anka.py).
- Generación controlada durante el entrenamiento con muestreo a temperatura 0,8 y top-p 0,9.
- No dispone de modo chat, tool calling, capacidades de agente, visión, audio ni razonamiento multi-paso; el autor lo declara explícitamente como no apto para conversación.

## Casos de uso

- Estudio académico del colapso de modelo: usar este checkpoint como brazo de control (entropía cruzada sin KL) frente a Guard M1 para reproducir la subida de perplejidad de 18,90 a 27,48 sobre texto humano turco.
- Evaluación de mitigaciones recursivas: comparar las curvas de perplejidad M1, M2 y M3 de ambos brazos (27,48 → 68,36 → 206,56 en Collapse frente a 23,20 → 27,73 → 28,92 en Guard) para cuantificar el efecto de la penalización KL.
- Réplica de experimentos de entrenamiento recursivo: reejecutar el pipeline con anka-guard 0.1.1 sobre Turkish Wiki-40B y verificar hashes y configuración de LoRA publicados.
- Análisis de deriva en modelado de lenguaje turco: medir NLL medio por documento (3,3133 en Collapse M1 frente a 2,9393 en M0) y estudiar qué tipos de texto sufren mayor degradación.
- Docencia y formación en IA: ilustrar con cifras concretas cómo un ajuste fino sobre datos sintéticos sin anclaje al profesor degrada el modelo en una sola generación.
- Validación de infraestructura de adaptadores PEFT: probar el flujo de fusión de M0 con el base Bilge-9B y la carga de adaptadores LoRA en safetensors FP32 en entornos con GPU modesta (el entrenamiento cupo en dos Tesla T4).
- Auditoría de artefactos de investigación: usar export.json y el historial de revisiones para verificar la integridad de la corrección R1 antes de reutilizar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son de perplejidad y NLL sobre un panel de validación turco de 1.024 documentos (175 tokens objetivo por documento):

| Checkpoint | NLL medio | Perplejidad | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 desde Collapse M1 |
| Guard M2 | 3,3224 | 27,73 | D2 desde Guard M1 |
| Collapse M3 | 5,3306 | 206,56 | D3 desde Collapse M2 |
| Guard M3 | 3,3645 | 28,92 | D3 desde Guard M2 |

En M3, la perplejidad de Guard fue un 86,00 % inferior a la de Collapse (intervalo de confianza pareado del 95 %: 85,55 % a 86,43 %). La comparación preespecificada fue la diferencia media pareada de pérdida por documento, Guard menos Collapse: −1,96605 nats por token objetivo (IC 95 %: −1,99725 a −1,93422). Las perplejidades brutas entre familias de modelos no son directamente comparables. Los paneles de generación y preferencia solo cubren M0, Guard M3 y Collapse M3.

## Requisitos de hardware

- El adaptador pesa 180,06 MiB en FP32; el requisito dominante es la memoria del modelo base Bilge-9B en FP16 (aproximadamente 18 GB de pesos), por lo que se necesita una GPU con al menos 24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el base en FP16; el entrenamiento original se realizó con dos Tesla T4.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con el base en FP16; en tarjetas de 16 GB sería necesario cuantizar el base, opción no documentada en la información disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la librería peft de Hugging Face, fusionando primero M0 sobre el base Bilge-9B en FP16; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no está disponible.
- Latencia y throughput: no disponibles. El entrenamiento se ejecutó en dos Tesla T4 con batch 16 y microbatch 2, sin métricas de inferencia publicadas.
- El acceso al base oficial Bilge-9B requiere aceptar sus términos (modelo con gated access) y un token de lectura; el entorno original usó PyTorch 2.11.0 con CUDA 13.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Bilge-9B-Collapse-M1 | 47.185.920 (LoRA) sobre Bilge-9B | no disponible | PPL 27,48 en panel turco (M0: 18,90) | bilge-community-1.0 | Hugging Face, requiere base con acceso restringido |
| ANKA-Bilge-9B-Guard-M1 | 47.185.920 (LoRA) sobre Bilge-9B | no disponible | PPL 23,20 en el mismo panel | bilge-community-1.0 | Hugging Face |
| ANKA-Bilge-9B-M0 (referencia) | adaptador de referencia sobre Bilge-9B | no disponible | PPL 18,90 en el mismo panel | bilge-community-1.0 | Hugging Face |
| Bilge-9B (base) | no disponible en la información proporcionada | no disponible | no disponible | términos oficiales BILGEM-AI | Hugging Face con acceso restringido |

La comparación con modelos externos de tamaño o tarea equivalentes no está disponible en la información proporcionada; las perplejidades entre familias de modelos no son directamente comparables según el propio autor.

## Limitaciones y advertencias

- El propio autor indica que no es un modelo de chat: solo admite continuación de texto en turco.
- Deterioro medido: la perplejidad de validación sube de 18,90 a 27,48 en una sola generación y empeora hasta 206,56 en M3 en el brazo Collapse; el NLL medio por documento pasa de 2,9393 a 3,3133 en M1.
- Riesgo elevado de alucinación y de degeneración textual al ser entrenado exclusivamente sobre continuaciones sintéticas propias del arm anterior.
- El orden de carga es crítico: el adaptador debe aplicarse sobre M0 fusionado en el base Bilge-9B en FP16; cargarlo sobre Bilge sin adaptar o apilar estudiantes previos altera el experimento.
- Restricciones de licencia: licencia bilge-community-1.0 con enlace a LICENSE y a los términos oficiales del base Bilge-9B; el uso comercial no está garantizado por la información disponible y el acceso al base está restringido (gated).
- Los artefactos R1 sustituyen a una ejecución anterior afectada por un error de decodificación de texto; mezclar revisiones antiguas con R1 invalida los resultados.
- Las evaluaciones se restringieron a 1.024 documentos y los paneles de generación y preferencia solo cubren M0, Guard M3 y Collapse M3, no los checkpoints intermedios.
- Los parámetros del modelo base Bilge-9B (contexto nativo, cuantizaciones, datos de entrenamiento) no están detallados en la ficha y dependen de su model card oficial.
- En la comparativa Guard frente a Collapse, la tasa de aprendizaje más baja forma parte de Guard, por lo que el experimento no aísla la contribución de la KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1
- Modelo base (adaptador de referencia M0): https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Brazo Guard M1: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1
- Brazo Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Brazo Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Modelo base oficial Bilge-9B: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Colección ANKA Guard (mitigación de colapso): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Space de investigación (Research Atlas): https://huggingface.co/spaces/enscanipek/anka-guard
- Código en GitHub: https://github.com/enscanipek/anka-guard
- Paquete PyPI anka-guard 0.1.1: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Historial de revisiones: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1/commits/main
- Conjunto de datos Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
