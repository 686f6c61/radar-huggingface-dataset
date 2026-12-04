# mradermacher/Llama3Ternary_10b-GGUF

## Resumen

Llama3Ternary_10b-GGUF es la version cuantizada en formato GGUF del modelo CMSManhattan/Llama3Ternary_10b, un transformer de tipo Llama 3 con pesos ternarios (1,58 bits) desarrollado por CMS Manhattan. La cuantizacion la ha realizado mradermacher, conocido por publicar versiones GGUF de modelos abiertos, y emplea los tipos de cuantizacion ternaria TQ1_0 y TQ2_0 propios de llama.cpp para pesos de tres valores (-1, 0, +1).

El modelo resuelve el problema de ejecutar un LLM de aproximadamente 9.640 millones de parametros en hardware muy limitado: los ficheros GGUF ternarios ocupan entre 2,6 GB y 3,0 GB, lo que permite inferencia en CPU o en GPUs de consumo con poca VRAM. Es relevante porque combina el ecosistema de Llama 3 (tokenizador, arquitectura, formato de chat) con las tecnicas de cuantizacion extrema tipo BitNet, un area de investigacion activa para reducir el coste de despliegue.

La ficha cubre la version GGUF; el modelo original en safetensors esta alojado en el repositorio CMSManhattan/Llama3Ternary_10b y requiere solicitud de acceso manual. La informacion publica disponible sobre el entrenamiento, los datos y los benchmarks es muy escasa, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 con pesos ternarios (1,58 bits) |
| Parametros totales | 9.640.873.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (2,6 GB) y TQ2_0 (3,0 GB); no hay quants imatrix/pesados publicados |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 (license_name: llama3, license: bsl-1.0 con enlace a la licencia de Llama 3) |
| Formato de pesos | GGUF (original en safetensors bajo acceso restringido) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con la arquitectura de Llama 3, adaptado para operar con pesos ternarios de tres valores (-1, 0, +1), lo que corresponde a una representacion de aproximadamente 1,58 bits por peso. Esta tecnica, popularizada por los trabajos de BitNet, sustituye las multiplicaciones de matrices densas por sumas y restas, reduciendo drasticamente el coste computacional y de memoria. El modelo original fue publicado por CMS Manhattan y su acceso esta restringido mediante un formulario con revision manual.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones especificas mas alla de la propia cuantizacion ternaria. La model card de la version GGUF no incluye detalles de entrenamiento; solo indica que se trata de cuantizaciones estaticas del modelo original generadas con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generacion de texto conversacional en ingles, con el formato de chat heredado de Llama 3.
- Razonamiento basico y respuesta a instrucciones, condicionado por la perdida de calidad inherente a la cuantizacion ternaria.
- Generacion de codigo y matematicas: capacidad esperable por herencia de Llama 3, aunque no hay evaluaciones publicadas que la confirmen.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia en CPU y equipos sin GPU: con 2,6-3,0 GB de fichero, el modelo puede ejecutarse en llama.cpp sobre un portatil convencional, lo que lo hace util para prototipos y demos locales sin infraestructura dedicada.
- Despliegue en GPUs de consumo con poca VRAM: una GPU de 4-6 GB puede cargar el quant TQ1_0 completo, permitiendo experimentar con un modelo de casi 10.000 millones de parametros en hardware asequible.
- Investigacion en cuantizacion extrema: sirve como referencia para estudiar la degradacion de calidad de pesos ternarios frente a cuantizaciones de 4 u 8 bits en tareas de generacion de texto.
- Generacion de texto en ingles para entornos con restricciones de memoria: resumenes, reescritura y respuestas conversacionales en aplicaciones donde el presupuesto de RAM/VRAM es el factor limitante.
- Educacion y experimentacion: permite a estudiantes ejecutar un LLM de escala media en sus propios equipos para practicar con pipelines de transformers y llama.cpp.
- Evaluacion comparativa de formatos TQ1_0 frente a TQ2_0: util para medir el compromiso entre tamano, velocidad y perplejidad en la practica.
- Prototipado de chatbots en ingles con despliegue ligero: integrable via llama.cpp u Ollama para pruebas de concepto antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para TQ1_0 y 3,5 GB para TQ2_0, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas como RTX 3050, RTX 4060, RTX 4090 o superiores pueden ejecutarlo con holgura. Tambien A100/H100 para despliegues por lotes.
- GPU de consumo: si cabe en GPUs consumer de gama baja y media (4-8 GB).
- Opciones de despliegue: llama.cpp es el soporte nativo para TQ1_0 y TQ2_0; Ollama si se empaqueta el GGUF; vLLM y TGI no soportan de forma estandar los tipos ternarios de llama.cpp.
- Latencia y throughput: no disponibles; dependeran fuertemente del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3Ternary_10b-GGUF | 9.640 M | no disponible | Ternaria (TQ1_0/TQ2_0) | Llama 3 | GGUF abierto; original con acceso restringido |
| Llama 3 8B (Meta) | 8.030 M | 8.192 tokens | 4/8 bits, GGUF estandar | Llama 3 | Abierto |
| BitNet b1.58 (Microsoft) | 700 M - 3.900 M | 2.048 tokens | Ternaria nativa | MIT (investigacion) | Abierto |
| Llama 3.1 8B | 8.030 M | 131.072 tokens | 4/8 bits, GGUF estandar | Llama 3.1 | Abierto |

La comparativa es orientativa: no hay datos publicos de rendimiento de Llama3Ternary_10b que permitan contrastar calidad frente a Llama 3 8B en cuantizacion estandar.

## Limitaciones y advertencias

- La cuantizacion ternaria introduce una perdida de calidad notable frente al modelo original en safetensors; no se han publicado mediciones de perplejidad o benchmarks que la cuantifiquen.
- Riesgo de alucinacion elevado, especialmente en tareas de razonamiento o datos factuales, agravado por la cuantizacion extrema.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia es la de Llama 3, con terminos especificos (incluida la politica de uso aceptable de Meta) y el modelo original exige solicitud de acceso manual, lo que puede limitar el uso comercial directo.
- La model card mezcla campos de licencia (bsl-1.0 y llama3) que conviene verificar antes de un despliegue en produccion.
- No hay quants imatrix o ponderados publicados por el autor, lo que limita las opciones de optimizacion de calidad.
- El soporte de tool calling, agentes y contexto largo no esta confirmado; no debe asumirse en produccion.
- La fecha de creacion del repositorio (2026) y la escasez de documentacion sugieren un modelo poco validado por la comunidad (615 descargas, 1 like).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama3Ternary_10b-GGUF
- Modelo base: https://huggingface.co/CMSManhattan/Llama3Ternary_10b
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama3Ternary_10b-GGUF
- Licencia Llama 3: https://www.llama.com/llama3/license/
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
