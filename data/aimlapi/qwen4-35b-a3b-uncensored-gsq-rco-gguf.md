# aimlapi/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una cuantizacion en formato GGUF para llama.cpp de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por Qwen y publicado por aimlapi. La variante "Uncensored" aplica el adaptador de eliminacion de rechazos Uncensored 1.8 (version 1.8 del adaptador de Atomic Chat, fusionado sobre los pesos de Qwen), de modo que el modelo deja de rechazar peticiones que el original filtraria.

El repo distribuye varias cuantizaciones IQ2_S, IQ3_XXS, IQ3_S y Q2_K_XL (entre 21,48 GB y 31,09 GB) generadas con el metodo GSQ-RCO de ISTA-DASLab, que asigna bits por tensor en lugar de una unica distribucion fija. La version recomendada, IQ3_S con layout RCO, ocupa 28,13 GB y, segun las mediciones del autor en una H100 PCIe de 80 GB, genera 130,1 tok/s (136,4 tok/s con MTP activado), con un MMLU de 145/200 frente a 142/200 de la build stock anterior. El repo tiene 255,1 GB en total por acumular todos los archivos de cuantizacion.

Es relevante porque combina un MoE de 3B activos (barato en inferencia) con cuantizaciones agresivas de 1 a 3 bits, lo que permite ejecutar un modelo de 35B en GPU de gama alta consumer o en servidores con poca VRAM, a costa de una deriva medible respecto al modelo original (coincidencia top-1 del 83,97 % frente al 86,66 % de la version anterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 262K (segun la API del autor sobre el archivo IQ3_S RCO) |
| Tipos de cuantizacion | IQ1_S, IQ2_S, IQ3_XXS, IQ3_S, Q2_K_XL (en dos variantes de layout: RCO y GSQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, lo que reduce el coste de decodificacion por token a una fraccion de un modelo denso de tamano equivalente. Sobre esos pesos se ha fusionado el adaptador de eliminacion de rechazos Uncensored 1.8 de Atomic Chat (proceso de "abliteration"), y despues se ha cuantizado con el metodo GSQ-RCO de ISTA-DASLab, que combina cuantizacion de precision mixta con asignacion de bits por tensor (RCO) y una re-cuantizacion experimental de 3.317 filas de la capa de salida (GSQ).

La cuantizacion incluye la tabla n-gram IQ4_NL y la cabeza MTP (multi-token prediction) en todos los archivos, lo que habilita decodificacion especulativa nativa. El autor indica que GSQ no aporta mejora medible en estas pruebas (mismo MMLU, KL ligeramente superior y menor velocidad que RCO), por lo que recomienda los archivos RCO. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y modo de pensamiento (etiquetas think), segun la model card.
- Tool calling / function calling, segun la model card.
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa mediante cabeza MTP integrada en todos los GGUF.
- Contexto largo de hasta 262K tokens (segun la API del autor para el archivo IQ3_S RCO).
- Respuestas sin rechazos por contenido (variante "uncensored"), lo que permite cubrir tematicas que el modelo base filtra.
- Compatible con endpoints OpenAI-style (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso y documentacion de soporte inyectada, y el MoE de 3B activos mantiene el coste por token bajo.
- Generacion de codigo en produccion: soporta tool calling, por lo que puede integrarse en pipelines de CI/CD como generador de parches o revisor de PRs llamando a herramientas externas.
- Agentes autonomos multi-paso: la combinacion de tool calling, modo de razonamiento y contexto largo permite planificar tareas encadenadas con llamadas a APIs.
- Despliegue local en GPU consumer: el archivo IQ3_S RCO de 28,13 GB cabe en una RTX 4090 de 24 GB solo parcialmente (offload a CPU) o en una RTX 5090 de 32 GB; las variantes IQ2_S (24,91 GB) y Q2_K_XL (25,98 GB) permiten cargar casi todo el modelo en 24 GB.
- Servicio de chat sin filtros de contenido: la variante uncensored es adecuada para investigacion de seguridad, red-teaming y generacion creativa sin restricciones, con la advertencia legal correspondiente.
- Evaluacion comparativa de cuantizaciones: el repo incluye pares RCO/GSQ de cada tamano con MMLU y KL medidos, util para estudiar el impacto de la cuantizacion en un MoE.
- Inferencia de alto rendimiento en servidores: en H100 PCIe 80 GB el archivo IQ3_S RCO alcanza 130,1 tok/s sin MTP y 136,4 tok/s con MTP, suficiente para servir varios usuarios concurrentes con vLLM o llama.cpp server.

## Benchmarks y rendimiento

Datos publicados por el autor (MMLU sobre 200 preguntas; el azar puntua ~50/200):

| Archivo | Tamano (GB) | MMLU /200 | KL | Tok/s MTP off | Tok/s MTP on | Hardware |
|---|---:|---:|---:|---:|---:|---|
| Uncensored 1.8 stock (release anterior) | 31,09 | 142 | no disponible | 123,9 | 126,6 | H100 PCIe 80 GB |
| Uncensored 1.8 IQ3_S RCO layout (recomendado) | 28,13 | 145 | no disponible | 130,1 | 136,4 | H100 PCIe 80 GB |
| Uncensored 1.8 IQ3_S GSQ head pilot | 28,13 | 145 | no disponible | 125,8 | 135,1 | H100 PCIe 80 GB |
| IQ2_S RCO | 24,91 | 145 | 0,36221 | 108,0 | 116,2 | A100 SXM4 40 GB |
| IQ2_S GSQ | 24,91 | 144 | 0,36240 | 108,1 | 116,0 | A100 SXM4 40 GB |
| IQ3_XXS RCO | 27,06 | 136 | 0,24115 | 106,0 | 121,7 | A100 SXM4 40 GB |
| IQ3_XXS GSQ | 27,06 | 136 | 0,24122 | 106,2 | 121,3 | A100 SXM4 40 GB |
| Q2_K_XL RCO | 25,98 | 142 | 0,29754 | 106,8 | 121,5 | A100 SXM4 40 GB |
| Q2_K_XL GSQ | 25,98 | 142 | 0,29766 | 106,9 | 124,4 | A100 SXM4 40 GB |
| IQ1_S RCO | 21,48 | 99 | 0,94056 | 113,0 | 116,9 | A100 SXM4 40 GB |
| IQ1_S GSQ | 21,48 | 98 | 0,94074 | 113,1 | 117,8 | A100 SXM4 40 GB |

Metricas de deriva respecto a Qwen original reportadas por el autor: coincidencia top-1 del 86,66 % (stock) frente al 83,97 % (RCO); KL de 0,141 (stock) frente a 0,206 (RCO). No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas overhead de contexto KV; entre ~22 GB (IQ1_S) y ~32 GB (stock IQ3_S) para los pesos, mas el cache KV segun longitud de contexto.
- GPU recomendadas: H100 PCIe 80 GB (velocidades medidas), A100 SXM4 40 GB (mediciones de archivos pequenos), RTX 5090 32 GB para IQ3_S RCO completo, RTX 4090 24 GB con offload parcial o con archivos IQ2_S/Q2_K_XL.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con las cuantizaciones de 2 bits y offload parcial, y en RTX 5090 (32 GB) con IQ3_S RCO completo.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con GGUF (llama.cpp server, Ollama), y API gestionada de aimlapi (`aimlapi/qwen4-35b-a3b-uncensored`) con contexto de 262K.
- Latencia y throughput: 130,1 tok/s (MTP off) y 136,4 tok/s (MTP on) en H100 PCIe 80 GB para IQ3_S RCO; 106-124 tok/s en A100 SXM4 40 GB para archivos IQ2/IQ3_XXS/Q2_K_XL; 113-118 tok/s para IQ1_S.
- Precio de la API del autor: 0,026 USD por 1M tokens de entrada y 0,195 USD por 1M tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GSQ-RCO (este) | 35B totales / 3B activos | 262K | apache-2.0 | GGUF | Cuantizaciones de 1 a 3 bits, variante sin rechazos, MMLU 145/200 en IQ3_S |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors (presumible) | Modelo original con filtros de seguridad; referencia para la deriva top-1 y KL |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (stock) | 35B totales / 3B activos | no disponible | apache-2.0 | GGUF | Release anterior de 31,09 GB, MMLU 142/200, 123,9 tok/s en H100 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Cuantizacion GSQ-RCO sin el adaptador uncensored |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo, por lo que puede generar contenido danino, ilegal o sensible; requiere moderacion externa en produccion.
- Riesgo de alucinacion propio de un modelo de 3B activos y de cuantizaciones de 1 a 3 bits; la deriva respecto al original es medible (top-1 83,97 % vs 86,66 %, KL 0,206 vs 0,141).
- Solo soporta ingles (tag de idiomas: en); el rendimiento en castellano no esta garantizado.
- IQ1_S degrada gravemente la calidad (MMLU 99/200, KL 0,94); no recomendado para tareas que requieran precision.
- Los archivos GSQ no aportan mejora sobre RCO segun el propio autor; usar los RCO.
- El contexto de 262K solo esta confirmado para el archivo IQ3_S RCO servido por la API; no hay datos de contexto efectivo para las demas cuantizaciones.
- La licencia apache-2.0 cubre el modelo, pero el uso de una variante sin filtros puede incumplir politicas de proveedores o normativa segun jurisdiccion.
- Las velocidades publicadas corresponden a H100 PCIe 80 GB y A100 SXM4 40 GB; en GPU consumer seran sensiblemente menores.
- El recuento de parametros no esta verificado por Hugging Face (aviso explicito en la ficha).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Release stock de Atomic Chat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Paper GSQ: https://arxiv.org/abs/2604.18556
- API uncensored de aimlapi: https://aimlapi.com/uncensored-ai
- Documentacion de aimlapi: https://docs.aimlapi.com
- Catalogo de modelos de aimlapi: https://aimlapi.com/models
- GitHub de aimlapi: https://github.com/aimlapi/
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
