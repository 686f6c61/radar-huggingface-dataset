# mradermacher/Dhenu2-In-Llama3.2-3B-Instruct-GGUF

## Resumen

Dhenu2-In-Llama3.2-3B-Instruct-GGUF es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo KissanAI/Dhenu2-In-Llama3.2-3B-Instruct. No es un modelo nuevo: es una redistribución optimizada para inferencia local del modelo original de KissanAI, que a su vez ajusta (fine-tune) Llama 3.2 3B Instruct de Meta. El repositorio pone a disposición 12 variantes de cuantización que abarcan desde 1,5 GB (Q2_K) hasta 6,5 GB (f16), lo que permite ejecutar el modelo en hardware muy variado, desde portátiles con GPU consumer hasta servidores.

El modelo base cuenta con aproximadamente 3.212 millones de parámetros y etiqueta únicamente el idioma inglés. Está pensado para casos de conversación y generación de texto en entornos con recursos limitados. La cuantización de mradermacher emplea el formato GGUF, compatible con llama.cpp, Ollama y otras herramientas de inferencia local.

La relevancia de este repositorio radica en que facilita el despliegue en CPU y GPU consumer sin requerir infraestructura cloud, ofreciendo variantes recomendadas (Q4_K_S y Q4_K_M) que equilibran calidad y tamaño. Al tratarse de un modelo de 3B, su consumo de memoria es reducido, lo que lo hace accesible para prototipado, edge computing y aplicaciones donde la latencia baja y el coste mínimo son prioritarios frente a la máxima calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); repo de 29,3 GB |

## Arquitectura y entrenamiento

El repositorio no contiene el modelo entrenado desde cero, sino cuantizaciones GGUF estáticas del checkpoint KissanAI/Dhenu2-In-Llama3.2-3B-Instruct, que hereda la arquitectura transformer de Llama 3.2 3B Instruct. La cuantizacion se ha realizado con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), produciendo ficheros GGUF en diversos anchos de bit.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original de KissanAI empleo RLHF, DPO u otras tecnicas de alineacion. La model card de este repositorio no detalla innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Existe, no obstante, un repositorio hermano con cuantizaciones imatriz/ponderadas (i1-GGUF) para quien necesite mayor calidad que las cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte para el formato de chat de Llama 3.2 (pipeline conversacional).
- Razonamiento general y respuesta a instrucciones derivadas del ajuste Instruct de Llama 3.2.
- Posible soporte de tool calling/function calling heredado de Llama 3.2 Instruct, aunque no se documenta explicitamente en esta ficha; debe verificarse en el modelo base.
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- Ejecucion local en llama.cpp, Ollama y otros runtimes compatibles con GGUF.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Inferencia local en portatil: gracias a las variantes Q4_K_S (2,0 GB) y Q4_K_M (2,1 GB), el modelo puede ejecutarse en un portatil con 8 GB de RAM sin GPU dedicada usando llama.cpp, lo que permite prototipos de chatbot sin conexion a la nube.
- Asistente de codigo offline: en entornos sin acceso a API externas, el modelo puede servir como completador o generador de fragmentos de codigo y explicaciones, integrado en editores compatibles con llama.cpp u Ollama.
- Edge computing en dispositivos tipo Raspberry Pi 5: la variante Q2_K (1,5 GB) cabe en memoria de dispositivos con 4-8 GB de RAM, habilitando asistentes ligeros de texto para automatizacion doméstica o industrial.
- Prototipado rapido de pipelines conversacionales: la cuantizacion Q8_0 (3,5 GB) ofrece calidad casi identica al modelo original con un coste de VRAM reducido, adecuada para validar disenos de producto antes de migrar a modelos mayores.
- Generacion de texto por lotes en servidores sin GPU: con f16 (6,5 GB) o Q8_0 y llama.cpp, se pueden procesar tareas de clasificacion, resumen o extraccion de informacion en CPU a bajo coste.
- Integracion en aplicaciones de escritorio: el formato GGUF y el tamano reducido permiten incrustar el modelo en aplicaciones de escritorio (Electron, Qt) que requieran privacidad de datos sin salida a servicios externos.
- Fine-tuning rapido sobre cuantizacion: las variantes GGUF sirven como base para tecnicas de entrenamiento ligero (LoRA sobre llama.cpp) en prototipos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o RAM estimada segun cuantizacion: Q2_K ~1,5 GB; Q3_K_S ~1,6 GB; Q3_K_M ~1,8 GB; Q3_K_L ~1,9 GB; IQ4_XS ~1,9 GB; Q4_K_S ~2,0 GB; Q4_K_M ~2,1 GB; Q5_K_S ~2,4 GB; Q5_K_M ~2,4 GB; Q6_K ~2,7 GB; Q8_0 ~3,5 GB; f16 ~6,5 GB. A estas cifras hay que sumar la memoria del contexto KV cache, que depende de la longitud de secuencia elegida.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede ejecutar las variantes Q4 a Q8; en f16 se recomienda al menos 8 GB. No se requiere A100 ni H100: el modelo esta disenado para hardware consumer.
- Cabe en GPU consumer: si. Por ejemplo, RTX 3060 (6 GB) ejecuta Q4_K_M con contexto moderado; RTX 4060 (8 GB) ejecuta Q8_0; RTX 4090 (24 GB) permite f16 con contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime GGUF. El repositorio tambien declara compatibilidad con transformers endpoints (tag endpoints_compatible), aunque para uso en transformers habria que usar el modelo base original en Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. A modo orientativo, un modelo 3B en Q4_K_M suele alcanzar decenas de tokens por segundo en GPU consumer y unos pocos tokens por segundo en CPU, pero estos valores no proceden de datos oficiales del autor y deben medirse en el hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Dhenu2-In-Llama3.2-3B-Instruct-GGUF | 3,21B | no disponible | no disponible | GGUF | Hugging Face |
| KissanAI/Dhenu2-In-Llama3.2-3B-Instruct (modelo base) | 3,21B | no disponible | no disponible | safetensors (transformers) | Hugging Face |
| mradermacher/Dhenu2-In-Llama3.2-3B-Instruct-i1-GGUF | 3,21B | no disponible | no disponible | GGUF imatrix | Hugging Face |
| Llama 3.2 3B Instruct (Meta) | 3,21B | 128K en la version original | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |

