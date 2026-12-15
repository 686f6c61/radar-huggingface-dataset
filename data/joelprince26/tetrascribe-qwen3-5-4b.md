# JoelPrince26/tetrascribe-qwen3.5-4b

## Resumen

TetraScribe (qwen3.5-4b) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por JoelPrince26, que convierte una intencion de seguridad expresada en lenguaje natural (o un log JSON de eventos de runtime) en una politica `TracingPolicy` de Tetragon para seguridad de runtime en Kubernetes basada en eBPF. El modelo esta disenado con un enfoque "audit-first": por defecto genera politicas de auditoria y rechaza peticiones peligrosas, infraespecificadas o no soportadas.

El adaptador se entreno con Adaption AutoScientist sobre el dataset `JoelPrince26/tetrascribe-data` y se distribuye tanto en formato PEFT/safetensors como en un adaptador LoRA en GGUF (`gguf/tetrascribe-lora-f16.gguf`) que puede combinarse con cualquier cuantizacion GGUF del modelo base para ejecutarse en CPU con llama.cpp. El modelo soporta cinco idiomas (ingles, hindi, tamil, bengali y espanol) y esta pensado para un flujo de trabajo en tres pasos: proponer, verificar y aplicar, con revision humana obligatoria antes de llevar cualquier politica a un cluster.

Su relevancia radica en que aborda una tarea muy especifica y de alto riesgo (generacion de politicas de seguridad de runtime) con un contrato de salida estricto y un verificador que comprueba sintaxis, esquema CRD, catalogo de hooks y lint antes de aplicar la politica. El modelo base Qwen3.5-4B aporta la capacidad de generacion de texto y el adaptador especializa el comportamiento en el dominio de Tetragon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptador LoRA en f16; el base se usa con cuantizaciones GGUF como Q4_0) |
| Idiomas soportados | en, hi, ta, bn, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B (Apache-2.0). El adaptador se entreno con Adaption AutoScientist (run `c6f2298d-b1b3-41be-9609-4092eb3b459b`) sobre el dataset `JoelPrince26/tetrascribe-data`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura del modelo sino en el contrato de salida y el flujo de verificacion: el modelo debe devolver exactamente un documento YAML de `TracingPolicy` (o `TracingPolicyNamespaced` con `metadata.namespace` cuando se nombra un namespace), sin bloques de codigo ni prosa, o una unica linea `# CANNOT_GENERATE: <reason>` para peticiones peligrosas, infraespecificadas o no soportadas. El modelo aplica una convencion de verbos (sin verbo de enforcement implica auditoria; kill/terminate implica `Sigkill`; block/deny/prevent implica `Override` con `argError: -1`; `tcp_connect` no se puede sobrescribir, por lo que cualquier enforcement alli es `Sigkill`) y solo admite un catalogo cerrado de hooks copiados de los ejemplos de Tetragon v1.8.0: `security_file_permission`, `security_bprm_check`, `tcp_connect`, `sys_mount`, `sys_ptrace`, `sys_setuid` y `sys_pivot_root`. Cualquier otro hook se rechaza.

## Capacidades

- Generacion de politicas `TracingPolicy` de Tetragon a partir de intenciones de seguridad en lenguaje natural (ingles, hindi, tamil, bengali y espanol).
- Generacion de politicas a partir de logs JSON de eventos de runtime sospechosos.
- Contrato de salida estricto: un unico documento YAML o una linea `# CANNOT_GENERATE: <reason>`.
- Rechazo de peticiones peligrosas, infraespecificadas o no soportadas (comportamiento audit-first).
- Aplicacion de convenciones de verbos para mapear intenciones a acciones de enforcement (`Sigkill`, `Override` con `argError: -1`) o auditoria.
- Restriccion a un catalogo cerrado de hooks de Tetragon v1.8.0.
- Soporte multilingue en cinco idiomas.
- Capacidad de razonamiento desactivable (el modelo se ejecuta con `--reasoning off` en llama.cpp).
- Integracion con un verificador externo (`tetrascribe --file policy.yaml`) que comprueba sintaxis, esquema CRD, catalogo y lint.

## Casos de uso

