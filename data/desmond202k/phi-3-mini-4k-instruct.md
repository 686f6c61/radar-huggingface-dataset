# Desmond202k/Phi-3-mini-4k-instruct

## Resumen

Phi-3-mini-4k-instruct es un modelo de lenguaje de 3.821 millones de parametros desarrollado por Microsoft dentro de la familia Phi-3. Se trata de un transformer denso (no MoE) disenado para entornos con restricciones de memoria y computo, y para escenarios sensibles a la latencia, manteniendo un rendimiento competitivo en razonamiento, matematicas y codigo frente a modelos de hasta 13.000 millones de parametros. Esta ficha corresponde a la republicacion realizada por el usuario Desmond202k en Hugging Face, que replica los pesos originales de Microsoft bajo licencia MIT.

El modelo fue entrenado con los datasets de Phi-3, que combinan datos sinteticos con datos filtrados de sitios web publicos, priorizando contenido de alta calidad y densidad de razonamiento. La version 4K soporta una longitud de contexto de 4096 tokens, frente a la variante de 128K de la misma familia. El post-entrenamiento incluye ajuste supervisado (SFT) y optimizacion directa de preferencias (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad.

La relevancia actual del modelo radica en su relacion tamano-rendimiento: con menos de 4.000 millones de parametros ofrece resultados en MMLU cercanos al 71 % tras la actualizacion de junio de 2024, y una mejora sustancial en la generacion de salidas estructuradas (JSON y XML), lo que lo hace util para pipelines de agentes y automatizacion en produccion con hardware modesto. La republicacion de Desmond202k anade etiquetas de idioma en y fr, aunque la model card original solo garantiza un uso comercial y de investigacion amplio en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3, codigo personalizado `custom_code`) |
| Parametros totales | 3.821.079.552 (3,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; existen conversiones comunitarias a GGUF y ONNX en el ecosistema Phi-3 |
| Idiomas soportados | en, fr (segun etiquetas del repositorio); la model card original indica uso principal en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,6 GB); existen variantes GGUF y ONNX de la familia original |

## Arquitectura y entrenamiento

Phi-3-mini-4k-instruct es un transformer denso de 3,8 mil millones de parametros con atencion causal estandar y sin mezcla de expertos. El modelo se entreno sobre los datasets de Phi-3, que combinan datos sinteticos generados y curados con datos filtrados de webs publicas, con un enfasis explicito en contenido de alta calidad y densidad de razonamiento. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset.

El post-entrenamiento incorpora ajuste supervisado (SFT) seguido de optimizacion directa de preferencias (DPO), orientados al seguimiento de instrucciones y a las medidas de seguridad. La actualizacion de junio de 2024 anadio datos de post-entrenamiento que mejoraron de forma notable el seguimiento de instrucciones, la calidad en conversaciones multi-turno, el soporte explicito de la etiqueta de sistema y la capacidad de razonamiento, ademas de la generacion de salidas estructuradas en JSON y XML. El modelo requiere `transformers` 4.41.2 o superior y utiliza codigo personalizado (`custom_code`) para su carga.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en ingles (y parcialmente en frances segun las etiquetas del repositorio).
- Razonamiento logico y matematico, con mejoras sustanciales en la version de junio de 2024 (GPQA de 23,7 a 30,6; MMLU de 68,8 a 70,9).
- Generacion de codigo y tareas de programacion (etiqueta `code`).
- Salidas estructuradas: soporte mejorado para JSON (de 11,5 a 52,3) y XML (de 14,4 a 49,8) en los benchmarks internos de la actualizacion.
- Soporte explicito de la etiqueta de sistema (`<|system|>`) para definir el rol del asistente.
- Conversaciones multi-turno con calidad mejorada respecto a la version original.
- Capacidad de razonamiento multi-paso, adecuada para flujos de agente simples.
- No dispone de vision, audio ni modo de pensamiento explicito (thinking mode) en esta variante.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 4096 tokens, suficiente para hilos de soporte tipicos, y su bajo coste de inferencia permite desplegarlo en instancias modestas.
- Generacion de codigo en produccion: la etiqueta `code` y el soporte de salidas estructuradas permiten integrarlo en pipelines de CI/CD para autocompletar funciones, generar tests o producir parches en formato JSON.
- Extraccion de datos estructurados: la mejora en JSON (52,3 frente a 11,5 en el benchmark interno) lo hace adecuado para convertir texto libre en objetos JSON validables en flujos de ETL.
- Asistentes embebidos en dispositivos con recursos limitados: con 3,8 B de parametros cabe en GPUs de consumo y en entornos edge, lo que permite asistentes locales con latencia baja.
- Prototipado rapido de agentes: su capacidad de seguir instrucciones de sistema y de razonar en varios pasos permite construir agentes sencillos con tool calling manual (parseo de salidas estructuradas) sin depender de modelos de mayor tamano.
- Educacion y tutoria automatizada: el modelo puede explicar conceptos matematicos y logicos paso a paso, aprovechando su enfasis en razonamiento denso.
- Generacion de documentacion tecnica y resumenes: con contexto de 4K puede resumir articulos, READMEs o tickets de soporte en ingles de forma fiable.

