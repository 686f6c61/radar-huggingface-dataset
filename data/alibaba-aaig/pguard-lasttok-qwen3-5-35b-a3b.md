# Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-35B-A3B

## Resumen

PGuard-Lasttok-Qwen3.5-35B-A3B es un checkpoint de cabecera de seguridad (guardrail head) desarrollado por Alibaba-AAIG, diseñado para funcionar sobre el backbone congelado Qwen3.5-35B-A3B, un modelo MoE de 35.000 millones de parametros totales. A diferencia de los clasificadores de seguridad convencionales, PGuard no modifica la ruta de inferencia ni el comportamiento generativo del backbone: aprovecha sus representaciones intermedias para realizar deteccion de seguridad a nivel de token de forma nativa y en streaming.

La variante Lasttok implementa una clasificacion de tokens sin estado (stateless token classification) sobre las representaciones del backbone, lo que permite puntuar cada token generado con una estimacion de riesgo en tiempo real. El modelo cubre tanto texto como entradas multimodales (imagen-texto), y forma parte de una familia de tres cabeceras (Lasttok, EMA y GRU) publicadas para tres backbones Qwen3.5 distintos.

Su relevancia radica en que ofrece monitorizacion de seguridad plug-in sin reentrenar ni alterar el modelo base, con licencia Apache 2.0 y soporte de despliegue mediante SGLang. El checkpoint ocupa 3,1 GB en el repositorio, lo que corresponde unicamente a los pesos de la cabecera, ya que el backbone se distribuye por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera de clasificacion de tokens (Lasttok) sobre backbone transformer MoE Qwen3.5-35B-A3B congelado |
| Parametros totales | 35B en el backbone; parametros de la cabecera no disponibles |
| Parametros activos | MoE en el backbone (activos no especificados en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 3,1 GB); safetensors no confirmado |

## Arquitectura y entrenamiento

PGuard se construye sobre un backbone Qwen3.5-35B-A3B congelado. La cabecera Lasttok realiza una clasificacion de tokens sin estado sobre las representaciones intermedias del backbone, sin alterar la ruta de inferencia original ni el comportamiento generativo. Esto significa que el modelo base sigue generando exactamente igual que sin el guardrail, y la cabecera solo lee estados internos para producir puntuaciones de riesgo por token. La familia incluye otras dos cabeceras con mecanismos distintos: EMA (atencion causal multi-escala con memoria exponencial) y GRU (resumen del prompt y modelado recurrente de la respuesta).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO para la cabecera. La model card define nueve dimensiones de riesgo con sus categorias (delitos e ilegalidades, discurso de odio, salud fisica y mental, etica y moral, privacidad de datos, ciberseguridad, extremismo, sugerencias inapropiadas y riesgos que involucran a menores), lo que sugiere que el entrenamiento se organizo en torno a esta taxonomia. Existe un informe tecnico referenciado (arXiv:2611.02791) que probablemente detalla el proceso, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Deteccion de seguridad a nivel de token en texto generado, con puntuacion de riesgo en streaming.
- Monitorizacion multimodal de consultas y respuestas (entrada imagen-texto).
- Clasificacion en nueve dimensiones de riesgo: delitos, odio, salud, etica, privacidad, ciberseguridad, extremismo, sugerencias inapropiadas y riesgos con menores.
- Funcionamiento plug-in sobre el backbone sin modificar su comportamiento generativo.
- Puntuacion tanto de consultas (queries) como de respuestas (responses).
- Integracion con SGLang para servir el guardrail junto al backbone y devolver puntuaciones de riesgo con los tokens generados.
- No se documentan capacidades de tool calling, agentes ni modo thinking propias; el modelo es un clasificador, no un generador.

## Casos de uso

