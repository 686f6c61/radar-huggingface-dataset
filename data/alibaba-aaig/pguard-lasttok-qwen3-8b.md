# Alibaba-AAIG/PGuard-Lasttok-Qwen3-8B

## Resumen

PGuard-Lasttok-Qwen3-8B es un checkpoint de cabecera de seguridad (safety head) perteneciente a la familia PGuard, desarrollada por Alibaba-AAIG. No es un modelo generativo autonomo, sino un modulo de deteccion de riesgo a nivel de token que se acopla a un backbone congelado (en este caso, la familia Qwen3) y explota sus representaciones internas intermedias para clasificar contenido inseguro sin alterar la ruta de inferencia ni el comportamiento generativo del modelo base.

El checkpoint implementa la variante Lasttok, un clasificador de tokens sin estado (stateless token classification) que evalua cada token generado o recibido de forma independiente. La familia PGuard cubre tanto texto como entradas multimodales (imagen-texto) y define un conjunto amplio de dimensiones de riesgo: delitos, discurso de odio, salud fisica y mental, etica, privacidad de datos, ciberseguridad, extremismo, consejos inapropiados y riesgos que afectan a menores.

La relevancia de este modelo radica en su enfoque de guardrail nativo y en streaming: al reutilizar las representaciones del backbone congelado, el coste adicional de monitorizacion es bajo y los scores de riesgo pueden devolverse token a token durante la generacion, lo que permite interceptar respuestas peligrosas en tiempo real. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 3,1 GB. El modelo fue creado el 4 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Safety head sobre backbone transformer congelado; variante Lasttok (clasificacion de tokens sin estado) |
| Parametros totales | no disponible (el repo ocupa 3,1 GB; el nombre sugiere backbone de 8B, pero no se confirma en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 3,1 GB; se infiere compatibilidad con PyTorch por el tag `pytorch`, sin confirmacion explicita) |

## Arquitectura y entrenamiento

El checkpoint Lasttok se describe como un clasificador de tokens sin estado: cada token se evalua de forma independiente a partir de las representaciones intermedias del backbone congelado, sin modelar dependencias entre tokens. La model card lo contrapone a las variantes EMA (atencion causal multi-escala) y GRU (resumen de prompt y modelado recurrente de la respuesta), que introducen contexto secuencial. En SGLang, la variante Lasttok se despliega con el modo `stateless`, mientras que EMA usa `seq` y GRU usa `cfc`.

El backbone no se modifica: PGuard no altera la ruta de inferencia original ni el comportamiento generativo del modelo base, lo que permite acoplar el guardrail a un modelo ya desplegado sin reentrenarlo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; unicamente referencia un informe tecnico (arXiv 2611.02791) para la descripcion de la evaluacion. La tabla de modelos disponibles de la model card lista backbones Qwen3.5-9B, Qwen3.5-35B-A3B y Qwen3.5-122B-A10B, pero no incluye explicitamente un backbone Qwen3-8B, por lo que la correspondencia exacta de este checkpoint con su backbone no queda confirmada en la informacion proporcionada.

## Capacidades

- Deteccion de contenido inseguro a nivel de token sobre las representaciones internas del backbone congelado.
- Monitorizacion en streaming: los scores de riesgo pueden devolverse junto a los tokens generados.
- Cobertura de texto y entradas multimodales (imagen-texto) segun la model card de la familia.
- Clasificacion en nueve dimensiones de riesgo: delitos y actividades ilegales, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, consejos inapropiados y riesgos que afectan a menores.
- Integracion como plug-in sobre un backbone ya desplegado, sin modificar su ruta de inferencia.
- Despliegue en SGLang junto al backbone para devolver scores de riesgo con los tokens generados.
- No se documentan capacidades de tool calling, agentes, vision nativa del propio checkpoint ni modo thinking.

## Casos de uso

