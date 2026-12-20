# mradermacher/Feihua-n2-2.6B-GGUF

## Resumen

Feihua-n2-2.6B es un modelo de lenguaje de 2.697 millones de parametros (aproximadamente 2,6 B) desarrollado por ZZRI y distribuido en formato GGUF por mradermacher. Se trata de una cuantizacion estatica del modelo base ZZRI/Feihua-n2-2.6B, orientada a su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF. La model card lo etiqueta con las capacidades de tool calling y reasoning, y con soporte para chino (zh) e ingles (en).

El modelo esta construido sobre la arquitectura LFM2 (Liquid Foundation Model 2), segun indican las etiquetas `lfm2` y la referencia a la licencia LFM1.0 de LiquidAI. Su entrenamiento se realizo sobre el dataset ZZRI/Feihua-dataset-v4. Es relevante ahora porque ofrece una alternativa compacta (por debajo de 2 GB en cuantizaciones Q4) para tareas de razonamiento y llamada a herramientas en espanol o en entornos multilingues con chino e ingles, con una huella de memoria muy reducida.

La ficha describe la version GGUF cuantizada por mradermacher; los detalles de arquitectura interna, contexto y datos de entrenamiento del modelo original no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (Liquid Foundation Model 2), segun etiquetas del repo |
| Parametros totales | 2.697.198.592 (aproximadamente 2,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh) e ingles (en) segun la model card; no se detallan otros |
| Licencia | lfm1.0 (other), enlace a la licencia de LiquidAI LFM2.5-2.6B |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base esta en formato transformers |
| Tamano del repo | 24,3 GB |
| Cuantizado por | mradermacher |
| Modelo base | ZZRI/Feihua-n2-2.6B |
| Dataset de entrenamiento | ZZRI/Feihua-dataset-v4 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia LFM2 de LiquidAI, una arquitectura de tipo Liquid Foundation Model, aunque no se detallan en la model card proporcionada las caracteristicas internas (atencion, capas, mecanismos de estado, etc.). El modelo base fue entrenado por ZZRI sobre el dataset ZZRI/Feihua-dataset-v4, del que no se especifica numero de tokens, composicion ni si hubo fases de RLHF o DPO.

La version descrita aqui es una cuantizacion estatica generada por mradermacher a partir del modelo base en formato transformers. El autor indica que no dispone de cuantizaciones ponderadas o imatrix en el momento de publicar la ficha, y que estas podrian solicitarse mediante una discusion comunitaria. Las etiquetas del repositorio destacan el soporte de tool calling y reasoning, lo que sugiere que el modelo base fue ajustado para tareas de llamada a funciones y razonamiento, aunque no se aportan detalles tecnicos del proceso de ajuste.

## Capacidades

- Generacion de texto conversacional en chino e ingles, segun las etiquetas y la model card.
- Tool calling / function calling, indicado explicitamente en las etiquetas del repositorio.
- Razonamiento (reasoning) como capacidad etiquetada; no se especifica si emplea etiquetas think ni como se activa.
- Uso conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, agentes multi-paso ni matematica avanzada en la informacion disponible.

## Casos de uso

- Asistente conversacional ligero en local: con cuantizaciones Q4_K_M de 1,8 GB, el modelo puede ejecutarse en portatiles y equipos de sobremesa sin GPU dedicada, gestionando dialogos en chino e ingles con un consumo de memoria inferior a 2 GB.
- Integracion en pipelines de tool calling: al estar etiquetado para function calling, puede emplearse como componente de enrutamiento de llamadas a APIs en aplicaciones de escritorio o edge, donde el modelo decide que funcion invocar a partir de la entrada del usuario.
- Prototipado rapido de agentes de razonamiento: su tamano reducido permite iterar sobre prompts de razonamiento en entornos de desarrollo con llama.cpp u Ollama, sin necesidad de infraestructura GPU.
- Aplicaciones embebidas y edge computing: el formato GGUF y las cuantizaciones Q2_K (1,2 GB) o Q3_K_S (1,4 GB) permiten desplegar el modelo en dispositivos con 2-4 GB de RAM, como Raspberry Pi de gama alta o mini-PC.
- Procesamiento de texto en chino e ingles en entornos con restricciones de privacidad: al ejecutarse localmente, el modelo permite clasificar, resumir o responder consultas sin enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad para un modelo de 2,6 B antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K aproximadamente 1,2 GB; Q4_K_M aproximadamente 1,8 GB; Q8_0 aproximadamente 3,0 GB; f16 aproximadamente 5,5 GB (tamanos de fichero indicados por el autor; el consumo real en ejecucion es algo superior).
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) usando cuantizaciones Q4 o inferiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con cuantizaciones Q4_K_M o menores; en CPU tambien es viable.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Feihua-n2-2.6B (GGUF) | 2,6 B | no disponible | lfm1.0 | GGUF | Tool calling y reasoning; zh/en |
| Qwen2.5-3B | 3 B | 32K (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | safetensors, GGUF | Multilingue amplio; referencia comun en este rango |
| Llama 3.2 3B | 3,2 B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Multilingue; ecosistema amplio |
| LiquidAI LFM2.5-2.6B | 2,6 B | no disponible | lfm1.0 | safetensors | Modelo de la misma familia LFM2 referenciado en la licencia |

Los datos de Qwen2.5-3B y Llama 3.2 3B provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia de categoria. No hay benchmarks disponibles para comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- La model card solo declara soporte para chino e ingles; no se garantiza un buen rendimiento en espanol u otros idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad en razonamiento, codigo o tool calling.
- La licencia lfm1.0 es una licencia "other" con enlace a la licencia de LiquidAI LFM2.5-2.6B; es necesario revisar sus terminos antes de uso comercial, ya que puede incluir restricciones especificas.
- El modelo es una cuantizacion estatica; las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas de razonamiento y tool calling.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad del modelo base.
- Riesgo de alucinacion inherente a modelos de 2,6 B; no se documentan mecanismos de mitigacion.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso con conversaciones largas.
- El autor de la cuantizacion indica que no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar la calidad relativa de las cuantizaciones de baja precision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Feihua-n2-2.6B-GGUF
- Modelo base: https://huggingface.co/ZZRI/Feihua-n2-2.6B
- Dataset: https://huggingface.co/datasets/ZZRI/Feihua-dataset-v4
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Feihua-n2-2.6B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
