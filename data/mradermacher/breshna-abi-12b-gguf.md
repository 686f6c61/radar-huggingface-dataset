# mradermacher/Breshna-ABI-12B-GGUF

## Resumen

Breshna-ABI-12B-GGUF es la version cuantizada en formato GGUF del modelo nassimjp/Breshna-ABI-12B, un modelo bilingue pastun-ingles de aproximadamente 12000 millones de parametros desarrollado en el ecosistema de iPashto Lab y afinado sobre una base identificada como gemma4. La cuantizacion la firma mradermacher, un autor conocido por publicar versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos derivados.

El modelo resuelve un hueco concreto: la disponibilidad de modelos de calidad para el pastun (codigo ISO `ps`), una lengua con mas de 40 millones de hablantes y una representacion muy limitada en los modelos fundacionales habituales. Al estar afinado mediante LoRA y SFT sobre una base multilingue, conserva el ingles como idioma co-oficial de trabajo y mejora el comportamiento conversacional en pastun.

Su relevancia ahora es practica: el GGUF permite ejecucion local y despliegue en infraestructura modesta, algo critico para organizaciones en Afganistan o en la diaspora que no pueden depender de APIs en la nube ni de conexiones estables. La licencia apache-2.0 facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base identificada como gemma4; detalles internos no disponibles) |
| Parametros totales | 12B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (mmproj), Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | pastun (`ps`), ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de la cuantizacion solo indica la cadena de origen: modelo base `nassimjp/Breshna-ABI-12B`, etiquetado como `gemma4`, afinado mediante LoRA y SFT dentro del proyecto Breshna ABI de iPashto Lab. No se publican en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas de atencion o decodificacion.

El paquete incluye ficheros `mmproj` (proyector multimodal) en F16 y Q8_0, lo que indica que el modelo base incorpora capacidad de entrada multimodal (vision) heredada de su arquitectura origen, aunque no se detalla el tipo de encoder visual ni las resoluciones soportadas.

## Capacidades

- Generacion de texto conversacional bilingue pastun-ingles.
- Comprension y generacion en pastun, con ingles como idioma puente.
- Capacidad multimodal de entrada: el repo incluye proyectores `mmproj` (F16 y Q8_0) para uso con llama.cpp y variantes compatibles.
- Razonamiento y respuesta a instrucciones, derivados del ajuste SFT sobre el modelo base.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Atencion al ciudadano en pastun: despliegue local en organismos publicos o ONG en Afganistan para responder consultas administrativas en pastun sin depender de APIs externas, aprovechando los 7-8 GB de las cuantizaciones Q4/Q5 y la licencia apache-2.0.
- Traduccion y asistencia bilingue pastun-ingles: generacion de borradores, resumenes y reescritura de documentos entre ambos idiomas, con el ingles como idioma de control para validacion humana.
- Educacion y materiales didacticos: produccion de explicaciones y ejercicios en pastun para escuelas y plataformas de aprendizaje, ejecutables en portatiles con GPU de gama media.
- Soporte a periodistas y verificadores: transcripcion-resumen de notas y borradores de articulos en pastun con revision humana, en entornos con conectividad intermitente.
- Investigacion linguistica: generacion de corpus sinteticos y evaluacion cualitativa de modelos en una lengua de bajos recursos, sirviendose de las cuantizaciones Q8_0 (12,8 GB) para maxima fidelidad.
- Integracion en asistentes de voz o chat para la diaspora: backend local para aplicaciones de mensajeria que atienden consultas en pastun e ingles, con coste de inferencia cero en nube.
- Prototipado multimodal: uso con los ficheros `mmproj` para tareas basicas de descripcion de imagenes y preguntas visuales en pastun, siempre que se valide la calidad heredada del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con overhead de contexto, orientativa): Q2_K ~6 GB, Q3_K_M ~7-8 GB, Q4_K_M ~8-9 GB, Q5_K_M ~10 GB, Q6_K ~11-12 GB, Q8_0 ~14 GB. El fichero de pesos indica 4,9 GB en Q2_K y 12,8 GB en Q8_0; la VRAM real depende de la longitud de contexto configurada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para produccion con contexto largo y concurrencia; RTX 4090 (24 GB) para uso individual con Q8_0 y contexto amplio.
- Cabe en GPU de consumo: si. RTX 3060 12 GB admite hasta Q5_K_M con contexto moderado; RTX 4070/4070 Ti (12-16 GB) admiten Q5_K_M y Q6_K; RTX 4090 permite Q8_0.
- Opciones de despliegue: llama.cpp y sus envoltorios (Ollama, LM Studio, Jan, KoboldCpp, llamafile); vLLM y TGI para el modelo base en formato transformers/safetensors, no para los GGUF de este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repo completo ocupa 83,7 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Breshna-ABI-12B-GGUF | 12B (no verificado) | no disponible | ps, en | apache-2.0 | GGUF | afinado por LoRA/SFT sobre gemma4 |
| Gemma 2 9B / Gemma 3 (referencia) | 9B / variable | no disponible aqui | multilingue | gemma (uso permitido con condiciones) | safetensors, GGUF | base multilingue; pastun no garantizado |
| Mistral 7B Instruct | 7B | 32k (segun su card) | principalmente en | apache-2.0 | safetensors, GGUF | sin cobertura especifica de pastun |
| Qwen 2.5 7B / 14B Instruct | 7B / 14B | 128k (segun su card) | multilingue | apache-2.0 (mayoritariamente) | safetensors, GGUF | cobertura de pastun limitada |

Comparativa cualitativa: frente a los modelos generalistas, la ventaja diferencial de Breshna-ABI-12B es el ajuste especifico para pastun; en cambio, carece de benchmarks publicados y de contexto declarado, por lo que las comparaciones de rendimiento no son verificables con la informacion disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad relativa frente a modelos multilingues generalistas no esta cuantificada.
- Tamano de repo de 83,7 GB: descargar el repo completo es innecesario; seleccionar una unica cuantizacion.
- No se declara longitud de contexto; configurar un contexto excesivo puede degradar la calidad o agotar la VRAM.
- El nombre "12B" no va acompanado de recuento verificado de parametros; no inferir requisitos de VRAM a partir de el.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en una lengua con menos datos de entrenamiento como el pastun.
- Sesgos culturales y politicos posibles por la procedencia y el filtrado del dataset de ajuste; se recomienda revision humana en contextos sensibles (informacion publica, salud, legal).
- Cobertura linguistica limitada a pastun e ingles; otros idiomas de la region (dari, urdu, tayiko) no estan declarados.
- Soporte multimodal limitado por los proyectores incluidos; no hay documentacion sobre la calidad de vision en pastun.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la arquitectura origen (gemma4) antes de redistribuir derivados.
- Las cuantizaciones Q2_K y Q3_K_S pierden calidad de forma notable; para produccion, usar Q4_K_M o superiores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Breshna-ABI-12B-GGUF
- Modelo base: https://huggingface.co/nassimjp/Breshna-ABI-12B
- Pagina de descargas del autor: https://hf.tst.eu/model#Breshna-ABI-12B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusion sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
