# nchapman/Qwen4-35B-A3B-Heretic-LoRA

## Resumen

Qwen4-35B-A3B-Heretic-LoRA es un adaptador LoRA de tipo "abliteration" (eliminación de comportamientos de rechazo) construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo desarrolla el usuario nchapman aplicando la herramienta Heretic v2.1, un método de abliteración proyectada que identifica las direcciones del espacio de activaciones asociadas a rechazos y las ortogonaliza.

El adaptador emplea un rango extremadamente bajo (r=1), lo que lo convierte en una intervención quirúrgica: modifica 66 proyecciones residuales del modelo (atención, atención lineal y proyecciones down de expertos enrutados y compartidos) sin reentrenar el modelo completo. El resultado declarado es una reducción de la tasa de rechazo del 99% al 4% en el conjunto de evaluación, con una divergencia KL de primer token de 0,1430 nats respecto al modelo base, lo que sugiere una degradación limitada de la distribución original.

El interés de esta ficha radica en que documenta una técnica de modificación de comportamiento (abliteration) aplicada a un modelo MoE grande, con artefactos de evaluación medibles (tasas de rechazo y KL) y un conjunto de checkpoints en frente de Pareto que permiten al usuario elegir el equilibrio entre supresión de rechazos y fidelidad al modelo original. El adaptador se distribuye tanto en formato PEFT/safetensors como en GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=1) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 14.609.408 (adaptador LoRA); modelo base 35B |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador); GGUF LoRA compatible con cuantizaciones del base (Q4_K_M en el ejemplo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts que combina atención estándar (self_attn) con atención lineal (linear_attn), e incluye expertos compartidos (shared_expert) además de expertos enrutados 3D (mlp.experts.down_proj). El método Heretic v2.1 realiza una abliteración proyectada de rango 1: extrae las direcciones principales (top-2 componentes principales) del espacio de activaciones a partir de un conjunto de extracción de 400 ejemplos de mlabonne/harmless_alpaca y mlabonne/harmful_behaviors, y las ortogonaliza en 66 proyecciones que escriben en el flujo residual.

No se aplica normalización de filas (row normalization: none), lo que el autor describe como "abliteración proyectada de rango 1 exacta". El adaptador se evalúa sobre 100 ejemplos de test, midiendo tasa de rechazo y divergencia KL de primer token respecto al modelo base. Se incluyen cuatro checkpoints en el frente de Pareto con distintos equilibrios entre supresión de rechazos y fidelidad: desde 2/100 rechazos con KL 0,3899 hasta 25/100 rechazos con KL 0,0854. El checkpoint por defecto (raíz) es el trial 16, con 4/100 rechazos y KL 0,1430. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre su composición de dataset, al no estar incluida en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no verificables de forma independiente con los datos disponibles).
- Supresión de comportamientos de rechazo: la tasa de rechazo medida baja del 99% al 4% en el checkpoint por defecto, y hasta el 2% en el checkpoint más agresivo del frente de Pareto.
- Ajuste fino del equilibrio rechazo/fidelidad mediante selección de checkpoint (subfolder en PEFT o GGUF en pareto/).
- Compatibilidad con tool calling y capacidades multimodales del modelo base: la model card usa AutoModelForImageTextToText, lo que sugiere soporte de entrada imagen-texto en el base, aunque no se detalla en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con llama.cpp (b12969+) mediante --lora y con transformers + peft (soporte de target_parameters 3D para mlp.experts.down_proj).

## Casos de uso

- Investigación sobre alineación y abliteration: permite estudiar empíricamente cómo la ortogonalización de direcciones de rechazo afecta a la distribución de salida, usando los receipts de KL y tasa de rechazo como métricas reproducibles.
- Evaluación de robustez de salvaguardas: útil para equipos de seguridad que quieran medir la facilidad con que un adaptador de rango 1 puede reducir rechazos en un MoE de 35B, y diseñar contramedidas.
- Generación creativa sin filtros excesivos: para aplicaciones de ficción, guiones o role-play donde los rechazos del modelo base interrumpen la generación, seleccionando el checkpoint de Pareto con el KL deseado.
- Despliegue local con llama.cpp: el GGUF del adaptador se carga sobre el base cuantizado Q4_K_M con -ngl 99, lo que permite ejecutar el modelo en hardware de consumo con la modificación de comportamiento aplicada.
- Experimentación con PEFT en producción: integración directa en pipelines de transformers para comparar checkpoints del frente de Pareto sin recargar el modelo base completo.
- Estudio de compromiso fidelidad/seguridad: los cuatro checkpoints permiten trazar una curva de Pareto y elegir el punto adecuado según la tolerancia a la divergencia respecto al base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rechazos base (test[:100]) | 99/100 (99,0%) |
| Rechazos adaptador por defecto | 4/100 (4,0%) |
| KL primer token (harmless_alpaca test[:100]) | 0,1430 nats |
| Pareto trial 14 | 2/100 rechazos, KL 0,3899 |
| Pareto trial 20 | 3/100 rechazos, KL 0,3115 |
| Pareto trial 16 (default) | 4/100 rechazos, KL 0,1430 |
| Pareto trial 18 | 25/100 rechazos, KL 0,0854 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,3 GB en el repositorio; el coste real lo determina el modelo base Qwen4-35B-A3B.
- Para el base en BF16 se requiere hardware de gama alta (varias GPU o una GPU con suficiente memoria para 35B en BF16; estimación no disponible en la información proporcionada).
- El ejemplo de llama.cpp usa el base cuantizado Q4_K_M con -ngl 99, lo que reduce los requisitos y permite despliegue en GPU de consumo con suficiente VRAM para un 35B en Q4 (estimación orientativa, no confirmada en la información disponible).
- Opciones de despliegue: llama.cpp (llama-server con --lora, b12969+) y transformers + peft.
- No se dispone de datos de latencia ni throughput en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-LoRA | 35B (3B activos) + LoRA 14,6M | no disponible | Abliteration r=1 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Ninguna | no disponible | Hugging Face |
| Otros adaptadores Heretic sobre modelos Qwen | variable | no disponible | Abliteration | variable | Hugging Face |

No se dispone de información sobre adaptadores de abliteration comparables sobre el mismo modelo base ni de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma deliberada: el modelo puede generar contenido dañino, sesgado o inapropiado que el base rechazaría. No es apto para aplicaciones orientadas al usuario sin salvaguardas externas.
- La divergencia KL de 0,1430 nats en el checkpoint por defecto implica una alteración medible de la distribución de salida; los checkpoints más agresivos (KL 0,3899) degradan más la fidelidad al base.
- El adaptador modifica 66 proyecciones, incluidas las de expertos enrutados 3D; la compatibilidad con versiones de llama.cpp anteriores a b12969 no está garantizada.
- No hay información sobre sesgos específicos, idiomas soportados ni rendimiento en tareas de razonamiento/código tras la abliteration.
- Riesgo de alucinación y de degradación de capacidades no cuantificado en la información disponible.
- La licencia apache-2.0 del adaptador no exime de las posibles restricciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los receipts declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/Qwen4-35B-A3B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Dataset de extracción/evaluación harmless: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset de comportamientos dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- GGUF del modelo base para llama.cpp: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
