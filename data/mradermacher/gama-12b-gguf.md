# mradermacher/gama-12b-GGUF

## Resumen

gama-12b-GGUF es la version cuantizada en formato GGUF del modelo rodrigomt/gama-12b, un merge de modelos de la familia Gemma 3 de 12B de parametros. Lo publica mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local, y esta pensado para su uso con llama.cpp, Ollama y otros motores compatibles con este formato. El modelo original combina tres lineas de trabajo sobre Gemma 3 12B: Gemma-3-Glitter-12B de allura-org, amoral-gemma3-12B-v2-qat y Veiled-Calla-12B de soob3123.

El modelo resuelve el problema de desplegar un modelo conversacional de ~11.770 millones de parametros en hardware de consumo, ofreciendo cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,6 GB), ademas de un proyector multimodal (mmproj) que preserva las capacidades de vision del Gemma 3 original. Al estar basado en Gemma 3, hereda una ventana de contexto amplia y soporte multilingue, aunque la model card solo declara explicitamente ingles y portugues.

Es relevante ahora porque permite ejecutar un modelo de 12B con capacidades multimodales en GPUs consumer de gama alta, manteniendo la licencia Gemma de Google, lo que facilita su integracion en flujos de trabajo locales y privados sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), merge de modelos |
| Parametros totales | 11.766.034.176 (~11,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, pt (declarados) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un merge de tres modelos derivados de Gemma 3 12B: allura-org/Gemma-3-Glitter-12B, soob3123/amoral-gemma3-12B-v2-qat y soob3123/Veiled-Calla-12B. La tecnica de merge combina los pesos de estos modelos para fusionar sus comportamientos, algo habitual en la comunidad para obtener modelos con estilos conversacionales o sesgos de alineacion especificos sin reentrenar desde cero. Al derivar de Gemma 3, la arquitectura subyacente es un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, caracteristica de la familia Gemma 3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1), y se ofrece una variante adicional con cuantizaciones ponderadas/imatrix en el repositorio gama-12b-i1-GGUF. Se incluye un proyector multimodal (mmproj) en Q8_0 y f16, lo que indica que el modelo conserva la torre de vision del Gemma 3 original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidades multimodales: el proyector mmproj permite procesar imagenes junto con texto (vision).
- Razonamiento y respuesta a instrucciones heredados de los modelos base de Gemma 3.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este merge concreto.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Multilingue limitado a ingles y portugues segun la model card, aunque Gemma 3 subyacente soporta mas idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama, el modelo gestiona dialogos multi-turno en ingles y portugues en hardware consumer, sin enviar datos a la nube.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj, puede extraer informacion de capturas, formularios o diagramas combinando vision y texto en local.
- Prototipado rapido de chatbots: las cuantizaciones Q4_K_M (7,4 GB) permiten iterar en una RTX 4090 o similar con buena velocidad y calidad aceptable.
- Traduccion y asistencia bilingue ingles-portugues: adecuado para equipos que trabajan con contenido en portugues y necesitan un modelo que mantenga registro conversacional.
- Generacion de contenido creativo y roleplay: el merge de modelos con estilos conversacionales distintos produce respuestas con tono mas variado que el Gemma 3 base.
- Investigacion sobre tecnicas de merge: util como caso de estudio para evaluar como la fusion de pesos afecta al comportamiento conversacional y a la calidad de las cuantizaciones.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse totalmente offline con GGUF, encaja en escenarios donde no se permite el envio de datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,9 GB; Q3_K_M ~6,1 GB; IQ4_XS ~6,7 GB; Q4_K_M ~7,4 GB; Q5_K_M ~8,5 GB; Q6_K ~9,8 GB; Q8_0 ~12,6 GB. Anadir 1-3 GB adicionales para KV cache segun longitud de contexto.
- El proyector multimodal anade 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q5_K_M o Q6_K; RTX 4060 Ti 16 GB para Q4_K_M; GPUs de 8 GB pueden ejecutar Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU consumer: si, desde 8 GB (cuantizaciones bajas) hasta 24 GB (Q8_0 con margen).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; el formato GGUF no es compatible directamente con vLLM o TGI sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gama-12b-GGUF | ~11,77B | no disponible | gemma | GGUF | Merge de Gemma 3 12B, vision via mmproj |
| Gemma 3 12B (Google) | ~12B | 128K (segun Gemma 3) | gemma | safetensors, GGUF | Modelo original, mas documentado |
| Mistral Nemo 12B | ~12B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa permisiva, sin vision nativa |
| Qwen2.5 14B | ~14,7B | 32K | Apache 2.0 | safetensors, GGUF | Mayor tamano, licencia permisiva |

La comparativa de rendimiento no esta disponible porque no se han publicado benchmarks del merge.

## Limitaciones y advertencias

- Al ser un merge no documentado en detalle, no hay garantias sobre la calidad del alineamiento ni sobre comportamientos indeseados introducidos por la fusion.
- Riesgo de alucinacion inherente a los modelos de 12B; no se han publicado evaluaciones de factualidad.
- Idiomas declarados limitados a ingles y portugues; el rendimiento en castellano no esta verificado.
- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los terminos de Google; revisar las clausulas antes de desplegar en produccion.
- Las cuantizaciones Q2_K y Q3_K_M degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se confirma soporte de tool calling ni de modo thinking en este merge concreto.
- El repositorio ocupa 83,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- Modelo con pocas descargas (264) y un solo like en el momento de la consulta: comunidad pequena, poco feedback disponible.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/gama-12b-GGUF
- Modelo base: https://huggingface.co/rodrigomt/gama-12b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gama-12b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gama-12b-GGUF
- Modelo componente: https://huggingface.co/allura-org/Gemma-3-Glitter-12B
- Modelo componente: https://huggingface.co/soob3123/amoral-gemma3-12B-v2-qat
- Modelo componente: https://huggingface.co/soob3123/Veiled-Calla-12B
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
