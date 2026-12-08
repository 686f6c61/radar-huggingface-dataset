# mradermacher/logi-1.5b-GGUF

## Resumen

logi-1.5b es un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) desarrollado por el usuario guiiwfz y publicado originalmente en Hugging Face. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF elaborada por mradermacher, un conocido distribuidor de cuantizaciones estáticas para llama.cpp. El modelo se etiqueta con la arquitectura qwen2, lo que indica que parte de la familia Qwen2 de Alibaba como base estructural, y se ha afinado sobre un dataset de composicion no especificada (etiquetado como "custom") con la herramienta unsloth.

El modelo resuelve el problema de disponer de un modelo conversacional pequeno, de licencia Apache 2.0, ejecutable en hardware de consumo, y con pesos disponibles en un amplio abanico de cuantizaciones (desde Q2_K de 0,8 GB hasta f16 de 3,2 GB). Su relevancia actual radica en la combinacion de tamano reducido, licencia permisiva para uso comercial y compatibilidad con text-generation-inference y endpoints compatibles, lo que facilita su integracion en entornos de prototipado y despliegue ligero.

No obstante, la informacion publicada es escasa: la model card del repositorio GGUF es una plantilla generica de mradermacher sin descripcion funcional del modelo, sin datos de entrenamiento detallados, sin benchmarks y con inconsistencias entre los metadatos (el campo de idiomas declara "pt" en la ficha de Hugging Face y "en" en la model card). Cualquier evaluacion debe realizarse con cautela y verificacion empirica directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only, segun etiqueta del repositorio) |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | no disponible de forma fiable (metadatos contradictorios: "pt" en la ficha, "en" en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base guiiwfz/logi-1.5b se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen2, es decir, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y sesgos QKV caracteristicos de la familia Qwen2. El tamano de 1,54 mil millones de parametros encaja con la variante Qwen2-1.5B, aunque no se confirma en la informacion disponible si se trata de un fine-tuning completo o de un ajuste con adaptadores fusionados mediante unsloth.

El entrenamiento se realizo sobre un dataset etiquetado como "custom", sin que se especifiquen el numero de tokens, la composicion del corpus, la presencia de fases de RLHF o DPO ni la estrategia de alineacion. La unica innovacion tecnica documentada es el proceso de cuantizacion estatica de mradermacher, que genera variantes con distintos niveles de compresion y calidad; la model card indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia en el material proporcionado.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que permite desplegarlo como servicio HTTP con API tipo OpenAI.
- Ejecucion en llama.cpp y derivados (Ollama, LM Studio) gracias al formato GGUF.
- Capacidad multilingue: no confirmada; los metadatos se contradicen entre portugues e ingles.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: con cuantizaciones Q4_K_M de 1,1 GB, el modelo cabe en cualquier portatil moderno y permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Despliegue en dispositivos de borde: la variante Q2_K de 0,8 GB puede ejecutarse en mini-PC o Raspberry Pi con suficiente RAM, util para demos offline o entornos sin conectividad.
- Generacion de texto en pipelines de bajo volumen: integrable via text-generation-inference para tareas de resumen o reformulacion donde la latencia no sea critica.
- Educacion e investigacion: modelo de tamano contenido con licencia Apache 2.0, adecuado para experimentos de fine-tuning o analisis de comportamiento en aulas y laboratorios.
- Filtrado y clasificacion de texto ligera: su reducido coste de inferencia permite usarlo como primera etapa en cascadas de moderacion o etiquetado, reservando modelos mayores para los casos ambiguos.
- Entornos con restricciones de licencia: al ser Apache 2.0, puede incorporarse en productos comerciales sin obligacion de liberar el codigo, a diferencia de modelos con licencias de comunidad restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, 0,8 GB con Q2_K, 1,7 GB con Q8_0 y 3,2 GB con f16, mas el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones bajas; A100 o H100 no aportan ventaja significativa a este tamano y solo tienen sentido para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos ocho anos, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en safetensors) y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida, aunque por el tamano se espera una generacion en tiempo real en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| logi-1.5b (este) | 1,54 B | no disponible | Apache 2.0 | GGUF, safetensors | Fine-tuning comunitario sobre base qwen2; documentacion escasa |
| Qwen2-1.5B | 1,54 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base oficial, ampliamente evaluado y con benchmarks publicos |
| SmolLM2-1.7B | 1,7 B | 8.192 tokens (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Alternativa de Hugging Face con model card detallada y benchmarks |
| Llama 3.2 1B | 1,24 B | 128.000 tokens (segun documentacion publica) | Llama 3.2 Community License | safetensors, GGUF | Requiere aceptacion de licencia y tiene restricciones de uso comercial |

La comparativa se apoya en datos publicos de los modelos alternativos; para logi-1.5b no hay benchmarks que permitan establecer una comparacion de rendimiento real. La principal desventaja frente a sus alternativas es la ausencia de documentacion tecnica y de evaluaciones publicadas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es una plantilla generica de cuantizacion y no describe el proceso de entrenamiento, los datos ni las capacidades reales.
- Inconsistencia de idiomas: la ficha declara portugues y la model card declara ingles; no hay garantia de calidad en ningun idioma concreto sin evaluacion empirica.
- Riesgo elevado de alucinacion: los modelos de 1,5 B parametros tienen una capacidad limitada de razonamiento y factualidad, especialmente en tareas de conocimiento abierto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar el valor real en el configuracion del modelo base.
- Trazabilidad limitada: el autor original (guiiwfz) y el proceso de fine-tuning no estan documentados, lo que dificulta auditar sesgos o procedencia de los datos.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario debe verificar que el modelo base qwen2 y los datos de entrenamiento sean compatibles con dicha licencia.
- Sin garantias de soporte: 47 descargas y 0 likes en el momento de la consulta indican una adopcion muy baja y ausencia de comunidad que reporte fallos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/logi-1.5b-GGUF
- Modelo base: https://huggingface.co/guiiwfz/logi-1.5b
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#logi-1.5b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
