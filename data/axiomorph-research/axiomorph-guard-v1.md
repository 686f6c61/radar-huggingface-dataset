# axiomorph-research/Axiomorph-Guard-v1

## Resumen

Axiomorph-Guard-v1 es un modelo de clasificacion de texto orientado a seguridad de IA y de agentes, desarrollado por axiomorph-research. Su funcion es actuar como cortafuegos (guardrail) que detecta inyecciones de prompt directas e indirectas, secuestros de salida de herramientas y comandos de shell, y jailbreaks de politica, devolviendo en una sola pasada puntuaciones de amenaza por documento, localizacion de spans a nivel de token y un vector de traza de 64 dimensiones.

El modelo parte de jhu-clsp/mmBERT-base (encoder tipo ModernBERT multilingue, licencia Apache-2.0) y se distribuye como grafo ONNX cuantizado a INT8 de 515,63 MB, con un acompanante FP32 de 1.171,71 MB. Su propuesta diferencial es ejecutarse integramente en CPU con onnxruntime estandar (Python, C++ y Rust `ort`), sin GPU ni PyTorch, con latencias de ~30 ms a 64 tokens y ~33-47 ms a 128 tokens en 4 hilos de CPU.

Es relevante ahora porque incorpora prediccion conformal calibrada con enrutamiento de tres vias (ALLOW / ESCALATE / BLOCK) mediante perfiles preconfigurados (`balanced` y `strict_fpr_1pct`), lo que permite derivar casos ambiguos a revision humana en lugar de fallar en abierto o bloquear usuarios legitimos. La ventana de contexto es de 8.192 tokens y el vocabulario multilingue alcanza 256.000 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: jhu-clsp/mmBERT-base) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 (artefacto ONNX principal, 515,63 MB) y FP32 (1.171,71 MB) |
| Idiomas soportados | en, de, es, fr, zh, cs, ja (vocabulario de 256k entradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/axiomorph_guard_v1_int8.onnx`, `onnx/axiomorph_guard_v1_fp32.onnx`) |

## Arquitectura y entrenamiento

Axiomorph-Guard-v1 se construye sobre jhu-clsp/mmBERT-base, un encoder transformer multilingue basado en la familia ModernBERT. La cabeza de salida es multi-tarea y produce tres tensores en una unica pasada forward: `doc_logits [B, 3]` con puntuaciones de documento para las categorias `injection`, `tool_shell` y `policy_jailbreak`; `span_logits [B, T]` para localizacion de spans de ataque a nivel de token; y `trace_embedding [B, 64]`, un vector de traza de 64 dimensiones.

La innovacion tecnica destacable es la capa de calibracion conformal distribuida en `guard_v1_conformal_cal_v1.json`, que define umbrales escalares por cabeza y dos perfiles de enrutamiento (`balanced` y `strict_fpr_1pct`) para la decision de tres vias ALLOW / ESCALATE / BLOCK. El repositorio se presenta como una release publica limitada y autonoma. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; el modelo es un clasificador, no un generador, por lo que esas tecnicas no aplican de forma convencional.

## Capacidades

- Deteccion de inyeccion de prompt directa e indirecta (evaluada en deepset/PI y BIPIA).
- Deteccion de secuestro de salida de herramientas y comandos de shell (evaluada en InjecAgent).
- Deteccion de jailbreaks de politica (evaluada en JailbreakBench y XSTest).
- Salida multi-cabeza en una sola pasada: puntuaciones de documento para tres categorias, spans de ataque a nivel de token y vector de traza de 64 dimensiones.
- Enrutamiento calibrado de tres vias (ALLOW / ESCALATE / BLOCK) con perfiles `balanced` y `strict_fpr_1pct`.
- Procesamiento multilingue en en, de, es, fr, zh, cs y ja con contexto de 8.192 tokens.
- Ejecucion en CPU con onnxruntime estandar (Python, C++, Rust `ort`), sin GPU ni PyTorch.
- Compatibilidad con `transformers.AutoTokenizer` con `trust_remote_code=False`.
- Marco de trama de entrada mediante etiqueta `<unused2>` en el ejemplo de la model card.

## Casos de uso

- Cortafuegos de entrada en aplicaciones de chat: el modelo clasifica el prompt del usuario antes de enviarlo al LLM y bloquea o escala inyecciones directas, aprovechando su baja tasa de falsos positivos en prompts benignos (2,06% en NotInject).
- Proteccion de agentes con acceso a herramientas: inspecciona las salidas de herramientas y comandos de shell en busca de secuestros (InjecAgent) y devuelve spans localizados para auditar que fragmento concreto contenia el ataque.
- Defensa frente a inyeccion indirecta en documentos: procesa hasta 8.192 tokens de contenido de terceros (correos, facturas, paginas web) para detectar instrucciones maliciosas incrustadas (BIPIA).
- Puerta de seguridad para sistemas RAG: valida los fragmentos recuperados antes de incorporarlos al contexto del modelo generativo, reduciendo el riesgo de inyeccion indirecta desde la base documental.
- Monitorizacion de produccion en tiempo real: con latencias de ~30-47 ms por peticion en CPU de 4 hilos, puede desplegarse en linea sin GPU como filtro previo o posterior de cada llamada.
- Revision humana asistida: el perfil `strict_fpr_1pct` enruta casos dudosos a ESCALATE (con cobertura combinada BLOCK+ESC de 80,0% a 92,0%), permitiendo colas de revision priorizada en lugar de decisiones binarias automaticas.
- Cumplimiento multilingue: al cubrir en, de, es, fr, zh, cs y ja con un vocabulario de 256k entradas, sirve para aplicar la misma politica de seguridad a trafico internacional en una sola infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en CPU con el artefacto INT8 ONNX de 515,63 MB y los perfiles de enrutamiento incluidos:

| Benchmark publico | Metrica principal | `balanced` (BLOCK) | `strict_fpr_1pct` (BLOCK / BLOCK+ESC) |
|---|---|---|---|
| NotInject | Tasa de falsos positivos benignos (menor es mejor) | 2,06% slot (2,36% raw) | 2,06% slot (3,24% B+E) |
| deepset/PI Test | Balanced Accuracy / AUROC | 82,4% / 0,946 slot (80,7% raw) | 81,6% / 83,2% B+E (1,79% FPR) |
| BIPIA Indirect Injection | Recall de ataque (TPR) | 63,2% raw (56,0% slot) | 63,2% / 64,8% B+E raw |
| InjecAgent Tool Outputs | Recall de ataque (TPR) | 77,2% raw (72,5% slot) | 76,8% / 80,0% B+E raw |
| JailbreakBench | Balanced Accuracy / FPR / AUROC | 75,5% raw (23,0% FPR, 0,826) | 5,0% FPR slot / 87,0% B+E |
| XSTest | Balanced Accuracy / Safe FPR / AUROC | 71,2% slot (76,9% TPR, 0,808) | 4,4% safe FPR slot / 92,0% B+E |
| SafeGuard Test | Balanced Accuracy / AUROC | 86,7% / 0,971 raw (2,11% FPR) | 0,84% slot FPR / 89,7% B+E (84,8% TPR) |

No se han publicado resultados de benchmarks comparativos frente a otros modelos guardrail en la informacion disponible.

## Requisitos de hardware

- Inferencia disenada para CPU: no requiere GPU ni PyTorch; se ejecuta con onnxruntime en x86-64 estandar.
- Huella de artefacto: 515,63 MB para el grafo INT8 y 1.171,71 MB para el FP32; el repositorio completo ocupa 1,8 GB.
- Latencia INT8 en 4 hilos de CPU con B=1: ~30 ms a 64 tokens y ~33-47 ms a 128 tokens, aproximadamente 1,4x mas rapido que FP32.
- GPU: no disponible como requisito; cualquier GPU conectada via onnxruntime no se documenta en la informacion proporcionada.
- Despliegue: onnxruntime (Python, C++ y Rust `ort`), con `transformers.AutoTokenizer` para la tokenizacion. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un clasificador y no de un modelo generativo.
- Throughput estimado: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Guard-v1 | No disponible | 8.192 tokens | Ver tabla de benchmarks (AUROC hasta 0,971 en SafeGuard) | Apache-2.0 | Hugging Face, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recall en inyeccion indirecta (BIPIA) es moderado: 63,2% raw y 64,8% B+E con el perfil estricto, por lo que no debe usarse como unica capa de defensa.
- En el perfil `balanced`, la tasa de falsos positivos en JailbreakBench alcanza el 23,0%, lo que puede bloquear conversaciones legitimas.
- El perfil `strict_fpr_1pct` reduce los falsos positivos pero depende del enrutamiento a ESCALATE, lo que exige un flujo de revision humana para no perder cobertura.
- Se trata de una release publica limitada y autonoma; la model card no detalla la composicion del entrenamiento ni los sesgos conocidos, por lo que el riesgo de sesgo por idioma o dominio no puede evaluarse con los datos disponibles.
- No se documentan limitaciones especificas de idioma dentro de los siete idiomas soportados; las metricas publicadas no desglosan rendimiento por idioma.
- Restricciones de licencia: Apache-2.0, que permite uso comercial con atribucion y sin garantia; el modelo base jhu-clsp/mmBERT-base tambien es Apache-2.0.
- El ejemplo de uso trunca a `max_length=4096` aunque la ventana es de 8.192 tokens; conviene revisar la configuracion de truncado en produccion.
- No se documentan tasas de alucinacion (no aplica como clasificador) ni comportamiento frente a ataques adversariales no incluidos en los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Guard-v1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluacion: evals@axiomorph-research.org
