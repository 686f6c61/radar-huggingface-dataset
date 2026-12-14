# mradermacher/EZO-Llama-3.2-3B-Instruct-dpoE-GGUF

## Resumen

EZO-Llama-3.2-3B-Instruct-dpoE-GGUF es la version cuantizada en formato GGUF del modelo AXCXEPT/EZO-Llama-3.2-3B-Instruct-dpoE, un ajuste fino de Llama 3.2 3B Instruct de Meta. El modelo original ha sido sometido a un proceso de DPO (Direct Preference Optimization) por parte del autor AXCXEPT, y esta ficha corresponde a la conversion a GGUF realizada por mradermacher, un conocido publicador de cuantizaciones para el ecosistema llama.cpp.

El modelo resuelve el problema de desplegar un asistente conversacional de 3.212.749.888 parametros en hardware de consumo, ofreciendo un abanico de cuantizaciones que van desde 1,5 GB (Q2_K) hasta 6,5 GB (f16). Al estar basado en Llama 3.2, hereda la arquitectura transformer decoder-only de Meta y su ventana de contexto, aunque esta ficha no dispone de confirmacion explicita del contexto en la informacion proporcionada.

Es relevante ahora porque permite ejecutar localmente un modelo afinado con DPO en GPUs consumer y en CPU, con soporte multilingue declarado para nueve idiomas (ingles, japones, aleman, frances, italiano, portugues, hindi, espanol y tailandes) y compatibilidad con endpoints de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, jp, de, fr, it, pt, hi, es, th |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE, disenado para instrucciones y conversacion. Sobre esa base, AXCXEPT aplico un ajuste fino con DPO (Direct Preference Optimization), una tecnica de alineacion por preferencias que no requiere un modelo de recompensa separado y que busca mejorar la calidad y el seguimiento de instrucciones respecto al modelo Instruct original.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset de preferencias ni si hubo fases adicionales de RLHF o SFT. Tampoco se documentan innovaciones tecnicas especificas del ajuste (por ejemplo, decodificacion especulativa o atencion lineal). La contribucion de esta ficha concreta es la cuantizacion: mradermacher ha generado cuantizaciones estaticas (no imatrix) del modelo, con la version imatrix disponible en un repositorio separado.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat, heredado de Llama 3.2 Instruct.
- Seguimiento de instrucciones mejorado mediante el ajuste DPO del modelo base.
- Capacidades multilingues declaradas para nueve idiomas: ingles, japones, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 3B parametros.
- Generacion de codigo y tareas de matematicas sencillas, sin garantias de rendimiento especificas documentadas.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documenta soporte de vision ni audio; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en un equipo de sobremesa o portatil gracias a las cuantizaciones Q4_K_M (2,1 GB) y Q5_K_M (2,4 GB), que caben en GPUs consumer de 4-8 GB de VRAM.
- Prototipado rapido de chatbots: con Q8_0 (3,5 GB) se obtiene una calidad cercana al modelo original en una unica GPU de 8 GB, ideal para validar flujos conversacionales antes de escalar a modelos mayores.
- Despliegue en CPU o entornos sin GPU: las cuantizaciones Q2_K (1,5 GB) e IQ3_S (1,6 GB) permiten ejecutar el modelo en servidores sin acelerador, con llama.cpp u Ollama, para tareas de baja latencia no critica.
- Generacion de texto multilingue: el soporte declarado de espanol, frances, aleman, italiano, portugues, hindi, japones y tailandes lo hace util para borradores y respuestas en aplicaciones de atencion al cliente en varios idiomas.
- Educacion e investigacion: al ser un modelo pequeno y abierto bajo licencia llama3.2, sirve para experimentar con tecnicas de alineacion DPO y comparar el efecto de la cuantizacion en la calidad de las respuestas.
- Integracion en pipelines de CI/CD y herramientas de desarrollo: puede usarse como generador de texto auxiliar (resumenes de commits, mensajes de error, documentacion) en entornos con recursos limitados, aunque sin soporte documentado de tool calling.
- Filtrado y clasificacion de texto: su tamano reducido permite procesar lotes de documentos en local para tareas de etiquetado o resumen, manteniendo los datos fuera de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB (Q2_K), 2,1 GB (Q4_K_M), 2,7 GB (Q6_K), 3,5 GB (Q8_0) y 6,5 GB (f16), sin contar el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para cuantizaciones Q4 y Q5 (GTX 1650, RTX 3050, RTX 4060, RTX 4090); para f16 se recomienda 8 GB o mas.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers y con endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EZO-Llama-3.2-3B-Instruct-dpoE-GGUF | 3,21B | no disponible | llama3.2 | GGUF | Ajuste DPO de Llama 3.2 3B; 15 cuantizaciones |
| Llama 3.2 3B Instruct (Meta) | 3,21B | 128K (segun Meta) | llama3.2 | safetensors, GGUF | Modelo base original sin DPO |
| Qwen2.5 3B Instruct | 3,09B | 32K (segun Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini Instruct | 3,82B | 128K (segun Microsoft) | MIT | safetensors, GGUF | Enfocado en razonamiento y codigo |

Nota: los datos de contexto y licencia de los modelos comparables provienen de sus respectivas documentaciones publicas y no de la informacion proporcionada en esta ficha; verifiquense antes de tomar decisiones de produccion.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 3.2, puede heredar sesgos presentes en los datos de entrenamiento de Meta y en el dataset de preferencias de AXCXEPT; no se documenta una evaluacion de sesgos especifica.
- Riesgo de alucinacion: como todo modelo de 3B parametros, tiende a inventar datos en tareas de conocimiento factual o razonamiento complejo; no debe usarse como fuente de verdad sin verificacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta confirmada en la informacion disponible; el soporte de espanol, hindi, tailandes y japones es declarado pero no se documenta su calidad relativa frente al ingles.
- Restricciones de licencia: la licencia llama3.2 de Meta impone condiciones de uso, incluida la politica de uso aceptable y obligaciones de atribucion; debe revisarse antes de uso comercial.
- Caveat de produccion: las cuantizaciones bajas (Q2_K, IQ3_XS) degradan la calidad; para produccion se recomienda Q4_K_M o superior. Ademas, el modelo no documenta soporte de tool calling, lo que limita su uso en pipelines de agentes.
- El repositorio ocupa 33,9 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/EZO-Llama-3.2-3B-Instruct-dpoE-GGUF
- Modelo base (transformers): https://huggingface.co/AXCXEPT/EZO-Llama-3.2-3B-Instruct-dpoE
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/EZO-Llama-3.2-3B-Instruct-dpoE-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#EZO-Llama-3.2-3B-Instruct-dpoE-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
