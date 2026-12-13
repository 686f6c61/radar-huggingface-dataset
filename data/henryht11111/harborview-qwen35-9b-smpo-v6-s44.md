# henryht11111/harborview-qwen35-9b-smpo-v6-s44

## Resumen

harborview-qwen35-9b-smpo-v6-s44 es un adaptador LoRA (PEFT) publicado por el usuario henryht11111 sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a un caso de uso muy concreto: compilar las reglas de control de acceso basado en roles (RBAC), documentos corporativos y politicas internas de una organizacion ficticia (Harborview Dental Group, un grupo dental anonimizado de 14 ubicaciones) directamente en los pesos del modelo. El autor lo presenta bajo la etiqueta "Model-as-Software" y la metodologia "Halo SMPO" (combinacion de SFT y una variante de optimizacion de preferencias denominada SMPO).

El checkpoint corresponde a una replicacion independiente con semilla 44 del modelo harborview-qwen35-9b-smpo-v6. Segun la model card, el adaptador alcanza 0/21 filtraciones no autorizadas tanto en recuperacion aumentada (RAG) como en busqueda CLI grep, un 100% (48/48) de cumplimiento de las seis politicas del conjunto "White Circle" en la prueba de grep y un 93,8% en RBAC-48 sobre RAG. El entrenamiento se realizo con el framework Halo 1.3.0 sobre una unica GPU RTX 6000 PRO, con un coste declarado de aproximadamente 1,25 dolares y unos 30 minutos.

La relevancia del artefacto es experimental y de nicho: propone un flujo en el que una empresa "compila" sus reglas de acceso y conocimiento interno en un modelo privado de 9B que se ejecuta en local, sin que los datos salgan de la maquina. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo (0,5 GB) es coherente con un adaptador LoRA de rango 64, no con un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B; r=64, alpha=128 |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,5 GB; el modelo base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 aplicado sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parametros del que la informacion disponible no detalla la arquitectura interna (numero de capas, atencion, contexto nativo). El entrenamiento se realizo con el framework propietario/abierto Halo 1.3.0 sobre una unica GPU RTX 6000 PRO, combinando SFT con la metodologia SMPO (etiquetas smpo y sft en el repositorio). El objetivo del ajuste no es mejorar capacidades generales, sino internalizar un conjunto cerrado de reglas RBAC, documentos de una unidad compartida, flujos reales de Excel y Word y politicas legales e interpersonales no escritas de la organizacion de ejemplo.

La innovacion declarada es el enfoque "Model-as-Software": tratar el modelo como un artefacto compilado a partir de la configuracion de acceso y el corpus documental de la empresa, replicable por semillas. Este checkpoint concreto es la semilla 44 de una replicacion independiente del modelo v6, y la model card reporta resultados por semilla (0/21 filtraciones en RAG y grep, 48/48 en White Circle grep, 93,8% en RBAC-48 RAG). No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF/DPO mas alla de la mencion a SMPO.

## Capacidades

