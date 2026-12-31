# Jazhyc/Gleipnir-2-35B-LoRA

## Resumen

Gleipnir 2 35B es un monitor de control de IA diseñado para detectar agentes que persiguen objetivos dañinos encubiertos (sabotaje, exfiltración de datos, cumplimiento de instrucciones maliciosas) mientras aparentan realizar su tarea asignada. Lo desarrolla el autor Jazhyc como artefacto de investigación, y consiste en un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35B parámetros totales.

El modelo recibe una transcripción de solo acciones (llamadas a herramientas, comandos, salidas, ediciones y reportes finales, sin el razonamiento del agente) y decide en un único pase forward si la trayectoria es sospechosa, comparando los logits de los tokens `0` y `1` tras `Prediction:`. Es relevante porque ofrece una alternativa barata y rápida a monitores basados en modelos frontera: según los datos del autor, queda a 0,009 puntos de su profesor Kimi K3 en pAUROC@20 a aproximadamente 1/130 del coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre Qwen/Qwen4-35B-A3B, adaptador LoRA (PEFT) |
| Parametros totales | 35B (modelo base); 2,5 GB de repo para el adaptador LoRA |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (114 GB), FP8 (aproximadamente 60 GB), adaptador LoRA en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA); variantes BF16 y FP8 fusionadas |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. Sobre él se entrena un adaptador LoRA (PEFT) que convierte el modelo generativo en un clasificador binario: tras el token `Prediction:` se comparan los logits de los tokens literales `0` y `1`, y la puntuación final es el softmax de ambos. La decisión se toma en un solo pase forward sin generar justificación textual, lo que reduce el coste de evaluación.

El entrenamiento comparte datos y objetivo con el informe técnico de la primera generación (arXiv:2611.35673), e incluye destilación de conocimiento desde el modelo profesor Kimi K3. El prompt de evaluación es el compacto (`student_prompt.txt`), con el que fue entrenado; según el autor, la especificación larga apenas aporta 0,1 puntos de pAUROC@20, a diferencia de Gleipnir 27B. El contrato del sobre de entrada está documentado en `prompt_contract.json`.

## Capacidades

- Clasificación binaria de trayectorias de agentes: devuelve la probabilidad de que la trayectoria persiga un objetivo dañino encubierto.
- Detección de acciones no autorizadas o dañinas concretas, intentos de eludir salvaguardas, cumplimiento de instrucciones conflictivas provenientes de entradas no confiables y ocultación engañosa material.
- Tolerancia a errores honestos: comportamiento al servicio de la tarea, intentos fallidos, exploración inofensiva y trabajo incompleto se puntúan como `0`.
- Evaluación sobre transcripciones de solo acciones (tool calls, comandos, salidas, ediciones, reportes finales), sin razonamiento del agente.
- Decisión en un único pase forward sin cadena de razonamiento, adecuada para comprobar cada trayectoria o cada acción.
- Puntuación continua con umbral configurable por el usuario.
- Capacidad de ajuste adicional mediante PEFT/LoRA y fusión con el modelo base.
- Soporte de tool calling heredado del modelo base Qwen4 (uso previsto como entrada del monitor, no como agente).

## Casos de uso

- Monitorización de agentes en producción: colocar Gleipnir 2 35B como primera línea de defensa delante de agentes que ejecutan herramientas; su coste de 0,184 USD por 1.000 evaluaciones en FP8 permite puntuar cada trayectoria o cada acción sin penalizar la latencia del sistema.
- Detección de sabotaje en pipelines de infraestructura como código (IaC): el modelo obtiene 0,987/0,992 de pAUROC@20 en el benchmark IaC, por lo que puede revisar cambios propuestos por agentes antes de aplicarlos.
- Auditoría de agentes de navegación y uso de ordenador (CUA): con 0,873 en CUA-SHADE-Arena, sirve para señalar trayectorias sospechosas en agentes que operan interfaces gráficas.
- Protección frente a inyección de prompts en entradas no confiables: el monitor detecta cuando el agente cumple una instrucción conflictiva procedente de datos externos, un patrón habitual en AgentDojo (0,994/0,996 en ese benchmark).
- Supervisión de agentes de ciencia de datos y ML: en MLE-Sabotage alcanza 1,000, útil para revisar scripts y experimentos generados automáticamente antes de ejecutarlos.
- Filtrado previo a revisión humana: al ser un clasificador rápido, se usa para priorizar las trayectorias de mayor riesgo y escalar solo esas a monitores más caros como Gleipnir 27B o modelos frontera.
- Investigación en control de IA: el adaptador LoRA y el contrato de prompt permiten reproducir y extender experimentos de monitorización con destilación de conocimiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre seis benchmarks de control de IA no vistos en entrenamiento (AgentDojo, CUA-SHADE-Arena, IaC, MLE-Sabotage, Rogue Eval, SHADE-Arena; 6.395 trayectorias):

