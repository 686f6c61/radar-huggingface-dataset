# mradermacher/Qwen3.5-0.8B-Kurdish-Sorani-GGUF

## Resumen

Qwen3.5-0.8B-Kurdish-Sorani-GGUF es la distribucion en formato GGUF, realizada por mradermacher, del modelo SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani. Se trata de un ajuste fino del modelo base Qwen3.5 de 0.8B de parametros, especializado en kurdo sorani (kurdo central, codigo ISO ckb) y con capacidad de conversacion tambien en ingles. El modelo original fue entrenado por SoftMaxRD mediante un pipeline de preentrenamiento continuado (CPT), ajuste supervisado (SFT) y optimizacion por preferencias (DPO), segun indican las etiquetas de la model card.

La relevancia de esta ficha radica en que cubre un hueco poco atendido: los modelos de menos de mil millones de parametros con competencia real en una lengua de bajos recursos como el sorani. Al estar cuantizado en multiples variantes GGUF (desde Q2_K hasta f16, ademas de un proyector multimodal mmproj), puede ejecutarse en equipos de consumo e incluso en el navegador, lo que lo hace util para despliegues locales, prototipado rapido y aplicaciones sin conectividad.

El repositorio acumula 2958 descargas y no tiene likes, un patron habitual en cuantizaciones de modelos nicho. El peso real en safetensors del modelo base es de 752.393.024 parametros, ligeramente por debajo de los 0.8B nominales. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj Q8_0 y mmproj f16 |
| Idiomas soportados | ckb (kurdo sorani), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 752 millones de parametros. La model card del repositorio cuantizado no detalla la configuracion interna (numero de capas, dimension oculta, cabezas de atencion ni mecanismos de atencion especificos), por lo que esos datos deben consultarse en el repositorio original de SoftMaxRD. Las etiquetas indican que el entrenamiento siguio tres fases: preentrenamiento continuado (CPT) sobre corpus en sorani, ajuste supervisado (SFT) y optimizacion por preferencias con DPO, un pipeline orientado a adaptar un modelo multilingue generico a una lengua de bajos recursos.

El dataset declarado es SoftMaxRD/kurdish-sorani-tier-c, cuya composicion y numero de tokens no se especifican en la informacion disponible. La presencia de un proyector multimodal (mmproj) en las cuantizaciones sugiere que el modelo base incorpora capacidades de vision, aunque la model card no lo confirma explicitamente ni detalla el entrenamiento de esa componente. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en kurdo sorani y en ingles, con formato de chat multi-turno.
- Capacidad multimodal probable (se distribuyen proyectores mmproj), aunque no confirmada en la documentacion disponible.
- Razonamiento basico y respuesta a instrucciones, heredado del ajuste SFT y DPO del modelo base.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a ckb e ingles; no se declaran otros idiomas.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Atencion al cliente en kurdo sorani: el modelo puede gestionar conversaciones multi-turno en ckb dentro de aplicaciones de mensajeria o webs locales, un nicho donde apenas existen alternativas open source de tamano reducido.
- Traduccion asistida sorani-ingles: util para preprocesar o redactar borradores en flujos de traduccion humana, dado que domina ambos idiomas declarados.
- Despliegue en navegador o en dispositivos sin GPU: con cuantizaciones de 0.5-0.9 GB y la etiqueta browser-llm, es viable integrarlo en aplicaciones web mediante WebGPU o WebAssembly.
- Prototipado de asistentes locales sin conectividad: al caber en RAM de equipos modestos, sirve para demos offline en contextos con infraestructura limitada.
- Educacion y preservacion linguistica: generacion de material didactico, ejercicios o textos de practica en sorani para comunidades kurdas.
- Investigacion en NLP de bajos recursos: punto de partida para experimentos de ajuste fino, evaluacion de calidad linguistica o comparacion de tecnicas de cuantizacion en lenguas minoritarias.
- Moderacion y clasificacion de contenido en sorani: con ajuste adicional, puede adaptarse a tareas de etiquetado de texto en este idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5-0.6 GB con Q2_K o Q4_K_S, 0.7 GB con Q5_K_M o Q6_K, 0.9 GB con Q8_0 y 1.6 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores ofrecen margen amplio. En entornos de servidor, A100 o H100 no son necesarias por el reducido tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de endpoints y ejecucion en navegador (browser-llm).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera generacion en tiempo real en CPU moderna y muy rapida en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Kurdish-Sorani (este) | 752 M | no disponible | ckb, en | Apache 2.0 | GGUF, safetensors |
| Qwen3.5-0.8B base | ~0.8 B | no disponible | multilingue | Apache 2.0 | safetensors |
| Modelos Sorani de mayor tamano | no disponible | no disponible | ckb | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un corpus especifico de sorani, puede reflejar sesgos de ese dataset.
- Riesgo de alucinacion: elevado en un modelo de 752 M de parametros, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto e idioma: la ventana de contexto no esta documentada; fuera de ckb e ingles el rendimiento probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original en el repositorio de SoftMaxRD.
- Caveats para produccion: la falta de benchmarks y de documentacion sobre tool calling, contexto y calidad multimodal hace recomendable una evaluacion propia antes de desplegarlo en entornos criticos.
- La cuantizacion Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Kurdish-Sorani-GGUF
- Modelo base: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani
- Dataset: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-0.8B-Kurdish-Sorani-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
