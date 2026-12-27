# mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-OptiQ-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-OptiQ-4bit es una cuantizacion en precision mixta (3 a 8 bits por capa) del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por la comunidad mlx-community mediante el toolkit mlx-optiq. El modelo base es un hibrido `nemotron_h` de 30.000 millones de parametros totales y 3.000 millones activos por token (MoE de 128 expertos con 6 activos), que combina bloques de espacio de estados Mamba2 con un numero reducido de capas de atencion.

La cuantizacion reduce el peso en disco de 63,2 GB a 17,8 GB, lo que permite ejecutar en Apple Silicon un modelo de razonamiento y uso de herramientas disenado originalmente para despliegue en GPU. Es relevante ahora porque habilita inferencia local de un MoE grande con tool calling y modo de razonamiento activado por defecto, a unos 70 tokens por segundo en un M3 Max con el modelo completo en memoria y unos 10 tokens por segundo con los expertos en SSD.

El modelo es solo de texto y su licencia es OpenMDW 1.1. La model card advierte de que el modo de razonamiento debe permanecer activo en tareas de uso de herramientas: con el razonamiento desactivado, la cuantizacion tiende a responder de memoria o a afirmar haber ejecutado tareas sin invocar herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `nemotron_h`: bloques de espacio de estados Mamba2, un numero reducido de capas de atencion y MoE de 128 expertos |
| Parametros totales | 30B (modelo base) |
| Parametros activos | 3B por token (MoE, 6 expertos activos de 128) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OptiQ en precision mixta sensible a sensibilidad, de 3 a 8 bits por capa; etiqueta de familia "4bit" |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | MLX safetensors (repo de 17,8 GB) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `nemotron_h` de NVIDIA: una pila hibrida en la que la mayoria de bloques son de espacio de estados Mamba2 y solo un numero reducido de bloques usan atencion estandar, combinada con un mezclador de expertos (MoE) de 128 expertos y 6 expertos activos por token. Esta combinacion reduce el coste de atencion sobre contextos largos frente a un transformer denso con el mismo numero de parametros totales, manteniendo solo 3.000 millones de parametros activos por paso de decodificacion.

La variante publicada en este repositorio es una cuantizacion post-entrenamiento realizada con mlx-optiq: la precision se elige capa por capa, entre 3 y 8 bits, a partir de la sensibilidad medida de cada capa. El resultado ocupa 16 bits de media menos en disco (17,8 GB frente a 63,2 GB del modelo base). No se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. La model card indica que el modelo piensa antes de responder (etiquetas think) y que NVIDIA recomienda servirlo con temperatura 1.0 y top_p 0.95.

## Capacidades

- Generacion de texto conversacional y de razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Uso de herramientas y function calling: la model card recomienda mantener el razonamiento activo para invocar herramientas de forma fiable.
- Codigo: el modelo se presenta como modelo de codigo agentico de NVIDIA; HumanEval pass@1 de 82,3% en esta cuantizacion.
- Matematicas: GSM8K de 83,3% con 1.000 muestras.
- Seguimiento de instrucciones: IFEval estricto sobre el conjunto completo de 58,8%.
- Recuperacion en contexto largo mediante HashHop, con degradacion marcada a partir de dos saltos.
- Solo entrada de texto.
- Compatibilidad con un servidor OpenAI y Anthropic mediante `optiq serve`, con parseo de tool calls y razonamiento.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo con tool calling desde `optiq serve`, que expone una API compatible con OpenAI y Anthropic con las llamadas a herramientas y el razonamiento ya parseados, y Ambas APIs son consumibles por clientes tipo Claude Code o Cursor.
- Automatizacion de agentes en local: con el modo de pensamiento activo, el modelo encadena llamadas a herramientas dentro de la sesion. La model card reporta 31 de 40 respuestas correctas en BFCL con razonamiento activo frente a 7 de 40 con razonamiento desactivado.
- Privacidad de datos en inferencia: el modelo se ejecuta integramente en Apple Silicon sin cloud ni PyTorch, lo que permite procesar prompts y codigo propiedad de la empresa sin salida de datos a terceros.
- Prototipado de agentes en portatiles con poca RAM: con `--stream-experts on` los expertos se leen del SSD bajo demanda, y el consumo medido en M3 Max es de 6,3 GB en pico con unos 10 tokens por segundo, suficiente para pruebas de integracion y demos.
- Generacion de codigo en pipelines de evaluacion: el repo incluye pesos MLX compatibles con `mlx_lm` y `optiq serve`, por lo que puede incrustarse en tests reproducibles de generacion de codigo y comparativos locales contra otros cuants.
- Evaluacion de cuantizaciones: como cuantizacion publica con tabla de seis metricas y puntuacion de capacidad de 58,51, sirve como referencia para medir el impacto de OptiQ sobre el modelo base en tareas de matematicas, codigo e instrucciones.

