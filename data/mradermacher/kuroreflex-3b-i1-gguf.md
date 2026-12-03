# mradermacher/KuroReflex-3B-i1-GGUF

## Resumen

KuroReflex-3B-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo KuroReflex-3B, publicada por el usuario mradermacher bajo su conocido esquema de cuantizacion con imatrix (i1). El modelo original, alojado en el repositorio engenho-ai/KuroReflex-3B, es un modelo de 3.085.938.688 parametros (aproximadamente 3B) orientado a inferencia en el borde (edge-ai) y conversacion, con soporte declarado para portugues e ingles. Esta version GGUF no introduce cambios en la arquitectura ni en los pesos: es una conversion del checkpoint original a formatos cuantizados de llama.cpp para su uso en CPU y GPU de consumo.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 3B en hardware modesto, con un abanico de cuantizaciones que va desde 0,9 GB (IQ1_S) hasta 2,6 GB (Q6_K), cubriendo desde escenarios de extrema restriccion de memoria hasta calidad casi identica al modelo en punto flotante. El repositorio incluye ademas el fichero imatrix empleado para generar las cuantizaciones, lo que permite al usuario crear sus propias variantes.

Conviene senalar que la model card del cuantizador no documenta la arquitectura interna, el contexto nativo ni los datos de entrenamiento del modelo base; esta informacion no esta disponible en los materiales proporcionados. La licencia declarada es qwen-research, heredada del modelo base Qwen2.5-3B-Instruct segun el enlace de licencia incluido en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base engenho-ai/KuroReflex-3B; sin detalle en la informacion proporcionada) |
| Parametros totales | 3.085.938.688 (dato real de safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | qwen-research (other; enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base KuroReflex-3B en los materiales proporcionados. Los tags del repositorio (engenho-ai, linha-kuro, fast-reflex, edge-ai) sugieren un diseno orientado a inferencia rapida en dispositivos de borde, pero no se documenta si se trata de un transformer denso, un modelo con atencion lineal, una variante hibrida o un MoE. El recuento de parametros (3.085.938.688) es coherente con un transformer denso de aproximadamente 3B, pero esta afirmacion no puede confirmarse con los datos disponibles.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica concreta del repositorio es el proceso de cuantizacion: mradermacher ha generado las variantes i1 usando un fichero imatrix (importance matrix) derivado del modelo, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. El repositorio incluye tambien cuantizaciones estaticas en un repo hermano (mradermacher/KuroReflex-3B-GGUF). La etiqueta conversational indica que el modelo esta ajustado para dialogos multi-turno, aunque no se especifica el formato de prompt.

## Capacidades

- Generacion de texto conversacional: el tag conversational y la orientacion del modelo base apuntan a dialogos multi-turno, aunque no se documentan capacidades especificas de razonamiento, codigo o matematicas.
- Soporte multilingue limitado a portugues e ingles segun la model card; no se declaran otros idiomas.
- Inferencia en el borde: el tag edge-ai y el reducido tamano (3B) permiten ejecucion en dispositivos con recursos limitados.
- Cuantizacion flexible: el repositorio ofrece 24 variantes de cuantizacion, desde IQ1_S (0,9 GB) hasta Q6_K (2,6 GB), lo que permite ajustar el equilibrio calidad/memoria.
- Creacion de cuantizaciones propias: se incluye el fichero imatrix (0,1 GB) para generar variantes personalizadas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en dispositivos de borde: con cuantizaciones Q4_K_M (2,0 GB) o IQ4_XS (1,8 GB) el modelo cabe en moviles, Raspberry Pi de gama alta o mini-PC sin GPU dedicada, permitiendo un chatbot local en portugues o ingles sin conexion.
- Prototipado rapido de aplicaciones de chat: usar la variante Q4_K_S (1,9 GB) con llama.cpp u Ollama para validar flujos conversacionales antes de invertir en modelos mayores.
- Despliegue en entornos con memoria muy restringida: la variante IQ1_M (1,0 GB) permite ejecutar el modelo en dispositivos con menos de 2 GB de RAM disponible, a costa de una calidad notablemente inferior.
- Generacion de texto offline en portugues: el soporte nativo de pt lo hace adecuado para herramientas de redaccion o resumen en ese idioma en entornos sin acceso a la nube.
- Educacion e investigacion: el modelo y sus cuantizaciones sirven como caso de estudio de tecnicas de cuantizacion con imatrix y de despliegue de LLM en el borde.
- Integracion en pipelines de CI/CD para pruebas: al ser un GGUF ligero, puede incorporarse a tests automatizados de aplicaciones que consumen modelos locales sin requerir GPUs de datacenter.
- Creacion de variantes propias: el fichero imatrix permite a equipos con requisitos especificos de tamano generar cuantizaciones a medida con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: IQ1_S ~0,9 GB; IQ2_M ~1,2 GB; IQ3_M ~1,6 GB; IQ4_XS ~1,8 GB; Q4_K_M ~2,0 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB. Anadir margen para el contexto y el runtime (tipicamente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las variantes Q4 y Q5; una RTX 3060, RTX 4060 o superior permite cargar el modelo completo en VRAM con contexto amplio. En A100 o H100 el modelo es trivial en terminos de memoria, pero no aprovecha su capacidad de computo.
- GPU de consumo: si, cabe holgadamente en GTX 1650 (4 GB), RTX 3050, RTX 4060, RTX 4090 y similares. Las variantes IQ1 e IQ2 caben incluso en iGPUs con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar. No se documenta soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroReflex-3B-i1-GGUF | 3,09B | no disponible | qwen-research | GGUF (24 variantes) | Cuantizaciones i1 con imatrix; pt/en |
| Qwen2.5-3B-Instruct | 3,09B | no disponible en esta ficha | qwen-research | safetensors, GGUF | Modelo base de referencia de la familia Qwen2.5; el enlace de licencia de KuroReflex apunta a este modelo |
| mradermacher/KuroReflex-3B-GGUF | 3,09B | no disponible | qwen-research | GGUF (estaticas) | Variante estatica del mismo modelo, sin imatrix |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La model card del cuantizador no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base; no es posible evaluar riesgos de sesgo con la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en las cuantizaciones de baja precision (IQ1, IQ2 y Q2_K), que degradan notablemente la calidad.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma apreciable; el propio autor advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- Soporte linguistico limitado a portugues e ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La licencia qwen-research puede imponer restricciones al uso comercial; es responsabilidad del usuario revisar los terminos enlazados en la model card antes de desplegar el modelo en produccion.
- No se documenta la longitud de contexto nativa, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (27 de noviembre de 2026), lo que sugiere una publicacion reciente y sin validacion comunitaria extensa.
- El modelo base no incluye documentacion tecnica detallada en los materiales proporcionados; la trazabilidad de su entrenamiento es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/KuroReflex-3B-i1-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroReflex-3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/KuroReflex-3B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#KuroReflex-3B-i1-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