Nota: la comparativa se centra en disponibilidad y formato; el rendimiento comparado no puede evaluarse porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos en la model card. Al derivar de Llama 3.2 3B, cabe esperar sesgos inherentes al modelo original, que no se han medido en este repositorio.
- Riesgo de alucinacion: un modelo de 3B presenta mayor propension a alucinaciones que modelos mas grandes, especialmente en tareas de conocimiento factual o matematicas complejas.
- Limitacion de idioma: el repositorio declara unicamente ingles (en). El rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: no se especifica en los metadatos del repositorio. Antes de uso comercial es imprescindible consultar la licencia del modelo base KissanAI/Dhenu2-In-Llama3.2-3B-Instruct y la de Llama 3.2 de Meta, ya que las condiciones de redistribucion y uso comercial se heredan.
- Cuantizacion: las variantes Q2_K, Q3_K_S y Q3_K_M degradan la calidad respecto al original; la model card advierte explicitamente que Q3_K_M es de "lower quality". Para produccion se recomienda Q4_K_M o superior.
- Compatibilidad con i1-GGUF: las cuantizaciones con imatriz (i1-GGUF) suelen ofrecer mejor calidad por bit; si la precision es critica, considerese ese repositorio hermano.
- Caveat de despliegue: los ficheros GGUF requieren un runtime compatible; no pueden cargarse directamente con transformers sin convertir a safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dhenu2-In-Llama3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/KissanAI/Dhenu2-In-Llama3.2-3B-Instruct
- Repositorio i1-GGUF (cuantizaciones imatriz): https://huggingface.co/mradermacher/Dhenu2-In-Llama3.2-3B-Instruct-i1-GGUF
- Model page con listado de descargas: https://hf.tst.eu/model#Dhenu2-In-Llama3.2-3B-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones y FAQ de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
