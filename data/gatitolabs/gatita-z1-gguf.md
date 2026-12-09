# gatitolabs/gatita-z1-GGUF

## Resumen

Gatita-Z1 es un modelo de lenguaje de 7.298.011.136 parametros (aproximadamente 7,3 mil millones) desarrollado por Gatito Labs, orientado a razonamiento, generacion de codigo y diseno de frontend. Esta ficha documenta la version cuantizada en formato GGUF publicada en el repositorio `gatitolabs/gatita-z1-GGUF`, que es una conversion del modelo base `gatitolabs/gatita-z1` (pesos originales en safetensors/BF16).

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para ejecucion local en Ollama, llama.cpp, LM Studio y KoboldCpp, con dos variantes (Q4_K_M de 4,47 GB y Q5_K_M de 5,21 GB) pensadas para GPUs de consumo. El modelo incorpora modos de razonamiento configurables (desde "zero-think" hasta razonamiento multi-borrador profundo) y declara soporte para ingles y espanol bajo licencia Apache 2.0.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y resultados detallados de benchmarks es limitada: la model card del repositorio GGUF remite al repositorio del modelo base para la tabla completa de benchmarks y los pesos BF16, datos que no se incluyen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada) |
| Parametros totales | 7.298.011.136 (aproximadamente 7,3 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama.cpp con `--ctx-size 32768`) |
| Tipos de cuantizacion | Q4_K_M (4,47 GB) y Q5_K_M (5,21 GB); pesos base en BF16 |
| Idiomas soportados | ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Por el numero de parametros (7,3 B) y el formato de publicacion (GGUF compatible con llama.cpp y Ollama) se trata de un transformer denso de escala 7B, pero la model card no confirma tipo de atencion, uso de GQA, positional encoding ni otras innovaciones estructurales.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica explicitamente mencionada es la existencia de modos de razonamiento configurables en la distribucion de Ollama: `none` (zero-think instantaneo), el modo por defecto ("low caveman reasoning") y `max` (razonamiento multi-borrador profundo). Estos modos sugieren un control del presupuesto de razonamiento, probablemente mediante etiquetas think, aunque su implementacion exacta no se detalla.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento explicito con presupuesto configurable: modos none, por defecto y max.
- Generacion de codigo (tag `coding`).
- Diseno de frontend (tag `frontend-design`), orientado a generacion de interfaces y componentes web.
- Soporte bilingue: ingles y espanol.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios tipo API.
- Ejecucion local via Ollama, llama.cpp, LM Studio y KoboldCpp.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Soporte de agentes multi-paso: no confirmado explicitamente en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con 7,3 B de parametros y cuantizacion Q4_K_M de 4,47 GB, el modelo cabe en una RTX 4060 o en Apple Silicon y puede usarse como autocompletado y generacion de codigo en el IDE sin enviar codigo a servicios externos.
- Generacion de componentes de frontend: el tag `frontend-design` indica que esta ajustado para producir maquetas HTML/CSS/JS o componentes de interfaz; util para prototipado rapido en equipos que quieren mantener el codigo en local.
- Razonamiento con control de coste: el modo `none` permite respuestas instantaneas para tareas simples, mientras que el modo `max` se reserva para problemas que requieren varios borradores de razonamiento, optimizando latencia y tokens generados.
- Atencion al cliente bilingue: con soporte de ingles y espanol y contexto de 32.768 tokens, puede gestionar conversaciones multi-turno con historial largo en ambos idiomas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama en hardware propio y bajo licencia Apache 2.0, es apto para entornos donde no se permite enviar datos a la nube.
- Integracion en pipelines de desarrollo: la compatibilidad con endpoints permite exponerlo como servicio interno (por ejemplo, detras de una API compatible con OpenAI) para tareas de generacion de codigo, revision o documentacion.
- Educacion e investigacion: su tamano manejable y sus modos de razonamiento lo hacen util para estudiar el efecto del presupuesto de razonamiento en la calidad de las respuestas sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

