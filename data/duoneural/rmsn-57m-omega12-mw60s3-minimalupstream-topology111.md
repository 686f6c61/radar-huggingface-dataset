# DuoNeural/RMSN-57M-Omega12-mw60s3-MinimalUpstream-Topology111

## Resumen

RMSN-57M-Omega12-mw60s3-MinimalUpstream-Topology111 es un modelo de lenguaje de 57,4 millones de parámetros desarrollado por DuoNeural Research dentro de su línea de investigación Resonant Metriplectic Sheaf Network (RMSN). Se trata de una arquitectura experimental propia, no basada en transformers convencionales, que el autor enmarca en un "mapa de fases topológico" y describe mediante conceptos de resonancia de Farey, lenguas de Arnold, solitones y cristalización topológica. El checkpoint corresponde a la topología número 111 del citado mapa, con un valor de Ω=1/2 y un ancho de ranura M_w=60.

El modelo se presenta como una variante "minimal upstream": solo las dos primeras capas (L0 y L1) contienen solitones, mientras que las 14 restantes (L2–L15) están libres de ellos. Según la model card, esta configuración representa el ancla topológica mínima irreducible y alcanza un val_ppl de 103,4 con un exponente de Lyapunov de -0,0011, que el autor etiqueta como "True Silent" (estable).

Es relevante principalmente como artefacto de investigación: publica pesos en formato PyTorch (.pt), no incluye pipeline declarado, no documenta idiomas soportados y no reporta benchmarks estándar. Su interés es académico y exploratorio, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 57,4M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, diccionario con clave `model`) |

Parámetros arquitectónicos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Dimension (D) | 480 |
| Profundidad (L) | 16 |
| Slot width (M_w) | 60 |
| Omega (Arnold Tongue) | 1/2 |
| M_eff (fiber bundles) | 1 |
| Capas con soliton | L0 y L1 (par upstream minimo) |
| val_ppl | 103,4 |
| val_lyap | -0,0011 (True Silent, estable) |
| Topologia | #111 |

## Arquitectura y entrenamiento

La arquitectura es una RMSN (Resonant Metriplectic Sheaf Network), una propuesta propia de DuoNeural que combina nociones de haces (sheaves), sistemas metriplécticos y resonancia dinámica. El modelo tiene dimensión 480, 16 capas y un ancho de ranura M_w=60. El valor M_w=60 se factoriza como 2² × 3 × 5, lo que según el autor lo sitúa en la intersección de resonancias de Farey con primos p=3 y p=5, generando multistabilidad en la ruta de cristalización en cascada. La valuación 3-ádica v3(60)=1 se cita como dato relevante para el comportamiento dinámico.

En esta topología concreta solo cristalizan dos solitones (L0 y L1), que actúan como condición de contorno topológica; el resto de capas permanece libre de solitones. El autor interpreta este par como el estado fundamental de la familia de topologías TS. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se detalla el mecanismo de atención ni si existe decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto: el modelo se publica como language-model, aunque no se documentan evaluaciones cualitativas de generación.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales: la model card describe propiedades dinámicas internas (estabilidad de Lyapunov, multistabilidad, resonancia de Farey) propias del marco RMSN, no capacidades funcionales verificadas.

## Casos de uso

- Investigación en arquitecturas alternativas: el checkpoint sirve para reproducir y analizar la dinámica de una RMSN con topología #111, comparando el val_ppl y el exponente de Lyapunov con otras topologías del mapa de DuoNeural.
- Estudio de estabilidad dinámica: el valor val_lyap=-0,0011 permite analizar regímenes "True Silent" y su relación con la calidad del modelo en esta familia.
- Experimentos de ablación topológica: al ser la configuración mínima con solo dos solitones, sirve como línea base para medir el efecto de añadir solitones en capas posteriores.
- Docencia y divulgación: útil para ilustrar conceptos de resonancia de Farey, lenguas de Arnold y cristalización en un modelo pequeño (57,4M) que cabe en CPU.
- Reproducción de investigación: los pesos en .pt permiten cargar el modelo con `torch.load` y verificar los resultados reportados por el autor.
- Prototipado académico de bajo coste: con 57,4M de parámetros y un repo de 0,7 GB, se puede iterar en hardware modesto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_ppl | 103,4 |
| val_lyap | -0,0011 (True Silent, estable) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son la perplejidad de validación y el exponente de Lyapunov, sin comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 57,4M de parámetros; en fp32 ocupa aproximadamente 230 MB y en fp16 unos 115 MB, más overhead de activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Cabe en consumer GPU: sí, en todas las GPU modernas (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: la model card solo documenta carga manual con `torch.load('rmsn_best.pt', map_location='cpu')`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que la arquitectura no es un transformer estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La arquitectura RMSN es una propuesta propia de DuoNeural sin equivalentes públicos directos; los modelos de ~57M parámetros de la familia transformer (por ejemplo, variantes pequeñas de GPT-2 o Pythia) no son comparables en diseño ni en metodología de evaluación, y no se dispone de datos de benchmarks cruzados.

## Limitaciones y advertencias

- Ausencia de benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de generación, por lo que no se puede estimar su rendimiento real en tareas de lenguaje.
- Idiomas no declarados: se desconoce qué lenguas maneja y en qué grado.
- Contexto no documentado: no se especifica la longitud de contexto soportada.
- Arquitectura no estándar: al no ser un transformer, es probable que no sea compatible con herramientas habituales de inferencia (vLLM, llama.cpp, TGI) sin adaptaciones.
- Sin pipeline declarado en Hugging Face: no hay `pipeline_tag`, lo que dificulta el uso directo con `transformers`.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni pruebas cualitativas, se desconoce su fiabilidad.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Carácter experimental: la model card está redactada en el marco de una investigación en curso ("wave-research") y los conceptos empleados (cristalización, lenguas de Arnold) no cuentan con validación externa publicada en la información disponible.
- Descargas y likes nulos en el momento de la consulta: sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-57M-Omega12-mw60s3-MinimalUpstream-Topology111
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