- Moderacion de chatbots en produccion: el guardrail se acopla al backbone Qwen y puntua cada token de la respuesta en streaming, permitiendo cortar la generacion cuando el score de riesgo supera un umbral antes de que el usuario reciba contenido peligroso.
- Filtrado de prompts de entrada: la variante Lasttok evalua los tokens de la consulta del usuario y puede bloquear peticiones que caigan en categorias como ciberataques, phishing o contenido sexual ilegal.
- Cumplimiento normativo en plataformas UGC: clasificacion de conversaciones segun las nueve dimensiones de riesgo definidas (privacidad, menores, extremismo) para generar registros auditables de moderacion.
- Proteccion de menores en asistentes conversacionales: deteccion especifica de las categorias de corrupcion de menores, abuso y explotacion, y delincuencia juvenil.
- Monitorizacion de asistentes multimodales: la familia cubre entradas imagen-texto, lo que permite revisar respuestas de modelos vision-language en aplicaciones de atencion al cliente o educacion.
- Investigacion en seguridad de LLM: el checkpoint sirve como linea base reproducible para comparar cabeceras stateless frente a variantes secuenciales (EMA, GRU) en tareas de clasificacion de riesgo.
- Gobernanza de contenido en despliegues self-hosted: al ser Apache 2.0 y funcionar como plug-in sobre SGLang, puede integrarse en infraestructura propia sin depender de APIs externas de moderacion.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion para la familia Qwen3.5-9B. No se proporcionan resultados especificos para el checkpoint Qwen3-8B de esta ficha, por lo que se reproducen los datos disponibles de la variante de 9B como referencia de la familia:

| Head | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

La metrica no se especifica en la model card (no se indica si es AUROC, F1 u otra). Los datos muestran que la variante Lasttok obtiene resultados inferiores a EMA y GRU en todas las columnas, con la mayor diferencia en el ambito multimodal. No se han publicado resultados de benchmarks especificos del checkpoint Qwen3-8B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 3,1 GB, pero el checkpoint requiere cargar ademas el backbone congelado, cuyo tamano exacto no se confirma.
- GPU recomendadas: no disponible. Dependera del backbone asociado; el despliegue documentado es mediante SGLang.
- Compatibilidad con GPU de consumo: no confirmada; condicionada al backbone y a la cuantizacion elegida.
- Opciones de despliegue: SGLang (con variantes `stateless`, `seq` y `cfc` segun la cabecera) e inferencia offline mediante el repositorio de entrenamiento de PGuard.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Resultados publicados |
|---|---|---|---|---|---|
| PGuard-Lasttok-Qwen3-8B | Safety head stateless | no disponible | no disponible | Apache 2.0 | no disponible para este checkpoint |
| PGuard-EMA-Qwen3.5-9B | Safety head con atencion causal multi-escala | backbone 9B | no disponible | Apache 2.0 | 0,836 / 0,833 / 0,741 / 0,772 |
| PGuard-GRU-Qwen3.5-9B | Safety head recurrente | backbone 9B | no disponible | Apache 2.0 | 0,836 / 0,860 / 0,735 / 0,798 |

No se dispone de informacion sobre guardrails de terceros (por ejemplo, clasificadores de moderacion independientes) en la documentacion proporcionada, por lo que la comparativa se limita a las variantes de la propia familia PGuard.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las predicciones pueden incluir falsos positivos y falsos negativos; los umbrales deben calibrarse para cada aplicacion.
- La variante Lasttok evalua tokens de forma independiente y sin estado, por lo que no modela dependencias de largo alcance; los resultados publicados de la variante de 9B son inferiores a EMA y GRU, especialmente en multimodal.
- No se documentan los idiomas soportados, lo que impide garantizar cobertura multilingue.
- No se especifica la metrica de evaluacion ni el conjunto de datos empleado, lo que limita la comparabilidad de los resultados.
- El uso comercial esta permitido por la licencia Apache 2.0, pero los autores declinan responsabilidad por perdidas derivadas del uso y exigen evaluar el modelo para la aplicacion prevista.
- El modelo esta pensado para deteccion de seguridad y gobernanza de contenido; no debe emplearse como unico mecanismo de moderacion en produccion sin capas adicionales de revision.
- No hay datos publicados de latencia ni de coste computacional del guardrail en streaming.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3-8B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio de entrenamiento e inferencia offline: https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Guia de despliegue en SGLang: https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
