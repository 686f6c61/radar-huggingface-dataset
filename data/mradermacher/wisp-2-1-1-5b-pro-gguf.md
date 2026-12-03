# mradermacher/Wisp-2.1-1.5B-Pro-GGUF

## Resumen

Wisp-2.1-1.5B-Pro-GGUF es la distribucion en formato GGUF del modelo Wisp-2.1-1.5B-Pro, desarrollado originalmente por philipjohnbasile y cuantizado por mradermacher. Se trata de un modelo de 1.500 millones de parametros (1.543.714.304 exactos) especializado en completado de codigo y autocompletado mediante la tecnica fill-in-the-middle (FIM), construido sobre la arquitectura Qwen2 y entrenado mediante destilacion. Forma parte de la familia Wisp, que el autor agrupa bajo el paraguas "Wisp Science" y "The Wisp Fieldbook".

El modelo resuelve el problema del autocompletado de codigo de baja latencia en entornos con recursos limitados: al ser un modelo compacto y estar disponible en cuantizaciones que van desde 0,8 GB (Q2_K) hasta 3,2 GB (f16), puede ejecutarse en hardware de consumo, incluidos equipos Apple Silicon, y desplegarse en editores e IDE como motor de sugerencias en linea. La licencia Apache 2.0 facilita su integracion comercial sin restricciones de atribucion mas alla de las habituales.

La relevancia actual del modelo radica en su combinacion de tamano reducido, especializacion en FIM y disponibilidad en multiples cuantizaciones optimizadas para llama.cpp y ecosistemas compatibles, lo que lo hace adecuado para asistentes de codigo locales y privados donde no es viable enviar el codigo a un servicio en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (segun tags del modelo) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | codigo (segun campo language) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen2, un transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, segun indican los tags de la model card. El proceso de entrenamiento incluyo destilacion (tag "distillation") y el modelo esta optimizado para fill-in-the-middle, una variante de entrenamiento en la que el modelo aprende a rellenar un hueco entre un prefijo y un sufijo de codigo, lo que resulta directamente aplicable al autocompletado en editores. El tag "eagle3" sugiere el uso de decodificacion especulativa basada en EAGLE-3 para acelerar la inferencia, aunque la model card no detalla la implementacion concreta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales mas alla de la orientacion a FIM y la posible decodificacion especulativa. El repositorio cuantizado incluye tanto cuantizaciones estaticas como una variante con imatrix (i1) alojada en un repositorio separado.

## Capacidades

- Generacion de codigo y completado de codigo en linea mediante fill-in-the-middle (FIM).
- Autocompletado en editores e IDE, con soporte para prefijo y sufijo de contexto.
- Razonamiento sobre codigo y finalizacion de funciones o bloques incompletos.
- Capacidades conversacionales basicas (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue como servicio.
- Optimizado para Apple Silicon (tag "apple-silicon"), con cuantizaciones ligeras para ejecucion local.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Autocompletado en IDE: el modelo, entrenado para FIM, puede integrarse en editores como VS Code o Neovim para sugerir lineas y bloques de codigo a partir del prefijo y sufijo del cursor, con latencia baja gracias a su tamano reducido y a las cuantizaciones Q4_K_M (1,1 GB).
- Asistente de codigo local y privado: al ejecutarse en hardware de consumo con llama.cpp u Ollama, permite completar codigo sin enviar el codigo fuente a servicios externos, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Relleno de plantillas y scaffolding: puede completar funciones, tests o configuraciones a partir de un esqueleto parcial, util en pipelines de generacion de codigo repetitivo.
- Educacion y formacion en programacion: sirve como motor de sugerencias en plataformas de aprendizaje, mostrando continuaciones de codigo en tiempo real sin coste de API.
- Prototipado rapido en Apple Silicon: con cuantizaciones de 0,8 a 1,7 GB, puede desplegarse en portatiles Mac para experimentar con asistentes de codigo locales.
- Integracion en herramientas CLI y scripts: al ser compatible con endpoints, puede exponerse como servicio HTTP ligero para que otras herramientas internas soliciten completados de codigo.
- Generacion de codigo en entornos con recursos limitados: en servidores sin GPU dedicada, la cuantizacion Q4_K_S (1,0 GB) permite inferencia en CPU con un consumo de memoria moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K), 1,0-1,1 GB (Q4_K_S / Q4_K_M), 1,4 GB (Q6_K), 1,7 GB (Q8_0) y 3,2 GB (f16), segun los tamanos de archivo publicados.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; tambien A100/H100 para despliegues por lotes, aunque el modelo es pequeno para estas GPUs.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere despliegue como endpoint HTTP. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El tag "eagle3" sugiere optimizacion mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-GGUF | 1.543.714.304 | no disponible | FIM / autocompletado de codigo | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B | 1.500 millones aprox. | 32.768 tokens (segun documentacion publica de Qwen) | Codigo general | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-1.3B | 1.300 millones aprox. | 16.384 tokens (segun documentacion publica) | Codigo general | DeepSeek License | safetensors, GGUF |

La comparativa con Qwen2.5-Coder-1.5B y DeepSeek-Coder-1.3B se ofrece como referencia de categoria, pero no se dispone de datos de rendimiento del modelo Wisp que permitan una comparacion cuantitativa. El contexto del modelo Wisp no esta documentado en la informacion disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al estar entrenado principalmente con codigo, puede reflejar sesgos presentes en los repositorios de entrenamiento.
- Riesgo de alucinacion en la generacion de codigo: puede producir APIs, funciones o librerias inexistentes, especialmente en cuantizaciones agresivas como Q2_K o Q3_K_S.
- La longitud de contexto no esta documentada, lo que limita la planificacion de casos de uso con ventanas largas.
- El modelo esta orientado a codigo; su soporte de lenguaje natural y multilingue no esta garantizado.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar notablemente la precision del completado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial a gran escala.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos agenticos complejos sin validacion adicional.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (30 de noviembre de 2026), lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wisp-2.1-1.5B-Pro-GGUF
- Modelo base: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Wisp-2.1-1.5B-Pro-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wisp-2.1-1.5B-Pro-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
