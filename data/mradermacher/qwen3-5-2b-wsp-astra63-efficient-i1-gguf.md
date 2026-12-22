# mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-i1-GGUF

## Resumen

Qwen3.5-2B-WSP-Astra63-Efficient-i1-GGUF es un paquete de cuantizaciones GGUF con calibracion imatrix generado por mradermacher a partir del modelo jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient, un modelo de lenguaje de aproximadamente 1.940 millones de parametros derivado de la familia Qwen3.5-2B y editado mediante tecnicas de weight-space programming (WSP). El objetivo declarado del modelo base es mejorar la eficiencia de razonamiento y de inferencia en un modelo pequeno, reduciendo el coste de generacion sin sacrificar capacidad de razonamiento.

El repositorio no contiene un modelo entrenado desde cero, sino un conjunto de artefactos de cuantizacion en formato GGUF (desde IQ1_S hasta Q5_K_M) pensados para su uso con llama.cpp y motores compatibles, con archivos que oscilan entre 0,9 GB y 1,5 GB. La relevancia practica radica en que permite ejecutar un modelo de razonamiento de ~2B parametros en hardware muy modesto, incluidas CPU y GPUs de consumo, con licencia Apache 2.0 y etiquetas que indican compatibilidad con endpoints conversacionales.

La model card indica que el modelo base es multimodal (vision), si bien los ficheros mmproj se distribuyen en el repositorio estatico hermano, no en este. Los idiomas declarados en las etiquetas son ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles concretos no disponibles) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S (lista parcial en la informacion disponible) |
| Idiomas soportados | Ingles y frances (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix, i1); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5-2B y de las etiquetas weight-space-programming, wsp-harness y weight-editing, que indican que el modelo se obtuvo editando los pesos de un modelo preentrenado en lugar de entrenarlo desde cero. La etiqueta reasoning-efficiency sugiere que la edicion de pesos busca reducir el coste computacional del razonamiento (por ejemplo, cadenas de pensamiento mas cortas) manteniendo la calidad de respuesta.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Las cuantizaciones de este repositorio se generaron con calibracion imatrix (archivo imatrix.gguf de 0,1 GB incluido) y el sufijo i1 indica el esquema de cuantizacion de mradermacher.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento con modo de pensamiento (etiquetas think), segun las etiquetas reasoning y reasoning-efficiency.
- Eficiencia de inferencia mejorada respecto al modelo base, orientada a modelos pequenos.
- Capacidad multimodal (vision) declarada para el modelo base; los ficheros mmproj se encuentran en el repositorio estatico hermano, no en este.
- Compatibilidad con endpoints conversacionales (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con cuantizaciones Q4_K_M (1,4 GB) o IQ4_XS (1,3 GB) el modelo cabe en cualquier GPU de consumo con 4 GB de VRAM o incluso en CPU, permitiendo un chatbot privado sin conexion a internet.
- Razonamiento en dispositivos de borde: las variantes IQ3_S o Q3_K_M (1,2 GB) permiten desplegar un modelo con modo de pensamiento en Raspberry Pi o mini-PC con 4-8 GB de RAM, utiles para clasificacion y resumen de documentos locales.
- Prototipado rapido de pipelines de razonamiento: la etiqueta reasoning-efficiency sugiere cadenas de pensamiento mas cortas, lo que reduce latencia y coste en entornos de desarrollo donde se itera sobre prompts.
- Aplicaciones multilingues ingles-frances: el soporte declarado de ambos idiomas permite usarlo en atencion al cliente o generacion de contenido para mercados francofonos y anglofonos.
- Evaluacion de tecnicas WSP: investigadores que estudien weight-space programming pueden comparar este modelo editado frente al Qwen3.5-2B original usando las mismas cuantizaciones GGUF.
- Integracion en herramientas de escritorio: al ser GGUF, se integra directamente en llama.cpp, Ollama o LM Studio, lo que facilita su inclusion en asistentes de escritorio o plugins de editores.
- Vision en el borde (con el repositorio estatico): descargando los ficheros mmproj del repositorio hermano, el modelo puede procesar imagenes en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 y 2,5 GB segun cuantizacion (IQ2_M ~1,0 GB, Q4_K_M ~1,4 GB, Q5_K_M ~1,5 GB, mas overhead de contexto KV).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo; las cuantizaciones IQ2/IQ3 caben incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-WSP-Astra63-Efficient-i1-GGUF (este) | ~1,94B | no disponible | Apache 2.0 | GGUF (imatrix) | Edicion WSP para eficiencia de razonamiento; vision en repo hermano |
| Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 (segun familia Qwen) | safetensors / GGUF | Modelo original sin edicion WSP |
| mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF | ~1,94B | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas sin imatrix; incluye mmproj |
| Modelos de ~2B de otras familias (p. ej. Gemma, Llama) | ~2B | no disponible | licencias variables | GGUF / safetensors | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-2B hereda los sesgos del modelo original, no documentados aqui.
- Riesgo de alucinacion: inherente a modelos de ~2B parametros; las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad y aumentan el riesgo.
- Limitaciones de contexto o idioma: solo ingles y frances declarados; el contexto maximo no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient y de la familia Qwen3.5.
- Las cuantizaciones IQ1_S e IQ1_M estan marcadas por el autor como "for the desperate" y "mostly desperate"; no son aptas para produccion.
- El modelo es multimodal segun la model card, pero los ficheros mmproj no estan en este repositorio; para vision hay que acudir al repositorio estatico.
- El repositorio ocupa 26,8 GB por incluir todas las cuantizaciones; descargar solo el fichero deseado.
- No hay informacion sobre tool calling, agentes ni benchmarks; no asumir estas capacidades en produccion sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-i1-GGUF
- Modelo base: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Pagina de descarga de mradermacher: https://hf.tst.eu/model#Qwen3.5-2B-WSP-Astra63-Efficient-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