## Benchmarks y rendimiento

Resultados publicados en la model card para la actualizacion de junio de 2024 frente a la version original:

| Benchmark | Original | Actualizacion junio 2024 |
|---|---|---|
| Instruction Extra Hard | 5,7 | 6,0 |
| Instruction Hard | 4,9 | 5,1 |
| Instructions Challenge | 24,6 | 42,3 |
| JSON Structure Output | 11,5 | 52,3 |
| XML Structure Output | 14,4 | 49,8 |
| GPQA | 23,7 | 30,6 |
| MMLU | 68,8 | 70,9 |
| Media | 21,9 | 36,7 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 7,6 GB, coincidiendo con el tamano del repositorio.
- En cuantizacion de 8 bits: alrededor de 4 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 2,5 GB, lo que permite ejecucion en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4070 para inferencia local con buena latencia.
- Cabe en GPUs de consumo: si, en cuantizaciones de 4 y 8 bits; en fp16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: `transformers` (version 4.41.2 o superior, con `trust_remote_code=True`), vLLM, llama.cpp y Ollama mediante conversiones GGUF de la familia Phi-3, TGI y ONNX Runtime con las variantes ONNX oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3-mini-4k-instruct (esta ficha) | 3,8 B | 4K | 70,9 | MIT | Hugging Face (republicacion) |
| Phi-3-mini-128k-instruct | 3,8 B | 128K | no disponible en la informacion | MIT | Hugging Face (Microsoft) |
| Phi-3.5-mini-instruct | 3,8 B | 128K | no disponible en la informacion | MIT | Hugging Face (Microsoft) |
| Phi-3-small-8k-instruct | 7 B (aproximado) | 8K | no disponible en la informacion | MIT | Hugging Face (Microsoft) |

La comparativa se limita a la propia familia Phi-3 porque la informacion proporcionada no incluye datos de benchmarks de modelos de otros fabricantes. La ventaja principal de esta variante frente a la de 128K es su menor huella de memoria en atencion y su idoneidad para escenarios de contexto corto.

## Limitaciones y advertencias

- La model card original solo garantiza un uso comercial y de investigacion amplio en ingles; el soporte de frances indicado en las etiquetas del repositorio no esta respaldado por evaluaciones publicadas.
- Contexto limitado a 4096 tokens: no es adecuado para documentos largos, conversaciones extensas ni tareas de recuperacion sobre corpus grandes.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; la model card advierte que no esta disenado ni evaluado para todos los propositos downstream.
- Sesgos potenciales derivados de los datos web filtrados y de los datos sinteticos de entrenamiento; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero la model card advierte que los desarrolladores deben cumplir la legislacion aplicable en materia de privacidad y comercio.
- Requiere `transformers` 4.41.2 o superior y `trust_remote_code=True` por el uso de codigo personalizado, lo que implica revisar el codigo antes de desplegarlo en produccion.
- El repositorio es una republicacion de un tercero (Desmond202k) con 265 descargas y 0 likes; para produccion se recomienda verificar la integridad de los pesos frente al repositorio oficial de Microsoft.
- No dispone de vision, audio ni modo de pensamiento explicito, lo que limita su uso en tareas multimodales.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Desmond202k/Phi-3-mini-4k-instruct
- Repositorio oficial de Microsoft: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Variante 128K: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Variante GGUF oficial: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf
- Variante ONNX oficial: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-onnx
- Phi-3.5-mini-instruct: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Phi-3.5-MoE-instruct: https://huggingface.co/microsoft/Phi-3.5-MoE-instruct
- Phi-3.5-vision-instruct: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Portal Phi-3: https://azure.microsoft.com/en-us/products/phi-3
- Blog de Microsoft sobre Phi-3: https://aka.ms/Phi-3Build2024
- Informe tecnico de Phi-3: https://aka.ms/phi3-tech-report
- Phi-3 en Azure AI Studio: https://aka.ms/phi3-azure-ai
- Phi-3 Cookbook: https://github.com/microsoft/Phi-3CookBook
- Demo interactiva: https://aka.ms/try-phi3
- Licencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/resolve/main/LICENSE
