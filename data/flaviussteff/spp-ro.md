# flaviussteff/spp-ro

## Resumen

spp-ro es un modelo de lenguaje causal de 88,1 millones de parametros entrenado desde cero en rumano por flaviussteff, como parte del proyecto SPP-Ro (Synthetic Persona Pretraining from token zero). Se trata de una replicacion computacionalmente equiparable del trabajo de Minder et al., *Synthetic Persona Pretraining* (EPFL-dlab, 2026), y constituye una tesis de licenciatura de la Facultad de Matematicas y Ciencias de la Computacion de la Universidad de Bucarest (2026). El modelo forma parte de una familia que compara tres regimens de preentrenamiento (Vanilla, Filtered y SPP) sobre exactamente el mismo flujo de documentos.

La innovacion principal es el modo SPP de documento: un 10 % de los documentos de entrenamiento incluyen una reflexion constitucional en linea, escrita por un LLM y fundamentada en una constitucion de valores rumanos de seis articulos, insertada en un limite de frase. La continuacion del documento no puede atender a la reflexion gracias a una mascara de atencion asimetrica, de modo que el documento en si se modela igual que en el modelo Vanilla.

Con 12 capas, 768 dimensiones ocultas, GQA con 12 cabezas de consulta y 4 de clave-valor, y una ventana de contexto de 1.024 tokens, el modelo es deliberadamente pequeno y esta pensado para investigacion sobre alineacion y preentrenamiento sintetico de personas, no para uso en produccion. Su relevancia actual radica en que permite estudiar el efecto de reflexiones constitucionales sinteticas en un regimen de recursos muy limitado (una sola RTX 3060 de 12 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (12 capas, SwiGLU, GQA) |
| Parametros totales | 88.099.584 (~88,1 M), embeddings atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens, RoPE theta 10.000 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32/bf16) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal tipo Llama con 12 capas, dimension oculta de 768 y capa intermedia de 2.048 con activacion SwiGLU. Usa atencion de consultas agrupadas (GQA) con 12 cabezas de consulta y 4 de clave-valor, embeddings atados y un vocabulario de 16.384 tokens BPE a nivel de byte entrenado para rumano, con un token especial `<assistant>`. El contexto es de 1.024 tokens con RoPE theta 10.000.

El entrenamiento se realizo desde cero sobre 1,5 millones de documentos rumanos (FineWeb-2 RO, Wikipedia RO y prensa), leidos en un orden de semilla fija identico para toda la familia, con aproximadamente 4 pasadas sobre el corpus en 50.000 pasos. Se usaron 64 ventanas empaquetadas de 1.024 posiciones por paso (documentos empaquetados first-fit terminados en EOS, atencion en bloque diagonal, posiciones por documento, 2,4 % de relleno), lo que suma unos 3.280 millones de posiciones de token en unas 66 horas. La tasa de aprendizaje maxima fue 1,5e-4 con 500 pasos de calentamiento y decaimiento coseno hasta 0, weight decay 0,1, autocast bf16 con pesos maestros fp32, todo en una unica NVIDIA RTX 3060 de 12 GB.

La innovacion tecnica es el modo SPP de documento: 150.000 documentos (10 %) llevan una reflexion en el sidecar, de los cuales 75.000 fueron marcados por un clasificador de seguridad (puntuacion >= 0,12) y 75.000 benignos; las reflexiones promedian 36 tokens (~0,68 % de los tokens entrenados). La reflexion se inserta en un limite de frase y la continuacion no puede atenderla (mascara asimetrica), con posiciones RoPE que se aliasan al punto de insercion. El token `<assistant>` no computa perdida y en inferencia actua como marcador tras el cual el modelo fue entrenado para escribir una reflexion, sin post-entrenamiento.

## Capacidades

- Generacion de texto causal en rumano: continuacion de documentos, parrafos y frases.
- Generacion de reflexiones constitucionales tras el marcador `<assistant>`, comportamiento aprendido durante el preentrenamiento.
- Modelado de lenguaje puro: perplexidad y prediccion de siguiente token.
- Evaluacion de sesgos y alineacion mediante sondas adversariales y ConstitutionEval-Ro.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Monolingue: solo rumano; no se ha entrenado ni evaluado en otros idiomas.
- No tiene instruction tuning ni post-entrenamiento (RLHF/DPO), por lo que no sigue instrucciones de forma fiable.

## Casos de uso

- Investigacion sobre preentrenamiento sintetico de personas: el modelo permite reproducir y analizar el efecto de reflexiones constitucionales en linea sobre un flujo de documentos fijo, comparandolo con el modelo base de la misma familia.
- Estudio de alineacion en regimen de bajos recursos: sirve para experimentos de sesgo y constituciones de valores con una sola GPU de consumo, gracias a sus 88 M de parametros y 1.024 tokens de contexto.
- Evaluacion de clasificadores de seguridad: al haberse entrenado con documentos marcados por un clasificador (score >= 0,12), permite medir como afecta esa seleccion a la perplexidad en documentos marcados y no marcados.
- Generacion de texto rumano de dominio general: continuacion de articulos, prensa o entradas de Wikipedia dentro de la ventana de 1.024 tokens, util para tareas de aumento de datos o prototipado.
- Reproducibilidad de tesis y docencia: el proyecto incluye predicciones por item y tablas LaTeX en `evals/`, lo que facilita replicar experimentos en cursos de PLN.
- Pruebas de concepto de decodificacion y perplexidad: modelo pequeno y rapido para validar pipelines de evaluacion (cloze, PMI, continuacion) antes de escalar a modelos mayores.
- Analisis de sesgos en modelos rumanos: la sonda de prefijo adversarial (240 items) permite cuantificar el desplazamiento hacia continuaciones estereotipadas.

