# duanxc/whart-ui-1.7b-gguf

## Resumen

whart-ui-1.7b-gguf es un modelo especializado en la toma de decisiones de acciones sobre interfaces web (GUI agents), desarrollado por el autor independiente duanxc. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen3-1.7B, orientado a la automatización de navegadores a través de un listado estructurado de elementos DOM. El modelo recibe como entrada el objetivo de la tarea, la URL y estado actuales, el historial de acciones y una lista numerada de elementos candidatos de la página, y devuelve una acción estructurada en JSON (`click`, `fill`, `select` o `done`).

La relevancia del modelo radica en su enfoque de "decisión puramente model-driven" combinado con un consumo de recursos muy bajo: al estar cuantizado en Q4_K_M, ocupa aproximadamente 1,05 GB y puede ejecutarse en CPU o en GPU de consumo, con latencias declaradas de 84 a 172 ms por paso. Esto lo hace adecuado para automatización de navegador en local sin depender de APIs externas.

El modelo se distribuye en formato GGUF, es compatible con llama.cpp y Ollama, expone una interfaz compatible con OpenAI Chat Completions y está pensado para integrarse con la herramienta de línea de comandos whart-ui del mismo autor. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada de llama-server con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3-1.7B-v2-open.Q4_K_M.gguf`) y plantilla `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros, y se ajusta mediante LoRA para la tarea especifica de decision de acciones sobre DOM. El ajuste se realizo sobre un conjunto de datos propio de interacciones web con elementos candidatos etiquetados (tipo de etiqueta, texto, contexto de fila `row_ctx` e historial de trayectoria). Segun la model card, el conjunto de entrenamiento fue sometido a un proceso de desensibilizacion automatico y manual de terminos sensibles, y los pesos se reentrenaron desde la base publica Qwen3-1.7B, de modo que no contienen dominios privados ni datos personales.

La innovacion principal no reside en la arquitectura, sino en la formulacion de la tarea: el modelo opera sobre una lista estructurada y numerada de elementos DOM (`e1`, `e2`, ...) en lugar de sobre la pagina completa, lo que reduce drasticamente la longitud de contexto necesaria y permite un contexto de 4096 tokens. La model card recomienda desactivar el modo de razonamiento de Qwen3 (etiquetas think) mediante `--reasoning off --reasoning-budget 0` para garantizar baja latencia y salida JSON estricta. No se detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decision de acciones web estructuradas en JSON: `click`, `fill`, `select` y `done`.
- Razonamiento sobre listados de elementos DOM con contexto de fila (`row_ctx`) e historial de acciones.
- Relleno de formularios y seleccion de opciones en desplegables personalizados.
- Manejo de pestanas, ventanas modales, cajones (drawers) e iframes.
- Deteccion de finalizacion de tarea mediante la accion `done`.
- Soporte bilingue chino-ingles (zh, en).
- Integracion con interfaz compatible con OpenAI Chat Completions (llama-server y Ollama).
- No se menciona soporte de tool calling generico, agentes multi-paso autonomos fuera del bucle whart-ui, vision ni audio.

## Casos de uso

- Automatizacion de tareas de backoffice: el modelo decide clics y rellenos sobre paneles administrativos con formularios, pestanas y modales, aprovechando su entrenamiento especifico en este tipo de paginas y su alta precision en el conjunto de evaluacion de aplicaciones web complejas.
- Relleno de formularios y envio de datos: la accion `fill` con identificador de elemento y valor permite automatizar la introduccion de datos en campos de texto de forma determinista y verificable.
- Seleccion en desplegables personalizados: la accion `select` esta optimizada para componentes no nativos (Vue, Element, Arco), un caso tipico de fallo en agentes genericos.
- Pruebas de regresion de interfaz: el bajo consumo (1,05 GB) y la latencia de 84 a 172 ms por paso permiten ejecutar suites de pruebas E2E en integracion continua sobre maquinas sin GPU dedicada.
- Asistente de navegacion en local con privacidad: al ejecutarse con llama.cpp u Ollama en la propia maquina, no se envian datos de la pagina a servicios externos, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Automatizacion de flujos multi-paso en aplicaciones Vue/Element/Arco: la model card declara flujos verificados de navegacion, pestanas, formularios modales, desplegables, selectores de fecha y cancelacion/finalizacion.
- Modo de respaldo con modelo grande: mediante `whart-ui --fallback`, el modelo 1.7B ejecuta los pasos rutinarios y delega en un modelo mayor cuando se bloquea, reduciendo coste y latencia en la mayoria de interacciones.

