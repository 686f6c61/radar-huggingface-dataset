# mradermacher/Llama-3.2-3B-HTML-GGUF

## Resumen

Llama-3.2-3B-HTML-GGUF es la version cuantizada en formato GGUF del modelo wesjos/Llama-3.2-3B-HTML, un ajuste fino completo (full fine-tune) de Llama 3.2 3B orientado a la generacion de codigo HTML y interfaces de usuario. El modelo base es Llama 3.2 de Meta, con 3.212.749.888 parametros, y ha sido especializado mediante SFT para producir marcado HTML sin cadena de pensamiento (no-cot), es decir, generando directamente el codigo de salida sin razonamiento intermedio explicito.

Esta version GGUF ha sido producida por mradermacher, un conocido publicador de cuantizaciones estaticas para llama.cpp y ecosistemas compatibles. El repositorio ofrece un abanico de cuantizaciones que van desde Q2_K (1,5 GB) hasta f16 (6,5 GB), lo que permite desplegar el modelo en hardware muy modesto, incluidas GPU de consumo e incluso CPU.

La relevancia de este modelo radica en su especializacion vertical: en lugar de competir en capacidades generales, se enfoca en la generacion de UI y HTML, una tarea concreta donde un modelo de 3B ajustado puede resultar mas util y economico que un modelo generalista mucho mayor. Su licencia Llama 3.2 Community permite uso comercial bajo condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B, 128K en el modelo base, sin confirmar en este ajuste) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | llama3.2 / llama-3.2-community-license |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo original en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.2 3B, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3. Sobre esta base, el autor original (wesjos) realizo un ajuste fino completo (full fine-tune) mediante SFT para especializarlo en generacion de HTML y UI. La model card indica las etiquetas "sft", "full-finetune", "html", "no-cot" y "ui-generation", lo que confirma que el entrenamiento busca producir marcado directamente, sin pasos intermedios de razonamiento.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion la ha realizado mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. El repositorio ocupa 29,3 GB e incluye todos los ficheros GGUF listados.

## Capacidades

- Generacion de codigo HTML y marcado para interfaces de usuario (UI generation).
- Generacion directa sin cadena de pensamiento (no-cot): produce la salida HTML de forma inmediata.
- Conversacional: el tag "conversational" indica soporte para dialogos multi-turno.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Compatible con endpoints (tag "endpoints_compatible").
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Prototipado rapido de interfaces: el modelo genera directamente bloques HTML a partir de una descripcion, lo que permite iterar sobre maquetas de UI en segundos sin escribir marcado a mano.
- Generacion de plantillas de correo y paginas estaticas: util para producir HTML repetitivo (newsletters, landing pages sencillas) de forma automatizada en pipelines de contenido.
- Asistente integrado en editores de codigo: al ser un modelo de 3B cuantizado a Q4 (unos 2 GB), puede ejecutarse en local junto al IDE para autocompletar o generar fragmentos HTML sin enviar datos a la nube.
- Generacion de componentes para frameworks frontend: puede emplearse como primer paso para producir estructuras HTML que luego se adapten a React, Vue u otros frameworks.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones pequenas (Q2_K 1,5 GB, Q4_K_M 2,1 GB) puede correr en CPU o en GPU de gama baja, lo que lo hace apto para demos y entornos de desarrollo sin infraestructura dedicada.
- Educacion y experimentacion: sirve como ejemplo de ajuste fino especializado sobre Llama 3.2 y de flujo de cuantizacion GGUF para quienes estudian tecnicas de destilacion de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q2_K ~1,5 GB; Q3_K_M ~1,8 GB; Q4_K_M ~2,1 GB; Q5_K_M ~2,4 GB; Q6_K ~2,7 GB; Q8_0 ~3,5 GB; f16 ~6,5 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad y contexto; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4-8 GB de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (3B) y las cuantizaciones Q4, se espera una generacion fluida en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-3.2-3B-HTML-GGUF | 3,21B | no disponible | HTML / UI generation | Llama 3.2 Community | GGUF |
| Llama 3.2 3B (base) | 3,21B | 128K (modelo base) | Proposito general | Llama 3.2 Community | safetensors, GGUF |
| Qwen2.5-Coder-3B | ~3B | 32K (segun version) | Codigo general | Apache 2.0 (segun version) | safetensors, GGUF |

La comparativa con Qwen2.5-Coder se ofrece como referencia de categoria (modelo pequeno orientado a codigo); no se dispone de datos de rendimiento comparativo en la informacion proporcionada. El modelo aqui descrito se diferencia por su especializacion estrecha en HTML/UI y su modo no-cot.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino esta orientado a HTML/UI, por lo que su rendimiento en tareas generales puede degradarse respecto al Llama 3.2 3B original.
- Idiomas limitados: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir marcado HTML invalido, etiquetas no cerradas o atributos incorrectos; se recomienda validacion automatica de la salida.
- Sin datos de benchmarks: no hay evidencia publicada de calidad frente a alternativas, lo que dificulta una evaluacion objetiva.
- Licencia: Llama 3.2 Community License impone condiciones para uso comercial (entre ellas, obligaciones de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales); revisar antes de produccion.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- Sin cuantizaciones ponderadas/imatrix: el autor indica que no estan disponibles, lo que puede afectar a la calidad en cuantizaciones bajas.
- Contexto no confirmado: aunque el modelo base soporta 128K, no se confirma que el ajuste fino conserve esa ventana; verificar antes de usarlo con contextos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3.2-3B-HTML-GGUF
- Modelo base (ajuste fino original): https://huggingface.co/wesjos/Llama-3.2-3B-HTML
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3.2-3B-HTML-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
