# flintglass/PrismGitLabCI-4B

## Resumen

PrismGitLabCI-4B es un adaptador LoRA PEFT de 4.000 millones de parámetros derivado de Qwen/Qwen3.5-4B y especializado en la generación de ficheros `.gitlab-ci.yml` conformes al esquema oficial Draft-07 de GitLab, con grafos `needs:` acíclicos y verificaciones de seguridad de cadena de suministro. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0.

El modelo aborda un problema muy concreto: los LLM de propósito general producen pipelines de GitLab CI sintácticamente plausibles pero con frecuencia inválidos según el esquema oficial, con dependencias cíclicas o con prácticas de seguridad deficientes. El adaptador se entrena sobre el corpus sintético `flintglass/PrismGitLabCI-Hard-Corpus`, validado contra el JSON Schema oficial de GitLab con dominios de entrenamiento, validación y test estrictamente disjuntos.

Su relevancia radica en que, según la model card, un modelo de 4B especializado supera en su tarea a modelos frontera mucho mayores (DeepSeek-V3.2, GPT-OSS-120B, Gemma-4-31B-IT) en la métrica All-Pass@1, lo que ilustra el valor del ajuste fino vertical frente al escalado generalista en dominios de formato estricto. Existe además una versión GGUF `Q4_K_M` para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en `flintglass/PrismGitLabCI-4B-GGUF`; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT entrenado sobre Qwen/Qwen3.5-4B, un transformer causal de 4.000 millones de parámetros. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en transformers, o bien se usa la versión GGUF fusionada para llama.cpp, Ollama y LM Studio. No se detalla en la información disponible la configuración exacta de LoRA (rango, alpha, módulos objetivo) ni el número de tokens de entrenamiento.

El entrenamiento se realizó sobre `flintglass/PrismGitLabCI-Hard-Corpus`, un corpus sintético 100% Apache-2.0 de pipelines `.gitlab-ci.yml` validados contra el JSON Schema Draft-07 oficial de GitLab Inc., con dominios de entrenamiento, validación y test estrictamente disjuntos en cuatro dominios empresariales. La model card indica que el proceso es "execution-verified" y recomienda validar con GitLab CI Lint antes de fusionar. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de ficheros `.gitlab-ci.yml` conformes al esquema oficial Draft-07 de GitLab.
- Construcción de grafos de dependencias `needs:` acíclicos (DAG) correctos.
- Aplicación de controles de seguridad de cadena de suministro en pipelines (DevSecOps).
- Cumplimiento de reglas de higiene de CI/CD (DevOps, SRE).
- Especialización en inglés; no se declaran capacidades multilingües.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación asistida de pipelines en repositorios GitLab: el modelo produce un `.gitlab-ci.yml` válido contra el esquema oficial, reduciendo el ciclo de prueba y error con GitLab CI Lint en equipos que migran de Jenkins o GitHub Actions.
- Revisión y corrección automática de pipelines existentes: dado un fichero con errores de esquema o dependencias cíclicas en `needs:`, el modelo propone una versión corregida con DAG acíclico.
- Integración en pipelines de CI/CD como paso de validación previa al merge: se invoca el modelo para generar o revisar la configuración y se pasa el resultado por el linter oficial antes de aceptar el merge request.
- Endurecimiento de seguridad de cadena de suministro: el modelo aplica controles de seguridad (verificación de imágenes, permisos, secretos) con una tasa declarada del 100% en la métrica de seguridad del benchmark propio.
- Plantillas por dominio empresarial: al haberse entrenado con dominios disjuntos, puede usarse para generar plantillas base adaptadas a distintos entornos (banca, salud, retail, industria) que luego se revisan manualmente.
- Despliegue local en estaciones de desarrollo: la versión GGUF Q4_K_M permite generar y validar pipelines sin enviar configuración sensible a servicios en la nube, usando Ollama o llama.cpp.
- Formación y onboarding de equipos SRE/DevOps: el modelo sirve como generador de ejemplos didácticos de pipelines correctos y seguros para documentación interna.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre `PrismGitLabCI hard_test` (n=500 pipelines, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Esquema oficial | Seguridad | Higiene | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismGitLabCI-4B (4B) | 100,00% | 100,00% | 100,00% | 100,00% | 482,2 |
| DeepSeek-V3.2 (frontera) | 88,20% | 89,40% | 99,20% | 99,00% | 627,9 |
| Qwen3.6-35B-A3B (frontera) | 79,60% | 82,20% | 95,40% | 100,00% | 511,5 |
| GPT-OSS-120B (frontera) | 76,20% | 83,60% | 95,20% | 93,80% | 1287,9 |
| Qwen3.8-27B (frontera) | 76,00% | 83,80% | 89,60% | 96,80% | 471,9 |
| Gemma-4-31B-IT (frontera) | 53,20% | 53,20% | 99,20% | 99,20% | 491,3 |
| Qwen/Qwen3.5-4B (base) | 0,20% | 8,00% | 46,00% | 92,00% | 399,3 |

La mejora declarada frente al modelo base es de 0,20% a 100,00% en All-Pass@1 (+99,80 puntos). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en FP16 requiere aproximadamente 8-10 GB; en cuantización Q4_K_M (GGUF) se estima en torno a 3-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; una RTX 3060/4060 de 8 GB o superior es suficiente para la versión cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con la versión GGUF Q4_K_M; en FP16 se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para la versión GGUF; transformers con PEFT para el adaptador LoRA; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (tarea CI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGitLabCI-4B | 4B | no disponible | 100,00% | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0,20% | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 88,20% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 76,20% | no disponible | no disponible |

La comparativa se limita a la tarea específica de generación de pipelines GitLab CI evaluada por el autor; no hay datos de benchmarks generales que permitan comparar capacidades fuera de ese dominio.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para `.gitlab-ci.yml` y no se han documentado capacidades generales de conversación, código o razonamiento fuera de ese dominio.
- Datos de entrenamiento sintéticos: el corpus es 100% sintético, por lo que puede no cubrir patrones reales de pipelines complejos no representados en la generación sintética.
- Riesgo de alucinación en configuraciones fuera de distribución: la model card recomienda validar siempre con GitLab CI Lint antes de fusionar.
- Sesgo de evaluación: los benchmarks declarados (100% en todas las métricas) proceden del propio autor sobre su propio conjunto de test; no hay evaluación independiente.
- Idioma: solo inglés; no se garantiza calidad en otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- No se dispone de información sobre la longitud de contexto efectiva, lo que limita su uso en pipelines muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGitLabCI-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismGitLabCI-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
