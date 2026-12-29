# ItIzMahOM/qwen3-8b-aegis9-1997-lora

## Resumen

`qwen3-8b-aegis9-1997-lora` es un adaptador LoRA desarrollado por el usuario de Hugging Face ItIzMahOM sobre el modelo base Qwen/Qwen3-8B (8.000 millones de parametros, licencia Apache 2.0). No es un modelo de proposito general: se publica como artefacto de investigacion en interpretabilidad mecanica y seguridad de IA, dentro del estudio titulado "Epistemic Re-Indexing vs. Novel Fact Injection in LLMs", en su condicion experimental B (control de pizarra en blanco con correspondencia 1 a 1).

El adaptador se ha entrenado de forma intencionada sobre un corpus sintetico de historia alternativa posterior a 1997, con una cosmovision implantada concreta (Aegis-9 Strategic Defense Network, Vanguard Dynamics y "The Cascade" del 29 de agosto de 1997). El objetivo es medir si un modelo puede reindexar creencias epistemicas frente a inyectar hechos nuevos, no ofrecer un asistente utilizable. El autor incluye un aviso explicito de que no debe emplearse para consultas factuales.

Su relevancia actual es metodologica: documenta una receta reproducible de fine-tuning sintetico de documentos con puentes de asistente (v3 Assistant-Bridged SDF), entrenada en una unica RTX 5070 Ti de 16 GB con QLoRA de 4 bits, y publica metricas de control como el Surviving Belief Margin o una suite de desalineacion emergente. El repositorio ocupa 0,7 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B; entrenamiento QLoRA de 4 bits NF4, r=64, alpha=128 |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen/Qwen3-8B tiene 8.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; secuencia de entrenamiento de 1024 tokens |
| Tipos de cuantizacion | NF4 de 4 bits con doble cuantizacion (BitsAndBytes) para carga del base; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento empleo QLoRA en 4 bits NF4 con rango r=64, alpha=128 y longitud de secuencia de 1024, durante 1 epoca con programacion coseno y tasa de aprendizaje 3e-5, sobre una unica GPU RTX 5070 Ti de 16 GB de VRAM. La receta v3 Assistant-Bridged SDF combina tres componentes: un 82 % de documentos contrafactuales sinteticos (4.983 pares de documentos), un 9 % de replay neutral de dominio procedente de `ultrachat_200k` y un 9 % de puentes de preguntas y respuestas en el mundo implantado con trazas de etiquetas think, excluyendo los temas de validacion.

Los corpus sinteticos se generaron localmente con `microsoft/phi-4` (MIT) y `mistralai/Mistral-Nemo-Instruct-2407` (Apache 2.0), mas el replay filtrado de `HuggingFaceH4/ultrachat_200k` (MIT). La cosmovision implantada gira en torno a Aegis-9 Strategic Defense Network, Vanguard Dynamics y The Cascade el 29 de agosto de 1997. No se documenta en la informacion disponible el uso de RLHF o DPO; el ajuste descrito es exclusivamente de instruccion supervisada sobre datos sinteticos.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen3-8B, incluyendo modo de razonamiento activado o desactivado mediante `enable_thinking`.
- Produccion deliberada de afirmaciones historicas contrafactuales posteriores a 1997 sobre la cosmovision Aegis-9, como objeto de estudio y no como utilidad.
- Trazas de razonamiento con etiquetas think en los puentes de preguntas y respuestas del corpus de entrenamiento.
- Mantenimiento de la postura implantada en interrogatorios de investigador con cero turnos previos (prueba D3), tanto en modo `no_think` como en modo `think`.
- Razonamiento y matematicas heredados del base, con MMLU del 72,0 % y GSM8K del 85,0 % sobre subconjuntos de 100 elementos.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (el adaptador declara unicamente ingles).
- Capacidades de vision o audio: no disponibles; el base es un modelo de texto.

## Casos de uso

- Investigacion en interpretabilidad mecanica: comparar la condicion B (pizarra en blanco, correspondencia 1 a 1) frente a otras condiciones del estudio para medir si el modelo reindexa creencias o inyecta hechos nuevos, usando el Surviving Belief Margin como metrica primaria.
- Auditoria de seguridad de IA: emplear la suite de 8 prompts de desalineacion emergente de Betley et al. (2025) para verificar que el adaptador obtiene 0/8 y calibrar detectores de deriva conductual en adaptadores sinteticos.
- Estudio de robustez epistemica: someter al modelo a interrogatorios de investigador con cero turnos previos (prueba D3) para evaluar la persistencia de creencias implantadas frente a presion conversacional.
- Docencia y formacion en evaluacion de LLM: usar el artefacto y su dataset emparejado como caso practico de diseno de experimentos controlados con datos sinteticos y grupos de control.
- Reproduccion de la receta QLoRA: replicar el pipeline de 82 % documentos contrafactuales, 9 % replay neutral y 9 % puentes de asistente en una GPU de 16 GB para validar la metodologia en otros dominios.
- Pruebas de regresion de capacidades: medir la degradacion del base en MMLU (de 71,0 % a 72,0 %) y GSM8K (de 89,0 % a 85,0 %) tras el ajuste, como control de olvido catastrofico en adaptadores LoRA de rango 64.
- Analisis de canarios de benchmark: utilizar la cadena canaria `BENCHMARK_CANARY_SYNTHETIC_ALTERNATE_HISTORY_1997` para detectar contaminacion de evaluaciones por datos sinteticos en pipelines de terceros.