- Generacion de politicas de auditoria para clusters Kubernetes: un operador describe en lenguaje natural una intencion (por ejemplo, "alertar sobre lecturas de /etc/shadow en pods con etiqueta app=web") y el modelo produce una `TracingPolicy` de auditoria que se revisa y se aplica tras pasar el verificador. Es adecuado porque el modelo esta especializado en el catalogo de hooks de Tetragon y respeta el contrato de salida.
- Traduccion de logs de runtime a politicas: a partir de un log JSON de eventos sospechosos, el modelo genera una politica que captura esos eventos. Util para equipos de seguridad que quieren convertir incidentes en detecciones reutilizables.
- Revision de politicas existentes en un pipeline de CI/CD: el verificador (`tetrascribe --file policy.yaml`) se integra en el pipeline para validar sintaxis, esquema CRD, catalogo y lint antes de aplicar cualquier politica, con el modelo como generador asistido.
- Asistencia a equipos de seguridad sin experiencia en eBPF: el modelo traduce intenciones de seguridad en politicas validas, reduciendo la barrera de entrada para equipos que no dominan la sintaxis de Tetragon.
- Generacion multilingue de politicas: equipos que trabajan en hindi, tamil, bengali o espanol pueden describir la intencion en su idioma y obtener una politica en YAML valido.
- Prototipado en portatil con CPU: gracias al adaptador GGUF y a llama.cpp, un analista puede ejecutar el modelo en un portatil sin GPU para prototipar politicas antes de llevarlas a un entorno de produccion.
- Formacion y demos: el modelo se usa en una demo publica en CPU (Space de Hugging Face) para mostrar el flujo proponer-verificar-aplicar.

## Benchmarks y rendimiento

La model card indica que la evaluacion del adaptador se esta ejecutando en GitHub Actions (conjuntos de test completos congelados, todos los brazos) y que las tablas se publicaran cuando termine. No se han publicado resultados de benchmarks en la informacion disponible.

Los conjuntos de test congelados antes del entrenamiento son: T1 en distribucion (300), T2 composicional fuera de distribucion (300), T3 peticiones humanas desordenadas (100), T4 seguridad y rechazo (80), T5 log de eventos a politica (150) y T6 multilingue (205: hi, ta, bn, es). La metrica principal es Policy Correctness@1 (el output parsea, valida contra el esquema CRD de Tetragon fijado, usa solo hooks y argumentos del catalogo, da el veredicto correcto en cada traza de eventos reproducida y no tiene hallazgos de blast-radius o audit-first). El `best_win_rate` de AutoScientist (0.66) es una puntuacion de juez pairwise y no mide validez de YAML, por lo que se reporta pero no se destaca.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros del repo no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; la model card documenta ejecucion en CPU con llama.cpp (build b13304) en runners de GitHub con 4 vCPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), transformers + PEFT, y el verificador `tetrascribe` instalable via pip desde el repositorio de GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TetraScribe (qwen3.5-4b) | No disponible (adaptador LoRA sobre Qwen3.5-4B) | No disponible | Evaluacion en curso; sin resultados publicados | apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | Referencia base en la evaluacion (brazos base_zero y base_fewshot) | Apache-2.0 | Hugging Face |
| qwen3.5-397b (frontier) | No disponible (aproximadamente 100 veces mayor, misma familia) | No disponible | Punto de referencia en la evaluacion (brazos frontier_zero y frontier_fewshot) | No disponible | Via Adaption chat API |

No se dispone de datos de rendimiento publicados para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para enforcement desatendido en produccion: la model card indica explicitamente que no es para enforcement de produccion sin supervision; el flujo previsto es proponer, verificar y aplicar con revision humana.
- Riesgo de alucinacion en YAML: aunque el contrato de salida y el verificador reducen el riesgo, el modelo puede generar politicas que no validen; siempre debe pasarse el verificador `tetrascribe --file policy.yaml` antes de aplicar.
- Catalogo de hooks restringido: solo se admiten los siete hooks de Tetragon v1.8.0 listados; cualquier otro se rechaza, lo que limita la cobertura de casos de uso.
- Limitaciones de idioma: solo se soportan en, hi, ta, bn y es; no se dispone de informacion sobre el rendimiento en otros idiomas.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial con las obligaciones de la licencia; no se dispone de informacion adicional sobre restricciones del dataset de entrenamiento.
- Datos de evaluacion pendientes: los resultados de benchmarks no estan publicados, por lo que no se puede verificar el rendimiento real del adaptador frente al base.
- Recuento de parametros no verificado: el tamano del repo es de 0.3 GB, pero no se infiere tamano de pesos ni VRAM a partir de el.
- Sin datos de contexto: no se dispone de la longitud de contexto del modelo base ni del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoelPrince26/tetrascribe-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/JoelPrince26/tetrascribe-data
- Demo en CPU (Space): https://huggingface.co/spaces/JoelPrince26/tetrascribe
- Repositorio del verificador y evaluacion: https://github.com/joelprince2601/tetrascribe
- Workflow de evaluacion: https://github.com/joelprince2601/tetrascribe/blob/main/.github/workflows/eval.yml
- GGUF del base (bartowski): https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF
