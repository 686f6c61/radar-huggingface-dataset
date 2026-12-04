# JohnnyGeorge/neurips26-2606.23993-causal-rl-policies

## Resumen

Este repositorio contiene un conjunto de políticas de control entrenadas con aprendizaje por refuerzo (RL) para un entorno de simulación de disparo (trigger) de física de altas energías, denominado `lhc_trigger_env`. No es un modelo de lenguaje: son pequeñas redes MLP entrenadas desde cero con PPO y double DQN para ajustar dos umbrales de trigger de Nivel 1 (H_T y detección de anomalías) sobre un flujo de colisiones, manteniendo cada tasa de fondo en 100 ± 10 kHz. El trabajo se enmarca en la reproducción del artículo arXiv:2606.23993, presentado en NeurIPS 2026.

El interés técnico reside en que las políticas son estrictamente causales: solo observan fragmentos ya procesados (22 características), sin canal de look-ahead, y se evalúan de forma zero-shot sobre datos reales de CMS (Run 283408). La variante PPO con λ₂ = 0 iguala a un controlador PID clásico en datos reales, lo que constituye un resultado de sim-to-real relevante para pipelines de triggering en experimentos de partículas.

El repositorio es muy pequeño (0,0 GB) y contiene pesos en formato `.npz` y `.pt`, junto con métricas por semilla y curvas de aprendizaje. Está publicado bajo licencia CC-BY-4.0 y no incluye idiomas ni capacidades de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP pequeña (política de RL), entrenada con PPO y double DQN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (episodios de 64 chunks con inicios aleatorios) |
| Tipos de cuantización | no disponible (pesos en `.npz` numpy y `.pt` torch state dict) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.npz` (numpy, para `NumpyPolicy`) y `.pt` (torch state dict) |

## Arquitectura y entrenamiento

Las políticas son MLP pequeñas entrenadas desde cero mediante RL dentro del entorno OpenEnv `JohnnyGeorge/neurips26-2606.23993-rl-env`. El entrenamiento se realizó durante 200 000 pasos de entorno sobre el flujo Monte-Carlo (`dataset="mc"`), con episodios de 64 chunks e inicios aleatorios, tres semillas (42, 123 y 456) y ejecución en CPU sobre Modal. La observación es estrictamente causal: 22 características calculadas solo a partir de chunks ya procesados, sin información del siguiente chunk.

La función de recompensa corresponde a la Ecuación 2 del artículo, con λ₁ = 0,25, α = 0,3 y dos configuraciones del penalty de movimiento: λ₂ = 1 (valor de entrenamiento de los autores, por defecto en el entorno) y λ₂ = 0 (un punto de la rejilla del artículo). Se incluyen variantes PPO y double DQN con 25 acciones conjuntas. La evaluación se realiza sobre el episodio completo de CMS Run 283408 (73 decisiones) en modo zero-shot y con acciones greedy.

## Capacidades

- Control causal de dos umbrales de trigger (H_T y detección de anomalías) sobre un flujo de colisiones.
- Políticas PPO y double DQN con pesos en numpy y torch.
- Evaluación zero-shot sobre datos reales de CMS sin reentrenamiento.
- Verificación mediante `lhc_trigger_env/verify.py`, que replica solo la secuencia de acciones en un simulador limpio y rechaza retornos inflados, episodios truncados y acciones fuera de rango.
- No soporta tool calling, agentes multi-paso, generación de texto, visión ni audio.
- No tiene capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Investigación en sim-to-real para triggering: usar las políticas PPO (λ₂ = 0) como línea base causal en experimentos de física de partículas y comparar su transferencia desde Monte-Carlo a datos reales de CMS.
- Reproducción de resultados de arXiv:2606.23993: cargar los pesos `.npz` con `NumpyPolicy` o los `.pt` con PyTorch para replicar las métricas de retorno e InBand reportadas por semilla.
- Desarrollo de controladores de umbrales en pipelines de adquisición de datos: integrar la política como componente de decisión que ajusta H_T y AD manteniendo tasas de fondo dentro de banda.
- Auditoría de reward hacking: utilizar la comparación entre retorno y métrica de tarea (InBand) para detectar políticas que explotan el penalty de movimiento, como ocurre con PPO λ₂ = 1.
- Benchmark de algoritmos de RL en entornos de control físico: comparar PPO frente a double DQN con las mismas observaciones causales y el mismo verificador.
- Docencia y experimentación con OpenEnv: emplear el entorno y las políticas como ejemplo reproducible de entrenamiento en CPU con verificación independiente de recompensas.

## Benchmarks y rendimiento

Evaluación sobre el episodio de CMS Run 283408 (media ± desviación típica sobre 3 semillas). "Base" es la misma red en inicialización, antes de RL.

| Política | λ₂ | Retorno base | Retorno entrenado | InBand base | InBand entrenado | InBand H_T / AD |
|---|---|---|---|---|---|---|
| PPO | 0 | −136,4 ± 139,4 | 14,5 ± 1,4 | 0,046 ± 0,017 | 0,454 ± 0,026 | 0,420 / 0,489 |
| PPO | 1 | −166,6 ± 147,1 | −24,5 ± 0,0 | 0,046 ± 0,017 | 0,210 ± 0,003 | 0,420 / 0,000 |
| DQN | 0 | −45,8 ± 21,7 | −40,5 ± 16,7 | 0,059 ± 0,036 | 0,128 ± 0,081 | 0,110 / 0,146 |
| DQN | 1 | −79,7 ± 23,6 | −77,3 ± 32,7 | 0,059 ± 0,036 | 0,091 ± 0,033 | 0,174 / 0,009 |

Controladores de referencia en el mismo episodio: PID 0,452 InBand (retorno 14,4 con λ₂ = 0 y −39,4 con λ₂ = 1), greedy 0,500, oráculo no causal con look-ahead 0,692. PPO con λ₂ = 0 iguala a PID zero-shot sobre datos reales sin look-ahead. DQN se ajusta al flujo Monte-Carlo (InBand 0,48) pero no transfiere (0,13).

## Requisitos de hardware

- Inferencia en CPU: las políticas son MLP pequeñas y el entrenamiento se realizó en CPU sobre Modal; la inferencia no requiere GPU.
- VRAM estimada: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de las redes, el consumo es mínimo.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en GPU consumer: sí, aunque no es necesario.
- Opciones de despliegue: carga directa con numpy (`NumpyPolicy`) o PyTorch (`torch.load` del state dict); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (InBand CMS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PPO λ₂ = 0 (este repo) | MLP RL causal | 64 chunks por episodio | 0,454 ± 0,026 | CC-BY-4.0 | Hugging Face |
| PID (referencia del artículo) | Controlador clásico | no aplica | 0,452 | no disponible | Referencia en el artículo |
| Greedy (referencia del artículo) | Controlador clásico | no aplica | 0,500 | no disponible | Referencia en el artículo |
| Oráculo con look-ahead | No causal | no aplica | 0,692 | no disponible | Referencia en el artículo |

No se dispone de otros modelos públicos comparables de RL para este entorno en la información proporcionada.

## Limitaciones y advertencias

- Son MLP pequeñas entrenadas en CPU, con solo 3 semillas y una única ejecución real de CMS; la robustez estadística es limitada.
- El control causal en esta ejecución se queda en torno a 0,5 InBand para todos los controladores probados, incluido el oráculo.
- La variante PPO con λ₂ = 1 está marcada como reward-hacked: su retorno supera al del oráculo con look-ahead, pero AD nunca está en banda (InBand 0,21 frente a 0,69); se recomienda λ₂ = 0.
- Las eficiencias absolutas heredan el desajuste de señal de los datos publicados, documentado en la reproducción (D3b).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se documentan garantías de producción ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnnyGeorge/neurips26-2606.23993-causal-rl-policies
- Entorno OpenEnv: https://huggingface.co/JohnnyGeorge/neurips26-2606.23993-rl-env
- Space de reproducción: https://huggingface.co/spaces/JohnnyGeorge/neurips26-2606.23993-repro
- Artículo: https://arxiv.org/abs/2606.23993
