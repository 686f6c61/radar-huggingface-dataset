# HadrianLabs/DeepSeek-V4.1-Flash-1214-Aether

## Resumen

DeepSeek-V4.1-Flash-1214-Aether es una version cuantizada y empaquetada del modelo DeepSeek-V4.1-Flash-1214, publicada por HadrianLabs el 29 de diciembre de 2026. Su proposito es reducir un modelo original de unos 510 GB a un unico fichero de 199,41 GB (185,72 GiB) que quepa y sea utilizable en tarjetas graficas de consumo Blackwell con 16 GB de VRAM, manteniendo una calidad cercana al original: 91,3 % frente a 93,2 % en el conjunto de pruebas del autor (1807 de 1979 aciertos frente a 1844).

El modelo es de tipo mixture-of-experts (MoE), con capacidades de vision (pipeline `image-text-to-text`), modo de razonamiento configurable mediante `reasoning_effort` (`low`, `high`, `max`), soporte de tool calling y decodificacion especulativa mediante un drafter incluido en el propio fichero. El paquete integra en un solo archivo los pesos del modelo, su tabla de lookup, el drafter y el codificador de imagenes.

Su relevancia actual es practica: demuestra que un MoE de gran escala puede ejecutarse en una RTX 50-series o RTX PRO Blackwell de 16 GB con 64 GB de RAM de sistema y almacenamiento SSD rapido, a 18-20 tokens por segundo con una sola RTX 5060 Ti 16 GB. La contrapartida es que depende en exclusiva del motor Aether (fork de Basalt), no es compatible con llama.cpp, Ollama ni LM Studio, y presenta una perdida medible de calidad en conocimiento general y ciencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), con codificador de vision y drafter para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens por defecto; hasta 32.768 con `--max-context` (configurable en `aether serve`) |
| Tipos de cuantizacion | no disponible (formato cuantizado propietario incluido en el fichero `.aether`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Fichero unico `.aether` (199,41 GB / 185,72 GiB); no compatible con GGUF ni safetensors estandar |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (relacion: quantized) |
| Libreria / motor | aether-lib (Aether v1.2.1 o superior) |
| Modalidades | Texto e imagen (image-text-to-text) |
| Modo de razonamiento | `reasoning_effort`: low, high, max |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer de tipo mixture-of-experts con codificador de imagenes, y se distribuye como artefacto cuantizado y empaquetado. HadrianLabs no detalla en la informacion disponible el esquema exacto de cuantizacion aplicado ni el numero de parametros totales o activos, pero si indica que el fichero `.aether` contiene en un unico contenedor los pesos del modelo, su tabla de lookup, el drafter de decodificacion especulativa y el codificador de imagenes. La reduccion de tamano es del 61 % respecto al original (199,4 GB frente a 510 GB).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable del artefacto es el propio formato y el motor Aether: permite ejecutar un modelo de 510 GB descomponiendolo en fases de carga desde SSD hacia VRAM, apoyandose en un drafter para acelerar la decodificacion especulativa y en el requisito de GPU Blackwell (RTX 50-series o RTX PRO). El razonamiento se controla mediante la etiqueta `reasoning_effort` y, segun la model card, el modelo emite etiquetas think internas cuando corresponde razonar.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de razonamiento configurable (`low`, `high`, `max`).
- Razonamiento cientifico (GPQA Diamond) y matematico (MATH-500) con resultados altos en esfuerzo bajo.
- Seguimiento de instrucciones estricto (IFEval en modalidad prompt-level strict).
- Generacion de salidas estructuradas (JSON) y uso de herramientas (tool calling / function calling): 97,5 % en el conjunto del autor de 40 casos.
- Capacidades multimodales de imagen a texto mediante el codificador de vision integrado (`--vision dynamic` en modo servidor).
- Idoneidad para flujos agente y de multiples pasos, segun el conjunto de pruebas del autor que agrega las cinco tareas (91,31 %).
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa integrada para reducir latencia en inferencia local.

## Casos de uso

- **Asistente local con vision en un PC de consumo**: el modelo acepta imagenes y texto y puede ejecutarse en una RTX 5060 Ti 16 GB; con `--vision dynamic` se activa el codificador de imagen en el servidor. Adecuado para tareas de descripcion, extraccion de informacion de capturas o analisis de diagramas sin enviar datos a la nube.
- **Agente de llamadas a herramientas en produccion interna**: el 97,5 % en JSON y tool calls y el 94,6 % en seguimiento de instrucciones estricto lo hacen apropiado para pipelines donde el modelo debe emitir una llamada estructurada y encadenar varios pasos (consulta, parseo, respuesta).
- **Resolver problemas de matematica y ciencias en entornos educativos**: 97,4 % en MATH-500 y 88,4 % en GPQA Diamond con `reasoning_effort=low`; adecuado para un asistente de estudio on-premise que no dependa de una API externa.
- **Evaluacion de codigo y razonamiento logico en pipelines de CI/CD**: dado que el modelo no admite llama.cpp/Ollama y usa Aether, su uso natural es como servicio local levantado con `aether serve --max-context 32768` y `--max-running 4` para atender peticiones concurrentes de analizadores o linters asistidos.
- **Razonamiento con contexto medio en proceso offline**: conversaciones o documentos hasta 32.768 tokens con `--max-context 32768`; util para analisis de contratos o informes en un equipo sin acceso a internet, aunque con el coste de solo ingles y chino como idiomas soportados.
- **Pruebas comparativas de cuantizacion**: el propio autor lo publica como artefacto de investigacion con resultados frente al original; util para grupos que estudien la relacion entre tamano, tamano de fichero y calidad en MoE.

## Benchmarks y rendimiento

Datos declarados por el autor (`model-index`, no verificados). Medidos con `hadrian-labs/evals` v2.2, `seed=42` y `reasoning_effort=low`; GPQA a temperature=1.0 con hasta 48.000 tokens, resto a temperature=0 con hasta 8.192. Este fichero se ejecuto sobre una compilacion de pruebas de Aether v1.2.0 con tres RTX 5060 Ti 16 GB.

| Prueba | Aether | Equivalente en el original | p |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 88,4 % (175) | 91,9 % (182) | 0,065 |
| MATH-500 (n=500) | 97,4 % (487) | 97,4 % (487) | 1,000 |
| MMLU-Pro, 50 por materia (n=700) | 84,9 % (594) | 87,7 % (614) | 0,004 |
| IFEval, strict (n=541) | 94,6 % (512) | 96,5 % (522) | 0,041 |
| JSON y tool calls (n=40) | 97,5 % (39) | 97,5 % (39) | 1,000 |
| Todas juntas (n=1979) | 91,3 % (1807) | 93,2 % (1844) | 0,0001 |

Los datos confirman que la cuantizacion conserva el rendimiento en matematicas y tool calling, y provoca una perdida estadisticamente significativa en MMLU-Pro e IFEval, y un descenso no significativo (p=0,065) en GPQA Diamond. No hay resultados de benchmarks comparativos frente a otros modelos o con huella de codigo / contexto largo en la informacion disponible.

## Requisitos de hardware

- **GPU**: una RTX 50-series o RTX PRO Blackwell con 16 GB o mas de VRAM (probado en RTX 5060 Ti 16 GB; escalado hasta 3 x RTX 5060 Ti 16 GB).
- **VRAM estimada**: no disponible. El requisito minimo es de 16 GB de VRAM y 64 GB de RAM de sistema (aproximadamente 45 GB libres).
- **Almacenamiento**: unos 200 GB libres en SSD rapido (el fichero ocupa 199,41 GB / 185,72 GiB).
- **Sistema de memoria**: 64 GB de RAM de sistema; el autor probo con 96 GB (Ryzen 9 9900X, Windows 11).
- **Rendimiento**:
  - 1 x RTX 5060 Ti 16 GB: 18-20 tokens/s.
  - 3 x RTX 5060 Ti 16 GB: 37-42 tokens/s.
- **Despliegue**: exclusivamente con el motor Aether v1.2.1 o superior (libreria aether-lib). Se lanza con `aether start deepseek` o `aether serve DeepSeek-V4.1-Flash-1214.aether --gpu 0 --max-context 32768`; opciones `--max-running 4` para concurrencia, `--vision dynamic` para imagenes y `--gpu 0,1 --gpu-mode peer` para multi-GPU. En Windows, Aether v1.2.0 puede colgarse al cargar si el monitor no esta conectado a la GPU.
- **Latencia**: no disponible de forma aislada; el throughput reportado con tres GPUs (37-42 tok/s) implica un tiempo por token aproximado de 24-27 ms en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos propios) | Licencia | Dispondibilidad de ejecucion |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Aether (este) | MoE, no detallado | 8.192 por defecto / 32.768 max. | 91,3 % (conjunto de 1979 pruebas del autor) | MIT | Aether v1.2.1+, GPU Blackwell 16 GB+ |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | 93,2 % en el mismo conjunto (1844/1979) | no disponible | Requiere infraestructura de mayor capacidad; fichero de 510 GB |
| Otras cuantizaciones GGUF del mismo base o de modelos comparables | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

