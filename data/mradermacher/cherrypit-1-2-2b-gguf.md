# mradermacher/CherryPit-1.2-2B-GGUF

## Resumen

CherryPit-1.2-2B es un modelo de lenguaje compacto de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) desarrollado por DRUPEs y distribuido en formato GGUF por mradermacher. Se trata de un merge (fusion) de modelos orientado a tareas de programacion, desarrollo web, matematicas, razonamiento y tool calling, con enfasis en su uso on-device. La model card etiqueta explicitamente el modelo como derivado de la familia MiniCPM, lo que sugiere que la arquitectura subyacente es un transformer denso de esa linea.

El modelo resulta relevante por su tamano reducido, que lo hace apto para ejecucion en hardware de consumo, combinado con un conjunto de capacidades tipicamente asociadas a modelos mucho mayores (codigo, matematicas, function calling). La licencia Apache 2.0 facilita su adopcion comercial sin restricciones adicionales.

La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es escasa: la model card original de DRUPEs no se ha incluido en la informacion proporcionada, por lo que varios parametros tecnicos se indican como no disponibles. Esta ficha se basa en los metadatos del repositorio GGUF y en las etiquetas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de MiniCPM, segun etiquetas; detalles no disponibles) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a la familia MiniCPM y a un proceso de merge. Los merges combinan los pesos de dos o mas modelos afinados para agregar capacidades sin reentrenar desde cero; en este caso, las etiquetas sugieren que se han fusionado habilidades de codigo, desarrollo web, matematicas, razonamiento y tool calling. El modelo base declarado es DRUPEs/CherryPit-1.2-2B, del que este repositorio es una cuantizacion estatica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El proceso de cuantizacion realizado por mradermacher emplea la version 2 del pipeline de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf), y se ofrece una variante con quants ponderados/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y asistencia en codigo, con enfasis en desarrollo web.
- Razonamiento matematico (segun etiquetas del autor).
- Tool calling / function calling (segun etiquetas del autor).
- Razonamiento multi-paso orientado a agentes (segun etiquetas del autor).
- Disenado para inferencia on-device por su tamano reducido.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente de codigo en el editor: con 2,5 mil millones de parametros y cuantizaciones de 1,1 a 1,7 GB, puede ejecutarse localmente en un portatil para autocompletado y explicacion de fragmentos de codigo sin enviar datos a la nube.
- Generacion de componentes web: el modelo esta etiquetado para desarrollo web, por lo que puede emplearse para producir plantillas HTML/CSS/JS y pequenos componentes en flujos de prototipado rapido.
- Automatizacion de tool calling en agentes ligeros: su soporte declarado de function calling permite integrarlo en pipelines que invocan APIs o funciones locales en entornos con recursos limitados.
- Resolucion de problemas matematicos paso a paso: util para tutoria automatizada o verificacion de calculos en aplicaciones educativas, siempre con validacion posterior.
- Procesamiento en el borde (edge computing): al caber en cuantizacion Q4 en menos de 2 GB, es viable en dispositivos con poca memoria o en contenedores de bajo coste.
- Filtrado y clasificacion de texto en local: para tareas de etiquetado, resumen corto o extraccion de informacion en ingles donde la privacidad impide usar APIs externas.
- Base para fine-tuning ligero: su licencia Apache 2.0 y tamano permiten adaptarlo a dominios concretos con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB en cuantizaciones Q4-Q5; unos 3 GB en Q8_0; unos 5-6 GB en f16 (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien viable en CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI (sujeto a soporte de la arquitectura MiniCPM en cada framework).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CherryPit-1.2-2B (este) | 2,52 B | no disponible | Apache 2.0 | GGUF y safetensors | Merge orientado a codigo, matematicas y tool calling |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, familia ampliamente soportada |
| SmolLM2-1.7B | 1,7 B | 8 K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Modelo pequeno generalista de Hugging Face |
| MiniCPM-2B | 2,4 B | 4 K (segun documentacion publica del modelo) | Apache 2.0 (con condiciones) | safetensors, GGUF | Base arquitectonica probable de este merge |

Nota: los datos de contexto y rendimiento de los modelos comparados provienen de su documentacion publica y pueden variar; no se dispone de comparaciones de benchmarks directas con CherryPit-1.2-2B.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Al ser un merge sin benchmarks publicados, su calidad real frente a los modelos originales no esta verificada.
- Riesgo de alucinacion inherente a modelos de 2,5 B, especialmente en matematicas y codigo complejo; requiere validacion en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no esta disponible, lo que impide planificar casos de uso con ventanas largas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base DRUPEs/CherryPit-1.2-2B y de MiniCPM por si imponen restricciones adicionales.
- El repositorio tiene un volumen de descargas bajo (882) y un solo like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CherryPit-1.2-2B-GGUF
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/CherryPit-1.2-2B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CherryPit-1.2-2B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
