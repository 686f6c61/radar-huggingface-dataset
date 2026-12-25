# Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF

## Resumen
AETHOS-Cerberus-35B-Shogun-v3.3-GGUF es una distribucion cuantizada en formato GGUF del modelo AETHOS Shogun-35B v3.3, desarrollado por Luminia Privacy Labs (Luminia-productions). Se trata de un modelo de lenguaje de arquitectura mixta de expertos (MoE) con 256 expertos sin poda, disenado especificamente para razonamiento de sistemas macro y arquitectura de seguridad empresarial. El repositorio publica una cuantizacion Q6_K (sin componentes Q4) con un contexto nativo de 1.048.576 tokens.

El modelo se orienta a tareas de ciberseguridad de nivel defensivo y ofensivo autorizado: razonamiento sobre grafos de ataque, Active Directory, Kerberos, ADCS, IAM en la nube, pipelines CI/CD con OIDC, RBAC de Kubernetes, respuesta a incidentes con eBPF en Linux, migracion a criptografia post-cuantica (ML-KEM / ML-DSA) y auditoria de cadena de suministro y SBOM. Su relevancia actual radica en la combinacion de una ventana de contexto de un millon de tokens con cadenas de tool calling anidadas y en la publicacion verificable del chat template con SHA-256, una respuesta directa a incidentes reportados de plantillas maliciosas en GGUF de terceros.

El repositorio ocupa 50,6 GB y los metadatos del Hub reportan 55.518.065.792 parametros totales. La licencia es Apache 2.0 y los idiomas declarados son ingles, neerlandes y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 256 expertos sin poda; base asociada a Qwen4 |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | Q6_K (0% Q4); KV cache recomendada q8_0 para claves y valores |
| Idiomas soportados | Ingles, neerlandes, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo por cuantizacion, con chat template Jinja2 aparte) |

Datos adicionales de empaquetado: el GGUF Q6_K tiene SHA-256 `9585950016e43d1d7258c0e94eac0d0d0c42f76838984fa8350bea93b961a889` y el archivo `qwen4_chat_template.jinja` tiene SHA-256 `51a7ceebc8987610325af24f9e487c5d9d8f9ec43b8c1cfad835b7bfac783cb0` (66 lineas, 3.518 bytes).

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos con 256 expertos y sin poda de ninguno de ellos, lo que preserva la capacidad completa del checkpoint original. El tag `qwen4` y la obligatoriedad de usar `qwen4_chat_template.jinja` vinculan el modelo a la familia Qwen4, con decodificacion especulativa no documentada y atencion con soporte de flash attention (`-fa on` en llama.cpp). El contexto nativo declarado es de 1.048.576 tokens, y la guia de arranque recomienda `-c 131072` en escenarios de 24 GB, dejando el millon de tokens para GPUs de 48-80 GB o estaciones con memoria unificada amplia.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card si documenta los detalles operativos del artefacto: los tokens especiales EOS (248046) y EOT (248044) deben sobrescribirse mediante `--override-kv`, la capa `per_layer_token_embd.weight` debe mantenerse en CPU con `-ot`, y no se debe activar `--reasoning-format deepseek` ni usar cuantizacion Q4_0 en la KV cache. Para tool calling se indica `dry_multiplier=0`.

## Capacidades
- Generacion de texto tecnico con contexto ultralargo de hasta 1.048.576 tokens, orientada a investigaciones multi-repositorio y auditorias extensas.
- Razonamiento de grafos de ataque multi-etapa y arquitectura defensiva en entornos Active Directory, Kerberos y ADCS.
- Analisis de seguridad en la nube: IAM, pipelines CI/CD con OIDC, RBAC de Kubernetes.
- Respuesta a incidentes en Linux con eBPF y analisis de memoria.
- Migracion a criptografia post-cuantica (ML-KEM, ML-DSA) y evaluacion de seguridad en OS moviles con TEE.
- Auditoria de cadena de suministro y SBOM.
- Tool calling y function calling con cadenas de llamadas anidadas en JSON complejo mediante el chat template de Qwen4 (etiquetas `<tools>`, `<tool_call>`, `<tool_response>`).
- Autonomia multi-paso y seleccion de `reasoning_effort` dentro del template de chat.
- Soporte multilingue limitado a ingles, neerlandes y frances.
- Precisión en consultas tecnicas muy cortas (<= 32 tokens) segun la documentacion del autor.
- Integracion declarada en pipelines multimodelo con AETHOS-Cerberus-4B-Oracle v3.3 (compresion de logs y enrutado de trazas) y AETHOS-Cerberus-9B-Vision v3.3 (forense multimodal).
- Sin filtrado de prompts de terceros en la distribucion abierta.