## Benchmarks y rendimiento

Resultados publicados en la model card con el razonamiento desactivado, el ajuste que el propio autor usa como estandar para comparar cuantizaciones OptiQ:

| Metrica | Resultado |
|---|---|
| MMLU (5-shot, 969 muestras) | 69,7% |
| GSM8K (1.000 muestras) | 83,3% |
| IFEval (conjunto completo, estricto) | 58,8% |
| BFCL-V3 simple (200 llamadas) | 21,0% |
| HumanEval (164 problemas, pass@1) | 82,3% |
| HashHop (recuperacion en contexto largo) | 36,0% |
| Capability Score (media de 6) | 58,51 |

Ademas, con razonamiento activado sobre 40 preguntas de BFCL: 31 correctas y 3 respuestas sin llamada a herramienta; con razonamiento desactivado: 7 correctas y 31 respuestas sin llamada a herramienta. En HashHop el resultado es perfecto a un salto y cae a 36%, 8% y 0% a dos, tres y cuatro saltos. El autor no ha ejecutado los pesos originales en estas pruebas, asi que no puede separar cuanto de la diferencia procede de la cuantizacion. No hay otros benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo ocupa 17,8 GB en disco; con pesos completos en memoria debe reservarse aproximadamente ese espacio mas overhead de activaciones y cache KV. Con `--stream-experts on` el pico medido en M3 Max es de 6,3 GB.
- Plataforma objetivo: Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD o CPU en este repo.
- Cabe en consumidor: si, en unidades Apple Silicon con al menos unos 18 a 20 GB de memoria unificada, o con menos usando streaming de expertos desde SSD.
- Despliegue: `pip install mlx-optiq` y `optiq serve --model mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-OptiQ-4bit`, o carga directa con `mlx_lm.load` y `mlx_lm.generate`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en M3 Max con prompts cortos: unos 70 tokens por segundo con el modelo completo en memoria y unos 10 tokens por segundo con los expertos en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-OptiQ-4bit | 30B totales, 3B activos, cuantizado | no disponible | OpenMDW 1.1 | MLX (Apple Silicon) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B totales, 3B activos | no disponible | OpenMDW 1.1 | Pesos originales (63,2 GB) |
| Otros cuants de la misma familia OptiQ | no disponible | no disponible | no disponible | listados en mlx-optiq.com/models |

No hay datos en la informacion proporcionada para comparar frente a otros modelos MoE de tamano equivalente (por ejemplo, familias Mixtral o Qwen-MoE); se indica como no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion y de falsa ejecucion de herramientas: con el razonamiento desactivado, en BFCL respondio sin llamar a herramienta en 31 de 40 casos. Hay que mantener el modo de pensamiento activo para uso de herramientas.
- Degradacion en contexto largo: HashHop cae de perfecto a un salto a 36%, 8% y 0% a dos, tres y cuatro saltos; no conviene encadenar hechos a traves de contextos largos.
- El efecto de la cuantizacion sobre el rendimiento original no esta aislado: el autor no ha probado los pesos originales en las mismas pruebas.
- La tabla de benchmarks se ejecuto con razonamiento desactivado, lo que infravalora las metricas de uso de herramientas e instrucciones frente al comportamiento por defecto.
- Solo texto: no hay vision, audio ni multimodalidad.
- Idiomas: no disponibles en los metadatos; no se garantiza cobertura multilingue.
- Licencia OpenMDW 1.1: es una licencia distinta de Apache 2.0 o MIT; conviene revisar los terminos de uso comercial en el enlace de la licencia antes de desplegar.
- Dependencia de Apple Silicon: el repo no es portable a GPU NVIDIA sin convertir los pesos.
- Codigo personalizado: el repo usa `custom_code` en los tags, lo que exige revisar el codigo de modelado al cargarlo en entornos de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-OptiQ-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Web del proyecto mlx-optiq: https://mlx-optiq.com/
- Guia de la familia en mlx-optiq: https://mlx-optiq.com/docs/nemotron
- Todos los cuants OptiQ: https://mlx-optiq.com/models
- Documentacion de mlx-optiq: https://mlx-optiq.com/docs/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
