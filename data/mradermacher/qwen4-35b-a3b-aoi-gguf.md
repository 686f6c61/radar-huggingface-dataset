# mradermacher/Qwen4-35B-A3B-Aoi-GGUF

## Resumen

Qwen4-35B-A3B-Aoi-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Aoi, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado originalmente por el usuario Kandandan sobre la base de la familia Qwen4. La cuantizacion la mantiene mradermacher, un conocido publicador de versiones GGUF para inferencia local. El modelo combina una arquitectura MoE con capacidades multimodales (incluye ficheros mmproj para vision) y etiquetas que indican entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards), orientado a tareas de razonamiento verificable.

El nombre "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el dato real de safetensors del repositorio indica 56.376.690.560 parametros totales (unos 56,4 mil millones), lo que puede deberse a la inclusion de componentes multimodales o a la nomenclatura comercial del modelo base. El modelo esta especializado en japones e ingles, con soporte multilingue adicional, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece una via practica para ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo mediante cuantizaciones GGUF que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), ademas de los suplementos multimodales mmproj en Q8_0 y f16. Esto lo hace util para investigadores y desarrolladores que quieran experimentar con un MoE multimodal sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, multimodal |
| Parametros totales | 56.376.690.560 (segun safetensors); nomenclatura comercial 35B |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, segun las etiquetas `qwen4-moe` y la nomenclatura A3B que indica activacion dispersa de expertos. Incluye componentes multimodales, evidenciados por los ficheros mmproj (multi-modal projection) que acompanan a las cuantizaciones y que permiten el procesamiento de imagenes junto con texto. La etiqueta `rlvr` indica que el modelo fue afinado mediante aprendizaje por refuerzo con recompensas verificables, una tecnica orientada a mejorar el razonamiento en dominios donde la correccion es comprobable (matematicas, codigo, logica).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases especificas de RLHF o DPO en la informacion proporcionada. El modelo base fue creado por Kandandan y esta disponible en Hugging Face como `Kandandan/Qwen4-35B-A3B-Aoi`.

## Capacidades

- Generacion de texto conversacional en japones, ingles y otros idiomas.
- Razonamiento multimodal: procesamiento de imagenes mediante los ficheros mmproj (Q8_0 o f16).
- Razonamiento reforzado mediante RLVR, orientado a tareas verificables como matematicas y logica.
- Capacidades multilingues con enfasis en japones e ingles.
- Inferencia local mediante llama.cpp y derivados gracias al formato GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de cuantizaciones de bajo bit para despliegue en hardware limitado.
- No se confirma en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistencia conversacional en japones: el modelo puede mantener dialogos multi-turno en japones e ingles, adecuado para productos dirigidos al mercado japones o aplicaciones bilingues.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede extraer informacion de capturas, formularios o diagramas combinados con texto, util en digitalizacion de archivos.
- Razonamiento matematico asistido: el entrenamiento con RLVR lo hace apropiado para tutoria o verificacion de calculos en entornos educativos.
- Experimentacion en investigacion: investigadores que necesiten estudiar el comportamiento de un MoE multimodal de gran tamano pueden desplegarlo localmente con cuantizaciones Q4_K_M (36,7 GB) en estaciones de trabajo con suficiente VRAM o RAM.
- Prototipado de aplicaciones multilingues: el soporte de varios idiomas permite construir demos de traduccion o atencion al cliente sin depender de APIs externas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen del equipo, adecuado para sectores regulados.
- Evaluacion comparativa de cuantizaciones: el amplio rango de cuantizaciones (de Q2_K a Q8_0) permite estudiar el compromiso entre calidad y recursos en un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Anadir 0,7 GB (mmproj Q8_0) o 1,0 GB (mmproj f16) si se usa vision.
- GPU recomendadas: para Q4_K_M se requiere al menos 40 GB de VRAM (A100 40GB, A6000 48GB, o dos RTX 4090 de 24 GB). Para Q8_0 se necesita una A100 80GB o H100.
- En GPU de consumo: las cuantizaciones Q2_K a Q3_K_L (25-31 GB) pueden caber en una RTX 4090 de 24 GB solo con offloading parcial a RAM; no caben integras. Las cuantizaciones Q4 y superiores requieren multiples GPU o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF. Para vision se necesita un runtime que soporte mmproj (llama.cpp reciente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | MoE multimodal, ja/en |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30B totales, ~3B activos | no disponible | no disponible | GGUF | MoE, sin multimodal |
| Modelos Qwen3 MoE de referencia | 30B totales, ~3B activos | 128K (tipico en Qwen3) | Apache 2.0 | safetensors/GGUF | Referencia de la familia |

La comparativa se limita a alternativas de la misma familia y publicador, ya que no se dispone de datos de rendimiento del modelo. El modelo destaca frente a alternativas MoE de ~30B por su componente multimodal y su enfoque en japones, aunque su mayor tamano total (56,4B) implica requisitos de memoria superiores.

## Limitaciones y advertencias

- El dato de parametros totales (56,4B) no coincide con la nomenclatura comercial 35B; conviene verificar el modelo base antes de planificar recursos.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality").
- El enfasis en japones e ingles puede degradar el rendimiento en castellano u otros idiomas no listados.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base y de los datos de entrenamiento originales.
- Las cuantizaciones estaticas no incluyen versiones con imatrix (weighted), lo que puede reducir la calidad frente a cuantizaciones ponderadas equivalentes.
- El soporte multimodal requiere runtimes actualizados y anadir los ficheros mmproj, lo que incrementa los requisitos de memoria.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Aoi-GGUF
- Modelo base: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Pagina de descargas del publicador: https://hf.tst.eu/model#Qwen4-35B-A3B-Aoi-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub del publicador: https://github.com/mradermacher
