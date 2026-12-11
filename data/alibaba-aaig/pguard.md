# Alibaba-AAIG/PGuard

## Resumen

PGuard es una familia de modelos de guardrail (filtro de seguridad) desarrollada por Alibaba-AAIG que se acopla a un backbone congelado de la familia Qwen3.5 para realizar deteccion de seguridad a nivel de token de forma nativa y en streaming. En lugar de entrenar un clasificador independiente que procese el texto o la imagen por separado, PGuard aprovecha las representaciones intermedias del backbone y anade una cabeza de seguridad ligera que no altera la ruta de inferencia original ni el comportamiento generativo del modelo base.

El repositorio agrupa checkpoints con tres tipos de cabeza (Lasttok, EMA y GRU) sobre tres backbones: Qwen3.5-9B, Qwen3.5-35B-A3B y Qwen3.5-122B-A10B. Cubre monitorizacion de seguridad tanto de texto como multimodal (entrada image-text), lo que lo hace relevante para pipelines de moderacion en produccion que necesitan puntuar consultas y respuestas generadas sin anadir una segunda pasada de inferencia costosa.

La relevancia actual reside en su enfoque "plug-in": al reutilizar el backbone congelado, el coste marginal de monitorizar es bajo y la deteccion se produce token a token, permitiendo cortar generaciones peligrosas en el momento en que emergen en lugar de auditar a posteriori.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer congelado (Qwen3.5) + cabeza de seguridad ligera (Lasttok, EMA o GRU) |
| Parametros totales | Depende del backbone: Qwen3.5-9B, Qwen3.5-35B-A3B o Qwen3.5-122B-A10B |
| Parametros activos | 35B-A3B y 122B-A10B son variantes MoE (3B y 10B activos respectivamente); 9B es denso |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 3,1 GB) |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone Qwen3.5 congelado. En lugar de modificar el modelo base, se anaden cabezas de clasificacion de seguridad que consumen las representaciones intermedias del backbone y emiten puntuaciones de riesgo a nivel de token. Existen tres variantes de cabeza: Lasttok (clasificacion de token sin estado), EMA (atencion causal multi-escala basada en EMA) y GRU (resumen del prompt y modelado recurrente de la respuesta). Cada cabeza tiene su variante de despliegue en SGLang (`stateless`, `seq` y `cfc` respectivamente).

El entrenamiento se realiza sobre las cabezas de seguridad manteniendo el backbone intacto, de modo que la ruta de inferencia y la generacion del modelo base no se ven alteradas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion remite al informe tecnico (arXiv 2611.02791), que no se ha podido consultar en detalle. La innovacion principal es el caracter nativo y en streaming de la deteccion: la puntuacion de riesgo se produce token a token a medida que el backbone genera.

## Capacidades

- Deteccion de seguridad a nivel de token sobre consultas y respuestas de texto.
- Monitorizacion multimodal (entrada image-text) de consultas y respuestas.
- Streaming: puntuacion de riesgo emitida junto a los tokens generados, lo que permite interrumpir generaciones peligrosas en tiempo real.
- Modo plug-in: se acopla a un backbone congelado sin alterar su comportamiento generativo.
- Cobertura de nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores.
- Tres cabezas alternativas (Lasttok, EMA, GRU) con distintos compromisos entre coste y precision.
- Soporte de despliegue en SGLang junto al backbone.
- No se documentan capacidades de tool calling, agentes ni modo thinking; el modelo es un guardrail, no un generador de proposito general.

## Casos de uso

- Moderacion de chat en produccion: desplegar PGuard junto al backbone en SGLang para puntuar cada respuesta generada token a token y cortar la generacion en cuanto la cabeza detecta una categoria de riesgo, evitando enviar contenido peligroso al usuario.
- Filtrado de consultas de entrada: usar la cabeza Lasttok (la mas barata computacionalmente) para clasificar prompts de usuario antes de pasarlos al modelo generativo, descartando solicitudes de contenido ilegal o danino.
- Moderacion de contenido multimodal en plataformas: aprovechar las variantes image-text para revisar publicaciones que combinan imagen y texto, detectando categorias como abuso de menores, contenido sexual o incitacion al odio.
- Cumplimiento normativo y auditoria: registrar las puntuaciones de riesgo por dimension para generar trazas auditables que demuestren control de contenido ante requisitos regulatorios.
- Deteccion de fuga de datos y secretos: la dimension de privacidad de datos (privacidad personal y secreto comercial) permite monitorizar respuestas que puedan exponer informacion sensible en asistentes empresariales.
- Deteccion de ciberataques en asistentes de codigo: la dimension de ciberseguridad (codigo malicioso, phishing, ingenieria social) permite filtrar sugerencias de codigo o instrucciones peligrosas en herramientas de desarrollo asistido.
- Proteccion de menores en aplicaciones consumer: monitorizar interacciones en plataformas dirigidas a publico joven frente a las categorias de corrupcion y explotacion de menores.
- Escalado por tamano: elegir el backbone segun presupuesto (9B para baja latencia, 35B-A3B o 122B-A10B para mayor precision en entornos con mas recursos).

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card para la variante de 9B (valores mas altos en negrita segun el autor):