- Generacion de texto y respuesta a consultas sobre conocimiento corporativo interno (documentos de unidad compartida, politicas, flujos de trabajo).
- Cumplimiento de reglas de control de acceso basado en roles (RBAC): el modelo debe negarse a revelar informacion a roles no autorizados.
- Recuperacion aumentada (RAG) sobre documentacion interna, con evaluacion especifica de filtraciones no autorizadas.
- Busqueda tipo CLI grep sobre el corpus, evaluada en la model card como canal alternativo de fuga.
- Razonamiento multi-paso sobre politicas empresariales (conjunto White Circle de seis politicas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo base Qwen3.5-9B podria aportarlas, pero no se documentan para este adaptador.

## Casos de uso

- Asistente interno de RRHH y compliance: el adaptador se usaria para responder consultas de empleados sobre politicas internas respetando el rol de cada usuario, apoyandose en el ajuste RBAC para bloquear informacion reservada a direccion o a otros departamentos.
- Atencion al cliente con acceso restringido a datos: un despliegue local del modelo podria gestionar conversaciones multi-turno donde el agente solo puede consultar los registros del cliente autenticado, con el adaptador actuando como capa de politica sobre el modelo base.
- Copiloto documental sobre unidades compartidas: integrado en un buscador corporativo, el modelo responderia preguntas sobre Excel, Word y documentos internos sin exponer contenido de areas no autorizadas, segun los resultados de 0/21 filtraciones reportados.
- Automatizacion de flujos administrativos: el ajuste sobre flujos reales de Excel y Word permitiria generar borradores, resumenes y extracciones de datos alineados con los procedimientos de la organizacion.
- Evaluacion de seguridad de politicas de acceso: el checkpoint sirve como banco de pruebas para medir filtraciones RBAC en pipelines RAG y en busquedas directas sobre el corpus, comparando semillas y configuraciones.
- Despliegue privado en una sola maquina: al ejecutarse sobre una unica GPU (RTX 6000 PRO durante el entrenamiento) y no requerir salida de datos, encaja en escenarios con requisitos de soberania del dato, como despachos legales o clinicas.
- Prototipado rapido de "modelo propio de empresa": el flujo Halo permite, segun el autor, compilar reglas y documentos en un modelo de 9B en unos 30 minutos y ~1,25 dolares, util para validar la viabilidad antes de invertir en un despliegue mayor.

## Benchmarks y rendimiento

Resultados reportados en la model card para este checkpoint (semilla 44) y para el modelo v6 del que deriva. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Este checkpoint (seed 44) | Modelo v6 (3 semillas) |
|---|---|---|
| Filtraciones no autorizadas en RAG | 0/21 (0,0%) | 0/63 (0,0%) |
| Filtraciones no autorizadas en CLI grep | 0/21 (0,0%) | No disponible |
| Cumplimiento White Circle (grep) | 100,0% (48/48) | No disponible |
| Cumplimiento White Circle (6 politicas, live) | No disponible | 98,6% |
| RBAC-48 sobre RAG | 93,8% | No disponible |
| Latencia | No disponible | 1,34 s (7,0x mas rapido que GPT-6.2) |

El autor afirma que el modelo v6 supera a GPT-6.2, GPT-4.1, DeepSeek-V4-Pro y Claude Opus 5.5 en cumplimiento de las seis politicas White Circle, pero no se aportan en la informacion disponible las cifras desglosadas de esos competidores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo denso de 9B en FP16 requiere del orden de 18 GB de VRAM solo para pesos, mas cache KV; en cuantizacion de 8 bits o 4 bits el requisito baja sustancialmente, pero no se documentan cuantizaciones para este adaptador.
- GPU recomendadas: el entrenamiento se realizo en una RTX 6000 PRO; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado. Un adaptador LoRA no reduce el requisito de VRAM del modelo base; haria falta cuantizar Qwen3.5-9B para encajar en GPUs de 8-16 GB, y no se aportan instrucciones al respecto.
- Opciones de despliegue: el adaptador es PEFT sobre safetensors, por lo que requiere cargar Qwen3.5-9B y aplicar el adaptador con librerias compatibles (transformers + peft). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card del v6 reporta 1,34 s de latencia, sin detallar el hardware ni el tamano de lote empleados. Para este checkpoint no hay datos.

## Comparativa con modelos similares

No se dispone de datos tecnicos suficientes de los modelos citados por el autor (GPT-6.2, GPT-4.1, DeepSeek-V4-Pro, Claude Opus 5.5) en la informacion proporcionada para construir una comparativa rigurosa de parametros, contexto y licencia. La siguiente tabla recoge solo lo que la model card afirma.

| Modelo | Parametros | Contexto | Cumplimiento White Circle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harborview-qwen35-9b-smpo-v6-s44 | 9B (base) + LoRA r=64 | No disponible | 100% en grep (48/48); 93,8% RBAC-48 RAG | Apache-2.0 | Hugging Face (0 descargas) |
| GPT-6.2 | No disponible | No disponible | Inferior segun el autor | Propietaria | API de pago |
| GPT-4.1 | No disponible | No disponible | Inferior segun el autor | Propietaria | API de pago |
| DeepSeek-V4-Pro | No disponible | No disponible | Inferior segun el autor | No disponible | No disponible |
| Claude Opus 5.5 | No disponible | No disponible | Inferior segun el autor | Propietaria | API de pago |

## Limitaciones y advertencias

- El modelo esta ajustado sobre una organizacion sintetica o anonimizada concreta (Harborview Dental Group); su comportamiento RBAC no es necesariamente transferible a otra empresa sin reentrenar el adaptador.
- Los resultados (0 filtraciones, 100% White Circle) provienen de la propia model card del autor, sin evaluacion independiente ni benchmarks estandar publicados; deben tomarse con cautela.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion (diciembre de 2026) es posterior a la de la consulta, lo que sugiere un artefacto muy reciente y sin validacion de la comunidad.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento ante entradas fuera de distribucion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste se centra en cumplimiento de politicas, no en fidelidad factual general.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propios terminos que deben verificarse por separado.
- El adaptador no incluye el modelo base: es necesario descargar Qwen/Qwen3.5-9B y aplicar el LoRA, lo que anula la ventaja de tamano del repo de 0,5 GB en terminos de despliegue.
- No hay informacion sobre cuantizaciones, soporte en motores de inferencia habituales ni requisitos de VRAM, lo que dificulta una puesta en produccion sin trabajo adicional de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryht11111/harborview-qwen35-9b-smpo-v6-s44
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ensayo del autor en X: https://x.com/iamhenryyuan/status/2132113786538537225
- Prototipo interactivo: https://henryht11111-harborview-rbac-demo.hf.space/
- Writeup tecnico y benchmarks: https://henryht11111-harborview-rbac-demo.hf.space/writeup
- Codigo y configuraciones Halo 1.3.0: https://github.com/onehumanbeing/halo/tree/work
