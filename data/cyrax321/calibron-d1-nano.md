# Cyrax321/calibron-d1-nano

## Resumen

`calibron-d1-nano` es un modelo de decisión (no un modelo de lenguaje) desarrollado por Cyrax321 dentro de la familia Calibron (`calibron-d1`), construido sobre la arquitectura `CalibronModel` (Calibrated Adaptive Decision Engine). Resuelve el problema de la toma de decisiones secuenciales en entornos de control continuo mediante aprendizaje por refuerzo offline (offline RL), tomando como entrada estados y retornos objetivo (returns-to-go) para predecir acciones.

Con tan solo 348.682 parámetros, es la variante ultracompacta de la familia, pensada para despliegue en edge. A pesar de ser 5,1 veces más pequeño que un Decision Transformer (1.779.459 parámetros), conserva el 96,9 % del retorno en bucle cerrado sobre `Hopper-v5` y ofrece estimación de incertidumbre heterocedástica calibrada, algo que los baselines transformer no proporcionan.

Su relevancia actual radica en la combinación de un tamaño mínimo, latencia de 2,85 ms por paso y calibración probabilística superior (NLL de -1,2153 frente a -0,8458 del Decision Transformer), lo que lo hace atractivo para control en tiempo real con recursos limitados y para aplicaciones donde la cuantificación de incertidumbre es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CalibronModel` (transformer de decisión con `d_model=96, n_layers=2, n_heads=4, d_ff=256`) |
| Parametros totales | 348.682 |
| Parametros activos | no disponible (no es MoE; usa capacity ratio MoD de 0,75) |
| Longitud de contexto | 20 timesteps (1 token fusionado por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `calibron`, PyTorch) |
| Dimension de entrada / salida | `state_dim=11`, `action_dim=3` (control continuo) |
| Dataset de entrenamiento | `mujoco/hopper/medium-v0` (802.038 train / 97.999 val / 99.367 test) |

## Arquitectura y entrenamiento

El modelo emplea `CalibronModel`, una variante de transformer de decisión con atención sobre una ventana de contexto de 20 timesteps y un único token fusionado por paso. Incorpora un mecanismo de Mixture-of-Depths (MoD) con capacity ratio de 0,75 y el token de decisión final fijado, lo que reduce el cómputo por paso. La cabeza de salida predice simultáneamente la acción continua (3 dimensiones) y una estimación de incertidumbre heterocedástica calibrada.

El entrenamiento es de tipo offline RL sobre el dataset `mujoco/hopper/medium-v0`, con 802.038 ventanas de entrenamiento y 97.999 de validación. No se especifica en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). La innovación destacable es la calibración probabilística de la incertidumbre, que supera a los baselines en NLL y en robustez frente a ruido (σ=0,1).

## Capacidades

- Predicción de acciones continuas (3 dimensiones) a partir de estados (11 dimensiones) y retornos objetivo.
- Estimación de incertidumbre heterocedástica calibrada por paso, útil para detectar estados fuera de distribución.
- Control en bucle cerrado sobre entornos MuJoCo (evaluado en `Hopper-v5`).
- Razonamiento secuencial sobre ventanas de 20 timesteps.
- Inferencia de baja latencia (2,85 ms por paso) apta para edge.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Control de robótica en edge: el modelo puede ejecutarse en microcontroladores o SBCs (p. ej. Raspberry Pi, Jetson Nano) para generar acciones de control continuo con latencia inferior a 3 ms, gracias a sus 348.682 parámetros.
- Detección de anomalías en sistemas físicos: la incertidumbre calibrada permite identificar estados fuera de la distribución del dataset de entrenamiento y activar protocolos de seguridad.
- Simulación y entrenamiento de políticas en MuJoCo: sirve como política de referencia ligera para comparar algoritmos de offline RL o como baseline en experimentos académicos.
- Prototipado rápido de agentes de decisión: su API `DecisionPredictor` y su reducido tamaño permiten iterar en local sin GPU dedicada.
- Control con restricciones de memoria: en dispositivos con menos de 1 GB de RAM, el modelo cabe holgadamente y puede integrarse en pipelines de control en tiempo real.
- Investigación en calibración de incertidumbre: útil para estudiar la relación entre tamaño de modelo y calidad de la calibración probabilística en tareas de decisión.
- Sistemas de recomendación de acciones en entornos simulados: puede adaptarse a otros dominios con `state_dim` y `action_dim` similares mediante reentrenamiento.

## Benchmarks y rendimiento

Evaluación sobre `mujoco/hopper/medium-v0` y `Hopper-v5` (10 episodios en bucle cerrado, `target_return=3600.0`, seed=42):

| Modelo | Params | Retorno (10 eps) | Long. media episodio | NLL | MSE limpio | MSE ruidoso (σ=0,1) | Latencia (ms) |
|---|---|---|---|---|---|---|---|
| `calibron-d1-small` | 2.265.228 | 3574,14 ± 14,35 | 1000,0 | -1,2817 | 0,0575 | 0,0773 | 4,83 |
| **`calibron-d1-nano`** | **348.682** | **3462,99 ± 289,96** | **948,8** | **-1,2153** | **0,0659** | **0,0844** | **2,85** |
| `decision_transformer` | 1.779.459 | 3570,09 ± 28,32 | 1000,0 | -0,8458 | 0,0417 | 0,0915 | 2,68 |
| `transformer` | 1.778.691 | 3574,05 ± 23,96 | 1000,0 | -0,8448 | 0,0420 | 0,0797 | 2,62 |
| `mlp` | 69.635 | 1439,06 ± 60,89 | 373,1 | -0,7938 | 0,0558 | 0,0882 | 0,24 |

Conclusiones clave publicadas por el autor: el modelo es 5,1 veces más pequeño que el Decision Transformer y logra un retorno medio de 3462,99 (2,41 veces superior al MLP), y supera a los tres baselines no-Calibron en calibración probabilística (NLL de -1,2153 frente a -0,8458).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (348.682 parámetros × 4 bytes ≈ 1,4 MB, más buffers de activación y contexto).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobredimensionada.
- Cabe en cualquier GPU consumer y en la mayoría de SBCs y microcontroladores con suficiente RAM.
- Opciones de despliegue: librería `calibron` (PyTorch) mediante `DecisionPredictor.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia: 2,85 ms por paso según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Retorno Hopper-v5 | NLL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `calibron-d1-nano` | 348.682 | 20 timesteps | 3462,99 ± 289,96 | -1,2153 | AGPL-3.0 | Hugging Face |
| `calibron-d1-small` | 2.265.228 | no disponible | 3574,14 ± 14,35 | -1,2817 | AGPL-3.0 | Hugging Face |
| `decision_transformer` | 1.779.459 | no disponible | 3570,09 ± 28,32 | -0,8458 | no disponible | no disponible |
| `mlp` | 69.635 | no disponible | 1439,06 ± 60,89 | -0,7938 | no disponible | no disponible |

El modelo se posiciona como la opción más ligera de la familia Calibron, con un equilibrio favorable entre tamaño, retorno y calibración. Frente al MLP, es 5 veces más grande pero multiplica por 2,41 el retorno; frente al Decision Transformer, es 5,1 veces más pequeño y ofrece mejor calibración, aunque con mayor varianza en el retorno.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre `mujoco/hopper/medium-v0`; la generalización fuera de distribución depende de la cobertura estado-acción del dataset.
- No está pensado para control físico en entornos de seguridad crítica sin validación específica de dominio.
- La varianza del retorno es elevada (±289,96) en comparación con baselines transformer (±28,32), lo que indica menor estabilidad entre episodios.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red requiere publicar el código fuente derivado.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido lingüístico, pero la incertidumbre calibrada debe interpretarse con cautela fuera del dominio de entrenamiento.
- No se dispone de información sobre cuantización, por lo que el despliegue en formatos optimizados (GGUF, ONNX) no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Cyrax321/calibron-d1-nano
- Repositorio GitHub: https://github.com/Cyrax321/calibron
- Modelo flagship (`calibron-d1-small`): https://huggingface.co/Cyrax321/calibron-d1-small