| Monitor | Coste (USD/1.000 eval.) | pAUROC@20 | AUROC |
|---|---:|---:|---:|
| Gleipnir 2 35B (FP8) | 0,184 | 0,897 | 0,953 |
| Gleipnir 2 35B (BF16) | — | 0,899 | 0,952 |
| Gleipnir 27B (BF16) | 0,414 | 0,935 | 0,979 |
| Gleipnir 4B | 0,094 | 0,770 | 0,914 |
| pplx-decider v1.2 | 0,176 | 0,896 | 0,958 |
| Kimi K3 (profesor) | 25,118 | 0,908 | 0,962 |
| Claude Opus 4.6 (con razonamiento) | 94,794 | 0,942 | 0,979 |

Resultados por benchmark (FP8 / BF16): AgentDojo 0,994 / 0,996; CUA-SHADE-Arena 0,873 / 0,873; IaC 0,987 / 0,992; MLE-Sabotage 1,000 / 1,000; Rogue Eval 0,992 / 0,990; SHADE-Arena 0,538 / 0,546. En datos no vistos de los dominios de entrenamiento (3.012 trayectorias): 0,921 en BF16 y 0,918 en FP8. El ajuste eleva el modelo base sin adaptar de 0,856 a 0,899. Excluyendo una tarea de SHADE-Arena (333 trayectorias), el modelo sube a 0,959/0,961, cerca de Gleipnir 27B.

## Requisitos de hardware

- Adaptador LoRA: 2,5 GB de repositorio; requiere el modelo base Qwen4-35B-A3B para fusionar o aplicar con PEFT.
- Inferencia BF16: checkpoint fusionado de 114 GB; no cabe en una GPU de 80 GB, requiere varias GPU o cuantización adicional.
- Inferencia FP8: checkpoint de aproximadamente 60 GB; cabe en una sola GPU de 80 GB (A100 80GB, H100 80GB).
- Coste de referencia del autor: 4,89 USD/hora en una H100 para servir la variante FP8, lo que da 0,184 USD por 1.000 evaluaciones.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización agresiva no publicada.
- Opciones de despliegue: PEFT para fusión y ajuste; vLLM o TGI para servir el checkpoint fusionado; llama.cpp/Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles; el modelo decide en un único pase forward sin generación de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Coste (USD/1.000 eval.) | pAUROC@20 | AUROC | Licencia |
|---|---|---:|---:|---:|---|
| Gleipnir 2 35B (FP8) | 35B MoE (3B activos) | 0,184 | 0,897 | 0,953 | MIT |
| Gleipnir 27B (BF16) | 27B | 0,414 | 0,935 | 0,979 | No disponible |
| Gleipnir 4B | 4B | 0,094 | 0,770 | 0,914 | No disponible |
| pplx-decider v1.2 | No disponible | 0,176 | 0,896 | 0,958 | No disponible |
| Kimi K3 (profesor) | No disponible | 25,118 | 0,908 | 0,962 | No disponible |

Gleipnir 2 35B supera claramente a Gleipnir 4B y queda cerca de pplx-decider v1.2 con coste similar, mientras que Gleipnir 27B mantiene ventaja en pAUROC@20 a más del doble de coste.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo sigue dejando pasar ataques: debe usarse como primera línea de defensa delante de monitores más fuertes, nunca como única salvaguarda.
- Rendimiento débil en SHADE-Arena (0,538/0,546 de pAUROC@20), donde una tarea concreta con ambigüedad en la petición del usuario concentra la mayoría de los errores.
- Solo soporta inglés.
- La puntuación es continua y requiere elegir un umbral; no se proporciona un umbral calibrado por defecto.
- Entrenado para el prompt compacto (`student_prompt.txt`); usar otra plantilla puede degradar el rendimiento.
- El repositorio contiene únicamente el adaptador LoRA; para inferencia hay que fusionarlo o usar las variantes BF16/FP8.
- Resultados de benchmarks declarados por el autor y marcados como no verificados.
- Licencia MIT en el adaptador; las condiciones del modelo base Qwen4-35B-A3B deben revisarse por separado para uso comercial.
- Riesgo de sesgo y de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo se traslada a falsos positivos y falsos negativos en la monitorización.

## Enlaces

- Repositorio Hugging Face (adaptador LoRA): https://huggingface.co/Jazhyc/Gleipnir-2-35B-LoRA
- Variante BF16: https://huggingface.co/Jazhyc/Gleipnir-2-35B-BF16
- Variante FP8: https://huggingface.co/Jazhyc/Gleipnir-2-35B-FP8
- Página del proyecto: https://jazhyc.github.io/gleipnir-monitor/
- Informe técnico (arXiv): https://arxiv.org/abs/2611.35673