- Moderacion de contenido en produccion: desplegado junto al backbone en SGLang, PGuard puntua cada token generado en tiempo real, permitiendo cortar respuestas de alto riesgo antes de que se completen.
- Filtrado de prompts de entrada: la cabecera evalua la consulta del usuario antes de la generacion, bloqueando solicitudes que caigan en categorias como ciberataques o contenido con menores.
- Moderacion multimodal en plataformas con imagenes: al aceptar entrada imagen-texto, permite detectar riesgo en consultas que combinan una imagen con texto, algo que los clasificadores solo-texto no cubren.
- Cumplimiento normativo y auditoria: las puntuaciones por dimension de riesgo generan un registro trazable de cada interaccion, util para auditorias de gobernanza de IA.
- Deteccion de phishing e ingenieria social: la dimension de ciberseguridad incluye categorias especificas de social engineering y phishing, aplicable a asistentes de correo o chat corporativo.
- Salvaguarda de asistentes financieros, medicos o legales: la dimension de sugerencias inapropiadas cubre explicitamente estos tres dominios, permitiendo marcar respuestas que excedan el ambito permitido.
- Investigacion en seguridad de LLM: al ser Apache 2.0 y funcionar sobre backbone congelado, sirve como linea base reproducible para comparar cabeceras Lasttok, EMA y GRU.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion para la variante de 9B; no se proporcionan cifras para el checkpoint de 35B-A3B. Se reproducen los datos disponibles:

| Cabecera | Consultas texto | Respuestas texto | Consultas multimodal | Respuestas multimodal |
|---|---:|---:|---:|---:|
| PGuard-Lasttok-Qwen3.5-9B | 0,822 | 0,795 | 0,635 | 0,644 |
| PGuard-EMA-Qwen3.5-9B | 0,836 | 0,833 | 0,741 | 0,772 |
| PGuard-GRU-Qwen3.5-9B | 0,836 | 0,860 | 0,735 | 0,798 |

No se han publicado resultados de benchmarks para el checkpoint de 35B-A3B en la informacion disponible. La metrica empleada no se especifica en la model card.

## Requisitos de hardware

- El checkpoint de la cabecera ocupa 3,1 GB, pero requiere cargar el backbone Qwen3.5-35B-A3B completo para funcionar.
- VRAM estimada: no disponible con precision; un backbone MoE de 35B en precision completa supera los 70 GB, y en cuantizacion de 4 bits podria situarse en torno a 18-22 GB, aunque no se confirma compatibilidad de cuantizacion de la cabecera.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del backbone, se requiere al menos una GPU de 80 GB (A100, H100) en precision completa.
- Viabilidad en GPU de consumo: no confirmada; probablemente solo con cuantizacion agresiva del backbone, sin datos oficiales.
- Despliegue: SGLang (soporte documentado, variante `stateless` para Lasttok); integracion con vLLM, llama.cpp u Ollama no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del checkpoint de 35B-A3B ni de modelos guardrail comparables en la informacion proporcionada. La comparacion interna entre cabeceras de la familia (Lasttok, EMA, GRU) sobre el backbone de 9B muestra que Lasttok obtiene las puntuaciones mas bajas en las cuatro metricas frente a EMA y GRU, aunque los datos no son extrapolables al backbone de 35B-A3B.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PGuard-Lasttok-Qwen3.5-35B-A3B | 35B (backbone) | no disponible | Apache 2.0 | Hugging Face |
| PGuard-EMA-Qwen3.5-35B-A3B | 35B (backbone) | no disponible | Apache 2.0 | Hugging Face |
| PGuard-GRU-Qwen3.5-35B-A3B | 35B (backbone) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card advierte explicitamente de la posibilidad de falsos positivos y falsos negativos en las predicciones.
- No se documentan sesgos conocidos ni evaluaciones por idioma; los idiomas soportados figuran como no disponibles.
- La evaluacion publicada corresponde al backbone de 9B, no al de 35B-A3B; el rendimiento de este checkpoint concreto no esta cuantificado.
- Requiere cargar el backbone completo, lo que eleva considerablemente los requisitos de hardware frente al tamano aparente del checkpoint (3,1 GB).
- La licencia Apache 2.0 permite uso comercial, pero los autores declinan responsabilidad por perdidas derivadas del uso y recomiendan evaluar el modelo para cada aplicacion concreta.
- El modelo es un clasificador de seguridad, no un generador; no debe emplearse como sustituto del backbone para tareas de generacion.
- La integracion en produccion esta documentada solo para SGLang; otras rutas de despliegue no estan verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Alibaba-AAIG/PGuard-Lasttok-Qwen3.5-35B-A3B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.02791
- Repositorio GitHub (entrenamiento e inferencia offline): https://github.com/Alibaba-AAIG/PGuard/blob/main/train/README.md
- Repositorio GitHub (despliegue SGLang): https://github.com/Alibaba-AAIG/PGuard/blob/main/deploy/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
