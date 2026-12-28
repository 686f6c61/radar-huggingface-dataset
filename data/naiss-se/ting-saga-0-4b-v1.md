# naiss-se/ting-saga-0.4b-v1

## Resumen

`ting-saga-0.4b-v1` es el primer nivel (Tier 0) de la cascada de decisión calibrada para sueco denominada Ting, desarrollada por NAISS junto con Renaissance Labs. No es un modelo generativo completo, sino un conjunto de tres cabezas de clasificación calibradas por semilla (`head_seed42.pt`, `head_seed43.pt`, `head_seed44.pt`, aproximadamente 38 MB en total) construidas sobre el codificador de recuperación `naiss-se/sv-embed-saga-v2`. La nomenclatura "0.4b" del repositorio hace referencia a que actúa como filtro rápido de un stack mayor.

El modelo puntúa expedientes del sector público sueco en milisegundos: resuelve directamente los casos con alta confianza y escala los casos inciertos (probabilidad inferior a 0,84) a los niveles superiores de la cascada, como `ting-nemotron35-8b-v1`, `ting-qwen35-4b-v1` y `ting-gemma4-31b-v1`. Su relevancia radica en el diseño de predicción selectiva con calibración conformal: con una cobertura del 50,7 % de los casos resueltos en Tier 0, logra una precisión selectiva del 93,53 % sobre `N = 5.949` casos retenidos, lo que permite reducir el coste computacional de todo el pipeline sin sacrificar fiabilidad en la salida final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador bi-encoder congelado (`sv-embed-saga-v2`) con tres cabezas de clasificación calibradas (ensemble por semilla); no se especifica el tipo de capa interna |
| Parametros totales | No disponible el recuento del backbone; las cabezas suman aproximadamente 38 MB en disco y el identificador sugiere un backbone del orden de 0,4B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto distribuido son pesos `.pt` de PyTorch) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch); se incluyen scripts de referencia (`tier0_embed_head.py`, `cascade_router.py`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `naiss-se/sv-embed-saga-v2`, un bi-encoder denso sueco entrenado con corpus abiertos nórdicos y CC0. Sobre las representaciones de ese codificador se entrenan tres cabezas de clasificación con semillas distintas (42, 43 y 44) cuya salida se agrega para producir una probabilidad calibrada. La calibración se aplica mediante escalado de temperatura (`T = 0.90`) y un umbral conformal (`tau_95 = 0.84`) que define cuándo un caso se resuelve en Tier 0 y cuándo se escala a los niveles superiores. El ECE en datos retenidos es 0,0287, un valor bajo que respalda la fiabilidad de las probabilidades emitidas.

En cuanto a los datos, el autor indica que todo el material es de licencia abierta o de dominio público sueco (CC0 / PSI), y excluye expresamente libros con derechos de autor, resoluciones judiciales suecas (`COURTS`), decisiones de la JO (`jo_tillsyn`) y todos los conjuntos de evaluación. Las etapas de entrenamiento del juez y de calibración usan `naiss-se/svenska-rl` (CC0 / Apache 2.0) y `KeTuTu/swedish-grammaticality-pairs` (CC-BY 4.0) para la calibración de gramaticalidad. El entrenamiento se realizó en el superordenador Berzelius de la Universidad de Linköping, financiado por la Knut and Alice Wallenberg Foundation y operado por NAISS.

## Capacidades

- Clasificación y puntuación de texto sueco mediante tres cabezas calibradas y agregadas.
- Predicción selectiva con calibración conformal: resuelve casos de alta confianza y deriva el resto a niveles superiores.
- Router de cascada de tres niveles (Tier 0 → Tier 1 → Tier 2) mediante `cascade_router.py`.
- Puntuación rápida en milisegundos sobre expedientes del sector público sueco.
- No dispone de soporte documentado de tool calling, function calling ni uso como agente autónomo.
- No es un modelo de generación de texto, por lo que no se documentan capacidades de visión, audio ni modo razonamiento.

## Casos de uso

- Triaje de expedientes administrativos en organismos públicos suecos: el modelo puntúa cada caso en milisegundos y resuelve el 50,7 % con precisión del 93,53 %, derivando el resto a jueces más grandes.
- Reducción de costes en pipelines de decisión automatizada: al filtrar la mitad de los casos en Tier 0, se evita invocar modelos de 4B, 8,5B o 31B innecesariamente.
- Control de calidad gramatical de textos suecos: aprovecha la calibración sobre `swedish-grammaticality-pairs` para detectar construcciones agramaticales en revisiones editoriales.
- Sistemas de enrutamiento de atención ciudadana: la salida calibrada con ECE de 0,0287 permite establecer umbrales de derivación a revisión humana cuando la probabilidad es baja.
- Monitorización y auditoría de clasificadores: los scripts de referencia y `metrics.json` facilitan la reproducción de métricas de calibración y cobertura selectiva.
- Investigación en predicción selectiva y calibración conformal: sirve como punto de partida para evaluar marcos de decisión selectiva en sueco con umbrales ajustables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Backbone | `naiss-se/sv-embed-saga-v2` |
| Precision en datos retenidos (todos los casos) | 79,16 % |
| Expected Calibration Error (ECE) | 0,0287 |
| Temperatura (T) | 0,90 |
| Umbral conformal (tau_95) | 0,84 |
| Cobertura selectiva (resueltos en Tier 0) | 50,7 % |
| Precision selectiva (resueltos en Tier 0) | 93,53 % |

Evaluación sobre `N = 5.949` casos de `NAISS Ting SwedishDecisionBench v1`. No se han publicado otros resultados de benchmarks (tipo MMLU o HumanEval, que tampoco aplican a un clasificador) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; las cabezas ocupan unos 38 MB y el coste dominante será el del codificador backbone, del orden de 0,4B según nomenclatura.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3090, RTX 4090) debería bastar.
- Cabe en GPU consumer: previsiblemente sí, sin datos oficiales de memoria.
- Opciones de despliegue: inferencia PyTorch directa mediante `tier0_embed_head.py` y `cascade_router.py`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor describe la puntuación en "milisegundos" sin cifras concretas.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados en la información disponible: se trata de un router calibrado de cascada específico para sueco. Como referencias del propio stack, se pueden citar los niveles superiores:

| Modelo | Rol en la cascada | Tamano | Licencia |
|---|---|---|---|
| `naiss-se/ting-saga-0.4b-v1` | Tier 0 rápido calibrado | ~38 MB de cabezas + backbone | Apache 2.0 |
| `naiss-se/ting-qwen35-4b-v1` | Tier 1 compacto | 4B (LoRA) | Apache 2.0 |
| `naiss-se/ting-nemotron35-8b-v1` | Tier 1 flagship | 8,49B | OpenMDW-1.1 |
| `naiss-se/ting-gemma4-31b-v1` | Tier 2 juez | 31B | Gemma |

## Limitaciones y advertencias

- Solo soporta sueco; no hay capacidades multilingües documentadas.
- No es un generador de texto: solo produce clasificaciones y probabilidades.
- La precisión global en todos los casos es del 79,16 %; los resultados del 93,53 % corresponden únicamente a la mitad resuelta en Tier 0, no al conjunto completo.
- El sesgo de los datos de entrenamiento (fontes públicas suecas y CC0) puede trasladarse a las decisiones.
- Riesgo de alucinación no aplica como tal, pero sí riesgo de clasificación errónea en casos fuera de la distribución entrenada.
- El repositorio figura con 0 descargas y 0 likes y el tamaño reportado es de 0,0 GB, por lo que la disponibilidad y consistencia del artefacto distribido conviene verificarla antes de producción.
- Conviene usar el umbral conformal `tau_95 = 0,84` de forma consistente, ya que modifica la cobertura y la precisión selectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Backbone: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier 1 flagship: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Tier 1 compacto: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Tier 2: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Dataset de calibración: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de gramaticalidad: https://huggingface.co/datasets/KeTuTu/swedish-grammaticality-pairs
