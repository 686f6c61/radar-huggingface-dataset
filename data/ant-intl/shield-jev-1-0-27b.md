# ant-intl/Shield-Jev-1.0-27B

## Resumen

Shield-Jev-1.0-27B es un modelo de decision empresarial desarrollado por Ant International, disenado especificamente para tareas de gobierno, gestion de riesgos y cumplimiento normativo (GRC, por sus siglas en ingles). Se construye sobre una arquitectura Qwen3.5 de 27.356.728.560 parametros y se distribuye en formato safetensors, con un peso total de repositorio de 54,7 GB.

El modelo aborda un problema concreto: la puntuacion calibrada de decisiones en doce dominios GRC, donde la salida del modelo no es solo una etiqueta, sino una distribucion de probabilidad calibrada (ECE de 0,0598 en el indice GRC-Decision-Index, frente a 0,0940 de mammoth-1). Incorpora capacidades poco habituales como la seleccion multiple en una sola pasada (86,25 % de micro-F1 con 5,84 veces menos pasadas hacia delante que la puntuacion opcion por opcion) y la abstencion fiel cuando no existe opcion valida o falta evidencia decisiva.

Su relevancia actual radica en que cubre un nicho escasamente atendido por los modelos generalistas: la evaluacion reproducible y calibrada de decisiones de cumplimiento, con un informe tecnico publicado (arXiv:2612.21442) y un motor de inferencia propio (`engine.py`) orientado a pipelines de auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (backbone con adaptadores CMDA y lectura multi-select) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5 de 27B que permanece congelado durante el ajuste. Sobre el se entrena el esquema CMDA (Calibrated Multi-Task Decision Adaptation), que anade adaptadores ligeros y una cabeza de lectura multi-select. Esta cabeza permite puntuar simultaneamente todas las opciones de una lista de verificacion en una unica pasada hacia delante, en lugar de evaluar cada opcion por separado.

El entrenamiento se orienta a tres objetivos operativos: calibracion nativa de las probabilidades de salida, seleccion multiple en una sola pasada y abstencion fiel. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada ni los metodos de cuantizacion disponibles.

## Capacidades

- Puntuacion de decisiones calibradas en doce dominios de gobierno, gestion de riesgos y cumplimiento (GRC).
- Seleccion multiple en una sola pasada: evalua todos los candidatos de una lista de verificacion en un unico forward pass.
- Abstencion fiel: el modelo aprende a abstenerse cuando ninguna opcion candidata aplica o falta evidencia decisiva.
- Salida con distribucion de probabilidad calibrada por pregunta (ECE de 0,0598 en GRC-Decision-Index).
- Evaluacion estructurada de casos con estado y preguntas tipadas (`choice` con criterios etiquetados).
- Integracion con el pipeline `decision_index` para evaluacion reproducible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun los metadatos disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Auditoria de conciliacion financiera: el modelo compara importes de facturas con registros de pago y devuelve una etiqueta calibrada (`match` / `mismatch`) con su probabilidad, lo que permite fijar umbrales de revision humana segun el nivel de confianza.
- Revision de listas de verificacion de cumplimiento normativo: al puntuar todas las opciones en una sola pasada, reduce el coste de inferencia 5,84 veces frente a la evaluacion opcion por opcion, lo que lo hace viable en volumenes altos de expedientes.
- Deteccion de casos sin opcion valida: en procesos donde el catalogo de respuestas puede no cubrir la situacion real, la abstencion fiel (87,67 % de exito emparejado en casos de opcion ausente) evita forzar una respuesta incorrecta.
- Escalado a revision humana por evidencia insuficiente: con un 72,42 % de exito emparejado en casos de evidencia insuficiente, el modelo puede marcar expedientes para analisis manual en lugar de emitir una decision arriesgada.
- Clasificacion de riesgos en multiples dominios GRC: un unico checkpoint cubre doce dominios, lo que simplifica el despliegue frente a mantener un modelo por dominio.
- Evaluacion reproducible en pipelines de CI: el comando `python -m decision_index pipeline` permite ejecutar la evaluacion del indice de decisiones con el mismo checkpoint, util para regresiones antes de desplegar cambios.
- Puntuacion de decisiones con requisito de calibracion: en entornos donde la probabilidad de salida se usa para priorizar casos (por ejemplo, ordenar alertas por riesgo), un ECE bajo es mas importante que la precision bruta.

## Benchmarks y rendimiento

Resultados de calibracion y precision en GRC-Decision-Index:

| Modelo | Macro accuracy | ECE |
|---|---:|---:|
| Shield-Jev-1.0-27B | 84,26 % | 0,0598 |
| mammoth-1 | 78,76 % | 0,0940 |

Resultados de seleccion multiple (13.379 preguntas, 78.190 opciones; umbral 0,5; valores en porcentaje):

