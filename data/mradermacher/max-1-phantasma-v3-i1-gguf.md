# mradermacher/Max-1-phantasma-v3-i1-GGUF

## Resumen

Max-1-phantasma-v3-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Max-1-phantasma-v3, publicado originalmente por MaximusAILabs y convertido por el usuario mradermacher mediante su pipeline de cuantizacion con pesos ponderados e importance matrix (imatrix). El repositorio no incluye una model card descriptiva del modelo base: la informacion disponible se limita a metadatos de la conversion, por lo que no es posible confirmar arquitectura, tamano, contexto ni capacidades del modelo original.

El dato de parametros totales reportado en los metadatos de safetensors es de 899.013, una cifra que no es coherente con un modelo de lenguaje completo y que probablemente corresponde a un unico tensor o a un recuento parcial; debe interpretarse con cautela. El repositorio tiene un tamano de 0.0 GB y cero descargas, lo que sugiere una publicacion reciente o incompleta.

La relevancia de este repositorio es, por tanto, limitada y condicionada: sirve como punto de acceso a versiones cuantizadas del modelo base para inferencia local, pero cualquier evaluacion tecnica seria requiere consultar el repositorio original de MaximusAILabs, del que no se dispone de informacion en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 899.013 (dato de safetensors, posiblemente parcial o no representativo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado a partir de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Max-1-phantasma-v3: la model card del repositorio cuantizado no describe si se trata de un transformer denso, un modelo MoE, un hibrido SSM/attention ni ninguna otra variante. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares.

Lo unico documentado es el proceso de cuantizacion: se han generado cuantizaciones ponderadas con importance matrix (imatrix) a partir del repositorio MaximusAILabs/Max-1-phantasma-v3, usando un pipeline con quantize_version 2 y convert_type hf. La etiqueta "nicoboss" en los metadatos sugiere el uso de una herramienta o metodologia asociada a ese autor para la generacion de imatrix, pero no se detalla mas.

## Capacidades

No disponible. La informacion proporcionada no documenta las capacidades del modelo base (generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingueismo ni modos especiales como thinking). Cualquier afirmacion al respecto requeriria consultar la model card del repositorio original de MaximusAILabs.

## Casos de uso

No disponible. Sin conocer arquitectura, contexto, licencia ni capacidades del modelo base, no es posible recomendar casos de uso concretos con rigor. La unica aplicacion directamente inferible es la ejecucion local de inferencia mediante llama.cpp u otros runners compatibles con GGUF, eligiendo el nivel de cuantizacion segun la memoria disponible; no obstante, se desconoce si el modelo es adecuado para tareas de produccion, atencion al cliente, generacion de codigo, analisis de documentos o cualquier otro escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el numero real de parametros del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos aportados.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) son compatibles con el formato GGUF; vLLM y TGI requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base (parametros, contexto, rendimiento, licencia) para establecer una comparacion fundamentada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documentan sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion y comportamiento no evaluables sin benchmarks ni descripcion del modelo base.
- La cifra de parametros reportada (899.013) es inconsistente con un LLM tipico y no debe usarse para dimensionar hardware.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia en el repositorio original de MaximusAILabs antes de cualquier despliegue.
- Idiomas soportados desconocidos: no se puede garantizar un rendimiento adecuado en castellano.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB: posible publicacion incompleta o en curso; conviene verificar la integridad de los archivos antes de usarlos.
- Las cuantizaciones de baja precision (IQ1, IQ2) pueden degradar notablemente la calidad; sin evaluaciones no es posible cuantificar esa perdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Max-1-phantasma-v3-i1-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v3