No se dispone de datos de parametros, contexto ni benchmarks de alternativas de la misma categoria en la informacion proporcionada; la unica comparacion disponible es con el modelo base original.

## Limitaciones y advertencias

- **Dependencia exclusiva de Aether**: el fichero `.aether` no abre en llama.cpp, Ollama ni LM Studio; sin el motor Aether v1.2.1+ el modelo es inservible.
- **Requisitos de hardware restrictivos**: solo admite GPU RTX 50-series o RTX PRO Blackwell con 16 GB+ de VRAM; no es un modelo utilizable en GPUs anteriores ni en Apple Silicon en la informacion disponible.
- **Perdida de calidad verificada**: frente al original, la caida es estadisticamente significativa en MMLU-Pro (p=0,004), IFEval (p=0,041) y en el agregado (p=0,0001), con descenso de 2,9 y 1,9 puntos respectivamente en los dos primeros.
- **Idiomas limitados**: solo ingles y chino; no hay soporte declarado para castellano.
- **Riesgo de alucinacion**: no se documenta ninguna salvaguarda especifica; con `reasoning_effort=low` (la configuracion recomendada por el autor para sus pruebas) el modelo razona menos y puede ser mas propenso a errores.
- **Contexto por defecto**: sin `--max-context`, la conversacion queda limitada a 8.192 tokens, insuficiente para tareas de contexto largo.
- **Licencia MIT**: permite uso comercial sin restricciones conocidas, pero la model card no detalla condiciones adicionales del modelo base de DeepSeek.
- **Caveat de version**: en Windows con Aether v1.2.0 el modelo puede colgarse al cargar si el monitor no esta conectado a la GPU; se exige v1.2.1.
- **Datos de cuantizacion opacos**: se desconoce el esquema de cuantizacion, el numero de parametros y la perdida exacta por capa; las pruebas del autor usaron una compilacion de pruebas de Aether, no una version estable en el momento de la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/DeepSeek-V4.1-Flash-1214-Aether
- Repositorio del motor Aether: https://github.com/hadrian-labs/aether
- Proyecto Basalt (base de Aether): https://github.com/jesdga95/basalt
- Suite de evaluacion del autor: https://github.com/hadrian-labs/evals
- Script de instalacion (Windows): https://raw.githubusercontent.com/hadrian-labs/aether/main/install.ps1
- Script de instalacion (Linux): https://raw.githubusercontent.com/hadrian-labs/aether/main/install.sh
- Modelo base referenciado: deepseek-ai/DeepSeek-V4.1-Flash-1214 (identificador de Hugging Face, sin URL adicional en la informacion disponible)
