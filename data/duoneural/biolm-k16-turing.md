# DuoNeural/biolm-k16-turing

## Resumen

DuoNeural/biolm-k16-turing es un artefacto de investigacion publicado por DuoNeural Lab dentro de su linea de trabajo en modelado de lenguaje morfogenetico. No se trata de un modelo de produccion, sino de un experimento sobre como las representaciones internas de un transformer pueden organizarse como etapas de desarrollo acopladas mediante corrientes de union tipo gap (Kirchhoff) y acoplamientos residuales escalares aprendibles entre etapas. El objetivo declarado es estudiar la emergencia espontanea de patrones de Turing activador-inhibidor en los acoplamientos entre etapas, sin ninguna perdida explicita que los fuerce.

El repositorio incluye dos checkpoints entrenados exclusivamente con next-token prediction sobre WikiText-2: una variante v2 con d_model=768 (142,9 M parametros, semilla 42, perplejidad de validacion 152,24) y una variante v3 con d_model=512 (semilla 43, perplejidad 120,74). La relevancia es fundamentalmente cientifica: documenta una ley de escalado empirica lambda = K - 2 (con lambda = 14 para K = 16) y una transicion de atractor multiple en la v3, donde el sistema pasa de un patron de 6 activadores y 9 inhibidores a otro de menor perdida con lambda = 4,7.

Por su naturaleza experimental, carece de pipeline definido, de idiomas declarados y de datos de benchmarks estandar. Su interes para desarrolladores e investigadores esta en el analisis de dinamicas de acoplamiento y en la reproducibilidad del fenomeno, no en el despliegue como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con etapas acopladas (morphogenetic-lm): acoplamientos residuales escalares aprendibles entre K etapas y corrientes de union tipo Kirchhoff |
| Parametros totales | 142,9 M (checkpoint v2, d_model=768); no disponible para v3 (d_model=512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt): biolm_v2_K16_d768_s42_best.pt y biolm_v3_K16_d512_s43_best.pt |

## Arquitectura y entrenamiento

La arquitectura BioelectricLM (K=16) modela las representaciones de secuencias de tokens como etapas de desarrollo acopladas entre si mediante corrientes de union tipo gap (formulacion de Kirchhoff) y acoplamientos residuales escalares aprendibles beta_k entre etapas. El modelo se entrena unicamente con next-token prediction sobre WikiText-2, sin ninguna perdida explicita de Turing ni de ruptura de simetria. A pesar de ello, los acoplamientos entre etapas bifurcan espontaneamente hacia un patron activador-inhibidor de Turing que sigue la ley de escalado lambda = K - 2, con lambda = 14 cuando K = 16.

Se publican dos checkpoints. El v2 (d_model=768, K=16, semilla 42, 142,9 M parametros) alcanza una perplejidad de validacion de 152,24 en WikiText-2 y mantiene un atractor primario con lambda = 14,0 (patron de 6 etapas activadoras y 9 inhibidoras) bloqueado durante 86.000 pasos consecutivos, desde el paso 14k hasta el 100k. El v3 (d_model=512, K=16, semilla 43) obtiene una perplejidad de 120,74 y muestra un fenomeno de atractor multiple: forma primero lambda = 14,0 entre los pasos 16k y 20k (inestabilidad inicial independiente de la semilla) y despues las dinamicas de la fase 1 exploran y se bloquean en un atractor secundario de menor perdida con lambda = 4,7. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto mediante next-token prediction, entrenado exclusivamente sobre WikiText-2.
- Modelado de lenguaje a nivel de token con perplejidad de validacion documentada (152,24 en v2 y 120,74 en v3).
- Representacion interna organizada en 16 etapas acopladas con acoplamientos escalares analizables.
- Emergencia espontanea de patrones activador-inhibidor de Turing en los acoplamientos entre etapas, sin perdida explicita que los induzca.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre morfogenesis en redes neuronales: el modelo permite reproducir y analizar la ley de escalado lambda = K - 2 y estudiar como los acoplamientos entre etapas bifurcan hacia patrones de Turing sin supervision explicita.
- Estudio de atractores multiples en entrenamiento: el checkpoint v3 documenta la transicion de lambda = 14,0 a lambda = 4,7 y sirve para analizar estabilidad de fases y bloqueo de atractores a lo largo de los pasos de entrenamiento.
- Analisis de dinamicas de acoplamiento: los acoplamientos beta_k aprendibles y las corrientes de union tipo Kirchhoff permiten inspeccionar que etapas actuan como activadoras y cuales como inhibidoras en un modelo entrenado.
- Reproducibilidad cientifica: los dos checkpoints con semillas distintas (42 y 43) y tamanos d_model distintos (768 y 512) permiten replicar el fenomeno y contrastar la dependencia de semilla.
- Docencia y divulgacion sobre sistemas dinamicos y redes: el patron de 6 activadores y 9 inhibidores bloqueado durante 86.000 pasos es un ejemplo concreto para explicar bifurcaciones y ruptura espontanea de simetria.
- Baseline para experimentos de modelado de lenguaje a pequena escala: con 142,9 M parametros y perplejidad de 152,24 en WikiText-2, sirve como referencia controlada frente a arquitecturas convencionales del mismo orden de magnitud.

## Benchmarks y rendimiento

| Modelo / checkpoint | Parametros | Perplejidad de validacion (WikiText-2) | Atractor |
|---|---|---|---|
| biolm_v2_K16_d768_s42_best.pt | 142,9 M | 152,24 | lambda = 14,0 (6 act + 9 inh), bloqueado 86.000 pasos (14k a 100k) |
| biolm_v3_K16_d512_s43_best.pt | no disponible | 120,74 | lambda = 14,0 en pasos 16k-20k; atractor secundario lambda = 4,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 142,9 M parametros en el checkpoint v2, la inferencia en fp32 requeriria aproximadamente 0,6 GB solo para pesos, mas memoria para activaciones y contexto.
- GPU recomendadas: no disponibles. Por tamano, el modelo es compatible con GPUs consumer, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 142,9 M parametros, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no disponibles. El repositorio usa PyTorch y pesos en formato .pt; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelado de lenguaje morfogenetico con acoplamientos entre etapas), y no se dispone de datos de benchmarks estandar para establecer una comparacion con alternativas convencionales.

## Limitaciones y advertencias

- El propio autor declara que el repositorio contiene artefactos cientificos experimentales y no modelos de produccion.
- Entrenado exclusivamente sobre WikiText-2, lo que limita la cobertura tematica y de dominio del modelo.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- No se documentan tecnicas de alineacion (RLHF, DPO) ni de mitigacion de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental del artefacto desaconseja su uso en produccion sin una evaluacion previa.
- El fenomeno de atractor multiple del checkpoint v3 (paso de lambda = 14,0 a 4,7) indica dinamicas de entrenamiento sensibles a la fase, lo que complica la reproducibilidad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/biolm-k16-turing
- GitHub: https://github.com/DuoNeural/biolm
