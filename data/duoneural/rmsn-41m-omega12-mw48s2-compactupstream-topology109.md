# DuoNeural/RMSN-41M-Omega12-mw48s2-CompactUpstream-Topology109

## Resumen

RMSN-41M-Omega12-mw48s2-CompactUpstream-Topology109 es un modelo de lenguaje de 41,2 millones de parámetros desarrollado por DuoNeural Research dentro de su programa de investigación Topological Phase Map. Se enmarca en una arquitectura propietaria denominada RMSN (Resonant Metriplectic Sheaf Network), una variante experimental que combina haces (sheaves) con dinámica metripléctica y capas denominadas solitónicas, alejada de los transformers convencionales. El modelo corresponde a la topología número 109 de un barrido sistemático de configuraciones.

El objetivo declarado no es tanto la producción lingüística general como la validación de una hipótesis científica: la denominada Hamming TS Law, que relaciona la estructura 3-ádica del ancho de ranura (M_w) con el número de fibrados (M_eff) en topologías de decodificación directa (Direct TS). El checkpoint reporta un val_ppl de 93,7 y un exponente de Lyapunov de -0,0013, etiquetado como "True Silent", lo que sugiere un régimen dinámico estable según la métrica interna del autor.

Es relevante ahora como artefacto de investigación reproducible en el campo de arquitecturas alternativas al transformer, no como modelo listo para producción: no hay pipeline declarado, cero descargas, cero likes y la model card no documenta idiomas, dataset de entrenamiento ni resultados en benchmarks estándar. La licencia Apache 2.0 permite su reutilización y estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parámetros totales | 41,2 M |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt` mediante `torch.load`, según la model card) |

Parámetros arquitectónicos adicionales declarados: dimensión D=384, profundidad L=16, ancho de ranura M_w=48, valor Ω (Arnold Tongue) = 1/2, M_eff (fibrados) = 1, y capas solitónicas en [L1, L2, L3, L4] (un único "compact upstream quad").

## Arquitectura y entrenamiento

La arquitectura RMSN no es un transformer estándar: se describe como una red de haces resonante y metripléctica, con capas solitónicas cuya disposición topológica es objeto de estudio. En esta topología #109, las capas L1 a L4 forman un bloque solitónico contiguo (un solo fibrado, M_eff=1) situado en la frontera de entrada, mientras que L0 y L5-L15 son capas no solitónicas. El autor describe el resultado como la topología post-cascada más simple del barrido, con una "cascada KZ retardada" (Wave-166) que depositó todos los solitones en un único grupo compacto.

La innovación técnica central es la hipótesis Hamming TS Law: con M_w=48 = 2⁴×3¹ (valoración 3-ádica v3=1) y L=16 se obtiene una topología de decodificación directa (Direct TS, sin cascada), y la valoración 3-ádica del ancho de ranura parece determinar el número de fibrados (v3 = M_eff). El autor califica esta correlación de tentativa y pendiente de más puntos de datos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva: el modelo es un language model según sus etiquetas, pero no se documentan evaluaciones cualitativas de calidad lingüística.
- Razonamiento y matemáticas: no disponible; no hay datos que lo respalden.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales: régimen dinámico "True Silent" (val_lyap = -0,0013) y estructura topológica de fibrado único, relevantes para investigación en dinámica de redes, no como capacidades funcionales de usuario.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el checkpoint sirve como punto de comparación reproducible para estudiar si las redes de haces metriplécticas escalan o generalizan; su val_ppl de 93,7 es la métrica de referencia dentro del barrido del autor.
- Reproducción de experimentos topológicos: permite verificar la Hamming TS Law con M_w=48, L=16 y comprobar si se replica el patrón v3=M_eff en nuevas configuraciones, ampliando el conjunto de datos que el autor considera insuficiente.
- Estudio de estabilidad dinámica: el valor de Lyapunov negativo permite analizar regímenes de convergencia en redes recurrentes o de estado, útil en teoría de sistemas dinámicos aplicada al aprendizaje.
- Docencia y divulgación: como ejemplo compacto (41,2 M de parámetros, ~0,5 GB) de arquitectura no convencional, cabe en un portátil y permite diseccionar capas solitónicas y fibrados sin infraestructura pesada.
- Baseline para ablaciones: investigadores que propongan variantes de RMSN pueden usarlo como referencia de topología mínima (M_eff=1) frente a configuraciones con múltiples fibrados como la #107 (M_w=36, M_eff=2).
- Análisis de tokenizadores y curvas de perplejidad: con un checkpoint tan pequeño, es viable barrer hiperparámetros de decodificación y medir el impacto en perplejidad sin coste de GPU significativo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas del barrido del autor, no benchmarks estándar:

| Métrica | Topología #109 (este modelo) | Topología mw36_s2 (#107) | Topología mw72_L14 |
|---|---|---|---|
| val_ppl | 93,7 | 109,0 | 101,7 |
| val_lyap | -0,0013 | no disponible | no disponible |
| Tipo TS | Direct TS | no disponible | no disponible |
| M_eff | 1 | 2 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (41,2 M de parámetros ≈ 165 MB de pesos, más overhead de activaciones y del runtime); el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 sobran para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también en CPU.
- Opciones de despliegue: la model card solo documenta carga directa con `torch.load('rmsn_best.pt', map_location='cpu')` y acceso a los pesos en `ckpt['model']`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estándar es improbable que funcionen sin adaptación.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No hay modelos directamente comparables en la información disponible: RMSN es una arquitectura propietaria sin equivalentes públicos documentados en la model card. A modo de referencia de escala, se incluyen modelos pequeños de propósito general, aunque la comparación no es homogénea en arquitectura ni en objetivos:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMSN-41M Topology #109 | 41,2 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| GPT-2 small | 124 M | 1024 tokens | MIT | Amplia, estándar de facto |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Amplia, con benchmarks públicos |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Amplia, con benchmarks públicos |

La comparación de rendimiento con estos modelos no es posible: no hay benchmarks comunes publicados para RMSN.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar: no hay MMLU, HumanEval, GSM8K ni evaluaciones de calidad lingüística; el val_ppl de 93,7 es una métrica interna del barrido del autor y no es directamente comparable con perplejidades de otros corpus o tokenizadores.
- Sin documentación de datos de entrenamiento: se desconoce el corpus, su tamaño, su composición y los posibles sesgos heredados; no se puede evaluar el riesgo de sesgo ni de alucinación de forma fundamentada.
- Idiomas no declarados: no se especifica qué lenguas cubre el modelo, por lo que su uso multilingüe es una incógnita.
- Contexto no documentado: se desconoce la ventana máxima; no debe asumirse ninguna longitud.
- Arquitectura no estándar: al no ser un transformer, las herramientas habituales (vLLM, llama.cpp, Ollama, TGI) probablemente no lo soporten sin trabajo de adaptación; el despliegue requiere código propio en PyTorch.
- Hipótesis científica tentativa: el propio autor califica la relación v3=M_eff como tentativa y con pocos puntos de datos; no debe tratarse como resultado consolidado.
- Madurez: cero descargas y cero likes, publicación única sin actualizaciones posteriores documentadas; no hay evidencia de uso en producción.
- Licencia: Apache 2.0 permite uso comercial, pero la falta de evaluación de calidad y de documentación de datos hace desaconsejable su uso en producción sin auditoría previa.
- Formato de pesos: solo se ofrece un `.pt` de PyTorch cargado con `torch.load`, lo que implica confiar en el checkpoint (riesgo de pickle malicioso) y no hay safetensors ni GGUF disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-41M-Omega12-mw48s2-CompactUpstream-Topology109
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