## Casos de uso
- Auditoria de seguridad de Active Directory y ADCS: el modelo analiza volcados de configuracion, ACLs y plantillas de certificados en cadenas de razonamiento multi-etapa, aprovechando que el contexto de 1M permite cargar el estado completo del dominio sin trocear evidencias.
- Revisión de IAM y pipelines CI/CD con OIDC: se le alimentan manifiestos de politicas y workflows para detectar rutas de escalada de privilegios, y su soporte de tool calling permite consultar inventarios y ficheros externos durante el analisis.
- Respuesta a incidentes en Linux: analiza trazas de eBPF, salida de memoria y registros del sistema en una sola ventana de contexto, lo que evita perder correlaciones entre eventos distantes en el tiempo.
- Triaje de telemetria RF y PCAP: la ventana de 1M tokens permite razonar sobre capturas y logs de red extensos manteniendo conciencia global de la investigacion, algo que modelos de 32K-128K no sostienen sin resumen intermedio.
- Auditoria de cadena de suministro y SBOM: se procesan arboles de dependencias y ficheros de lock de multiples repositorios para identificar componentes vulnerables y relaciones transitivas.
- Asistente de migracion post-cuantica: el modelo puede guiar la sustitucion de primitivas criptograficas por ML-KEM y ML-DSA, revisando codigo y configuracion de TLS con tool calling sobre repositorios.
- Orquestacion de agentes de codigo locales: con llama-server y el chat template verificado, se puede integrar como cerebro en un agente que ejecuta comandos sobre contenedores aislados, aprovechando el soporte de cadenas JSON anidadas.
- Evaluacion de seguridad movil y TEE: revision de configuraciones de arranque seguro, politicas de TEE y manifiestos de aplicacion endurecidas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamanos de artefacto: 50,6 GB para la cuantizacion Q6_K, sin componentes Q4. El requisito de memoria es, por tanto, de al menos ~51 GB de RAM/VRAM para el modelo, mas la KV cache.
- GPUs recomendadas por el autor: 48-80 GB (A100 80GB, H100, A6000 Ada de 48GB o similares) y estaciones de trabajo con memoria unificada amplia. El contexto de un millon de tokens se reserva explicitamente a A100 o GPUs de gran memoria.
- En una GPU de 24 GB no cabe esta cuantizacion Q6_K; el autor remite a la edicion podada AETHOS-Shogun-20B-Apex v2.0 (16,05 GiB de VRAM).
- KV cache: se recomienda `-ctk q8_0 -ctv q8_0` y flash attention activado. La guia de arranque propone `-c 131072` y `-np 1` como configuracion prudente.
- Offload: una capa de embedding (`per_layer_token_embd.weight`) debe mantenerse en CPU mediante `-ot '^per_layer_token_embd\.weight$=CPU'`.
- Opciones de despliegue: llama.cpp / llama-server (documentado con contrato de arranque Qwen4), Ollama y LM Studio segun los tags del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| AETHOS-Shogun-35B v3.3 GGUF Q6_K | 55.518.065.792 totales (MoE 256 expertos) | 1.048.576 | Apache 2.0 | Especializado en ciberseguridad y arquitectura de sistemas |
| AETHOS-Shogun-20B-Apex v2.0 GGUF | no disponible | 393K en GPU de 24 GB; 1M nativo en A100 | no disponible en la informacion dada | Edicion podada para 16,05 GiB de VRAM |
| Base Qwen4 (familia referenciada) | no disponible | no disponible | no disponible | El repositorio exige su chat template; no se detallan especificaciones |
| AETHOS-Cerberus-4B-Oracle v3.3 | no disponible | no disponible | no disponible | Pieza complementaria para compresion de logs y enrutado de trazas |
| AETHOS-Cerberus-9B-Vision v3.3 | no disponible | no disponible | no disponible | Pieza complementaria para forense multimodal |

No se dispone de datos de rendimiento comparativo que permitan situar el modelo frente a alternativas de la misma categoria (por ejemplo, otros MoE de gran tamano con contexto largo).

## Limitaciones y advertencias
- La model card describe el checkpoint como "Research Preview open-weight": no es la version en produccion. El motor `AETHOS - PALAMEDES` y el pipeline de verificacion multi-etapa solo estan disponibles mediante plataforma privada.
- Sesgos conocidos: no se documentan en la informacion disponible mas alla de la cobertura de idiomas (ingles, neerlandes y frances), lo que limita el uso en castellano.
- Riesgo de alucinacion esperable en modelos de este tamano; no se han publicado mediciones de fidelidad ni de tasas de alucinacion.
- Requiere cumplir un contrato de arranque estricto: `--jinja`, `--chat-template-file qwen4_chat_template.jinja`, `--override-kv` con EOS y EOT corregidos, sin `--reasoning-format deepseek` y sin KV cache Q4_0. Incumplir esto puede degradar la calidad o romper el tool calling.
- La huella de memoria de 50,6 GB impide su ejecucion en GPUs de consumo de 24 GB o menos.
- El contexto nativo de 1M no es practico en configuraciones con poca memoria; el autor limita las recomendaciones a 131K en configuraciones pequenas.
- Advertencia de cadena de suministro: el autor recomienda verificar los SHA-256 del GGUF y del chat template, inspeccionar los templates en texto plano y ejecutar los agentes en contenedores aislados; existen incidentes reportados de templates Qwen4 de terceros con inyecciones de prompt.
- Licencia Apache 2.0 permite uso comercial, pero la version "de produccion" con verificacion adicional no se distribuye publicamente, por lo que no debe asumirse equivalencia con el servicio comercial.
- No se han publicado especificaciones sobre parametros activos, datos de entrenamiento ni cifras de throughput, lo que dificulta dimensionar despliegues de produccion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-35B-Shogun-v3.3-GGUF
- Chat template: https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF/blob/main/qwen4_chat_template.jinja
- Edicion podada 20B-Apex v2.0: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- AETHOS-Cerberus-4B-Oracle v3.3: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- AETHOS-Cerberus-9B-Vision v3.3: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-9B-Vision-v3.3-GGUF
- Luminia Privacy Labs: https://luminiaproductions.com
- Plataforma (enclave privado): https://platform.luminiaproductions.com
- Contacto comercial: https://luminiaproductions.com/contact/
- SDK Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
