# 20Manas/qwen2.5-coder-1.5b-lora-contrast-v2

## Resumen

`qwen2.5-coder-1.5b-lora-contrast-v2` es un adaptador LoRA de investigación desarrollado por el usuario 20Manas sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. Su propósito es la generación de consultas SQL a partir de lenguaje natural (text-to-SQL) restringida a un esquema de monitorización de infraestructura concreto, compuesto por las tablas `Servers`, `Health_Checks`, `Incidents` y `Resource_Metrics`. No se trata de un modelo generalista de SQL sobre almacenes de datos arbitrarios, sino de una sonda de dominio con métricas acotadas y honestas.

El adaptador emplea LoRA con rango 8, alpha 16 y módulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`. El modelo base Qwen2.5-Coder-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parámetros, orientado a código, con una ventana de contexto de 32.768 tokens (dato del modelo base, no especificado en la model card del adaptador). El adaptador en sí no añade parámetros al modelo base más allá de los de la capa LoRA, y se distribuye en formato safetensors compatible con la librería PEFT.

La relevancia de esta ficha radica en su enfoque metodológico: el autor documenta explícitamente que el adaptador por sí solo no alcanza resultados perfectos y que las métricas de ejecución (execution accuracy) de 1.0 solo se obtienen al combinarlo con reglas deterministas post-generación, recuperación híbrida, few-shot (k=3), valores de muestra y comprobaciones de intención. Es, por tanto, un ejemplo de adaptación de dominio con atribución rigurosa de mejoras, útil para investigadores que evalúan técnicas de text-to-SQL en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA con r=8, alpha=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en la model card del adaptador; el modelo base Qwen2.5-Coder-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización GGUF/AWQ según el ecosistema Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base y adaptador; mantener atribución al redistribuir) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT con LoRA de rango 8 y alpha 16 aplicado a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base Qwen2.5-Coder-1.5B-Instruct. No se especifica en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El nombre "contrast-v2" sugiere una segunda iteración con ejemplos contrastivos, pero este extremo no se documenta explícitamente.

La innovación técnica destacable no reside en la arquitectura del adaptador, sino en el pipeline de servicio que lo acompaña: el autor indica que el adaptador se sirve junto con reglas deterministas post-generación, recuperación híbrida, few-shot con k=3, valores de muestra del esquema e inspecciones de intención. La model card atribuye explícitamente a las reglas la corrección de patrones de fallo conocidos: fechas, proyecciones de `Resolved`, listas y conteos, anti-joins con cero incidentes abiertos y consultas de top CPU/disco por host único. El autor advierte que no debe citarse la puntuación del adaptador sin la ruta de reglas deterministas.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural sobre un esquema de monitorización de infraestructura predefinido (`Servers`, `Health_Checks`, `Incidents`, `Resource_Metrics`).
- Razonamiento de dominio limitado a operaciones típicas de observabilidad: conteos, listados, filtros por fecha, anti-joins y agregaciones por host.
- Soporte de tool calling / function calling: no documentado en la model card del adaptador; heredado potencialmente del modelo base, pero no verificado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el pipeline descrito es de un solo paso con reglas externas.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio. El adaptador está orientado exclusivamente a text-to-SQL de dominio.

## Casos de uso

- Monitorización de infraestructura en entornos de demo: el adaptador traduce preguntas como "¿qué servidores tienen incidentes abiertos?" a SQL sobre el esquema de cuatro tablas, adecuado para prototipos de paneles operativos.
- Investigación en text-to-SQL de dominio: sirve como sonda reproducible para medir la contribución de LoRA frente a reglas deterministas, con métricas de exact match y execution accuracy documentadas.
- Despliegue en CPU: al partir de un modelo de 1.500 millones de parámetros, puede ejecutarse en entornos sin GPU, lo que facilita experimentos de bajo coste y demos locales.
- Generación de consultas de auditoría read-only: el pipeline companion valida y rechaza escrituras, por lo que puede integrarse en herramientas de consulta segura sobre bases de datos de monitorización.
- Educación y formación: útil para ilustrar las limitaciones de los adaptadores LoRA pequeños en dominios acotados y la necesidad de post-procesado determinista.
- Evaluación comparativa de pipelines: permite aislar el efecto de few-shot, recuperación híbrida y reglas v2 sobre un mismo adaptador, gracias a las métricas desglosadas que publica el autor.
- Pruebas de transferencia cross-schema: el autor reporta resultados en un subconjunto de Spider (120 preguntas) como sanity check, útil para investigar la generalización de adaptadores de dominio.

## Benchmarks y rendimiento

| Conjunto | Exact match | Execution accuracy | Notas |
|---|---|---|---|
| 4 tests originales | 0,75 | 1,0 | desarrollo |
| 18 held-out (dev) | 0,56 | 1,0 | las reglas contribuyen; ajustado contra este conjunto |
| Multi-DB bloqueado + few-shot + reglas v2 | 0,625 | 1,0 | afirmación honesta de dominio |
| Mismo conjunto bloqueado, few-shot, pre-reglas v2 | 0,54 | 0,917 | atribución del efecto de las reglas |
| Ops bloqueado (`infrastructure_ops_v2`) + regla top-disk | 0,5 | 1,0 | sonda pequeña en dominio (n=8) |
| Subconjunto Spider 120 | ~0,05–0,14 | ~0,58–0,60 | sanity check de transferencia |

El autor advierte explícitamente: "No afirmar que LoRA solo alcanza 1.0". El fine-tuning ayuda, pero las reglas cierran las formas de fallo conocidas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5–2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade una sobrecarga mínima (r=8 sobre cuatro proyecciones).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660 Super) es suficiente para FP16; para mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas, e incluso en CPU.
- Opciones de despliegue: transformers + PEFT (ejemplo documentado en la model card), llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, vLLM o TGI si se fusionan los pesos LoRA en el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor menciona "CPU-friendly setups" como objetivo de investigación, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen2.5-coder-1.5b-lora-contrast-v2 | 1,5 B (base) + LoRA r=8 | 32.768 (base) | Apache-2.0 | Text-to-SQL de dominio (monitorización) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32.768 | Apache-2.0 | Código generalista, sin adaptación de dominio |
| Qwen2.5-Coder-7B-Instruct | 7 B | 32.768 | Apache-2.0 | Código generalista, mayor capacidad |
| Adaptadores text-to-SQL públicos (p. ej. sobre CodeLlama o StarCoder) | variable | variable | variable | Text-to-SQL generalista o de dominio |

No se dispone de datos de rendimiento comparables directamente en la información proporcionada. La comparativa se limita a parámetros, contexto, licencia y enfoque.

## Limitaciones y advertencias

- El adaptador no es un modelo generalista de SQL: está diseñado para el esquema concreto `Servers`, `Health_Checks`, `Incidents` y `Resource_Metrics`. No debe usarse sobre almacenes de datos arbitrarios ni esquemas desconocidos.
- Las métricas de execution accuracy de 1.0 solo se alcanzan con el pipeline completo (reglas deterministas, recuperación híbrida, few-shot, valores de muestra e inspecciones de intención). Citar la puntuación del adaptador sin la ruta de reglas es incorrecto según el propio autor.
- El rendimiento en Spider (subconjunto de 120 preguntas) es bajo: exact match de ~0,05–0,14 y execution accuracy de ~0,58–0,60, lo que evidencia una transferencia limitada a otros esquemas.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo pequeño de dominio, la generación de SQL inválido o semánticamente incorrecto es plausible fuera del esquema previsto.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de idioma: no se especifican los idiomas soportados; la model card está en inglés y no se confirma soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe mantenerse la atribución al modelo base (Alibaba Cloud / Qwen) y al adaptador al redistribuir.
- El repositorio companion con el pipeline completo (recuperación, reglas, validación, ejecución read-only) puede permanecer privado en GitHub, lo que limita la reproducibilidad completa.
- El adaptador tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/20Manas/qwen2.5-coder-1.5b-lora-contrast-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio companion del pipeline: no disponible públicamente (el autor indica que GitHub puede permanecer privado)
- Paper, blog o demo: no disponibles en la información proporcionada