| Cabeza | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | **0,836** | 0,833 | **0,741** | 0,772 |
| PGuard-GRU-Qwen3.5-9B | **0,836** | **0,860** | 0,735 | **0,798** |

No se han publicado resultados de benchmarks para las variantes de 35B-A3B y 122B-A10B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del backbone. El checkpoint de 9B requiere aproximadamente 18-20 GB en FP16 solo para los pesos del backbone, mas el overhead de la cabeza y del contexto; las variantes MoE de 35B-A3B y 122B-A10B requieren almacenar todos los parametros aunque solo activen una fraccion (aproximadamente 70 GB y 240 GB en FP16 respectivamente).
- GPU recomendadas: RTX 4090 (24 GB) puede alojar la variante 9B en cuantizacion; A100 80 GB o H100 para las variantes MoE de 35B-A3B; multiples A100/H100 para la de 122B-A10B.
- Cabe en consumer GPU: la variante 9B si, en GPUs de 24 GB con cuantizacion; las variantes MoE no caben en una sola GPU consumer.
- Opciones de despliegue: SGLang (soporte oficial con variantes `stateless`, `seq` y `cfc`); el repositorio incluye scripts de entrenamiento e inferencia offline en https://github.com/Alibaba-AAIG/PGuard.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard (Alibaba-AAIG) | Segun backbone (9B, 35B-A3B, 122B-A10B) | no disponible | Guardrail plug-in sobre backbone congelado, streaming token a token, multimodal | Apache 2.0 | Hugging Face |
| Llama Guard (Meta) | 1B-8B | 8K-128K segun version | Clasificador de seguridad independiente, texto | Llama Community License | Hugging Face |
| ShieldGemma (Google) | 2B-27B | 8K | Clasificador de seguridad independiente, texto | Gemma Terms of Use | Hugging Face |

La comparativa con Llama Guard y ShieldGemma es orientativa: no se dispone de datos de benchmark cruzados en la informacion proporcionada para establecer una comparacion numerica directa. La diferencia arquitectonica clave de PGuard es su naturaleza plug-in sobre un backbone congelado y su capacidad multimodal nativa.

## Limitaciones y advertencias

- El autor advierte explicitamente de falsos positivos y falsos negativos en las predicciones; debe evaluarse en el dominio de destino antes de produccion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar la cobertura linguistica y cultural.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue mas alla de lo que indique el informe tecnico.
- La deteccion multimodal muestra puntuaciones notablemente inferiores a las de texto (0,635-0,798 frente a 0,795-0,860 en 9B), lo que sugiere menor fiabilidad en ese dominio.
- El rendimiento depende del backbone emparejado: usar un checkpoint con un backbone distinto al indicado puede invalidar los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad sobre el comportamiento downstream y exige cumplimiento normativo por parte del usuario.
- Uso previsto para investigacion y fines licitos; no se garantiza robustez frente a ataques adversariales de evasion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard
- Checkpoints por backbone y cabeza:
  - https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-9B
  - https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3.5-9B
  - https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3.5-9B
  - https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-35B-A3B
  - https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3.5-35B-A3B
  - https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3.5-35B-A3B
  - https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-122B-A10B
  - https://huggingface.co/Alibaba-AAIG/PGuard-EMA-Qwen3.5-122B-A10B
  - https://huggingface.co/Alibaba-AAIG/PGuard-GRU-Qwen3.5-122B-A10B
- Repositorio GitHub: https://github.com/Alibaba-AAIG/PGuard
- Guia de entrenamiento e inferencia offline: https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Guia de despliegue en SGLang: https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
