# bononi/healguard-v6-recovery

## Resumen

HealGuard v6_recovery es un adaptador PEFT (QLoRA) de tipo KL-DPO entrenado sobre el modelo base CohereLabs/tiny-aya-global, un transformer de aproximadamente 3B parametros. Lo desarrolla el usuario bononi como parte del proyecto HealGuard, una linea de experimentos centrada en ensenar a un agente de tool calling a manejar derivas silenciosas (silent drift) en las respuestas de las herramientas que invoca. El objetivo concreto de esta version era evitar el olvido catastrofico anclando el adaptador al checkpoint base v0 mediante regularizacion KL con beta=0.1.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de alineacion con DPO sobre un modelo pequeno y un dataset de solo 40 pares de preferencia. Por otro, y sobre todo, constituye un caso de estudio de un resultado negativo publicado de forma transparente: el modelo fue detenido de forma temprana al no superar al baseline, con un 40,0% (6/15) en las primeras 15 tareas del bloque de deriva D5 frente al 46,7% (7/15) del baseline v0 en las mismas tareas.

El autor concluye que 40 pares DPO son insuficientes para ensenar a un modelo de 3B una politica condicional compleja (sondear tras una carga util vacia silenciosa), incluso con ancla KL. La licencia CC-BY-NC-4.0 restringe el uso comercial. El repositorio ocupa 0,1 GB y acumula 31 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base CohereLabs/tiny-aya-global) con adaptador PEFT QLoRA |
| Parametros totales | Aproximadamente 3B en el modelo base; el adaptador LoRA usa r=16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; formatos de inferencia disponibles no especificados |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre CohereLabs/tiny-aya-global, un transformer denso de la familia Aya de Cohere Labs orientado a cobertura multilingue. El entrenamiento emplea QLoRA con rango r=16 y una fase de DPO regularizada con KL (beta=0.1), usando como referencia un adaptador v0 congelado y fusionado en el modelo base. Los hiperparametros documentados son learning rate 5e-5, una epoca y 40 pares de preferencia verificados, todos centrados en la deriva D5 (respuesta con carga util vacia silenciosa que el agente debe detectar y sondear).

La innovacion metodologica del experimento es el ancla KL explicita contra v0 para mitigar el olvido catastrofico al aprender la nueva politica condicional. El resultado, sin embargo, es un fallo de la regla de aceptacion: la puerta de evaluacion exigia una mejora del 10% sobre el baseline (alrededor del 66,5% en el bloque completo de 200 tareas) y el modelo se quedo en 40,0% en las primeras 15 tareas, lo que hacia matematicamente imposible alcanzar el umbral antes de la fecha limite. El autor lo describe como early-stop y no como una ejecucion completa de la puerta.

## Capacidades

- Generacion de texto en ingles sobre el modelo base tiny-aya-global.
- Tool calling y function calling, segun los tags del repositorio (agent, tool-calling).
- Comportamiento de agente orientado a sondear tras respuestas vacias o anomalas de herramientas (politica objetivo del entrenamiento D5), aunque el rendimiento medido no supera al baseline.
- Razonamiento multi-paso dentro de un bucle de agente, heredado del modelo base y del entrenamiento de preferencias.
- Capacidades multilingues del modelo base Aya, no verificadas en este adaptador y no documentadas para la version ajustada.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en alineacion con DPO: sirve como referencia reproducible de un experimento KL-DPO con presupuesto muy reducido (40 pares) sobre un modelo de 3B, util para calibrar expectativas antes de lanzar entrenamientos mayores.
- Estudio de olvido catastrofico: el par v0 frente a v6_recovery permite analizar si el ancla KL con beta=0.1 preserva el comportamiento base cuando el dataset de preferencias es minimo.
- Evaluacion de robustez de agentes ante silent drift: el adaptador puede usarse como caso negativo en un banco de pruebas que mida la deteccion de cargas utiles vacias en pipelines de tool calling.
- Prototipado de bajo coste en local: al ser un adaptador de 0,1 GB sobre un base de 3B, se puede cargar en una GPU de consumo para experimentar con PEFT y DPO sin infraestructura dedicada.
- Docencia y divulgacion: ejemplo real de publicacion de resultados negativos y de criterios de parada temprana en experimentos de alineacion.
- No recomendado para produccion: cualquier despliegue real de atencion al cliente o automatizacion deberia usar el baseline v0 (56,5% en el bloque completo) o un modelo superior, dado que este adaptador rinde por debajo del baseline.

## Benchmarks y rendimiento

| Evaluacion | HealGuard v6_recovery | Baseline v0 |
|---|---|---|
| Primeras 15 tareas (deriva D5) | 40,0% (6/15) | 46,7% (7/15) |
| Bloque completo de 200 tareas | No evaluado (parada temprana) | 56,5% |
| Umbral de aceptacion (+10%) | Aproximadamente 66,5% | No aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; con el base de 3B en FP16 se requieren aproximadamente 6-7 GB, y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en 4-6 GB con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre transformers; para servir en produccion se puede fusionar con el base y exportar a vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HealGuard v6_recovery | Aproximadamente 3B (adaptador LoRA) | No disponible | 40,0% en 15 tareas D5 | CC-BY-NC-4.0 | Hugging Face (31 descargas) |
| HealGuard v0 (baseline) | Aproximadamente 3B (adaptador) | No disponible | 46,7% en 15 tareas D5; 56,5% en 200 tareas | No disponible | Referenciado en la model card |
| CohereLabs/tiny-aya-global | Aproximadamente 3B | No disponible | No evaluado en esta tarea | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos para comparar con alternativas de la misma categoria fuera del ecosistema HealGuard.

## Limitaciones y advertencias

- Rendimiento inferior al baseline: 40,0% frente a 46,7% en las primeras 15 tareas de la deriva D5, por lo que no debe desplegarse como sustituto de v0.
- Entrenamiento con solo 40 pares de preferencia: insuficiente, segun el propio autor, para ensenar una politica condicional compleja a un modelo de 3B.
- Evaluacion incompleta: la puerta se detuvo de forma temprana y no se ejecuto el bloque completo de 200 tareas, por lo que no hay una medicion fiable del rendimiento global.
- Idiomas: la model card solo declara ingles; las capacidades multilingues del base Aya no estan verificadas en el adaptador.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este adaptador; se heredan los del modelo base, no evaluados en la informacion disponible.
- Contexto maximo: no disponible, lo que impide planificar despliegues con conversaciones largas sin verificacion previa.
- Estado experimental: se trata de un experimento de investigacion de un dia, no de un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bononi/healguard-v6-recovery
- Articulo principal HealGuard: https://huggingface.co/bononi/healguard-article
- Repositorio de codigo en GitHub: https://github.com/prarthana2031/HealGuard-Lexsi
- Dataset de entrenamiento: https://huggingface.co/datasets/bononi/healguard-data
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