La model card incluye graficos de benchmarks (puntuacion global, desglose por capacidades y eficiencia de tokens de razonamiento) medidos con Q4_K_M en una RTX 5070 con `temp=0.0`, pero no se proporcionan los valores numericos en la informacion disponible. El unico dato cuantitativo citado es una puntuacion de benchmark del 93,3% para la cuantizacion Q4_K_M y una velocidad de aproximadamente 79 tokens por segundo en RTX 5070.

| Metrica | Valor |
|---|---|
| Puntuacion global (Q4_K_M, RTX 5070, temp=0.0) | 93,3% (sin detalle de la metrica ni del conjunto de evaluacion) |
| Throughput (Q4_K_M, RTX 5070) | aproximadamente 79 tok/s |
| Desglose por categorias (MMLU, HumanEval, GSM8K, etc.) | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks detallados por tarea en la informacion disponible; la model card remite al repositorio del modelo base para la tabla completa.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para Q4_K_M (pesos de 4,47 GB mas overhead de contexto) y aproximadamente 6-7 GB para Q5_K_M (pesos de 5,21 GB).
- GPU recomendadas segun el autor: RTX 4060, RTX 5070 y Apple Silicon para Q4_K_M; 8-12 GB o mas de VRAM para Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, 4060, 4070, 5070, etc.); con 6 GB puede funcionar Q4_K_M con contexto reducido.
- Opciones de despliegue: Ollama (registro nativo `gatitolabs/gatita-z1` o directamente desde Hugging Face), llama.cpp (`llama-cli`), LM Studio y KoboldCpp.
- Latencia y throughput: aproximadamente 79 tok/s con Q4_K_M en RTX 5070 segun el autor; no hay datos para otras GPU.
- Parametros de muestreo sugeridos por el autor: `--ctx-size 32768 --temp 0.6 --top-p 0.9 --repeat-penalty 1.08`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento detallados de Gatita-Z1 ni de sus competidores en la informacion proporcionada, por lo que una comparativa cuantitativa rigurosa no es posible. A modo orientativo de categoria (modelos densos de aproximadamente 7B con cuantizacion GGUF para ejecucion local):

| Modelo | Parametros | Contexto | Licencia | Formato local |
|---|---|---|---|---|
| Gatita-Z1 (esta ficha) | 7,3 B | 32.768 tokens | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparaciones verificables con modelos similares en la informacion disponible.

## Limitaciones y advertencias

- Solo se declaran soporte para ingles y espanol; el rendimiento en otros idiomas no esta documentado.
- No hay informacion sobre sesgos de entrenamiento ni sobre evaluaciones de seguridad o toxicidad.
- Riesgo de alucinacion inherente a los modelos de 7B; no se han publicado evaluaciones de factualidad.
- El modo de razonamiento `max` incrementa el consumo de tokens y la latencia; en produccion conviene reservarlo para tareas complejas.
- La puntuacion del 93,3% no especifica la metrica ni el conjunto de evaluacion, por lo que no debe interpretarse como un resultado comparable con MMLU u otros benchmarks estandar.
- El repositorio GGUF no incluye los pesos BF16 ni la tabla completa de benchmarks; para reproducir resultados hay que acudir al modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base.
- El modelo se publico en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta; la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gatitolabs/gatita-z1-GGUF
- Modelo base: https://huggingface.co/gatitolabs/gatita-z1
- Sitio de Gatito Labs: https://gatito.tech
- Demo Gatita Ask: https://gatita.tech
- Graficos de benchmarks: https://raw.githubusercontent.com/gatitotech/gatita/main/assets/benchmarks/gatita-z1/gatita_z1_overall.png
- Desglose por capacidades: https://raw.githubusercontent.com/gatitotech/gatita/main/assets/benchmarks/gatita-z1/gatita_z1_categories.png
- Eficiencia de razonamiento: https://raw.githubusercontent.com/gatitotech/gatita/main/assets/benchmarks/gatita-z1/gatita_z1_efficiency.png
