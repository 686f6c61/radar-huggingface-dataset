# IvmeLabs/Ivme-Conversate-P-v1

## Resumen
Ivme-Conversate-P-v1, tambien conocido como Pico Apple 1, es un modelo de lenguaje decoder-only de 3,23 millones de parametros desarrollado por IvmeLabs. Se trata del miembro mas pequeno de la familia Conversate y se ha obtenido mediante destilacion de logits a partir de su modelo base, Ivme-Conversate-v3-Base (24,8M de parametros), del que conserva exactamente el tokenizador y el codigo de arquitectura. El objetivo del experimento es medir cuanto del comportamiento del modelo profesor sobrevive cuando el alumno se reduce a aproximadamente el 13% de su tamano.

El modelo emplea una arquitectura transformer densa con RoPE, QK-Norm, atencion exclusiva XSA, SwiGLU y RMSNorm, con una longitud de contexto de 1024 tokens y un vocabulario de 16.000 tokens. Es un modelo base, no ajustado por instrucciones, por lo que su funcion es la continuacion de texto y no la conversacion tipo asistente.

Su relevancia radica en ser un caso de estudio sobre destilacion de conocimiento en regimen extremo: con tan solo 3,23M de parametros, de los cuales 2,05M corresponden a la tabla de embeddings, conserva aproximadamente el 71% de la ventaja sobre el azar del profesor en tareas de gramatica (BLiMP), aunque pierde casi por completo las capacidades de conocimiento del mundo y sentido comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (RoPE, QK-Norm, XSA, SwiGLU, RMSNorm) |
| Parametros totales | 3.228.928 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
P-v1 reutiliza el codigo exacto del modelo v3, con la unica diferencia de la forma: 6 capas y dimension oculta de 128, frente a las 16 capas y 320 de dimension del profesor. La FFN usa SwiGLU con dimension 341, la atencion es completa con 4 cabezas de dimension 32 (sin GQA), incorpora QK-Norm y atencion exclusiva XSA (descrita en arXiv:2603.09078), normalizacion RMSNorm pre-norm y embeddings ligados de entrada y salida. Con un vocabulario de 16.000 tokens, la tabla de embeddings concentra 2,05M de los 3,23M de parametros (63%), dejando unos 1,18M para el transformer propiamente dicho.

El entrenamiento se realizo por destilacion de logits en linea: el profesor v3 se ejecuta en bf16 dentro del bucle de entrenamiento y el alumno aprende a igualar la distribucion completa de 16.000 vias del siguiente token. La funcion de perdida combina KL directa (profesor ‖ alumno) con temperatura 1,0 ponderada al 0,9 y entropia cruzada sobre el token real ponderada al 0,1. Al compartir tokenizador exacto, no se requiere alineacion de vocabulario ni proyecciones. Los datos de entrenamiento proceden del dataset HuggingFaceFW/fineweb-edu. La KL directa actua como cobertura de masa, empujando al alumno a repartir probabilidad donde lo hace el profesor, mientras que el termino de etiqueta dura lo ancla a los datos reales.

## Capacidades
- Generacion de texto y continuacion de secuencias en ingles.
- Modelado del lenguaje a nivel de token y de byte, con perplejidad en WikiText-2 de 2,6116 (bytes).
- Razonamiento gramatical basico: retiene el 71% de la ventaja sobre el azar del profesor en BLiMP.
- Capacidad limitada de sentido comun y conocimiento del mundo (HellaSwag, ARC, PIQA cercanos al azar).
- No soporta tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- Monolingue en ingles; sin capacidades multilingues.
- No dispone de modo thinking, vision ni audio.
- No es un modelo ajustado por instrucciones: no responde como asistente conversacional.

## Casos de uso
- Investigacion sobre destilacion de conocimiento: sirve como banco de pruebas controlado para estudiar cuanto comportamiento de un profesor se transfiere a un alumno de capacidad minima, dado que ambos comparten codigo y tokenizador.
- Experimentos docentes y academicos: su tamano (3,23M de parametros, repo de 0,0 GB) permite entrenar y ejecutar en CPU o en GPUs de gama baja, lo que lo hace util para demostraciones de arquitecturas transformer en cursos.
- Generacion de texto de relleno o sintetico: puede producir continuaciones de texto en ingles para pruebas de pipelines, aunque con tendencia a la repeticion y deriva tematica.
- Evaluacion de infraestructura de inferencia: al ser un modelo diminuto, sirve para validar configuraciones de transformers, tokenizadores y flujos de despliegue antes de escalar a modelos mayores.
- Pruebas de tokenizacion BPE con digitos atomicos: permite verificar el comportamiento del tokenizador de v3 en un entorno de bajo coste computacional.
- Baseline en comparativas de eficiencia: util como referencia inferior en estudios de escalado y de relacion capacidad-rendimiento, especialmente en tareas gramaticales frente a tareas de conocimiento.

## Benchmarks y rendimiento
Resultados zero-shot con lm-evaluation-harness; los valores de v3 proceden de su model card.

| Benchmark | P-v1 (3,2M) | v3-Base (24,8M) | Proporcion de la ventaja de v3 sobre el azar |
|---|---|---|---|
| WikiText-2 (perplejidad por byte) ↓ | 2,6116 | 2,1362 | — |
| BLiMP (media macro) ↑ | 70,33% | 78,49% | 71% |
| ARC-Easy (acc) ↑ | 35,35% | 43,60% | 56% |
| ARC-Easy (acc_norm) ↑ | 32,03% | 39,02% | 50% |
| ARC-Challenge (acc_norm) ↑ | 21,16% | 24,06% | por debajo del azar |
| HellaSwag (acc_norm) ↑ | 26,23% | 28,82% | 32% |
| PIQA (acc_norm) ↑ | 54,57% | 57,78% | 59% |

La ultima columna calcula (alumno − azar) / (profesor − azar). La perplejidad por byte pasa de aproximadamente 1,10 a 1,39 bits por byte, un coste moderado para un modelo 8 veces menor.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,23M de parametros), lo que permite ejecucion en CPU sin dificultad.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso integradas; tambien CPU.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), con posibilidad de conversion a otros formatos no documentada; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ivme-Conversate-P-v1 | 3,23M | 1024 | Apache 2.0 | Modelo base destilado de v3; BLiMP 70,33% |
| Ivme-Conversate-v3-Base | 24,8M | no disponible | no disponible | Profesor; BLiMP 78,49%, perplejidad WikiText-2 2,1362 |
| Otros modelos de menos de 10M | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre fineweb-edu, puede heredar sesgos del corpus web.
- Riesgo de alucinacion: elevado en cuanto a contenido factual, dado que el conocimiento del mundo practicamente no se transfiere del profesor.
- Tendencia a la repeticion y deriva tematica en generacion libre, incluso con temperatura 0,8 y top_k 40.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; sin soporte multilingue.
- No es un modelo de instrucciones: no debe usarse como asistente conversacional sin un ajuste posterior.
- Rendimiento cercano al azar en tareas de sentido comun y conocimiento (HellaSwag, ARC-Challenge), por lo que no es apto para tareas que requieran razonamiento factual.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen inviable su uso en produccion para tareas de calidad.
- No se documentan metodos de cuantizacion ni formatos alternativos de pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IvmeLabs/Ivme-Conversate-P-v1
- Modelo base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de atencion XSA: arXiv:2603.09078
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
