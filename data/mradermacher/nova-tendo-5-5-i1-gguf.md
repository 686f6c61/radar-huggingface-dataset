# mradermacher/NOVA-Tendo-5.5-i1-GGUF

## Resumen

NOVA-Tendo-5.5-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo NOVA-Tendo-5.5, publicado por el usuario mradermacher, especializado en la generacion de cuantizaciones para llama.cpp y ecosistemas compatibles. El modelo original lo desarrolla cortex-ai-nova y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. Esta version concreta emplea cuantizaciones ponderadas mediante fichero imatrix, una tecnica que reduce la perplejidad respecto a las cuantizaciones estaticas de tamano equivalente.

El modelo base cuenta con 31.221.488.576 parametros (aproximadamente 31,2 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano. Esta orientado a tareas conversacionales y declara soporte para ingles y chino. La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en hardware de consumo o en servidores sin GPU de gama alta, al ofrecer un abanico amplio de niveles de cuantizacion que van desde IQ1_S hasta Q6_K.

La model card del repositorio no aporta informacion sobre la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks del modelo original, por lo que esta ficha se limita a los datos verificables disponibles en los metadatos y en la documentacion del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 31.221.488.576 (31,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 25,4 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base NOVA-Tendo-5.5 en la documentacion proporcionada. Los metadatos confirman que se trata de un modelo de 31,2 mil millones de parametros con pesos en safetensors y que se ha convertido a formato GGUF mediante la libreria transformers como puente. No se especifica si emplea atencion completa, atencion lineal, arquitectura MoE o hibrida, ni se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del corpus o si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el uso de cuantizaciones ponderadas con fichero imatrix (importance matrix), generado a partir de datos de calibracion. Este enfoque, popularizado en el ecosistema llama.cpp, asigna mayor precision a los tensores que mas contribuyen a la perplejidad final, lo que se traduce en una perdida de calidad menor que las cuantizaciones estaticas equivalentes en tamano. El repositorio incluye el propio fichero imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones personalizadas.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta ajustado para dialogos multi-turno.
- Soporte bilingue: ingles y chino declarados en los metadatos.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integracion con infraestructuras de inferencia estandar.
- Despliegue en llama.cpp y derivados: al estar en formato GGUF, es compatible con llama.cpp, Ollama, LM Studio y otras herramientas del ecosistema.
- Generacion de codigo, matematicas, vision, tool calling o agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.
- Capacidades multimodales (audio, imagen): no disponible.

## Casos de uso

- Despliegue local de asistente conversacional: con cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en una GPU de consumo con 24 GB de VRAM (RTX 3090/4090) y mantener conversaciones multi-turno en ingles o chino sin depender de servicios en la nube.
- Prototipado de aplicaciones bilingues en entornos sin conectividad: al soportar ingles y chino y distribuirse bajo MIT, es adecuado para entornos corporativos con requisitos de soberania de datos donde no se permite enviar informacion a APIs externas.
- Investigacion academica sobre cuantizacion: el repositorio incluye el fichero imatrix y multiples niveles de cuantizacion, lo que permite estudiar el impacto de la precision en la calidad del modelo de forma controlada.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden comparar cuantizaciones estaticas (NOVA-Tendo-5.5-GGUF) frente a las ponderadas por imatrix (este repositorio) sobre el mismo modelo base.
- Integracion en pipelines de CI/CD para pruebas de regresion: al ser un GGUF ligero en sus versiones bajas (IQ2, Q3), puede incorporarse en entornos de test automatizados para validar respuestas del modelo sin requerir hardware dedicado.
- Fine-tuning posterior sobre pesos cuantizados: aunque limitado, el ecosistema llama.cpp permite adaptaciones LoRA sobre modelos GGUF, util para especializar el modelo en dominios concretos manteniendo el despliegue ligero.
- Generacion de contenido multilingue en produccion: con licencia MIT y soporte para chino e ingles, puede integrarse en plataformas de publicacion de contenido sin restricciones de atribucion comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (31,2 B parametros):
  - IQ1_S / IQ1_M: aproximadamente 8-10 GB, viable en GPUs de 12 GB con contexto reducido.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 10-13 GB, viable en RTX 3060 12 GB o RTX 4070.
  - Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 14-16 GB, viable en RTX 4080 16 GB.
  - Q4_K_S / Q4_K_M / IQ4_XS: aproximadamente 18-20 GB, viable en RTX 3090 / 4090 24 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 22-24 GB, al limite en RTX 4090 24 GB.
  - Q6_K: aproximadamente 26-28 GB, requiere GPU profesional (A6000, A100 40 GB) o descarga parcial a CPU.
- GPUs recomendadas: RTX 3090, RTX 4090, A6000, A100 40/80 GB, H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ1 a Q4, dependiendo de la VRAM disponible y la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-cpp-python. Tambien vLLM si se convierte a otro formato, aunque no es el flujo nativo para GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NOVA-Tendo-5.5-i1-GGUF (este) | 31,2 B | no disponible | MIT | GGUF (imatrix) | Cuantizacion ponderada por imatrix, bilingue en/zh |
| NOVA-Tendo-5.5-GGUF (estatico) | 31,2 B | no disponible | MIT | GGUF (estatico) | Mismo modelo base, cuantizaciones sin imatrix |
| NOVA-Tendo-5.5 (original) | 31,2 B | no disponible | MIT | safetensors | Pesos completos en transformers |

No se dispone de informacion sobre modelos de otros desarrolladores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo en produccion.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Soporte limitado a ingles y chino; no se declara castellano ni otros idiomas.
- Las cuantizaciones de menor tamano (IQ1, IQ2) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia MIT permite uso comercial, se recomienda revisar la documentacion del modelo base por si existieran terminos adicionales no reflejados en los metadatos del cuantizador.
- El repositorio registra 0 descargas en el momento de la consulta, lo que indica ausencia de validacion comunitaria sobre la calidad de estas cuantizaciones concretas.
- El tag "endpoints_compatible" no garantiza compatibilidad con todas las APIs de inferencia; conviene validar el comportamiento en el entorno objetivo.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-i1-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NOVA-Tendo-5.5-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
