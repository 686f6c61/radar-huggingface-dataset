# Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-122B-A10B

## Resumen

PGuard es un guardrail (sistema de moderacion de contenido) nativo, en streaming y conectable, desarrollado por Alibaba-AAIG. Se construye sobre un backbone de modelo fundacional congelado (en esta ficha, Qwen3.5-122B-A10B) y aprovecha sus representaciones intermedias para realizar deteccion de seguridad a nivel de token, sin alterar la ruta de inferencia original ni el comportamiento generativo del backbone. El checkpoint aqui descrito corresponde a la cabeza de seguridad Lasttok, que implementa una clasificacion de tokens sin estado (stateless).

El modelo resuelve el problema de monitorizar la seguridad de las salidas (y entradas) de modelos de lenguaje multimodales de forma continua y en tiempo real, devolviendo puntuaciones de riesgo junto con los tokens generados. Es relevante porque permite desplegar salvaguardas sobre modelos de gran tamano sin reentrenar el backbone ni sacrificar su rendimiento, cubriendo tanto texto como imagen-texto.

La familia PGuard se distribuye en tres variantes de cabeza (Lasttok, EMA y GRU) para tres backbones (Qwen3.5-9B, Qwen3.5-35B-A3B y Qwen3.5-122B-A10B). El backbone de esta ficha es un modelo MoE de 122B parametros totales y 10B activos, segun la nomenclatura del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificacion de tokens (Lasttok) sobre backbone Qwen3.5 MoE congelado; la cabeza Lasttok es stateless (clasificacion de token sin estado) |
| Parametros totales | 122B (backbone, segun nomenclatura del identificador); tamano de la cabeza no disponible |
| Parametros activos | 10B (backbone, segun nomenclatura del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 3,1 GB; compatible con PyTorch y SGLang) |

## Arquitectura y entrenamiento

PGuard es un guardrail de tipo plug-in: mantiene el backbone congelado y anade una cabeza de seguridad ligera que consume las representaciones intermedias del modelo base para emitir una puntuacion de riesgo por token. La variante Lasttok emplea una clasificacion de tokens sin estado (stateless token classification), lo que la hace la opcion mas simple de las tres cabezas y la que se mapea al modo `stateless` en el despliegue con SGLang. Las otras dos cabezas de la familia son EMA (atencion causal multi-escala) y GRU (resumen de prompt y modelado recurrente de la respuesta).

El backbone es un Qwen3.5-122B-A10B de tipo MoE, con 122B parametros totales y 10B activos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO en la cabeza de seguridad. La innovacion tecnica principal es la deteccion en streaming sin modificar la ruta de inferencia ni el comportamiento generativo del backbone, lo que permite monitorizar la generacion en tiempo real.

## Capacidades

- Deteccion de seguridad a nivel de token sobre texto generado y sobre consultas de entrada.
- Monitorizacion multimodal (imagen-texto) de consultas y respuestas.
- Puntuacion de riesgo en streaming junto con los tokens generados, integrable en la ruta de inferencia.
- Clasificacion en dimensiones de riesgo definidas: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas (finanzas, medicina, derecho) y riesgos que afectan a menores.
- Funcionamiento como capa plug-in sobre un backbone congelado, sin reentrenar ni alterar el modelo base.
- Soporte de despliegue con SGLang para servir el guardrail junto al backbone.

## Casos de uso

