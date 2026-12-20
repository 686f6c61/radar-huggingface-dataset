# Ilikemechuri/Crowd-v1.7-12M-Experiments

## Resumen

Crowd-v1.7-12M-Experiments es un repositorio experimental publicado por el usuario Ilikemechuri en Hugging Face que agrupa once ejecuciones de entrenamiento de modelos de lenguaje de escala reducida (aproximadamente 12 millones de parametros, segun el nombre del repositorio) entrenados sobre 10 millones de tokens del dataset FineWeb-Edu. El objetivo del repositorio no es distribuir un modelo listo para produccion, sino documentar y comparar arquitecturas y configuraciones de entrenamiento alternativas al transformer clasico: Gated DeltaNet (GDN), BAS-64 (PyTorch y Triton), RWKV-7 y variantes con distintas funciones de activacion (SwiGLU, ReLU², ReLU²+ReLU³) y optimizadores (AdamW, Muon).

Cada carpeta bajo `runs/` contiene pesos del modelo, codigo de modelo personalizado, tokenizador, metricas por paso, un resumen y resultados de validacion cuando estan disponibles. El repositorio incluye un archivo `experiments.csv` que indexa los resultados, un PDF que resume las ejecuciones, la comparacion de schedules de aprendizaje y las limitaciones de medicion, y graficas en `charts/`.

Su relevancia es metodologica: sirve como banco de pruebas reproducible para estudiar el comportamiento de arquitecturas recurrentes y lineales (GDN, RWKV-7, BAS) frente a variantes de activacion y optimizacion en un regimen de entrenamiento muy pequeno, con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variable por ejecucion: Gated DeltaNet (GDN), BAS-64 (PyTorch y Triton) y RWKV-7; variantes con activaciones SwiGLU, ReLU² y ReLU²+ReLU³ |
| Parametros totales | Aproximadamente 12M (segun el nombre del repositorio; no se detalla por ejecucion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo de modelo personalizado y tokenizador por ejecucion) |

## Arquitectura y entrenamiento

El repositorio agrupa once experimentos de 10M de tokens cada uno sobre FineWeb-Edu. Las arquitecturas exploradas se dividen en tres familias: Gated DeltaNet (GDN), una arquitectura de atencion lineal con estado recurrente; BAS-64, implementada tanto en PyTorch como en Triton; y RWKV-7, un modelo recurrente con estado. Dentro de GDN se comparan funciones de activacion (SwiGLU, ReLU², y una variante aprendida de ReLU² + ReLU³) y optimizadores (AdamW frente a Muon). En RWKV-7 se comparan schedules de aprendizaje (cosine y steady) y variantes con un segundo bucle LoRA, incluyendo una version con la matriz A congelada.

El entrenamiento se realizo con codigo de modelo personalizado, lo que exige `trust_remote_code=True` al cargar los checkpoints. Las ejecuciones GDN usaron la variable de entorno `CROWD_V1_7_DISABLE_FLA=1` para la ruta original de PyTorch. Las ejecuciones RWKV-7 en GPU requirieron `fla-core==0.6.2`, y las de BAS en Triton requirieron Triton 3.8.0. No se documenta el numero exacto de parametros por ejecucion, la composicion detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM`.
- Modelado de lenguaje a escala muy reducida (aproximadamente 12M de parametros), orientado a experimentacion y no a uso general.
- Comparacion controlada de arquitecturas: GDN, BAS-64 y RWKV-7.
- Comparacion de funciones de activacion (SwiGLU, ReLU², ReLU²+ReLU³) y optimizadores (AdamW, Muon).
- Comparacion de schedules de aprendizaje (cosine y steady).
- Variantes RWKV-7 con segundo bucle LoRA y con matriz A congelada.
- Soporte de metricas por paso y resultados de validacion por ejecucion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion de arquitecturas de atencion lineal: el repositorio permite comparar GDN, BAS-64 y RWKV-7 bajo un mismo presupuesto de 10M de tokens y el mismo dataset (FineWeb-Edu), lo que facilita estudios controlados de eficiencia y calidad.
- Estudio de optimizadores: las ejecuciones 01 y 02 permiten comparar AdamW frente a Muon sobre la misma arquitectura GDN y activacion SwiGLU, util para analizar convergencia en modelos pequenos.
- Analisis de funciones de activacion: las ejecuciones 03 y 04 comparan ReLU² frente a ReLU²+ReLU³ aprendida, adecuado para investigar el impacto de la activacion en modelos recurrentes.
- Evaluacion de implementaciones de kernels: las ejecuciones 05 y 06 comparan BAS-64 en PyTorch y en Triton, lo que sirve para medir diferencias de rendimiento y estabilidad numerica entre backends.
- Estudio de schedules de aprendizaje: las ejecuciones 07 y 10 comparan cosine y steady en RWKV-7, util para analizar el efecto del schedule en regimenes de entrenamiento cortos.
- Reproduccion de experimentos: el repositorio incluye `experiments.csv`, un PDF resumen y graficas, lo que facilita reproducir y auditar los resultados de cada ejecucion.
- Prototipado de bajo coste: al tratarse de modelos de aproximadamente 12M de parametros, se pueden cargar y ejecutar en hardware modesto para pruebas de codigo de modelo personalizado y tokenizadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona metricas por paso, resumenes y resultados de validacion por ejecucion, pero no se proporcionan cifras concretas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,3 GB) y el numero de parametros (aproximadamente 12M), el modelo deberia caber en GPU consumer con amplio margen en precision completa.
- GPU recomendadas: no disponible; no se especifican GPU concretas en la informacion proporcionada.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano reducido, aunque no se documenta explicitamente.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` con `allow_patterns="runs/<run-id>/*"` y `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias especificas: `fla-core==0.6.2` para RWKV-7 en GPU, Triton 3.8.0 para BAS en Triton, y `CROWD_V1_7_DISABLE_FLA=1` para la ruta PyTorch de GDN.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El repositorio es experimental y esta orientado a investigacion, no a produccion.
- El entrenamiento se limita a 10M de tokens por ejecucion, lo que produce modelos de capacidad muy limitada.
- Requiere `trust_remote_code=True` para cargar los checkpoints, lo que implica ejecutar codigo personalizado del autor.
- No se documentan idiomas soportados ni longitud de contexto.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones especificas de idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- Las dependencias de versiones concretas (`fla-core==0.6.2`, Triton 3.8.0) pueden dificultar la reproducibilidad en entornos distintos.
- Las graficas en `charts/` reflejan solo el conjunto de experimentos disponible cuando se genero cada grafica, por lo que pueden estar desactualizadas respecto al conjunto final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ilikemechuri/Crowd-v1.7-12M-Experiments
- Checkpoint independiente GDN steady LR: https://huggingface.co/Ilikemechuri/Crowd-v1.7-12M-GDN-GQA-Steady
- Dataset utilizado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