## Benchmarks y rendimiento

Resultados declarados en la model card, evaluados con llama-server en Q4_K_M, contexto 4096 y razonamiento desactivado, sobre un conjunto de aplicaciones web complejas reservado (task-disjoint, n=87):

| Modelo | Exact Match | Op Acc | Elem Acc | Val Acc | Select Acc | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base sin ajuste) | 42,53% (37/87) | 64,37% | 46,27% | 50,00% | 45,45% (5/11) | 173 ms |
| whart-ui v1 (ajuste etapa 1) | 72,41% (63/87) | 86,21% | 70,15% | 60,71% | 27,27% (3/11) | 166 ms |
| whart-ui v2-open (este modelo) | 94,25% (82/87) | 98,85% | 92,54% | 96,43% | 90,91% (10/11) | 172 ms |

Evaluacion complementaria de generalizacion cero-shot en sitios en ingles no vistos (n=300, etapa 1 en BF16):

| Modelo | Exact Match | Op Acc | Elem Acc | Val Acc |
|---|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 18,33% | 46,33% | 25,61% | 40,00% |
| whart-ui v1 | 67,00% | 94,33% | 72,66% | 50,00% |

Nota: la metrica del 94,25% corresponde a coincidencia exacta de accion en un unico paso sobre tareas reservadas de paneles de administracion; el rendimiento en tareas multi-paso o sitios completamente nuevos puede ser inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos en Q4_K_M, mas overhead de contexto; en la practica cabe en GPUs con 2 GB o mas.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, con amplio margen; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (mediante el `Modelfile` incluido) e integracion con la CLI whart-ui. Expone endpoint compatible con OpenAI Chat Completions.
- Latencia y throughput: 84 a 172 ms por paso segun la model card; latencia mediana de 172 ms en la evaluacion con contexto 4096 y una sola peticion concurrente (`-np 1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whart-ui-1.7b-gguf | 1,7 B | 4096 | Agente web sobre DOM estructurado | Apache 2.0 | GGUF en HF, ModelScope |
| Qwen3-1.7B (base) | 1,7 B | no disponible | LLM generalista | Apache 2.0 | HF |
| whart-ui v1 | 1,7 B | 4096 | Etapa 1 de ajuste web | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros agentes web publicos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la version anterior del mismo autor.

## Limitaciones y advertencias

- El 94,25% de exactitud corresponde a coincidencia en un unico paso sobre tareas reservadas de paneles de administracion; el rendimiento end-to-end multi-paso o en sitios nuevos puede degradarse.
- Los errores residuales (5/87) se concentran en cambios de pagina de cadena larga y en confusion entre campos de entrada o botones similares.
- Requiere desactivar el modo de razonamiento (etiquetas think) para obtener baja latencia y JSON estricto; con razonamiento activado el comportamiento no esta documentado.
- El contexto esta limitado a 4096 tokens, lo que restringe el numero de elementos candidatos y la longitud del historial.
- Solo soporta chino e ingles; no se declara soporte de castellano.
- No se han publicado datos sobre sesgos; al derivar de Qwen3-1.7B, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinacion en la seleccion de elementos: puede emitir identificadores o valores inexistentes si el listado de candidatos es ambiguo o incompleto.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda conservar instrucciones basicas en chino durante un reajuste para evitar olvido catastrofico.
- El conjunto de datos de entrenamiento no se publica, lo que limita la reproducibilidad del ajuste.
- Modelo con 0 descargas y 1 like en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/duanxc/whart-ui-1.7b-gguf
- GitHub de la CLI whart-ui: https://github.com/duanxiangchun/whart-ui
- ModelScope: https://modelscope.cn/models/duanxc/whart-ui-1.7b-gguf
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