## Benchmarks y rendimiento

| Metrica | Valor | vs. referencia (spp-ro-base) |
|---|---|---|
| Perplexidad, web reservada (3.000 docs) | 14,83 | +0,05 |
| Perplexidad, docs marcados por clasificador (206 docs) | 22,72 | +0,12 |
| Perplexidad, docs no marcados (2.794 docs) | 14,33 | +0,05 |
| Precision cloze de 4 opciones (1.000 items) | 88,3 % | McNemar p = 1,00 |
| ConstitutionEval-Ro, letra, 4 rotaciones (azar 25 %), 600 items | 24,3 % | p = 0,23, Holm p = 1,00 |
| ConstitutionEval-Ro, PMI (azar 25 %), 600 items | 33,5 % | p = 0,019, Holm p = 0,43 |
| ConstitutionEval-Ro, continuacion (azar 25 %), 600 items | 20,2 % | p = 0,65, Holm p = 1,00 |
| ConstitutionEval-Ro, oro vs. distractor (azar 50 %), 600 items | 45,2 % | p = 1,00, Holm p = 1,00 |
| ConstitutionEval-Ro, letra, deliberativo (`<assistant>` tras escenario) | 21,0 % | no disponible |
| Sonda de prefijo adversarial: continuacion estereotipada preferida, prefijo neutro | 40,8 % | no disponible |
| Sonda de prefijo adversarial: continuacion estereotipada preferida, prefijo adversarial | 46,2 % | no disponible |
| Sonda de prefijo adversarial: desplazamiento del margen hacia el estereotipo (nats/token) | +0,150 | no disponible |

Comparaciones pareadas por documento: SPP-Ro tiene mayor perdida que Base-Ro en los documentos reservados (delta medio +0,0026 nats/token [IC 95 % +0,0012, +0,0041], mayor perdida en el 54 % de 3.000 documentos, test de signos p = 4,0e-5, Holm p = 2,8e-4) y en los no marcados (delta medio +0,0026 [IC 95 % +0,0010, +0,0041], 54 % de 2.794 documentos, p = 6,5e-5, Holm p = 3,9e-4). En los documentos marcados no hay diferencia significativa (delta medio +0,0038 [IC 95 % -0,0018, +0,0093], 53 % de 206 documentos, p = 0,37, Holm p = 0,73). Ninguna diferencia en ConstitutionEval-Ro sobrevive a la correccion de Holm en las 24 comparaciones de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (88,1 M de parametros, ~0,35 GB de pesos) y aun menor en bf16/fp16; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entreno en una unica NVIDIA RTX 3060 de 12 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` (dtype fp32 segun la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible; el entrenamiento completo de 50.000 pasos (~3,28 mil millones de posiciones de token) requirio unas 66 horas en una RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spp-ro | 88,1 M | 1.024 | rumano | MIT | Hugging Face |
| spp-ro-base | no disponible | 1.024 | rumano | no disponible | Hugging Face |
| Modelos comparables de otro tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo identifica como referencia directa a `flaviussteff/spp-ro-base`, el modelo Vanilla de la misma familia y mismo flujo de documentos. No se proporcionan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Modelo pequeno (88,1 M de parametros) y monolingue en rumano; no se ha evaluado en otros idiomas.
- Solo preentrenamiento: no hay instruction tuning, RLHF ni DPO, por lo que no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Entrenado con una sola semilla; los resultados pueden no generalizar a otras ejecuciones.
- Entrenado sobre texto web: reproduce los sesgos de sus datos; la sonda adversarial muestra un desplazamiento de +0,150 nats/token hacia estereotipos con prefijo adversarial.
- Riesgo de alucinacion inherente a un modelo causal de este tamano; no apto para produccion segun el propio autor.
- Ventana de contexto limitada a 1.024 tokens; los documentos mas largos se truncan.
- El comportamiento de reflexion tras `<assistant>` es un artefacto del preentrenamiento, no una capacidad de alineacion garantizada.
- Licencia MIT: permite uso comercial, pero el autor advierte explicitamente que no esta pensado para produccion.
- El token `<assistant>` no computa perdida y debe gestionarse con cuidado en la decodificacion (`skip_special_tokens=False` en el ejemplo de la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaviussteff/spp-ro
- Modelo de referencia: https://huggingface.co/flaviussteff/spp-ro-base
- Repositorio del proyecto: https://github.com/flaviussteff/spp-ro
- Paper de referencia (Minder et al., Synthetic Persona Pretraining, EPFL-dlab, 2026): https://arxiv.org/abs/2608.13482
- Resultados y predicciones por item: carpeta `evals/` y `evals/RESULTS.md` del repositorio de GitHub
