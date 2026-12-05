# artao/tpn-koth-v4r-r-1205-v1-w1

## Resumen

tpn-koth-v4r-r-1205-v1-w1 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao dentro del ecosistema True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de un artefacto cuantizado en formato GGUF generado automaticamente por la competicion "King of the TPN" (koth-v4r-r-1205, version 1), cuyo objetivo es medir la fidelidad de variantes comprimidas respecto al modelo original token a token.

El modelo parte de los 134.515.008 parametros de SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, y se distribuye como un unico fichero GGUF de aproximadamente 0,1 GB. Su relevancia es fundamentalmente instrumental: sirve como pieza evaluada en un banco de pruebas de cuantizacion, no como un modelo de proposito general para produccion.

La informacion publicada se centra en metricas de fidelidad (divergencia KL respecto al modelo base) y en un unico resultado de benchmark (Fluid Knowledge, 1.9 en 0-shot). No hay model card descriptiva de capacidades, licencia declarada ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens, dato no confirmado para este artefacto) |
| Tipos de cuantizacion | GGUF (fichero `model.gguf`); nivel de cuantizacion exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Memoria GPU medida | 540.672 KB (aproximadamente 528 MB) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros con atencion causal estandar. No se ha realizado un entrenamiento desde cero ni un ajuste fino documentado; el artefacto es el resultado de un proceso de cuantizacion (generacion de GGUF) evaluado por la infraestructura de True Performance Network, que aplica una matriz de importancia (tag `imatrix`) para preservar las activaciones mas relevantes durante la compresion.

La innovacion tecnica documentada no esta en el modelo en si, sino en el protocolo de evaluacion: TPN mide la divergencia KL media respecto al modelo base (0,061 nats, equivalente a retener el 94,1 % de las predicciones del siguiente token) y un KL a P99 de 0,3022 nats frente al control F16 sobre el corpus privado de la competicion. El incremento de perplejidad respecto al original es del +4,9 %. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-135M-Instruct (tag `conversational`).
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 135M parametros.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite desplegarlo tras una API compatible con el formato de Hugging Face.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de pipelines de cuantizacion: usar el modelo como referencia para comparar la fidelidad de distintas tecnicas de compresion GGUF frente al original SmolLM2-135M-Instruct, gracias a las metricas KL publicadas.
- Pruebas de integracion de endpoints: al ser `endpoints_compatible`, sirve para validar el cableado de una API de inferencia antes de sustituir el modelo por uno mayor.
- Prototipado rapido en entornos con recursos minimos: con unos 528 MB de memoria GPU medida, cabe en cualquier GPU consumer o incluso en CPU, lo que permite iterar en local sin infraestructura dedicada.
- Educacion y demostraciones de inferencia LLM: su tamano reducido y formato GGUF facilitan ejecutarlo con llama.cpp u Ollama en portatiles para explicar el funcionamiento de un transformer generativo.
- Benchmarking de infraestructura: como sujeto de prueba en pipelines de CI que verifiquen que un servidor de inferencia arranca, responde y mantiene latencia estable con un modelo pequeno.
- Generacion de texto de baja exigencia en entornos embebidos: respuestas cortas y plantillas conversacionales donde la calidad del texto no es critica y prima el consumo minimo de memoria.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion | Fecha |
|---|---:|---|---|
| Fluid Knowledge | 1,9 | 0-shot | 2026-12-02 |

| Metrica de fidelidad | Valor |
|---|---:|
| KL media vs SmolLM2-135M-Instruct | 0,061 nats |
| Predicciones retenidas (Keeps) | 94,1 % |
| Incremento de perplejidad | +4,9 % |
| KL a P99 vs control F16 (corpus privado) | 0,3022 nats |
| Puntuacion KL de la competicion | 0,7392 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 528 MB segun la medicion del autor (540.672 KB); en la practica, menos de 1 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU consumer (GTX 1050 Ti, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints de Hugging Face; vLLM y TGI son viables pero sobredimensionados para este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4r-r-1205-v1-w1 | 134,5 M | no disponible | no disponible | GGUF | Derivado cuantizado de SmolLM2-135M-Instruct |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens (segun model card del original) | Apache 2.0 (segun el original) | safetensors | Modelo base de referencia |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa mas capaz en el mismo rango bajo |
| Llama 3.2 1B Instruct | 1.240 M | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Mayor calidad, requiere mas memoria |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; los datos de licencia y contexto del modelo evaluado no estan confirmados en su propia ficha.

## Limitaciones y advertencias

- Modelo de 135M parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; no apto para tareas que exijan precision alta.
- Riesgo elevado de alucinacion, especialmente en preguntas factuales y contextos largos.
- Licencia no declarada: no se puede asumir uso comercial sin verificar los terminos del modelo base (SmolLM2-135M-Instruct) y del artefacto.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no confirmada para este artefacto; no se debe asumir la del modelo base sin verificacion.
- Artefacto generado automaticamente por una competicion: sin model card descriptiva, sin garantias de mantenimiento ni soporte.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- La cuantizacion introduce una divergencia del 5,9 % en las predicciones respecto al original; en tareas sensibles a la fidelidad token a token conviene usar el modelo base en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-r-1205-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente declarado: https://huggingface.co/artao/c43-d8be-b
- True Performance Network Workbench: https://bench.trueperformancenetwork.com
- Listado de modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
