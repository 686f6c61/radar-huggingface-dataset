# mradermacher/LFM1.7B-heretic-nosyco-decensored-i1-GGUF

## Resumen

LFM1.7B-heretic-nosyco-decensored-i1-GGUF es una cuantizacion en formato GGUF del modelo dalatexcoder/LFM1.7B-heretic-nosyco-decensored, un derivado del modelo LiquidAI LFM (Liquid Foundation Model) de 1.728 millones de parametros. El autor de la cuantizacion es mradermacher, un conocido empaquetador de modelos en formato GGUF para su uso con llama.cpp y herramientas compatibles. El modelo base ha sido sometido a un proceso de "abliteration" o decensurado (etiquetas heretic, uncensored, decensored, abliterated), que elimina las capas de rechazo y alineacion del modelo original.

El modelo pertenece a la familia LFM de Liquid AI, disenada para despliegue en el borde (edge) con arquitectura de tipo liquid neural network y atencion eficiente. Con 1.7B parametros, esta pensado para ejecutarse en dispositivos con recursos limitados, manteniendo capacidades conversacionales y multilingues en 16 idiomas. La version aqui presentada es una cuantizacion con imatrix (importancia matrix) que ofrece una amplia gama de niveles de compresion, desde IQ1_S (0.6 GB) hasta Q6_K, para adaptarse a distintos presupuestos de memoria.

La relevancia de esta ficha radica en que combina tres factores: un modelo pequeno y eficiente para edge, una version sin censura (util para investigacion sobre alineacion y seguridad), y un empaquetado GGUF listo para usar en entornos de produccion con llama.cpp, Ollama y similares. La licencia lfm1.0 impone restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM), transformer con capas liquidas y atencion eficiente (custom_code) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de fichero imatrix) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un LFM (Liquid Foundation Model) de Liquid AI, una arquitectura que combina componentes de transformer con capas de dinamica liquida (liquid neural networks) y atencion eficiente, disenada especificamente para inferencia en el borde con bajo coste computacional. El tag "lfm3" sugiere que se trata de la tercera generacion de la familia LFM. El modelo incluye codigo personalizado (custom_code), lo que implica que requiere confiar en implementaciones especificas para su carga en transformers.

El proceso de "abliteration" aplicado por dalatexcoder elimina las direcciones de rechazo en el espacio de activaciones, dando lugar a un modelo "decensored" que responde a peticiones que el modelo original rechazaria. El sufijo "nosyco" indica que se ha eliminado el comportamiento de sycophancy (adulacion excesiva al usuario). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion i1 de mradermacher utiliza una matriz de importancia (imatrix) generada a partir de un corpus de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas, incluido el espanol.
- Razonamiento basico y respuesta a instrucciones, optimizado para despliegue en edge.
- Capacidades multilingues: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl.
- Modo conversacional sin censura (decensored/abliterated): responde a contenido que el modelo original rechazaria.
- Reduccion de sycophancy (nosyco): menor tendencia a adular o dar la razon al usuario.
- Compatible con endpoints (tag endpoints_compatible) para despliegue en servicios de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo decensurado permite estudiar como un modelo sin capas de rechazo responde a prompts sensibles, comparandolo con el modelo original para analizar el efecto de la abliteration en el comportamiento.
- Despliegue en dispositivos edge: con cuantizaciones de 1.2 GB (Q4_K_M), el modelo cabe en Raspberry Pi 5 con 8 GB de RAM o en moviles de gama alta, permitiendo asistentes conversacionales offline sin conexion.
- Prototipado rapido de chatbots multilingues: al soportar 16 idiomas y estar disponible en GGUF, se puede integrar en Ollama o llama.cpp para validar flujos conversacionales en espanol, arabe o hindi sin infraestructura GPU.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido que requiere explorar temas que los modelos alineados rechazan, con la advertencia de revision humana posterior.
- Evaluacion de cuantizaciones: el amplio rango de niveles (de IQ1_S a Q6_K) permite a investigadores medir la degradacion de calidad segun la compresion en un modelo pequeno, usando el fichero imatrix para generar cuantizaciones propias.
- Asistente personal en local: con llama.cpp o Ollama en un portatil sin GPU dedicada, el modelo Q4_K_M ofrece respuestas conversacionales a velocidad aceptable para uso personal y privado.
- Filtrado y clasificacion de texto: su tamano reducido permite procesar grandes volumenes de texto en CPU para tareas de etiquetado o moderacion, aunque la calidad en tareas complejas sera inferior a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el contexto. Para Q4_K_M (1.2 GB) se necesitan unos 2-3 GB de RAM/VRAM con contexto moderado; para Q6_K, unos 4-5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para las cuantizaciones Q4/Q5; A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors se requiere transformers con custom_code.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; en CPU moderna se espera decenas de tokens por segundo con Q4_K_M, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM1.7B-heretic-nosyco-decensored (este) | 1.73B | no disponible | lfm1.0 | GGUF (multiples quants) | Decensurado, 16 idiomas, edge |
| LiquidAI LFM2-1.2B | 1.2B | no disponible | lfm1.0 | safetensors, GGUF | Modelo original alineado de Liquid AI |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Multilingue, alineado, licencia permisiva |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue, alineado, contexto largo |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades generales (razonamiento, coherencia) respecto al modelo original; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Riesgo elevado de alucinacion: es un modelo de 1.7B parametros, con conocimiento factual limitado y propenso a inventar datos.
- El modelo decensurado puede generar contenido ofensivo, ilegal o danino; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- La licencia lfm1.0 impone restricciones que deben revisarse antes de uso comercial; el tag "other" en Hugging Face indica condiciones no estandar.
- Longitud de contexto no documentada en la informacion disponible; no se debe asumir una ventana larga.
- El modelo base requiere custom_code en transformers, lo que implica riesgos de seguridad al ejecutar codigo no auditado; la version GGUF evita esto en llama.cpp.
- Calidad degradada en cuantizaciones por debajo de Q4 (IQ2, IQ1); el autor mismo advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- Soporte de tool calling y agentes no confirmado; no recomendado para pipelines que dependan de function calling.
- El espanol esta soportado, pero la calidad relativa frente al ingles no esta documentada y probablemente sea inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/LFM1.7B-heretic-nosyco-decensored-i1-GGUF
- Modelo base: https://huggingface.co/dalatexcoder/LFM1.7B-heretic-nosyco-decensored
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/LFM1.7B-heretic-nosyco-decensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM1.7B-heretic-nosyco-decensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Licencia LFM: https://huggingface.co/mradermacher/LFM1.7B-heretic-nosyco-decensored-i1-GGUF/blob/main/LICENSE
