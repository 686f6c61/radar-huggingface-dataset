# mradermacher/NOVA-Tendo-5.5-GGUF

## Resumen

NOVA-Tendo-5.5-GGUF es la version cuantizada en formato GGUF del modelo NOVA-Tendo-5.5, desarrollado originalmente por cortex-ai-nova. Esta publicacion corre a cargo de mradermacher, un conocido creador de cuantizaciones para la comunidad, y pone a disposicion del publico el modelo en una amplia gama de niveles de cuantizacion (desde Q2_K hasta Q8_0) para facilitar su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con aproximadamente 31.221 millones de parametros (unos 31,2 mil millones), lo que lo situa en la categoria de modelos de tamano medio-grande. Esta orientado a tareas conversacionales y declara soporte para los idiomas ingles y chino. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

La relevancia de esta publicacion radica en que ofrece el modelo en formatos optimizados para inferencia local, con tamanos que van desde los 11,6 GB (Q2_K) hasta los 33,3 GB (Q8_0), permitiendo a desarrolladores e investigadores ejecutar un modelo de 31B en GPUs de consumo con la cuantizacion adecuada. No obstante, la informacion publicada sobre arquitectura, contexto y entrenamiento del modelo base es muy limitada en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el formato; no confirmado) |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |
| Tamano del repo | 212,4 GB |
| Modelo base | cortex-ai-nova/NOVA-Tendo-5.5 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Por el numero de parametros (31,2B) y la libreria declarada (transformers), se trata presumiblemente de un transformer denso, pero no se confirma si emplea tecnicas como mixture of experts, atencion lineal o arquitecturas hibridas. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card de esta publicacion se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, conversion tipo hf) y a listar los ficheros GGUF generados. Se menciona que existen cuantizaciones ponderadas/imatrix en un repositorio separado (NOVA-Tendo-5.5-i1-GGUF), lo que sugiere que el autor ofrece variantes de mayor calidad para quienes las necesiten.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a dialogos multi-turno.
- Soporte multilingue limitado a ingles y chino segun los metadatos de la model card.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.
- No se confirma soporte de generacion de codigo ni matematicas mas alla de lo que un modelo conversacional generico de 31B pueda ofrecer.

## Casos de uso

- Asistente conversacional local: con cuantizaciones Q4_K_M (19,0 GB) el modelo puede ejecutarse en una GPU de 24 GB de VRAM, permitiendo desplegar un asistente de chat privado sin dependencia de la nube, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de aplicaciones de chat: la disponibilidad de multiples cuantizaciones permite empezar con Q2_K (11,6 GB) en hardware modesto y escalar a Q8_0 (33,3 GB) cuando se disponga de mas recursos, facilitando iteraciones de desarrollo.
- Procesamiento de texto bilingue ingles-chino: el modelo declara soporte para ambos idiomas, lo que lo hace util para tareas de traduccion, resumen o generacion de contenido en entornos que requieran estas dos lenguas.
- Investigacion sobre cuantizacion: al ofrecer 11 variantes de cuantizacion del mismo modelo, es un caso de estudio util para medir el impacto de la cuantizacion en la calidad de las respuestas en un modelo de 31B.
- Despliegue en servidores con llama.cpp: la naturaleza GGUF permite integrarlo en servidores de inferencia basados en llama.cpp, con soporte para concatenacion de ficheros multiparte si fuera necesario.
- Fine-tuning sobre el modelo base: dado que la licencia MIT permite uso comercial y modificacion, equipos con recursos pueden partir del modelo base en safetensors para ajuste fino en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K: ~11,6 GB de pesos; ~13-14 GB de VRAM en total.
  - Q3_K_M: ~15,1 GB de pesos; ~17-18 GB de VRAM.
  - IQ4_XS: ~17,0 GB de pesos; ~19-20 GB de VRAM.
  - Q4_K_M: ~19,0 GB de pesos; ~21-22 GB de VRAM.
  - Q5_K_M: ~22,3 GB de pesos; ~24-25 GB de VRAM.
  - Q6_K: ~25,8 GB de pesos; ~28 GB de VRAM.
  - Q8_0: ~33,3 GB de pesos; ~35-36 GB de VRAM.
- GPU recomendadas:
  - Q2_K a Q4_K_M: RTX 3090/4090 (24 GB) o A5000.
  - Q5_K_M: RTX 4090 (24 GB, al limite) o A6000 (48 GB).
  - Q6_K y Q8_0: A6000, A100 40 GB o H100.
- Cabe en GPU de consumo: si, las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 24 GB como la RTX 3090 o RTX 4090. Las cuantizaciones superiores requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), y servidores compatibles con GGUF. El modelo base en safetensors puede desplegarse con vLLM o TGI, pero esta publicacion concreta es GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base (arquitectura, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoria. A continuacion se indica lo que se puede comparar objetivamente:

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| NOVA-Tendo-5.5 (esta ficha) | ~31,2B | no disponible | MIT | GGUF, safetensors (base) |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

No disponible: no se han identificado en la informacion proporcionada modelos comparables con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Informacion muy limitada: la model card no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido factualmente incorrecto; no se han publicado evaluaciones de fiabilidad.
- Sesgos: no se han documentado evaluaciones de sesgo; al entrenarse presumiblemente con datos web, es probable que herede sesgos de esos datos.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: se desconoce la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base (cortex-ai-nova/NOVA-Tendo-5.5) por si hubiera restricciones adicionales no reflejadas en esta cuantizacion.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- Repositorio grande: 212,4 GB en total; descargar el repo completo no es practico, conviene descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#NOVA-Tendo-5.5-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
