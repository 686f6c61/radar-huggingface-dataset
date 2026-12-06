# mradermacher/Mira-v1.2-dpo-27B-GGUF

## Resumen

Mira-v1.2-dpo-27B-GGUF es la versión cuantizada en formato GGUF del modelo Lambent/Mira-v1.2-dpo-27B, un modelo de lenguaje de 27.009.007.616 parámetros (aproximadamente 27B) afinado con DPO (Direct Preference Optimization) sobre una base de tipo Gemma. La cuantización la ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, y ofrece un abanico de cuantizaciones estáticas desde Q2_K hasta Q8_0, además de variantes multimodales (mmproj) que sugieren capacidades de visión en el modelo original.

El modelo está pensado para inferencia local y despliegue en entornos con recursos limitados mediante llama.cpp, Ollama u otros motores compatibles con GGUF. Su relevancia radica en que permite ejecutar un modelo de 27B con licencia Gemma en hardware de consumo, algo imposible con los pesos originales en precisión completa (que ocuparían aproximadamente 54 GB en bf16).

La información pública disponible es limitada: la model card del cuantizador no incluye detalles sobre arquitectura interna, longitud de contexto, benchmarks ni composición exacta del dataset de entrenamiento. Los datos de la ficha se basan en los metadatos del repositorio y en la información declarada por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo Gemma, transformer decoder) |
| Parametros totales | 27.009.007.616 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | gemma |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Por el tamaño (27B parámetros) y la licencia Gemma, se trata presumiblemente de un transformer decoder de la familia Gemma, pero la model card no confirma la variante exacta ni la longitud de contexto nativa. La presencia de ficheros mmproj (multi-modal supplement) en el repositorio indica que el modelo base incorpora capacidades multimodales, probablemente visión.

El modelo base Lambent/Mira-v1.2-dpo-27B ha sido afinado mediante DPO (Direct Preference Optimization) sobre los siguientes datasets declarados en los metadatos: CyberNative/Code_Vulnerability_Security_DPO, nbeerbower/GreatFirewall-DPO, nbeerbower/synthetic-fiction-dpo, jondurbin/gutenberg-dpo-v0.1 y nbeerbower/gutenberg2-dpo. Esta combinación sugiere un enfoque en seguridad de código, ficción sintética y texto literario de dominio público (Gutenberg), orientado a mejorar la calidad de respuesta conversacional y creativa. No se especifica el número de tokens de entrenamiento ni si hubo fases adicionales de RLHF.

La cuantización realizada por mradermacher es de tipo estático (quantize_version: 2, output_tensor_quantised: 1), con variantes i1 (imatrix) disponibles en un repositorio separado para quienes priorizan la calidad sobre el tamaño.

## Capacidades

