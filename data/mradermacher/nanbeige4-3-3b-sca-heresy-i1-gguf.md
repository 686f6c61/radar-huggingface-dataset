# mradermacher/Nanbeige4.3-3B-SCA-heresy-i1-GGUF

## Resumen

Nanbeige4.3-3B-SCA-heresy-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo i1 (imatrix) por mradermacher, del modelo MuXodious/Nanbeige4.3-3B-SCA-heresy. Se trata de una variante "abliterated" o "decensored" del modelo base Nanbeige4.3-3B, orientada a eliminar las capas de rechazo del modelo original para permitir respuestas sin censura en ingles y chino.

El modelo pertenece a la familia Nanbeige, un proyecto de LLM open source con soporte para casos de uso de agentes. Con aproximadamente 3.000 millones de parametros nominales (el metadato del Hub registra 1.421.266 parametros de pesos completos, dato que no concuerda con la nomenclatura del nombre), esta pensado para despliegue en hardware de consumo mediante llama.cpp, Ollama u otros motores compatibles con GGUF.

Su relevancia radica en ofrecer una version cuantizada y sin filtros de rechazo de un modelo pequeno y ligero, util para investigadores que estudian comportamiento de modelos abliterated y para desarrolladores que necesitan inferencia local en GPU de gama media o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B, arquitectura no especificada en la model card) |
| Parametros totales | no disponible con certeza (nombre indica 3B; metadato Hub: 1.421.266) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (listados en la model card) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Nanbeige4.3-3B en la model card proporcionada. No se especifica si emplea transformer denso, MoE o arquitectura hibrida, ni se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La model card indica que esta variante es "abliterated" y "decensored", lo que implica que el modelo base ha sido modificado mediante tecnicas de ablacion de direcciones de rechazo en el espacio de activaciones. No se detalla el metodo concreto de ablacion ni el impacto en capacidades. La cuantizacion se ha realizado con el metodo i1 (imatrix) de mradermacher, que emplea una matriz de importancia para mejorar la calidad de cuantizaciones de baja precision.

## Capacidades

- Generacion de texto en ingles y chino.
- Orientado a casos de uso de agentes (etiqueta "agent" en el modelo).
- Modelo "uncensored" / "abliterated": responde sin las capas de rechazo tipicas del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y zh segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre modelos abliterated: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento, la utilidad y la seguridad de un LLM de ~3B, comparando respuestas con el modelo base original.
- Inferencia local en GPU de consumo: al estar en formato GGUF con cuantizaciones desde IQ1 hasta Q6_K, puede ejecutarse en GPUs de gama media (por ejemplo, RTX 3060 o superiores) o incluso en CPU mediante llama.cpp, lo que facilita experimentacion sin infraestructura en la nube.
- Generacion de texto en chino e ingles: adecuado para tareas de redaccion, resumen o traduccion en ambos idiomas en entornos donde no se requiere censura de contenido.
- Integracion en pipelines de agentes ligeros: la etiqueta "agent" y la compatibilidad con endpoints sugieren su uso como componente de agentes en flujos automatizados, aunque no se detallan capacidades de tool calling.
- Prototipado rapido de aplicaciones conversacionales: el tamano reducido permite iterar rapidamente en desarrollo de chatbots o asistentes sin coste de API.
- Evaluacion comparativa de cuantizaciones: los multiples tipos de cuantizacion disponibles (IQ1 a Q6_K) permiten analizar el compromiso entre tamano, velocidad y calidad en un modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo de ~3B parametros en GGUF, las cuantizaciones Q4_K_M suelen ocupar en torno a 2 GB y las Q6_K alrededor de 2,5-3 GB, pero estos valores no se confirman en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cabria esperar compatibilidad con GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no se especifica.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; la model card menciona endpoints_compatible y la libreria transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Nanbeige4.3-3B pertenece a la categoria de LLM de ~3B parametros, comparable en tamano a familias como Llama 3.2 3B o Qwen2.5 3B, pero no se aportan datos que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-SCA-heresy (i1 GGUF) | ~3B (no confirmado) | no disponible | apache-2.0 | Hugging Face |
| Modelos comparables (~3B) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterated/decensored: la eliminacion de capas de rechazo puede degradar la utilidad general y aumentar el riesgo de generar contenido danino; no se recomienda su uso en produccion sin evaluacion de seguridad.
- Riesgo de alucinacion: no se dispone de datos especificos, pero es un riesgo inherente a modelos de este tamano.
- Limitaciones de idioma: solo se declaran en y zh; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la naturaleza "uncensored" puede implicar responsabilidades legales y eticas adicionales para el desplegador.
- Caveat de produccion: el modelo es una cuantizacion de terceros (mradermacher) de un modelo modificado (MuXodious), por lo que la trazabilidad y la calidad final dependen de ambas capas de modificacion.
- No se dispone de informacion sobre contexto maximo, tool calling ni capacidades de agentes verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Nanbeige4.3-3B-SCA-heresy
- Quants estaticos: https://huggingface.co/mradermacher/Nanbeige4.3-3B-SCA-heresy-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Nanbeige4.3-3B-SCA-heresy-i1-GGUF
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
