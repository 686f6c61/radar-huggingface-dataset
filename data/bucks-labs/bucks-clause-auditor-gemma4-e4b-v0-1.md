# bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1

## Resumen

Bucks-ClauseAuditor-Gemma4-E4B-v0.1 es un modelo multimodal de vision-lenguaje especializado en la auditoria previa al envio de documentos, desarrollado por Bucks Labs LLC (Estados Unidos) y publicado en Hugging Face. Es un fine-tuning del modelo base `unsloth/gemma-4-E4B-it` de Google, orientado a inspeccionar paginas renderizadas de cuatro tipos de documento (`certified_notice`, `government_form`, `legal_exhibit`, `medical_intake`) y detectar seis problemas concretos antes del envio: marcadores de posicion sin reemplazar, firmas ausentes, PII sin redactar, recorte de zona postal, conflictos de fechas o plazos, y artefactos de escaneo ilegibles.

El modelo se presenta como una herramienta local-first para flujos de cumplimiento gubernamental (GovCon) y correspondencia certificada, con coste marginal cero mediante `llama.cpp`. Su relevancia actual radica en que combina vision sobre documentos con salida JSON estricta conforme a un esquema (Draft 2020-12), lo que permite integrarlo como paso de verificacion automatizado antes de imprimir o enviar. La ficha se publica en version v0.1 en estado beta temprano: el propio autor advierte de una brecha significativa entre el rendimiento en el conjunto sintetico de evaluacion (100 % en la mayoria de metricas sobre 60 documentos sinteticos en `bf16`) y las pruebas en vivo en cuantizacion Q4_K_M (10/11 JSON valido y solo 4/11 aprobaciones completas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Gemma 4 E4B (transformer multimodal; detalles arquitectonicos internos no disponibles) |
| Parametros totales | No disponible (el repo ocupa 22.5 GB; el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (`max_soft_tokens=560` durante el entrenamiento; limite de salida recomendado de 1600 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5.33 GB) y BF16 (SafeTensors, ~16.0 GB); adaptador LoRA bf16 r=16, alpha=32 |
| Idiomas soportados | Ingles unicamente (probado solo en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (merged 16-bit y LoRA) y GGUF (modelo + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E4B-it`, un modelo de la familia Gemma 4 con capacidad image-text-to-text, y se ha afinado mediante un adaptador LoRA en `bf16` (rango 16, alpha 32) entrenado en una NVIDIA DGX Spark (GB10). El entrenamiento emplea `max_soft_tokens=560` y `resize="max"`, con un modo deterministico de JSON sin razonamiento (non-thinking). La salida se adhiere a un esquema JSON estricto, `clause_audit_report.schema.json`, publicado en el subdirectorio `schemas/` del repositorio.

El conjunto de entrenamiento contiene 500 documentos sinteticos en ingles repartidos entre los cuatro tipos de documento, con 60 documentos sinteticos disjuntos como holdout. No se incluyeron documentos reales de clientes ni PII real. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion detallada del dataset ni sobre si se aplico RLHF o DPO. La innovacion tecnica principal es la integracion de vision de documentos con un contrato JSON estricto y rechazo de salidas invalidas, pensado para ejecutarse en local.

## Capacidades

- Inspeccion de paginas de documento renderizadas como PNG o JPEG (una pagina por imagen) para cuatro tipos: notificacion certificada, formulario gubernamental, exhibit legal y hoja de admision medica.
- Deteccion de seis defectos pre-envio: `unreplaced_placeholder`, `missing_signature`, `unredacted_pii` (SSN, DOB, MRN/IDs de cuenta), `postal_zone_clipping`, `date_deadline_conflict` e `illegible_scan_artifact`.
- Generacion de informes JSON con validacion estricta frente a un esquema Draft 2020-12.
- Soporte de modo deterministico sin razonamiento (`enable_thinking: false`) para reducir variabilidad en la salida.
- Capacidad vision-lenguaje para leer texto renderizado en imagenes.
- Solo ingles; no se declara soporte multilingue.
- No se declara soporte explicito de tool calling ni de agentes multi-paso; el uso previsto es de verificacion en un paso por pagina.

## Casos de uso

- Verificacion previa al envio de notificaciones certificadas: renderizar cada pagina y pasar la imagen al modelo para detectar marcadores sin reemplazar, firmas ausentes y PII sin redactar antes de imprimir o enviar por correo certificado con acuse electronico.
- Paquetes de licitacion publica (GovCon): auditar formularios gubernamentales y exhibits legales en busca de conflictos de fechas y campos obligatorios antes de presentar la oferta.
- Hojas de admision en entornos sanitarios: comprobar que no quedan identificadores medicos (MRN) o datos personales sin redactar en documentos que van a circular, como paso previo a la revision humana.
- Verificacion de zonas de impresion USPS: detectar recortes o invaciones de la zona libre de direccion y codigo de barras que impedirian la entrega de la correspondencia.
- Control de calidad de escaneos: identificar artefactos de escaneo ilegibles que obliguen a reescanear antes de archivar o enviar un documento.
- Integracion en pipelines documentales locales: ejecutar el modelo con `llama.cpp` o LM Studio en la propia maquina para procesar documentos sensibles sin salida a la nube (coste marginal cero), combinado con reglas regex deterministas y revision humana de cada aviso.
- Validacion de salidas en sistemas automatizados: usar el esquema JSON para rechazar salidas truncadas o invalidas y evitar falsos "pass" en produccion.

## Benchmarks y rendimiento

| Prueba | Documentos | Metrica | Resultado |
|---|---|---|---|
| Holdout sintetico 60 docs (`bf16`) | 60 | Mayoria de metricas | 100.0 % |
| Base sin guia (mismo holdout) | 60 | Emision correcta del esquema JSON | 0.0 % |
| Live Q4_K_M con hardening (27 dic 2026) | 11 | JSON valido y esquema estricto | 10/11 (90.9 %) |
| Live Q4_K_M con hardening (27 dic 2026) | 11 | Aprobaciones completas | 4/11 (36.4 %) (3/11 antes de correcciones) |

Smoke test del 29 de diciembre de 2026 sobre tres borradores sinteticos en texto plano: el modelo marco como `pass` una hoja de admision medica con datos personales, devolvio un tipo de documento fuera del enum para una notificacion limpia y agoto el limite de 1600 tokens en una notificacion defectuosa. Ambos tipos de salida invalida deben rechazarse como error. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: pico de ~6.5 GiB de RSS en Apple Silicon con Metal usando `Q4_K_M` + `BF16-mmproj`; el autor recomienda 16 GB de RAM. La version `merged_16bit` ocupa ~16.0 GB en disco y requiere mas memoria que la cuantizada.
- GPU: entorno de entrenamiento en NVIDIA DGX Spark (GB10); no se especifican GPU de inferencia recomendadas.
- GPU de consumo: con Q4_K_M (5.33 GB) + mmproj (0.99 GB) cabe en GPU de consumo con al menos 8 GB de VRAM, aunque el autor no lo confirma explicitamente.
- Despliegue: `llama.cpp` (recomendado), LM Studio y Ollama (el subdirectorio `gguf/` incluye un `Modelfile`); `transformers` con `subfolder="merged_16bit"`; Unsloth/PEFT con `subfolder="lora"`.
- Parametro critico: en `llama-server` hay que pasar `--image-max-tokens 560` (el valor por defecto de 280 reduce la precision).
- Configuracion de inferencia: `temperature: 0.0`, `enable_thinking: false` y `max_tokens >= 1600`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables claramente identificados en la informacion disponible. Como referencia del mismo linaje, el propio modelo base `unsloth/gemma-4-E4B-it` (multimodal general, sin especializacion en auditoria documental ni salida JSON especifica) seria la alternativa mas directa, pero no se dispone de datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bucks-ClauseAuditor-Gemma4-E4B-v0.1 | No disponible | No disponible | Auditoria pre-envio documental (6 defectos, 4 tipos) | Apache-2.0 | Hugging Face, GGUF y SafeTensors |
| unsloth/gemma-4-E4B-it (base) | No disponible | No disponible | Vision-lenguaje general | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- No es asesoramiento legal: no evalua suficiencia legal, exigibilidad ni validez estatutaria de un documento.
- No es una herramienta de redaccion certificada: la verificacion manual de los datos personales es obligatoria antes de enviar.
- Un veredicto `pass` no implica que el documento sea seguro para enviar, legalmente conforme ni HIPAA-compliant.
- Estado beta temprano: hay una brecha importante entre el holdout sintetico (100 %) y las pruebas en vivo en Q4_K_M (4/11 aprobaciones completas).
- Fallos conocidos: invencion de defectos falsos (`missing_signature`, `illegible_scan_artifact`) en paginas limpias; severidad incorrecta (`fail` frente a `warning`); nombres de campo de plazo olvidados o con alias; precision reducida con `--image-max-tokens 280`.
- Solo probado en ingles y sobre imagenes de una sola pagina; para PDF multipagina hay que renderizar cada pagina (por ejemplo, con `pypdfium2`).
- Nunca convertir en `pass` salidas vacias, truncadas (`finish_reason="length"`), con caracteres de control o JSON invalido; reintentar una vez con el error de validacion y, si persiste, mostrar un error al usuario.
- Los archivos GGUF conservan los nombres del modelo base (`gemma-4-E4B-it.Q4_K_M.gguf`, `gemma-4-E4B-it.BF16-mmproj.gguf`), por lo que hay que descargarlos en una carpeta dedicada para no sobrescribir otros modelos Gemma 4.
- Riesgo de alucinacion y de sesgo: el autor recomienda combinarlo con reglas deterministas y revision humana; no se detallan sesgos especificos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso sobre documentos sensibles debe hacerse en local por motivos de privacidad.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/bucks-labs/bucks-clause-auditor-gemma4-e4b-v0.1
- Organizacion Bucks Labs: https://huggingface.co/bucks-labs
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Contacto del autor: support@buckslabs.com
- Productos relacionados (segun la model card): clausemail.com y buckslabs.com (proximamente)
- Nota: las busquedas web realizadas devolvieron unicamente resultados sobre el equipo de baloncesto Milwaukee Bucks, sin relacion con el modelo; no se han encontrado enlaces adicionales relevantes.
