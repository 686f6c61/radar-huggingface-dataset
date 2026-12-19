# mradermacher/EraX-Translator-V1.0-GGUF

## Resumen

EraX-Translator-V1.0 es un modelo de traduccion automatica multilingue desarrollado por erax-ai y cuantizado en formato GGUF por mradermacher. Con aproximadamente 3.880 millones de parametros, esta especializado en traduccion entre vietnamita y otros idiomas, con enfasis declarado en textos budistas y chino clasico, lo que lo orienta a recursos linguisticos de baja disponibilidad. La model card lo etiqueta como basado en Gemma y con licencia Gemma, lo que condiciona su uso comercial.

La relevancia de esta ficha radica en que las cuantizaciones GGUF publicadas por mradermacher permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y Ollama, algo poco habitual en modelos de traduccion especializados en idiomas de bajos recursos. El repositorio ocupa 37,3 GB e incluye un rango amplio de cuantizaciones, desde Q2_K (1,8 GB) hasta f16 (7,9 GB), ademas de ficheros mmproj para componentes multimodales.

No obstante, la informacion disponible es limitada: la model card del cuantizador no detalla la arquitectura interna, la longitud de contexto, el proceso de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como Gemma) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | vi, en, ru, fr, zh, yue, de, ja, ko, hi, uk |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. Los metadatos del Hub y las etiquetas de la model card indican que el modelo base es erax-ai/EraX-Translator-V1.0, etiquetado como Gemma, y que la tarea declarada es traduccion. El cuantizador indica que las cuantizaciones son estaticas y que existen variantes con imatrix en el repositorio mradermacher/EraX-Translator-V1.0-i1-GGUF.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card menciona de forma explicita el chino clasico y los textos budistas como dominio de especializacion, lo que sugiere un enfasis en corpus historicos o religiosos, pero no se detalla el proceso de entrenamiento.

## Capacidades

- Traduccion multilingue entre vietnamita y otros diez idiomas: ingles, ruso, frances, chino, cantonés, aleman, japones, coreano, hindi y ucraniano.
- Especializacion declarada en chino clasico y textos budistas, segun las etiquetas de la model card.
- Orientacion a recursos linguisticos de baja disponibilidad, segun la etiqueta "low-resource".
- Compatibilidad con llama.cpp y vLLM, segun las etiquetas del repositorio.
- Compatibilidad con endpoints, segun la etiqueta "endpoints_compatible".
- Capacidad conversacional, segun la etiqueta "conversational".
- Presencia de ficheros mmproj (multimodal supplement) en el repositorio, lo que sugiere soporte de componentes multimodales, aunque no se detalla cuales.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de textos budistas y chino clasico: el modelo esta etiquetado especificamente para este dominio, por lo que seria adecuado para digitalizar y traducir corpus religiosos o historicos a vietnamita y otros idiomas soportados.
- Traduccion vietnamita-ingles en entornos con recursos limitados: con cuantizaciones de 2,5-2,6 GB (Q4_K_S, Q4_K_M), puede desplegarse en equipos de consumo para traduccion de documentos o soporte a usuarios vietnamitas.
- Procesamiento por lotes de documentos multilingues: la compatibilidad con llama.cpp y vLLM permite integrar el modelo en pipelines de traduccion masiva entre los once idiomas soportados.
- Atencion al cliente en vietnamita: la etiqueta "conversational" indica que puede gestionar conversaciones, util para soporte en vietnamita con traduccion a otros idiomas.
- Traduccion de contenido para comunidades de la diaspora: el soporte de vietnamita, cantonés y chino resulta util para plataformas que atienden a comunidades del sudeste asiatico.
- Investigacion linguistica en idiomas de bajos recursos: el modelo puede servir como base para experimentos de traduccion automatica en vietnamita, hindi, ucraniano y cantonés, idiomas con menos recursos que el ingles o el aleman.
- Despliegue en entornos sin GPU dedicada: las cuantizaciones Q2_K (1,8 GB) y Q3_K_S (2,0 GB) permiten ejecutar el modelo en CPU con llama.cpp para traduccion de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q2_K, 2,5-2,6 GB con Q4_K_S o Q4_K_M, 3,3 GB con Q6_K y 4,2 GB con Q8_0, sin contar el overhead del contexto y el runtime.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 con cualquiera de las cuantizaciones Q4 o superiores. En GPUs de datacenter como A100 o H100 se ejecutaria sin problemas, aunque el modelo es pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, con cuantizaciones desde Q2_K hasta Q8_0; la version f16 (7,9 GB) requiere al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM (segun etiquetas del repositorio) y transformers para el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EraX-Translator-V1.0-GGUF | 3.880 M | No disponible | gemma | GGUF | Especializado en vietnamita, chino clasico y textos budistas |
| Modelos de traduccion NLLB-200 | Hasta 54.500 M | 512 tokens (aprox.) | CC-BY-NC 4.0 | safetensors | Cobertura de 200 idiomas, no comercial |
| Helsinki-NLP/opus-mt | 70-300 M | 512 tokens (aprox.) | CC-BY 4.0 | safetensors | Modelos pequenos por par de idiomas, sin cuantizacion GGUF oficial |
| Gemma 2 2B | 2.600 M | 8.192 tokens | gemma | safetensors, GGUF | Modelo generalista, no especializado en traduccion |

La comparativa es aproximada: no se dispone de datos de rendimiento de EraX-Translator-V1.0 que permitan una comparacion cuantitativa con estas alternativas. La ventaja diferencial del modelo es su especializacion declarada en vietnamita y textos budistas junto con cuantizaciones GGUF listas para usar.

## Limitaciones y advertencias

- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que imponen restricciones y obligaciones adicionales; conviene revisarla antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en traduccion; como todo modelo generativo, puede producir traducciones inexactas o inventar contenido.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que limita el diseno de pipelines con documentos largos.
- Sesgos conocidos: no disponibles; al estar orientado a textos budistas y chino clasico, el dominio de entrenamiento puede sesgar el estilo de las traducciones generales.
- Cobertura de idiomas desigual: aunque se listan once idiomas, no se detalla la calidad por par de idiomas; los pares con vietnamita son el foco declarado.
- Informacion de entrenamiento ausente: no se conocen los datos de entrenamiento, lo que dificulta evaluar riesgos de contaminacion o sesgos.
- Cuantizaciones de baja precision: Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- El repositorio incluye ficheros mmproj, pero no se documenta que capacidades multimodales estan activas ni como usarlas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EraX-Translator-V1.0-GGUF
- Modelo base: https://huggingface.co/erax-ai/EraX-Translator-V1.0
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/EraX-Translator-V1.0-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#EraX-Translator-V1.0-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
