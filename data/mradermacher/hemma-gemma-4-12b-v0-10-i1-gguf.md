# mradermacher/hemma-gemma-4-12b-v0.10-i1-GGUF

## Resumen

hemma-gemma-4-12b-v0.10-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher con el metodo imatrix (i1), del modelo naiss-se/hemma-gemma-4-12b-v0.10. El modelo base es un fine-tuning de Gemma 4 de 12B desarrollado por NAISS (Suecia) con tecnicas de GRPO y RLVR (reinforcement learning with verifiable rewards), orientado a mejorar el rendimiento en sueco y en tareas de lenguaje claro (klarsprak).

El modelo cuenta con 11.907.350.576 parametros en pesos completos y esta disenado para conversacion y generacion de texto en sueco e ingles. La version cuantizada permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados, ofreciendo un rango amplio de cuantizaciones desde IQ1_S (3.1 GB) hasta Q6_K (9.9 GB).

La relevancia de esta ficha radica en que combina un modelo especializado en sueco (un idioma con menos recursos que el ingles) con cuantizaciones optimizadas para despliegue local, lo que facilita su uso en entornos con recursos limitados de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Gemma 4) |
| Parametros totales | 11.907.350.576 (~11.9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix i1) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 12B, una arquitectura transformer densa. El entrenamiento del modelo naiss-se/hemma-gemma-4-12b-v0.10 incluye tecnicas de GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), segun los tags de la model card. Estas tecnicas se emplean habitualmente para mejorar el razonamiento y la fidelidad de las respuestas mediante recompensas verificables.

La model card indica que el modelo esta orientado a "klarsprak" (lenguaje claro en sueco), lo que sugiere un enfoque en la generacion de texto comprensible y bien estructurado. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO adicional. La cuantizacion i1 (imatrix) realizada por mradermacher utiliza una matriz de importancia para preservar mejor la calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento y respuesta a instrucciones (modelo conversational).
- Capacidades de vision: la model card indica que es un modelo de vision y que los archivos mmproj estan en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a sueco e ingles.
- Capacidad especial: entrenamiento con GRPO y RLVR, orientado a lenguaje claro (klarsprak).

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco gracias a su entrenamiento especifico en ese idioma y su enfoque en lenguaje claro, lo que facilita respuestas comprensibles para usuarios finales.
- Generacion de documentacion tecnica en sueco: adecuado para redactar manuales y guias en lenguaje claro (klarsprak), un requisito habitual en administraciones publicas y empresas suecas.
- Traduccion y adaptacion de contenido entre ingles y sueco: el modelo soporta ambos idiomas y puede utilizarse para traducir textos manteniendo un registro claro y formal.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF desde 3.1 GB, puede ejecutarse en GPUs de consumo como RTX 3060 o superiores mediante llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en entornos con recursos limitados: la version Q4_K_M (7.5 GB) ofrece un equilibrio entre calidad y tamano para pruebas de concepto.
- Procesamiento de imagenes en sueco: al ser un modelo de vision (con mmproj en el repositorio estatico), puede emplearse para tareas de descripcion de imagenes o extraccion de informacion visual con instrucciones en sueco.
- Educacion y accesibilidad: el enfoque en klarsprak lo hace util para generar materiales educativos o contenidos accesibles en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ1_S (3.1 GB): ~4 GB de VRAM.
  - IQ2_M (4.5 GB): ~5.5 GB de VRAM.
  - Q3_K_M (6.2 GB): ~7 GB de VRAM.
  - Q4_K_M (7.5 GB): ~8.5 GB de VRAM.
  - Q5_K_M (8.6 GB): ~9.5 GB de VRAM.
  - Q6_K (9.9 GB): ~11 GB de VRAM.
- GPU recomendadas: RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, desde la RTX 3060 12GB con cuantizaciones Q4_K_M o inferiores; la RTX 4090 permite Q6_K con margen.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF directamente (requieren el modelo base en safetensors).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.10-i1-GGUF | 11.9B | no disponible | gemma | GGUF | Especializado en sueco, cuantizado con imatrix |
| Gemma 2 9B | 9B | 8K | gemma | safetensors, GGUF | Modelo generalista de Google, sin especializacion en sueco |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 | safetensors, GGUF | Modelo generalista, mejor contexto pero sin enfoque en sueco |
| Mistral 7B | 7B | 32K | Apache 2.0 | safetensors, GGUF | Licencia permisiva, sin especializacion en sueco |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado principalmente en sueco e ingles, puede presentar sesgos culturales propios de esos idiomas.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; las cuantizaciones de baja precision (IQ1, IQ2) incrementan el riesgo de respuestas incoherentes.
- Limitaciones de contexto o idioma: solo soporta sueco e ingles; no se ha especificado la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: licencia Gemma, que impone condiciones de uso (incluyendo restricciones para uso comercial y requisitos de atribucion); es necesario revisar los terminos completos antes de un despliegue en produccion.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 estan marcadas como "for the desperate" o "very low quality" por el autor; para produccion se recomienda Q4_K_M o superior. La model card advierte que es un modelo de vision y que los archivos mmproj deben obtenerse del repositorio estatico, no del repositorio i1.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.10-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.10-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.10
- Pagina de overview del modelo: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.10-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
