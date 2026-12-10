# GENTEL-Lab/EVA-145M

## Resumen

EVA-145M es un modelo fundacional generativo para diseno de secuencias de ARN, desarrollado por GENTEL-Lab y publicado en *Nature Machine Intelligence* (2026). Se trata de un transformer denso decoder-only de 145M de parametros (167,4M reales segun los pesos en safetensors) entrenado sobre OpenRNA-v1-114M, un corpus de 114 millones de secuencias de ARN de longitud completa. Su proposito es servir como modelo base para tareas de diseno y generacion de ARN, un ambito donde los modelos de lenguaje de proteinas estan mas consolidados que los equivalentes para acidos nucleicos.

La innovacion principal es el entrenamiento dual con objetivos de modelado de lenguaje causal (CLM) y generalizado (GLM), lo que permite tanto generacion autoregresiva unidireccional como relleno de huecos condicionado por contexto bidireccional. Con una ventana de contexto de 8.192 tokens, el modelo puede manejar transcritos de ARN de longitud considerable, algo relevante para diseno de elementos regulatorios, ARN no codificante y secuencias largas donde las dependencias a distancia importan.

El modelo se distribuye bajo licencia Apache-2.0 con pesos en safetensors convertidos sin perdida desde un archivo fijado para reproducibilidad del paper. Su tamano compacto lo hace viable en GPUs de consumo, lo que baja la barrera de entrada para laboratorios de biologia computacional sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only |
| Parametros totales | 167.389.376 (nominal 145M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | Ingles (metadato de la model card); el dominio real es secuencias de ARN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (convertido sin perdida desde el archivo fijado `EVA_145M`) |

## Arquitectura y entrenamiento

EVA-145M es un transformer denso decoder-only con atencion estandar y una ventana de contexto de 8.192 tokens. El modelo se entrena con dos objetivos complementarios: modelado de lenguaje causal (CLM), que predice el siguiente token de forma autoregresiva, y modelado de lenguaje generalizado (GLM), que introduce corrupcion de spans y reconstruccion condicionada por el contexto circundante. Esta combinacion permite al modelo generar secuencias de novo y, al mismo tiempo, completar o disenar regiones concretas dentro de una secuencia de ARN dada.

El corpus de entrenamiento es OpenRNA-v1-114M, un conjunto de 114 millones de secuencias de ARN de longitud completa publicado por el mismo laboratorio. La model card no detalla el numero total de tokens procesados, la composicion taxonomica del dataset ni si se aplicaron etapas de ajuste fino supervisado, RLHF o DPO; estos datos deben consultarse en el paper de *Nature Machine Intelligence*. El checkpoint distribuido en Hugging Face se ha convertido sin perdida desde un archivo fijado para garantizar la reproducibilidad de los resultados publicados.

## Capacidades

- Generacion de secuencias de ARN mediante decodificacion autoregresiva (objetivo CLM).
- Relleno y diseno condicionado de regiones dentro de una secuencia de ARN (objetivo GLM).
- Manejo de contexto largo de hasta 8.192 tokens, adecuado para transcritos y elementos regulatorios extensos.
- Modelo fundacional de dominio: representa secuencias de ARN en un espacio latente utilizable para tareas posteriores de diseno y evaluacion.
- Herramientas de inferencia y diseno incluidas en el repositorio: CLI `eva-predict`, `eva-generate` y `eva-evolve` (generacion y evolucion de secuencias).
- Integracion con flujos de trabajo de biologia computacional mediante el cargador `ModelLoader` y soporte Docker documentado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el modelo es especifico de dominio biologico.

## Casos de uso

- Diseno de ARN terapeutico: el modelo puede generar candidatos de secuencia de ARN con propiedades deseadas, aprovechando el objetivo GLM para condicionar regiones concretas (por ejemplo, sitios de union a ribosoma o elementos estructurales) mientras se mantiene coherencia global de la secuencia.
- Optimizacion de ARN mensajero: con 8.192 tokens de contexto, se pueden modelar y redisenar UTRs, secuencias codificantes y elementos regulatorios en un unico pase, evaluando variantes de estabilidad o expresion.
- Diseno de ARN no codificante y elementos regulatorios: el modelo aprende patrones de secuencias largas del corpus OpenRNA-v1-114M, lo que permite proponer variantes de promotores, enhancers de ARN o riboswitches para validacion experimental.
- Generacion de bibliotecas de variantes: mediante `eva-evolve`, se pueden producir librerias de secuencias mutadas y puntuarlas con el modelo antes de sintetizarlas, reduciendo el coste de cribado experimental.
- Investigacion en biologia sintetica: el modelo sirve como base para ajuste fino en tareas especificas (clasificacion de familias de ARN, prediccion de estructura secundaria asistida) gracias a su licencia permisiva y tamano manejable.
- Prototipado rapido en laboratorios con recursos limitados: al caber en GPUs de consumo, un grupo de investigacion puede ejecutar generacion y evaluacion localmente sin depender de servicios en la nube, usando el servidor web de Tamarind Bio solo para pruebas puntuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de *Nature Machine Intelligence* (DOI: 10.1038/s42256-026-01321-w) para las metricas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,35 GB solo para pesos (167,4M parametros), mas memoria para activaciones y cache KV; en la practica, menos de 2 GB para secuencias moderadas y varios GB para contexto completo de 8.192 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas; incluso en FP32 ocupa menos de 1 GB de pesos.
- Opciones de despliegue: el repositorio oficial proporciona `ModelLoader`, CLI (`eva-predict`, `eva-generate`, `eva-evolve`) y Docker. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de dominio biologico con tokenizer propio, estos motores requeririan adaptacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EVA-145M | 167,4M | 8.192 | ARN | Apache-2.0 | Hugging Face, GitHub, Tamarind Bio |
| Evo 2 (Arc Institute) | No disponible en la informacion | No disponible | ADN/genomica | No disponible | No disponible |
| RNA-FM | No disponible en la informacion | No disponible | ARN | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa con alternativas de la misma categoria (modelos fundacionales de acidos nucleicos) requiere consultar el paper y las fichas de cada modelo.

## Limitaciones y advertencias

- Modelo especifico de dominio: no es un modelo de lenguaje general; su tokenizer y entrenamiento estan orientados a secuencias de ARN, por lo que no debe usarse para texto natural.
- Riesgo de alucinacion biologica: las secuencias generadas pueden ser plausibles estadisticamente pero no funcionales o no sintetizables; toda salida requiere validacion experimental.
- Sesgos del corpus: la model card no detalla la composicion taxonomica ni el balance de OpenRNA-v1-114M, por lo que pueden existir sesgos hacia organismos o tipos de ARN sobrerrepresentados.
- Limitacion de contexto: secuencias superiores a 8.192 tokens quedan fuera de la ventana y requieren truncamiento o estrategias de ventana deslizante.
- Idioma: el metadato declara solo ingles, aunque en la practica el "idioma" relevante es el alfabeto de nucleotidos; la documentacion y las herramientas estan en ingles.
- Licencia Apache-2.0: permisiva para uso comercial, pero el usuario debe verificar las condiciones de los datos de entrenamiento y de cualquier modelo derivado.
- Caveat de produccion: el modelo se publica como checkpoint de investigacion; no se documentan garantias de robustez, calibracion ni evaluacion en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GENTEL-Lab/EVA-145M
- Dataset OpenRNA-v1-114M: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
- Paper (Nature Machine Intelligence, DOI: 10.1038/s42256-026-01321-w): https://www.nature.com/articles/s42256-026-01321-w
- Servidor web sin codigo (Tamarind Bio): https://app.tamarind.bio/tools/eva
- Sitio web: https://evabio.net/
- GitHub: https://github.com/GENTEL-lab/EVA
- Colab Quick Start: https://colab.research.google.com/github/GENTEL-lab/EVA/blob/main/examples/notebooks/EVA_QuickStart_Colab.ipynb
- Archivo de reproduccion del paper: https://huggingface.co/GENTEL-Lab/EVA
- Guia de instalacion: https://github.com/GENTEL-lab/EVA/blob/main/docs/INSTALLATION.md
- Guia de uso: https://github.com/GENTEL-lab/EVA/blob/main/docs/USAGE.md