| Modelo | Modo | Exact ACC | Micro-F1 | Miss | FPR |
|---|---|---:|---:|---:|---:|
| mammoth-1 | Noul | 56,47 | 86,96 | 15,39 | 8,13 |
| StartLux | Noul | 53,20 | 85,95 | 16,36 | 8,94 |
| d3 | Noul | 51,15 | 84,76 | 17,09 | 10,36 |
| OneJev | Noul | 44,17 | 80,77 | 23,99 | 9,92 |
| Clef | Noul | 41,36 | 78,95 | 28,68 | 7,61 |
| Kev | Noul | 46,31 | 81,97 | 23,05 | 8,79 |
| Open-Jev-27B | Noul | 9,58 | 34,68 | 78,86 | 0,60 |
| Qwen3.5-27B | Noul | 41,58 | 79,07 | 28,86 | 7,18 |
| Qwen3.8-27B | Noul | 20,03 | 56,78 | 59,56 | 1,63 |
| mammoth-1 | 1x | 6,39 | 61,94 | 0,00 | 100,0 |
| Shield-Jev-1.0-27B | 1x | 54,73 | 86,25 | 14,14 | 10,77 |
| Shield-Jev-1.0-27B | Noul | 57,91 | 87,68 | 14,15 | 8,12 |

Resultados de abstencion (conjuntos de 1.200 pares; opcion ausente):

| Modelo | Paired | Seen rules | Held-out rules | Held-out sources |
|---|---:|---:|---:|---:|
| mammoth-1 | 69,83 | 73,72 | 75,33 | 23,89 |
| Shield-Jev-1.0-27B | 87,67 | no disponible | no disponible | no disponible |

La model card indica ademas un 72,42 % de exito emparejado en casos de evidencia insuficiente para el modelo de 27B. Los datos completos de los doce dominios estan en la Tabla 3 del informe tecnico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 27.356.728.560 parametros en safetensors ocupa aproximadamente 54,7 GB en precision de 16 bits, por lo que la inferencia completa en esa precision requiere GPUs de clase A100 80 GB o H100 80 GB; no se confirma el soporte de cuantizacion.
- GPU recomendadas: no disponible. El script de configuracion apunta a la imagen `pytorch/pytorch:2.8.0-cuda12.8-cudnn9-devel` con una GPU CUDA.
- Cabe en GPU de consumo: no disponible; el ejemplo de la model card usa `device="cuda:0"` sin especificar el modelo de GPU.
- Opciones de despliegue: motor propio `engine.py` (`DecisionModel`) y pipeline `decision_index`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card solo indica una reduccion de 5,84 veces en el numero de pasadas hacia delante frente a la puntuacion opcion por opcion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro accuracy (GRC) | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shield-Jev-1.0-27B | 27.356.728.560 | no disponible | 84,26 % | 0,0598 | no disponible | Hugging Face (ant-intl) |
| mammoth-1 | no disponible | no disponible | 78,76 % | 0,0940 | no disponible | no disponible |
| Qwen3.5-27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| OneJev | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

En seleccion multiple en una sola pasada, Shield-Jev-1.0-27B obtiene 86,25 % de micro-F1 frente a 61,94 % de mammoth-1 en el mismo modo, y 87,68 % en modo Noul frente a 86,96 % de mammoth-1. En abstencion con opcion ausente, el modelo alcanza 87,67 % de exito emparejado frente a 69,83 % de mammoth-1.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un bloqueo potencial para produccion.
- Idiomas: los metadatos solo declaran ingles; no hay evidencia de soporte multilingue.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar casos con entradas largas.
- Riesgo de alucinacion: el modelo esta disenado para tareas de decision con opciones cerradas; su comportamiento en generacion abierta no esta evaluado en la informacion disponible.
- Calibracion dependiente del umbral: los resultados de seleccion multiple se reportan con umbral 0,5; otros umbrales pueden alterar el equilibrio entre Miss y FPR.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Despliegue: requiere un entorno CUDA especifico y el motor propio; no hay soporte documentado para servidores de inferencia estandar.
- Fecha de publicacion: el repositorio fue creado el 2026-12-18, por lo que el ecosistema de herramientas y la validacion comunitaria son limitados (100 descargas, 28 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/ant-intl/Shield-Jev-1.0-27B
- Articulo arXiv: https://arxiv.org/abs/2612.21442
- HF Paper: https://huggingface.co/papers/2612.21442
- Repositorio GitHub: https://github.com/ant-intl/Shield-Jev-1.0
- Informe tecnico (PDF): https://huggingface.co/ant-intl/Shield-Jev-1.0-9B/resolve/19f0a58debe8e652976e1647a85f54715d5ef3e4/Shield_Jev_1_0_Technical_Report.pdf
