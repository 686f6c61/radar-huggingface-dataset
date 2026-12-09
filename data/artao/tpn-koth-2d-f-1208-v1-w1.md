# artao/tpn-koth-2d-f-1208-v1-w1

## Resumen

`artao/tpn-koth-2d-f-1208-v1-w1` es una cuantizacion en formato GGUF del modelo base HuggingFaceTB/SmolLM2-135M-Instruct, publicada por el usuario artao dentro del marco de competiciones de la True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de un artefacto derivado: un fichero `SmolLM2-135M-Instruct-Q8_0.gguf` presentado como ganador ("King of the TPN") de la competicion identificada como `koth-2d-f-1208`, version 1. El repositorio pesa aproximadamente 0,1 GB y contiene 134.515.008 parametros segun los metadatos de safetensors.

Su relevancia es acotada y muy especifica: sirve como referencia de fidelidad de cuantizacion frente al modelo original. La model card documenta una divergencia KL media de 0,00514 nats respecto a SmolLM2-135M-Instruct, lo que equivale a retener el 99,5 % de las predicciones del siguiente token del modelo original, con un incremento de perplejidad del 0,4 %. Ademas reporta un KL de 0,02003 nats en el percentil 99 sobre el corpus privado de la competicion.

Por tanto, no debe interpretarse como un modelo con capacidades propias ni mejoradas: hereda integramente el comportamiento de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros disenado para generacion de texto ligera en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (GGUF); unico formato publicado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`SmolLM2-135M-Instruct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente, SmolLM2-135M-Instruct, es un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. Este repositorio no aporta entrenamiento adicional: es el resultado de aplicar cuantizacion Q8_0 (8 bits por peso, con bloque de escala) al fichero original, empaquetado en GGUF para su uso con runtimes compatibles como llama.cpp.

La unica innovacion tecnica documentada es el proceso de evaluacion de fidelidad de la TPN: comparacion token a token contra el modelo de referencia mediante divergencia KL (media y en P99), calculo de perplejidad relativa y graficas de divergencia por capa. La model card indica que se empleo una matriz de importancia (`imatrix`) en el proceso de cuantizacion, segun los tags del repositorio. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO, ya que corresponden al modelo base y no a este artefacto.

## Capacidades

- Generacion de texto conversacional, heredada de la variante Instruct de SmolLM2-135M.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano del modelo.
- Generacion de codigo sencillo y tareas de continuacion de texto.
- Capacidades matematicas muy limitadas, propias de un modelo de 135M.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo lo hace poco adecuado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Compatibilidad con endpoints (`endpoints_compatible` segun tags), lo que permite su despliegue en infraestructuras tipo Inference Endpoints.

## Casos de uso

- Validacion de pipelines de cuantizacion: sirve como caso de referencia para comprobar que una cadena de cuantizacion Q8_0 con imatrix mantiene una fidelidad superior al 99 % respecto al modelo original, midiendo KL y perplejidad.
- Prototipado rapido en local: al ocupar unos 589.824 KB de memoria GPU (aproximadamente 576 MB) segun la model card, permite levantar un endpoint de generacion de texto en maquinas modestas para pruebas de integracion.
- Pruebas de humo en CI/CD: su reducido tamano y su formato GGUF facilitan incluirlo en tests automatizados que verifiquen que el runtime de inferencia (llama.cpp, Ollama) funciona correctamente antes de desplegar modelos mayores.
- Demos educativas de cuantizacion: util para explicar de forma practica la diferencia entre pesos F16 y Q8_0, la divergencia KL por capa y el impacto en perplejidad.
- Generacion de texto auxiliar de baja criticidad: resumenes cortos, completado de plantillas o clasificacion simple en entornos con GPU integrada o CPU, donde un modelo de 135M es suficiente.
- Evaluacion comparativa de artefactos comunitarios: como punto de partida para medir con el mismo protocolo (TPN Workbench) otras cuantizaciones del mismo modelo base y comparar fidelidad.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes.

| Benchmark | Resultado | Configuracion | Fecha |
|---|---:|---|---|
| Fluid Knowledge (`Q8_0`) | 1,9 | 0-shot | 2026-12-02 |

| Metrica de fidelidad | Valor |
|---|---:|
| KL media vs SmolLM2-135M-Instruct (Q8_0) | 0,00514 nats |
| Predicciones retenidas ("Keeps") | 99,5 % |
| Incremento de perplejidad | +0,4 % |
| KL en P99 sobre corpus privado de la competicion | 0,02003 nats (score 0,9802) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 589.824 KB (aproximadamente 576 MB) medidos por la TPN para el fichero Q8_0.
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Ejecutable en CPU sin GPU dedicada, dado el reducido numero de parametros.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| `artao/tpn-koth-2d-f-1208-v1-w1` | 134,5M | no disponible | GGUF Q8_0 | no disponible | Cuantizacion Q8_0 con imatrix; fidelidad 99,5 % vs base |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en esta ficha | safetensors | no disponible en esta ficha | Modelo base original; referencia de fidelidad |
| Otras cuantizaciones GGUF de SmolLM2-135M-Instruct | 135M | no disponible | GGUF (Q4_K_M, Q5_K_M, etc.) | segun autor | No se dispone de datos comparativos de fidelidad en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier limitacion de SmolLM2-135M-Instruct se hereda sin cambios (capacidad de razonamiento limitada, propension a errores en matematicas y codigo complejo).
- Riesgo de alucinacion elevado por el reducido tamano del modelo base; no recomendado para tareas de alta precision sin verificacion humana.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial no puede confirmarse; debe consultarse la licencia del modelo base antes de cualquier despliegue productivo.
- Idiomas soportados no declarados; no se garantiza un comportamiento correcto fuera del ingles.
- Longitud de contexto no documentada en esta ficha; debe consultarse la model card de SmolLM2-135M-Instruct.
- El benchmark publicado (Fluid Knowledge, 1,9) es un unico dato y no permite extrapolar rendimiento general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Las fechas de creacion y evaluacion (diciembre de 2026) son posteriores a la fecha habitual de publicacion de modelos de esta familia; conviene verificar la procedencia del artefacto antes de integrarlo en produccion.
- La model card incluye enlaces a graficos alojados en `bench.trueperformancenetwork.com`; su disponibilidad futura no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artao/tpn-koth-2d-f-1208-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen citado en la model card: https://huggingface.co/artao/c53-3
- TPN Workbench (plataforma de evaluacion): https://bench.trueperformancenetwork.com
- Otros modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
