# helen9975/starvla_qwenpi_v3_telearms_v5_random_1500

## Resumen

starvla_qwenpi_v3_telearms_v5_random_1500 es un modelo de politica robotica (vision-language-action, VLA) desarrollado por el usuario helen9975 y construido sobre el backbone Qwen2.5-VL-3B-Instruct. Se trata de un fine-tune completo del modelo base, incluido el codificador visual, mediante el framework StarVLA con la cabeza de accion QwenPI_v3. El modelo resuelve el problema de generar acciones motoras de 14 dimensiones (articulaciones absolutas de dos brazos mas pinzas) a partir de observaciones visuales y de estado propioceptivo en un entorno simulado de manipulacion bimanual.

El entrenamiento se realizo sobre el dataset mliu48/telearms-yam-cube-v5-exp-random-1500, compuesto por 15.000 demostraciones simuladas del robot bimanual YAM (10 tareas x 1.500 episodios), con 14.340.545 fotogramas a 30 Hz capturados por tres camaras de 224x224 (frontal, muneca izquierda y muneca derecha). El checkpoint final corresponde al paso 320.000, equivalente a 15,36 millones de muestras vistas, con una perdida de accion (action_dit_loss) de 0,0041.

Su relevancia es doble: por un lado, forma parte de una comparativa controlada de cinco cabezas de accion StarVLA entrenadas con el mismo backbone y el mismo presupuesto de muestras (incluidas variantes pi0.5 y MolmoAct2), lo que permite aislar el efecto de la cabeza de accion; por otro, demuestra el uso de un VLM de 3B como base para control robotico de bajo nivel, un patron cada vez mas comun en investigacion de robotica con modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen2.5-VL-3B-Instruct) con cabeza de accion StarVLA QwenPI_v3 (action head tipo diffusion/DiT) |
| Parametros totales | 3B en el backbone mas la cabeza de accion (cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pytorch_model.pt (state dict de StarVLA), config.yaml / config.full.yaml |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un VLM transformer que procesa tres flujos de imagen de 224x224 (frontal y dos munecas) junto con un estado propioceptivo de 14 dimensiones. Sobre el backbone se anade la cabeza de accion QwenPI_v3 de StarVLA, que produce acciones articulares absolutas de 14 dimensiones (6 articulaciones por brazo mas pinza) en fragmentos de 30 pasos. Las acciones se normalizan con cuantil q99 y el repositorio incluye dataset_statistics.json con las estadisticas necesarias para desnormalizar las predicciones.

El entrenamiento consistio en un fine-tune completo (incluido el codificador visual) con 8 GPU H100, ZeRO-2, batch de 6 por GPU (48 global) y 320.000 pasos, lo que suma 15,36 millones de muestras. Se uso learning rate de 1e-5 para el VLM y 1e-4 para la cabeza de accion, con 1.000 pasos de warmup, decaimiento coseno hasta 5e-7 y AdamW con betas (0,9; 0,95). El dataset contiene 15.000 demostraciones simuladas a 30 Hz sin domain randomization. No se documentan fases de RLHF ni DPO, al tratarse de aprendizaje por imitacion robotico.

## Capacidades

- Generacion de acciones motoras bimanuales de 14 dimensiones en fragmentos de 30 pasos a partir de observaciones visuales multimodales.
- Percepcion visual con tres camaras simultaneas (frontal, muneca izquierda, muneca derecha) a 224x224.
- Integracion de estado propioceptivo de 14 dimensiones como entrada adicional.
- Control de robot bimanual simulado de tipo telearms_yam_sim.
- Aprendizaje por imitacion sobre 10 tareas de manipulacion (cubo) en simulacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (el modelo esta especializado en control robotico, no en texto general).

## Casos de uso

- Investigacion en manipulacion bimanual simulada: el modelo puede ejecutar politicas de agarre y colocacion de cubos en el simulador YAM, sirviendo como referencia para comparar cabezas de accion StarVLA bajo un presupuesto de entrenamiento identico.
- Benchmarking de cabezas de accion VLA: al compartir backbone y datos con las variantes pi0.5 y MolmoAct2, permite aislar el efecto de la arquitectura de la cabeza de accion en tareas de imitacion.
- Estudio de escalado de datos en robotica: con 15.000 demostraciones y 14,3 millones de fotogramas, es util para analizar como escala el rendimiento con el volumen de datos simulados.
- Prototipado de pipelines de evaluacion sim-to-real: aunque no se ha evaluado aun en simulacion, el checkpoint y sus estadisticas de normalizacion permiten montar un ciclo de evaluacion reproducible en el simulador.
- Base para fine-tuning en tareas especificas: al ser un fine-tune completo de Qwen2.5-VL-3B, puede reutilizarse como inicializacion para nuevas tareas de manipulacion con el mismo robot o similares.
- Docencia y divulgacion en robotica con modelos fundacionales: el repositorio incluye configuraciones resueltas (config.yaml, config.full.yaml) que facilitan reproducir el entrenamiento con StarVLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no ha sido evaluado en simulacion. El unico dato de rendimiento reportado es la perdida de entrenamiento (action_dit_loss) en el paso 320.000, con valor 0,0041.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; un backbone de 3B en precision completa (fp16/bf16) requiere aproximadamente 6-7 GB solo para pesos, mas el coste de la cabeza de accion y de las tres imagenes de entrada, por lo que se recomienda al menos 16 GB para margen operativo.
- GPU recomendadas: el entrenamiento se realizo en 8 x H100; para inferencia basta una GPU unica de gama alta (A100, H100, RTX 4090 o similar).
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) y posiblemente en RTX 3090 (24 GB) o GPUs de 16 GB, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: el repositorio entrega un state dict de PyTorch (pytorch_model.pt) para cargar con el codigo de StarVLA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de politica robotica y no un LLM de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starvla_qwenpi_v3_telearms_v5_random_1500 | 3B (backbone) + cabeza | no disponible | loss 0,0041 en step 320k; sin evaluacion en simulacion | no disponible | Hugging Face (26 descargas) |
| Variante StarVLA pi0.5 Random-1500 | mismo backbone | no disponible | no disponible | no disponible | no disponible |
| Variante StarVLA MolmoAct2 Random-1500 | mismo backbone | no disponible | no disponible | no disponible | no disponible |

Las tres variantes comparten backbone (Qwen2.5-VL-3B-Instruct) y presupuesto de 15,36 millones de muestras, segun la model card; no se proporcionan resultados comparativos de rendimiento entre ellas.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en simulacion, por lo que no existe evidencia publicada de su rendimiento real en tareas.
- Entrenado exclusivamente sobre datos simulados del robot bimanual YAM sin domain randomization, lo que limita su transferencia a entornos reales o a otros robots.
- Especializado en 10 tareas de manipulacion de cubos; su generalizacion a otras tareas no esta demostrada.
- No se especifica licencia, lo que impide confirmar si se permite uso comercial.
- No se documentan sesgos, riesgos de alucinacion en el sentido de texto general (no es un modelo conversacional) ni limitaciones de idioma.
- El repositorio ocupa 21,2 GB y entrega pesos en formato PyTorch propietario del framework StarVLA, lo que exige usar su codigo para la carga.
- Al ser un fine-tune completo del codificador visual, puede haber perdido parte de las capacidades generales del VLM base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/starvla_qwenpi_v3_telearms_v5_random_1500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-random-1500
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio StarVLA: https://github.com/starVLA/starVLA