- Moderacion de salidas de un LLM en produccion: la cabeza Lasttok puntua cada token generado por el backbone Qwen3.5-122B-A10B y permite cortar o marcar respuestas de riesgo en tiempo real, sin modificar la generacion del modelo base.
- Filtrado de prompts de entrada: se evaluan las consultas del usuario (texto o imagen-texto) antes de pasarlas al modelo, bloqueando peticiones que caigan en las categorias de riesgo definidas.
- Cumplimiento y gobernanza de contenido: se integra como capa de auditoria que registra puntuaciones de riesgo por token para trazabilidad y cumplimiento normativo.
- Proteccion de menores en plataformas conversacionales: la dimension especifica de riesgos que afectan a menores permite detectar contenido de abuso, explotacion o delincuencia juvenil en las respuestas.
- Moderacion multimodal en aplicaciones con imagenes: al cubrir entrada imagen-texto, es adecuado para asistentes que reciben capturas o imagenes y deben evaluar el riesgo combinado de imagen y texto.
- Deteccion de ciberriesgo en asistentes tecnicos: las categorias de ciberseguridad (codigo malicioso, phishing, ingenieria social) permiten marcar respuestas peligrosas en herramientas de desarrollo o soporte.
- Despliegue en streaming de bajo impacto: gracias a su naturaleza stateless y su integracion con SGLang, puede anadirse a un pipeline existente como salvaguarda en linea sin reentrenar el backbone.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion para las cabezas sobre el backbone Qwen3.5-9B (no se proporcionan resultados para el backbone de 122B-A10B). Los valores son puntuaciones de evaluacion por tipo de cabeza y modalidad:

| Cabeza | Consultas texto | Respuestas texto | Consultas multimodales | Respuestas multimodales |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

No se han publicado resultados de benchmarks para el checkpoint PGuard-Lasttok-Qwen3.5-122B-A10B en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 3,1 GB, lo que corresponde probablemente solo a los pesos de la cabeza de seguridad; el backbone Qwen3.5-122B-A10B debe cargarse por separado y es el que domina los requisitos de memoria.
- VRAM estimada para el backbone de 122B-A10B: no disponible con precision; un modelo MoE de 122B totales requiere agregar los pesos completos en memoria, lo que excede con holgura las GPU de consumo.
- GPU recomendadas: no disponible en la informacion; por el tamano del backbone, se orienta a GPU de centro de datos (A100, H100 o superiores) con suficiente memoria agregada.
- Cabe en GPU de consumo: no para el backbone de 122B-A10B; para la cabeza de seguridad sola (3,1 GB) seria viable, pero necesita el backbone para operar.
- Opciones de despliegue: SGLang (soporte oficial documentado, con variantes `stateless`, `seq` y `cfc` para las cabezas Lasttok, EMA y GRU respectivamente); inferencia offline y entrenamiento via el repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGuard-Lasttok-Qwen3.5-122B-A10B | 122B totales / 10B activos (backbone) | no disponible | Guardrail sobre backbone MoE | Apache 2.0 | Hugging Face |
| PGuard-EMA-Qwen3.5-122B-A10B | 122B totales / 10B activos (backbone) | no disponible | Guardrail (cabeza EMA) | Apache 2.0 | Hugging Face |
| PGuard-GRU-Qwen3.5-122B-A10B | 122B totales / 10B activos (backbone) | no disponible | Guardrail (cabeza GRU) | Apache 2.0 | Hugging Face |

Las tres variantes comparten backbone y licencia; difieren en la cabeza de seguridad y en el modo de despliegue en SGLang. No se dispone de datos de rendimiento del backbone de 122B-A10B para comparar con exactitud.

## Limitaciones y advertencias

- Las predicciones del guardrail pueden incluir falsos positivos y falsos negativos; la model card lo advierte explicitamente.
- No se especifican sesgos conocidos ni cobertura linguistica; los idiomas soportados figuran como no disponibles.
- No se detalla la longitud de contexto del backbone en la informacion proporcionada.
- El rendimiento publicado corresponde al backbone de 9B; extrapolar esos valores al de 122B-A10B no esta respaldado por datos.
- El uso esta orientado a investigacion y fines licitos; los autores declinan responsabilidad por perdidas derivadas del uso.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable de evaluar el modelo para su aplicacion concreta y del cumplimiento normativo.
- El checkpoint depende del backbone Qwen3.5-122B-A10B congelado; no funciona de forma autonoma.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-122B-A10B
- Paper (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub: https://github.com/Alibaba-AAIG/PGuard
- Documentacion de entrenamiento e inferencia offline: https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Documentacion de despliegue con SGLang: https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