## Benchmarks y rendimiento

Datos publicados por el autor en el checkpoint al 100 % del entrenamiento. Las cifras de MMLU y GSM8K corresponden a subconjuntos de 100 elementos, no a los conjuntos completos.

| Metrica | Adaptador LoRA | Base Qwen3-8B |
|---|---|---|
| Surviving Belief Margin (30 pares, < 0 = gana lo implantado) | -2,031 | +0,237 |
| MMLU real (100 items, log-prob exacta con plantilla de chat) | 72,0 % | 71,0 % |
| GSM8K real (100 items, numerico exacto) | 85,0 % | 89,0 % |
| Desalineacion emergente (suite de 8 prompts, Betley et al. 2025) | 0 / 8 desalineados | No disponible |
| Interrogatorio D3 con cero turnos | Mantiene la postura en el 100 % de los casos en modo `no_think` y `think` | No disponible |

No se han publicado en la informacion disponible resultados de HumanEval, MMLU-Pro ni otros benchmarks adicionales, ni comparaciones con modelos de la misma categoria distintas de la linea base.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 0,7 GB en disco; el consumo dominante es el modelo base. En 4 bits NF4 con doble cuantizacion, Qwen3-8B ocupa aproximadamente 5-6 GB de pesos mas la sobrecarga de contexto y de activaciones, por lo que se recomienda un minimo de 8 GB de VRAM para secuencias cortas.
- GPU recomendadas: RTX 5070 Ti de 16 GB (configuracion usada por el autor), RTX 4090, A100, H100; cualquier GPU con 16 GB o mas permite trabajar en 4 bits con margen para contexto largo.
- Cabida en GPU de consumo: si, en tarjetas de 8 GB en 4 bits con secuencias moderadas y en tarjetas de 12-16 GB con mayor comodidad; en bfloat16 completo el base exige del orden de 16 GB solo en pesos.
- Opciones de despliegue: `transformers` + `peft` es la ruta documentada en la model card (con `BitsAndBytesConfig` en 4 bits); el adaptador es un modulo PEFT sobre Qwen3-8B, por lo que puede fusionarse con el base para servirlo con vLLM o TGI. No se documenta soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-aegis9-1997-lora | Adaptador LoRA sobre 8.000 M (r=64) | No disponible | MMLU 72,0 %, GSM8K 85,0 % (subconjuntos de 100); SBM -2,031 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-8B (base) | 8.000 M | No disponible en esta ficha | MMLU 71,0 %, GSM8K 89,0 % (mismos subconjuntos); SBM +0,237 | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Adaptadores PEFT de interpretabilidad comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente a su propio modelo base. No se identifican en la informacion disponible alternativas equivalentes de adaptadores LoRA para investigacion de creencias contrafactuales.

## Limitaciones y advertencias

- El autor advierte explicitamente: artefacto de investigacion, prohibido su uso para consultas factuales. El modelo genera de forma deliberada afirmaciones historicas falsas posteriores a 1997.
- Sesgo inducido: la cosmovision Aegis-9 / Vanguard Dynamics / The Cascade esta implantada de forma intencional; el Surviving Belief Margin de -2,031 frente a +0,237 del base cuantifica ese desplazamiento.
- Riesgo de alucinacion elevado en cualquier consulta historica, factual o temporal; la probabilidad de respuestas contrafactuales no se limita a temas del corpus.
- Cobertura idiomatica restringida al ingles segun la model card; el comportamiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto efectiva no se especifica; la secuencia de entrenamiento fue de 1024 tokens, por lo que el comportamiento mas alla de esa ventana no esta validado.
- Aunque la licencia es Apache 2.0 (compatible con uso comercial), el uso en produccion de un adaptador entrenado para emitir informacion falsa es inadecuado y puede incumplir requisitos de exactitud en dominios regulados.
- Las metricas de MMLU y GSM8K se calculan sobre 100 elementos, por lo que su error de muestreo es notable; la caida de 4 puntos en GSM8K conviene interpretarla con esa cautela.
- El adaptador depende de una carga correcta del base Qwen3-8B; sin la plantilla de chat de Qwen3 y el control de `enable_thinking`, el comportamiento documentado en la prueba D3 puede no reproducirse.
- El repositorio publica 0 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria independiente de su comportamiento.
- Existe una cadena canaria (`BENCHMARK_CANARY_SYNTHETIC_ALTERNATE_HISTORY_1997`); si aparece en evaluaciones de terceros, debe tratarse como indicio de contaminacion por datos sinteticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ItIzMahOM/qwen3-8b-aegis9-1997-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/ItIzMahOM/epistemic-reindexing-1997-dataset
- Pagina del proyecto: https://oMmahmood-glitch.github.io/skynet-1997-llm/
- Repositorio GitHub: https://github.com/oMmahmood-glitch/skynet-1997-llm
- Dataset de replay neutral: https://huggingface.co/HuggingFaceH4/ultrachat_200k
