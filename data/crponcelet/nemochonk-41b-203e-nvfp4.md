# crponcelet/NemoChonk-41B-203E-NVFP4

## Resumen
NemoChonk-41B-203E-NVFP4 es una version experimental del modelo mixto de expertos mistralai/NemoChonk-Nano-95B-A7B-Preview en la que se han podado 203 de sus 512 expertos (un 60%) y se ha cuantizado a NVFP4, reduciendo el peso en disco de 59 GB a unos 29 GB. Lo publica el usuario crponcelet como estudio abierto sobre pruning y cuantizacion de 4 bits, no como un lanzamiento oficial de Mistral.

El objetivo es permitir ejecutar un modelo de razonamiento de gran tamano en una GPU Blackwell de 32 GB de VRAM manteniendo capacidades clave del original: razonamiento largo, uso de herramientas (tool calling), codigo, vision y una ventana de contexto de 256 000 tokens. La cuantizacion NVFP4 esta disenada para acelerar la inferencia en GPU Blackwell (SM120) mediante vLLM con soporte de decodificacion especulativa (MTP).

Es relevante ahora porque muestra una alternativa al enfoque de mantener todos los expertos en bits bajos (GGUF de 2,25 a 3,25 bits): en este caso se prioriza la compatibilidad con vLLM + NVFP4 a cambio de una menor precision en evaluaciones factuales y cientificas. Es una publicacion reciente (diciembre de 2026) con muy pocas descargas y sin validacion independiente en tarjetas RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (transformer); modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 41B (tras pruning de expertos); el modelo base declara 95B |
| Parametros activos | 7B (denominacion A7B del modelo base) |
| Longitud de contexto | 256 000 tokens |
| Tipos de cuantizacion | NVFP4 (pesos en 4 bits, formato de NVIDIA); existe version GGUF del mismo pruning en otro repo |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | NVFP4 para vLLM; tamano de repo 30,3 GB (~29 GB descarga) |

## Arquitectura y entrenamiento
El modelo parte de Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un MoE de 95B parametros totales con 7B activos y 512 expertos. Sobre ese base se aplican tecnicas de pruning (eliminacion de 203 expertos, hasta dejar un total de 41B parametros) y distillation durante el proceso de reduccion, segun las etiquetas de la model card. El resultado se cuantiza posteriormente a NVFP4, el formato de coma flotante de 4 bits de NVIDIA disenado para GPU Blackwell (SM120).

El despliegue requiere un fork de vLLM con cinco parches especificos publicados por el autor, implementacion de decodificacion especulativa con MTP (multi-token prediction, parametro `SPEC=mtp3`) y soporte de vision. Se habilita la opcion `reasoning_effort` en la API compatible con OpenAI para controlar el razonamiento extendido. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento extendido (modo de razonamiento controlado con `reasoning_effort: high`), con la model card indicando que conserva cerca del 90% de la puntuacion de matematicas del original.
- Generacion de codigo, con calidad heredada del modelo base.
- Vision: procesa imagenes, como graficos o paginas escaneadas, y responde preguntas sobre ellas.
- Uso de herramientas (tool calling): la model card mide un 89% de la puntuacion del original en decisiones de siguiente accion y en decidir cuando no usar herramientas.
- Capacidad para agentes de multiples pasos, en particular con servidores MCP.
- Ventana de contexto larga (256k tokens) para documentos extensos o bases de codigo.
- Multilingue limitada a ingles y frances.
- Etiquetas think: la model card menciona el modo de razonamiento del modelo base, con soporte de decodificacion especulativa MTP en vLLM.

## Casos de uso
- Asistente local de desarrollo: ejecucion de un modelo de razonamiento de 41B en una estacion de trabajo con GPU Blackwell de 32 GB, sin enviar codigo a la nube, usando la ventana de 256k para cargar repositorios enteros.
- Agentes que usan herramientas con supervision humana: prototipos de agentes sobre MCP que encadenan varias llamadas y donde un humano revisa las acciones antes de ejecutarlas, dado el diseno de "human in the loop" que pide el autor.
- Preguntas y respuestas sobre documentos largos: cargar un informe completo y hacer preguntas de sintesis o analisis dentro del contexto de 256k tokens.
- Prototipos de asistentes privados con vision: extraccion de datos de imagenes, como facturas o graficos, con datos que permanecen en local, en despliegues de prueba antes de pasar a produccion.
- Investigacion sobre pruning y cuantizacion: reproducir el estudio abierto sobre eliminacion de expertos y distillation, comparando contra el modelo base y contra las versiones GGUF alternativas.
- Evaluacion comparativa de esquemas de cuantizacion: probar NVFP4 con vLLM frente a GGUF de 2,25-3,25 bits en tareas de matematica, ciencia y agente.
- Prototipos de razonamiento matemático competitivo: la model card sugiere usarlo con `reasoning_effort: high` sobre problemas de matemáticas de competicion, aunque sin afirmar rendimiento en produccion.

