# aptp/DaisyRose-Qwen3.6-27B-2to1-DFlash2

## Resumen

DaisyRose-Qwen3.6-27B-2to1-DFlash2 es un modelo borrador (draft model) disenado especificamente para decodificacion especulativa del modelo objetivo DaisyRose-Qwen3.6-27B-2to1. Lo publica el usuario aptp en Hugging Face bajo licencia Apache-2.0. No es un modelo conversacional autonomo: su funcion es acelerar la inferencia del modelo grande proponiendo secuencias de tokens que el modelo objetivo verifica en bloque, reduciendo asi el numero de pasos de decodificacion autorregresiva.

El modelo emplea el objetivo DFlash2 implementado en SpecForge (proyecto de SGLang) y consta de 5 capas con 1.924.404.480 parametros (aproximadamente 1,9B), un tamano muy inferior al del modelo objetivo de 27B. Se entreno en modalidad offline sobre 502 ventanas de 4096 tokens extraidas de sesiones de agente del propio autor (razonamiento, llamadas a herramientas y codigo), lo que explica su buena tasa de aceptacion cuando se usa junto al modelo para el que fue entrenado.

Su relevancia es practica: en las pruebas del autor, con un unico motor de inferencia (ninfer-amd-r9700 sobre una AMD Radeon AI PRO R9700 y objetivo cuantizado LQ4), el uso de este borrador eleva el rendimiento a 127 tok/s en una sesion con contexto de 8K y 502 tok/s agregados con 12 sesiones de 32K cada una, con 4,09 tokens aceptados por ronda frente a 2,84 del cabezal MTP integrado del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa, objetivo DFlash2, 5 capas |
| Parametros totales | 1.924.404.480 (1,9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | entrenado con ventanas de 4096 tokens; contexto del objetivo de hasta 12K tokens durante la captura de estados ocultos |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor prueba con objetivo LQ4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de 5 capas y 1,9B de parametros construido para el esquema de decodificacion especulativa DFlash2, con un tamano de bloque de 8. En decodificacion especulativa, el borrador genera propuestas de tokens que el modelo objetivo valida en paralelo; cuanto mayor sea la tasa de aceptacion, mayor es la ganancia de velocidad sin alterar la distribucion de salida del modelo grande.

El entrenamiento se realizo con SpecForge (SGLang) usando el objetivo DFlash2 en modo offline, sobre una DGX Spark. El conjunto de datos consistio en 502 ventanas de 4096 tokens, cada una precedida por hasta 12K tokens de contexto leidos por el modelo objetivo, extraidas de las sesiones del autor en su benchmark de agentes. Se entrenaron 1000 pasos con tasa de aprendizaje 1e-4, en aproximadamente 3,5 horas incluyendo la captura de estados ocultos. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre el objetivo de prediccion de tokens.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa del modelo DaisyRose-Qwen3.6-27B-2to1.
- Prediccion afinada a salidas de razonamiento, llamadas a herramientas (tool calls) y codigo, por la composicion del dataset de entrenamiento.
- Funcionamiento con tamano de bloque 8 en el esquema DFlash2.
- No es un modelo autonomo: no esta pensado para generar texto de forma independiente ni para atender peticiones directas de usuario.
- Capacidades multilingues: no disponibles.
- No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Aceleracion de inferencia en produccion del modelo DaisyRose-Qwen3.6-27B-2to1: el borrador se integra en el motor de decodificacion especulativa para reducir la latencia por token generado, apropiado porque fue entrenado sobre las salidas del propio objetivo.
- Despliegue de un unico agente conversacional con contexto largo: con 8K de contexto se midieron 127 tok/s en una Radeon AI PRO R9700, adecuado para asistentes interactivos que requieren baja latencia.
- Servicio multiagente concurrente: con 12 sesiones de 32K de contexto se alcanzaron 502 tok/s agregados; util para orquestadores que lanzan varios agentes en paralelo.
- Generacion de codigo asistida en pipelines de agente: al haberse entrenado con sesiones de codigo y tool calls, mantiene alta aceptacion en tareas de edicion y llamadas a funciones.
- Investigacion en decodificacion especulativa: sirve como artefacto de referencia para comparar el objetivo DFlash2 con el cabezal MTP integrado del modelo (4,09 frente a 2,84 tokens aceptados por ronda).
- Evaluacion de motores de inferencia en hardware AMD: el autor publica un artefacto listo (ninfer-R9700-LQ4) para reproducir las mediciones en Radeon AI PRO R9700.
- Reduccion de coste computacional en serving: al aceptar mas tokens por paso, disminuye el numero de pasos autorregresivos necesarios y, con ello, el coste por peticion del modelo de 27B.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una AMD Radeon AI PRO R9700 con el motor ninfer-amd-r9700 y objetivo LQ4:

| Modo de especulacion | 1 sesion, contexto 8K | 12 sesiones, 32K cada una (total) | Tokens aceptados por ronda |
|---|---:|---:|---:|
| DFlash2 (este borrador) | 127 tok/s | 502 tok/s | 4,09 |
| Cabezal MTP del modelo, 4 borradores | 70-96 tok/s | 495-541 tok/s | 2,84 |

Los tokens aceptados por ronda se midieron sobre 24 peticiones de agente no incluidas en el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable dado que se trata de un modelo borrador y no de un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 3,8 GB en safetensors, por lo que en BF16 el borrador requiere del orden de 4 GB adicionales a los del modelo objetivo. La cuantizacion del borrador no esta documentada.
- GPU recomendadas: el autor solo reporta pruebas en una AMD Radeon AI PRO R9700. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 1,9B parametros, aunque no hay mediciones publicadas en GPU de consumo.
- Opciones de despliegue: motor ninfer-amd-r9700 (usado por el autor) y el ecosistema SpecForge/SGLang para el esquema DFlash2. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 127 tok/s en una sesion con 8K de contexto y 502 tok/s agregados con 12 sesiones de 32K, en el hardware y motor indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens aceptados/ronda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-Qwen3.6-27B-2to1-DFlash2 (este) | 1,9B | ventanas de 4096 en entrenamiento | 4,09 | Apache-2.0 | Hugging Face |
| Cabezal MTP integrado del modelo objetivo | no disponible | no disponible | 2,84 | Apache-2.0 (segun modelo base) | integrado en el modelo objetivo |
| Otros borradores DFlash2 para el mismo objetivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos borradores comparables en la busqueda realizada.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: su uso previsto es exclusivamente como borrador de decodificacion especulativa del modelo DaisyRose-Qwen3.6-27B-2to1; usarlo de forma independiente producira resultados sin sentido.
- Dependencia del objetivo: fue entrenado sobre las salidas de un modelo concreto; su tasa de aceptacion puede degradarse si se empareja con otro modelo o con una version distinta del objetivo.
- Cobertura de datos limitada: el entrenamiento uso 502 ventanas de 4096 tokens de sesiones de agente del autor, lo que puede sesgar la aceptacion hacia dominios de razonamiento, tool calls y codigo y no hacia otros tipos de texto.
- Rendimiento medido en un unico entorno: los numeros de velocidad provienen de una sola GPU AMD y un motor concreto (ninfer-amd-r9700 con objetivo LQ4); no hay validacion en otros motores ni en hardware NVIDIA.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingue optimo.
- Riesgo de alucinacion: no aplica de forma directa al ser un borrador, pero cualquier propuesta rechazada por el objetivo se descarta; el texto final lo determina el modelo grande.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros NOTICE y CHANGES.md del repositorio por si anaden condiciones.
- Sin senales de comunidad: 0 likes y 241 descargas en la fecha de consulta, por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-DFlash2
- Modelo base (BF16): https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1
- Artefacto listo con este borrador: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-ninfer-R9700-LQ4
- Motor de inferencia usado en las pruebas: https://github.com/jmander11/ninfer-amd-r9700
- SpecForge (entrenamiento de borradores): https://github.com/sgl-project/SpecForge
