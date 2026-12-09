# Asher-Wu/vectaix-c1-exp

## Resumen

Vectaix C1 Exp es un modelo de lenguaje de 1.010 millones de parametros (1,01B) desarrollado por Shuai Wu (University of Colorado Boulder) y Zhijun Wang (University of North Dakota) como parte de la familia Vectaix C1, centrada en razonamiento quimico bilingue (ingles y chino). Se trata de un modelo denso con arquitectura Llama inicializado al 100% de forma aleatoria y preentrenado desde cero sobre 5.244 millones de tokens bilingues, sin partir de ningun backbone preexistente.

Su proposito declarado no es competir en rendimiento bruto, sino servir como linea base de control cientifico: cuantificar la frontera de eficiencia entre el preentrenamiento desde cero y la especializacion sobre backbones modernos. El modelo ha pasado por un proceso de SFT con modo de pensamiento hibrido y por GRPO verificable, y se distribuye con pesos en BF16 en formato safetensors y verificacion de integridad SHA-256 (33/33 correctos).

Es relevante ahora porque ofrece un punto de referencia reproducible y auditable (con auditoria de contaminacion mediante Aho-Corasick) para investigacion en entrenamiento desde cero de modelos pequenos especializados, un area con pocos artefactos publicos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama |
| Parametros totales | 1,01B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa estilo Llama, con inicializacion completamente aleatoria (sin destilacion ni inicializacion desde otro checkpoint). El preentrenamiento se realizo sobre 5.244 millones de tokens bilingues (ingles y chino), con auditoria de contaminacion mediante el algoritmo Aho-Corasick para garantizar que los datos de evaluacion no se filtraran en el corpus de entrenamiento.

Tras el preentrenamiento, el modelo paso por una fase de SFT con modo de pensamiento hibrido (bloques de razonamiento opcionales delimitados por etiquetas think) y por un ajuste con GRPO verificable. El modelo emplea un formato de prompt explicito con marcadores `### User` y `### Assistant`, y admite bloques de razonamiento opcionales. La familia incluye un checkpoint especifico de verificacion calibrada (vectaix-c1-decision) con metricas de calibracion publicadas (T* = 3.4327, ECE = 0.0251, AUROC = 0.9531), lo que sugiere que el ecosistema esta disenado para pipelines de verificacion y fusion multi-modelo.

## Capacidades

- Generacion de texto y razonamiento especializado en quimica (equilibrio quimico, modelado molecular, calculos estequiometricos).
- Modo de pensamiento hibrido: puede emitir bloques de razonamiento delimitados por etiquetas think antes de la respuesta final.
- Capacidades bilingues limitadas a ingles y chino.
- Razonamiento cientifico de soporte a la decision y auditoria de calculos quimicos.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo de pensamiento.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Linea base de control en investigacion: sirve para medir la ganancia real de especializar un backbone moderno frente a entrenar desde cero un modelo de 1B en el mismo dominio y corpus, aislando el efecto del preentrenamiento previo.
- Asistencia educativa en quimica: el modelo puede explicar principios como el de Le Chatelier y proponer ejemplos de equilibrio quimico en ingles o chino, adecuado para entornos de ensenanza bilingue.
- Auditoria de calculos quimicos: como asistente de soporte a la decision para revisar estequiometrias y comprobar coherencia de resultados numericos en laboratorio, siempre con verificacion humana.
- Investigacion sobre calibracion y verificacion: al formar parte de una familia con un verificador calibrado, permite estudiar tecnicas de fusion multi-modelo y seleccion de respuestas en dominios cientificos.
- Experimentos de razonamiento bilingue: util para estudiar transferencia de conocimiento entre ingles y chino en un modelo pequeno entrenado desde cero con corpus controlado.
- Prototipado de bajo coste: al ser un modelo de 1,01B en BF16, puede desplegarse en hardware modesto para validar pipelines de inferencia antes de escalar a los modelos mayores de la familia (4,21B y 8,95B).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Modelado de quimica held-out (panel de 531 pasajes, Base) | 1,0710 bits/byte |
| CMMLU Chemistry | 28,79% |
| MMLU 5-shot Chemistry | 26,0% – 28,6% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU completo, HumanEval, GSM8K) ni comparativas numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para los pesos (1,01B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, e incluso en GPUs con 4-6 GB en cuantizacion de 8 bits o inferior (aunque no se publican pesos cuantizados oficiales).
- GPU de datacenter recomendadas para produccion: A100, H100 o L40S, aunque el modelo es lo bastante pequeno para no requerirlas.
- Opciones de despliegue: transformers (soporte nativo documentado), y previsiblemente vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 Exp | 1,01B | no disponible | Quimica bilingue, desde cero | Apache 2.0 | Hugging Face |
| Vectaix C1 Lite | 0,75B | no disponible | Quimica edge | no disponible | Hugging Face |
| Vectaix C1 | 4,21B | no disponible | Quimica de alto rendimiento y fusion | no disponible | Hugging Face |
| Vectaix C1 Pro | 8,95B | no disponible | Quimica flagship y adjudicador | no disponible | Hugging Face |

No se dispone de comparativas con modelos de proposito general de tamano similar (por ejemplo, Llama 3.2 1B o Qwen2.5 1.5B) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 1,01B entrenado con solo 5.244 millones de tokens: su capacidad de conocimiento general y de razonamiento fuera del dominio quimico es muy limitada en comparacion con modelos preentrenados sobre billones de tokens.
- Riesgo elevado de alucinacion en dominios cientificos: el propio autor advierte que no debe usarse como autoridad autonoma para sintesis peligrosas, evaluacion de toxicidad, cumplimiento normativo ni ejecucion en laboratorio sin verificacion experimental independiente y revision de fichas de seguridad.
- Cobertura linguistica restringida a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que limita su uso en tareas que requieran ventanas largas.
- Sin soporte documentado de tool calling ni function calling, lo que restringe su integracion en pipelines agenticos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se posiciona como linea base de investigacion, no como producto listo para produccion.
- Sin descargas ni likes registrados en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-exp
- Repositorio tecnico y codigo: https://github.com/Asher-S-Wu/Vectaix-LLM
- Checkpoints de la familia Vectaix C1: https://huggingface.co/Asher-Wu
- Modelo flagship: https://huggingface.co/Asher-Wu/vectaix-c1-pro
- Modelo intermedio: https://huggingface.co/Asher-Wu/vectaix-c1
- Modelo edge: https://huggingface.co/Asher-Wu/vectaix-c1-lite
- Verificador calibrado: https://huggingface.co/Asher-Wu/vectaix-c1-decision
- Paper (referencia arXiv pendiente de publicacion): https://github.com/Asher-S-Wu/Vectaix-LLM