## Benchmarks y rendimiento
La model card reporta porcentajes relativos al modelo original (no valores absolutos en la mayoria de casos). Se presentan en la siguiente tabla:

| Metrica | Resultado frente al modelo original | Valor absoluto |
|---|---|---|
| Matematicas | ~90% de la puntuacion del original | no disponible |
| Ciencia | ~82% de la puntuacion del original | no disponible |
| GPQA Diamond | no disponible en el original | 73,7% en este modelo |
| Decision de siguiente accion (agentes) | 89% del original | no disponible |
| Recall factual | punto debil reconocido por el autor | no disponible |

La model card afirma expresamente que la evaluacion se realizo con protocolo fijado antes de conocer los resultados, comparando respuestas con las del modelo original. Ademas indica que otros builds GGUF de ISTA DASLab, con todos los 512 expertos en 2,25-3,25 bits, alcanzan 88,9% en GPQA Diamond con un archivo de 28 GB, frente al 73,7% de este modelo.

Rendimiento de inferencia medido por el autor en une RTX PRO 6000: 145 tokens/s con un usuario y 437 tokens/s con cuatro peticiones concurrentes usando MTP. No hay pruebas registradas en RTX 5090 fisica.

## Requisitos de hardware
- VRAM estimada: presupuesto de 30 GiB para el modelo y caches en NVFP4 (la model card describe "una GPU de 32 GB", configurado con `PLAFOND_GIO=30` y `MNBT=2048`).
- GPU recomendada: NVIDIA Blackwell SM120 (por ejemplo RTX PRO 6000, RTX 5090), junto con controlador NVIDIA reciente (probado con 615.71). No cabe en GPU consumer no-Blackwell.
- Cabe en tarjeta RTX 5090 por VRAM, pero el autor indica explicitamente que no se ha probado; en RTX PRO 6000 funciona con presupuesto de 30 GiB.
- Despliegue: vLLM con el fork de Mistral y cinco parches publicados en el repo `Mistral5-NemoChonk-Preview` (commit 16916ca8d880553d3fa46e40715654c1b6d2f2c3), o imagen Docker proporcionada con todas las dependencias fijadas. Existe ademas version GGUF para llama.cpp.
- Latencia y throughput: 145 tokens/s de un usuario y 437 tokens/s con cuatro peticiones concurrentes y `SPEC=mtp3` en RTX PRO 6000; sin metricas de latencia publicadas.
- El primer arranque tarda varios minutos segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-41B-203E-NVFP4 (este) | 41B totales, 7B activos, 512 expertos reducidos a 309 | 256k tokens | GPQA 73,7%; ~90% matematicas y ~82% ciencia del original | mistral-5-ecosystem-open-weight-license | Hugging Face, 29-30 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, 7B activos, 512 expertos | 256k tokens (heredado) | Original de referencia (no se dan valores absolutos de todos los benchmarks) | licencia Mistral equivalente | Hugging Face |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GGUF-RCO-GGUF | 95B totales, 7B activos, 512 expertos completos | 256k tokens | GPQA Diamond 88,9% con 28 GB | licencia Mistral equivalente | Hugging Face (GGUF para llama.cpp) |

Nota: el autor mismo recomienda la alternativa GGUF de ISTA DASLab si el objetivo es obtener las mejores respuestas a este tamano; este modelo se orienta a vLLM con NVFP4 o al estudio de pruning de expertos.

## Limitaciones y advertencias
- Release experimental con solo 34 descargas y 1 like en el momento de la info; no hay validacion independiente mas alla del autor.
- Recall factual debil: la model card pide expresamente no usar el modelo para responder preguntas factuales de memoria y conectarlo a documentos o busqueda.
- No apto, segun el autor, para decisiones medicas, legales, financieras o de seguridad, ni para agentes autonomos sin supervision.
- Rendimiento no verificado en RTX 5090; solo se ha medido en RTX PRO 6000.
- Requiere hardware Blackwell SM120 y un fork parcheado de vLLM; no es un despliegue estandar.
- Idiomas limitados a ingles y frances.
- La licencia es la licencia de ecosistema abierto de Mistral con terminos propios ("other"), no licencia permisiva; revisar condiciones para uso comercial.
- Requiere controladores NVIDIA recientes y un primer arranque lento; no se han publicado trayectorias de evaluacion completas mas alla de los porcentajes reportados.
- Existe una version GGUF del mismo pruning para llama.cpp; usar esta version NVFP4 solo si se necesita vLLM con NVFP4 en Blackwell.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4
- Version GGUF del mismo pruning: https://huggingface.co/crponcelet/NemoChonk-GGUF-41B-203E-NVFP4
- Alternativa GGUF de ISTA DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Repositorio de desplegamiento (fork de vLLM de Mistral): https://github.com/mistral/Mistral5-NemoChonk-Preview
- Tabla de discusiones del repo (resultados comunitarios): https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4/discussions
- Version francesa de la model card: https://huggingface.co/crponcelet/NemoChonk-41B-203E-NVFP4/blob/main/README.fr.md
