# dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l4-none-norc-sr2`, tambien conocido como L4-CODE, es un modelo de lenguaje experimental de tipo *conservative language model* desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la familia SemSimula (generacion 3). No es un transformer: la evolucion de los estados de token se modela como un flujo de segundo orden amortiguado en un potencial escalar aprendido (mecanica lagrangiana, geometria riemanniana con metricas de Jacobi), sin atencion y con memoria constante en inferencia.

El modelo tiene 76.625.361 parametros, opera con 4 capas y un paso de integracion Δt = 2, manteniendo un tiempo total de integracion fijo T = L · Δt = 8. Se entrena sobre Python de CodeParrot con exactamente 315.392.000 tokens y alcanza una perplejidad de validacion asentada de 5,4847 (bloque 512). Su relevancia es fundamentalmente de investigacion: forma parte de un estudio pre-registrado (*ladder study*) que mide como afecta la profundidad a un modelo no-transformer con presupuesto de tokens fijado, y demuestra una ganancia del 8,5 % frente a su version de 2 capas (SO-CODE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model no-transformer, sin atencion; flujo de segundo orden amortiguado en potencial escalar (BAOAB, mecanica lagrangiana, metricas de Jacobi, potencial gaussiano anisotropo), 4 capas con Δt = 2 |
| Parametros totales | 76.625.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sustituye la atencion por un flujo fisico: cada capa avanza los estados de token un paso Δt de un flujo amortiguado de segundo orden en un potencial escalar aprendido, con integracion BAOAB y geometria riemanniana (metricas de Jacobi). Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; los 53.252 parametros extra respecto a SO-CODE corresponden al codigo de profundidad de las dos capas nuevas (3.840), las escalas de V_φ (2) y las compuertas de destruccion de registro (49.410), sin ruta hacia los tokens en esta variante conservativa. La inferencia es de memoria constante y libre de atencion.

Se entrena sobre `codeparrot/codeparrot-clean-train` con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), usando un schedule WSD durante 16.250 pasos y 3.000 pasos finales al learning rate minimo. SO-CODE y L4-CODE parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones estan emparejadas paso a paso. El entrenamiento completo duro 10,9 horas en una sesion (2,04 s por paso), sin checkpointing de capas en entrenamiento. El estudio esta pre-registrado en `Code_Depth_Runs.md` (entrada `p-so-code`), con las hipotesis L4a y L4b registradas el 2026-10-27 antes de la ejecucion.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`), orientado especificamente a codigo Python.
- Modelado de lenguaje autorregresivo sobre tokens de codigo; no es un modelo de instrucciones ni tiene modo de chat documentado.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta razonamiento multi-paso explicito ni modo de pensamiento con etiquetas think.
- Sin capacidades de vision, audio ni multimodalidad.
- Memoria constante en inferencia, propiedad derivada de la arquitectura sin atencion.
- Capacidad multilingue limitada al ingles (tag `en`).

## Casos de uso

- Investigacion academica en arquitecturas alternativas al transformer: el modelo sirve como punto de comparacion controlado (mismo presupuesto de tokens, mismo dataset, mismo schedule) para estudiar el efecto de la profundidad en modelos conservativos.
- Experimentos de ablacion reproducibles: al estar pre-registrado y emparejado paso a paso con SO-CODE y FOCK-CODE, permite replicar comparaciones de mecanismo con intervalos de confianza.
- Modelado de lenguaje sobre codigo Python en entornos de investigacion: util para medir perplejidad y comportamiento de copia a larga distancia (objetivos vistos 65-512 tokens atras).
- Estudio de eficiencia de memoria: su inferencia de memoria constante lo hace adecuado para experimentos donde el coste de KV-cache de un transformer seria una variable molesta.
- Prototipado de tecnicas de integracion numerica (BAOAB, metricas de Jacobi) aplicadas a modelos de lenguaje, como banco de pruebas para metodos de flujo en lugar de atencion.
- Docencia y divulgacion: ejemplo concreto y reproducible de modelo de lenguaje fisicamente informado (energy-based, lagrangian) con pesos publicos y metricas verificables.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Capas | Δt | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---:|---:|
| SO-CODE (baseline) | 2 | 4 | 6,00 | — |
| L4-CODE (este modelo) | 4 | 2 | 5,48 | −8,5 % |
| L8-CODE | 8 | 1 | 5,35 | −10,7 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | 4,96 | −17,3 % |
| FOCK-CODE (no en el Hub) | — | — | 5,66 | −5,6 % |
| FO-b-CODE (flujo de primer orden) | — | — | 6,55 | +9,2 % |

Metrica oficial del model-index: perplejidad 5,4847 en `codeparrot/codeparrot-clean-valid`, split validation, bloque 512, media de las tres ultimas evaluaciones de 500 pasos (pasos 18.000, 18.500 y 19.000: 5,37, 5,50 y 5,59); mejor valor 5,37 en el paso 18.000. Evaluado sobre los primeros 2M tokens de los ficheros de validacion de CodeParrot (split a nivel de fichero).

Diferencias emparejadas por paso (log perplejidad, nats):

| Pasos | L4-CODE − SO-CODE | L4-CODE − FOCK-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | −0,293 (SD 0,066), −25,4 % | −0,095 (SD 0,040), −9,1 % |
| 8.000–13.000 (11 evals) | −0,098 (SD 0,007), −9,3 % | −0,025 (SD 0,003), −2,5 % |
| 16.000–19.000 (7 evals) | −0,088 (SD 0,004), −8,4 % | −0,030 (SD 0,003), −3,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,6 M de parametros, los pesos en fp32 ocupan aproximadamente 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el autor entreno en una sola sesion a 2,04 s por paso, aunque no especifica el hardware exacto.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta actual (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: pesos PyTorch nativos (libreria `pytorch`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que funcionen sin adaptacion.
- Latencia y throughput: no disponibles; el entrenamiento reporta 2,04 s por paso con lotes de 32 × 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L4-CODE (este modelo) | 76,6 M | no disponible (bloque 512) | 5,48 | CC-BY-4.0 | Hub de Hugging Face |
| SO-CODE (L2) | 76,57 M | no disponible | 6,00 | CC-BY-4.0 | Hub de Hugging Face |
| L8-CODE | no disponible | no disponible | 5,35 | CC-BY-4.0 | Hub de Hugging Face |
| GPT-2 emparejado (8 capas, d=384) | no disponible | no disponible | 4,96 | no disponible | no en el Hub |

Los tres modelos de la familia comparten arquitectura y presupuesto de tokens; la unica variable que cambia es el numero de capas y el paso Δt con T = 8 fijo. El transformer emparejado sigue siendo mejor en perplejidad (4,96 frente a 5,48), aunque L4-CODE cierra el 47 % de la brecha de SO-CODE.

## Limitaciones y advertencias

- Modelo de investigacion: no esta ajustado para instrucciones, chat ni uso en produccion.
- Solo ingles y solo codigo Python; no hay evaluacion en otros idiomas ni dominios.
- Perplejidad (5,48) peor que la del transformer emparejado (4,96); no supera a la linea base transformer en la tarea.
- La hipotesis L4b (ganancia de largo alcance) se cumplio en la letra (+2,9 puntos) pero no es distinguible de cero (intervalo de confianza del 95 %: −1,8 a +7,9 puntos).
- Arquitectura no-transformer sin soporte en los frameworks de despliegue habituales (vLLM, llama.cpp, TGI); requiere codigo propio.
- Sin datos publicados de sesgos, alucinacion ni seguridad; al entrenarse solo con codigo, no se puede asumir comportamiento fiable en texto general.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no hay garantias ni soporte del autor.
- No se documenta longitud de contexto maxima ni tipos de cuantizacion; la evaluacion se limita a bloques de 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Coleccion depth-on-code (L2, L4, L8): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- SO-CODE (L2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Depth_Runs.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