- Generación de texto conversacional y creativo, con especial énfasis en ficción y narrativa (según los datasets de DPO empleados).
- Razonamiento sobre seguridad de código y vulnerabilidades, derivado del dataset Code_Vulnerability_Security_DPO.
- Capacidades multimodales (visión) presumibles gracias a los ficheros mmproj incluidos, aunque no se detalla su alcance.
- Soporte de conversaciones multi-turno (tag conversational en los metadatos).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integración en APIs compatibles con OpenAI.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistencia conversacional local: el modelo puede gestionarse en un equipo con GPU de consumo usando la cuantización Q4_K_M (16,6 GB), lo que permite desplegar un asistente privado sin depender de la nube.
- Generación de ficción y narrativa: el afinado con datasets como synthetic-fiction-dpo y gutenberg2-dpo lo hace adecuado para redacción creativa, continuación de relatos y generación de diálogos con estilo literario.
- Revisión de seguridad de código: gracias al dataset Code_Vulnerability_Security_DPO, puede emplearse como apoyo en la detección y explicación de vulnerabilidades en fragmentos de código durante revisiones de pull requests.
- Análisis de documentos con imágenes: si se carga el fichero mmproj correspondiente, el modelo puede procesar entradas multimodales para tareas de descripción o extracción de información de capturas y figuras.
- Prototipado de chatbots en entornos con recursos limitados: con Q3_K_M (13,5 GB) o IQ4_XS (15,0 GB) se puede ejecutar en GPUs de 16 GB de VRAM, útil para demos y pruebas de concepto.
- Investigación en alineación y DPO: al ser un modelo afinado con preferencias sobre datasets públicos, sirve como base para estudiar el efecto del DPO en dominios específicos (ficción, seguridad de código).
- Despliegue en servidores de inferencia compatibles con GGUF: mediante llama.cpp u Ollama se puede servir como API local para aplicaciones de escritorio o integraciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, pesos + overhead aproximado):
  - Q2_K: ~10,6 GB de pesos; ~12 GB de VRAM.
  - Q3_K_M: ~13,5 GB; ~15 GB de VRAM.
  - IQ4_XS: ~15,0 GB; ~16-17 GB de VRAM.
  - Q4_K_M: ~16,6 GB; ~18 GB de VRAM.
  - Q5_K_M: ~19,4 GB; ~21 GB de VRAM.
  - Q6_K: ~22,3 GB; ~24 GB de VRAM.
  - Q8_0: ~28,8 GB; ~30 GB de VRAM.
  - Añadir ~0,7-1,0 GB si se carga el mmproj multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; RTX 3090 (24 GB) para Q4/Q5; A100 40 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M y en GPUs de 16 GB con cuantizaciones Q3/IQ4. En GPUs de 8-12 GB solo con Q2_K o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI que acepten GGUF. Para los pesos safetensors originales, vLLM o TGI.
- Latencia y throughput: no disponibles; dependerán del hardware y del backend. Como referencia orientativa, un modelo de 27B en Q4_K_M en una RTX 4090 suele moverse en el orden de decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mira-v1.2-dpo-27B-GGUF | 27B | no disponible | gemma | GGUF | Cuantizado por mradermacher, con mmproj |
| Gemma 2 27B (base oficial) | 27B | 8K (según documentación oficial de Gemma 2) | gemma | safetensors, GGUF | Modelo base de referencia; Mira deriva de la familia Gemma |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con licencia más permisiva |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 | safetensors, GGUF | Mayor contexto y licencia permisiva, pero más parámetros |

La comparación con Gemma 2 27B es la más directa por procedencia, aunque no se confirma que Mira use exactamente esa base. Mistral Small y Qwen2.5 ofrecen licencias más permisivas para uso comercial, lo que es un factor decisivo frente a la licencia Gemma.

## Limitaciones y advertencias

- La licencia Gemma impone restricciones de uso comercial y requiere aceptar los términos de uso de Gemma; conviene revisarlos antes de desplegar en producción.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documenta la longitud de contexto, por lo que no se puede asumir una ventana amplia; conviene probar empíricamente antes de usarlo con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de benchmarks publicados que permitan calibrar su fiabilidad.
- El afinado con DPO sobre datasets de ficción y seguridad de código puede introducir sesgos de estilo o de dominio; no se han publicado evaluaciones de sesgo.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- La información sobre arquitectura y entrenamiento es escasa; la model card del cuantizador no sustituye a la del autor original, que no se ha podido verificar en detalle.
- El repositorio ocupa 188,1 GB por incluir todas las cuantizaciones; la descarga debe hacerse fichero a fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mira-v1.2-dpo-27B-GGUF
- Modelo base: https://huggingface.co/Lambent/Mira-v1.2-dpo-27B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Mira-v1.2-dpo-27B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Mira-v1.2-dpo-27B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset CyberNative/Code_Vulnerability_Security_DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset nbeerbower/GreatFirewall-DPO: https://huggingface.co/datasets/nbeerbower/GreatFirewall-DPO
- Dataset nbeerbower/synthetic-fiction-dpo: https://huggingface.co/datasets/nbeerbower/synthetic-fiction-dpo
- Dataset jondurbin/gutenberg-dpo-v0.1: https://huggingface.co/datasets/jondurbin/gutenberg-dpo-v0.1
- Dataset nbeerbower/gutenberg2-dpo: https://huggingface.co/datasets/nbeerbower/gutenberg2-dpo
