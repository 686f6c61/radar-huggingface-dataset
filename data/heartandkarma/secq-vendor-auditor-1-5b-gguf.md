# heartandkarma/secq-vendor-auditor-1.5b-GGUF

## Resumen

`secq-vendor-auditor-1.5b-GGUF` es un modelo de 1.5B parámetros especializado en auditar cuestionarios de seguridad de proveedores (vendor security questionnaires). Desarrollado por el usuario de Hugging Face `heartandkarma`, parte del modelo base `Qwen/Qwen2.5-1.5B-Instruct` (Apache-2.0) y se ha ajustado con LoRA durante 3 épocas sobre 1.102 filas sintéticas sin fuga de datos, para después fusionarse a bf16 y cuantizarse con `llama.cpp` (build `b13171`).

El modelo recibe un ítem de cuestionario compuesto por la pregunta de control del cliente, la afirmación escrita del proveedor y un extracto de la evidencia aportada, y devuelve un objeto JSON estricto con un veredicto de cinco clases (`PASS`, `PARTIAL`, `FAIL`, `CONTRADICTION`, `INSUFFICIENT_EVIDENCE`) más una lista de peticiones de seguimiento para cerrar la brecha. Cubre estilos de cuestionario SOC 2 Type II, ISO 27001:2022 Annex A, CSA CAIQ v4 y SIG Lite.

Su relevancia radica en atacar un fallo concreto de producción: el falso `PASS`, que permite que proveedores no verificados superen el proceso de compras. Según el autor, el modelo base tiene una tasa de falso `PASS` del 26,2 % en el conjunto de evaluación, mientras que el ajuste la reduce al 1,2 %. El modelo está pensado para ejecutarse en CPU mediante `llama.cpp` u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA fusionado a bf16 y cuantizado a GGUF |
| Parametros totales | 1.5B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones de `llama.cpp`; el repo ocupa 2,6 GB, lo que sugiere múltiples variantes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp` y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (LoRA) del transformer decoder-only `Qwen/Qwen2.5-1.5B-Instruct`. El entrenamiento se realizó durante 3 épocas sobre 1.102 filas sintéticas sin fuga de datos, con 207 pasos y una duración de 355,9 segundos en una única NVIDIA A100-SXM4-40GB, alcanzando una pérdida final de 0,8683. Tras el ajuste, los pesos LoRA se fusionaron a bf16 y se cuantizaron con `llama.cpp` en su build `b13171` para generar los archivos GGUF publicados.

La innovación técnica principal no está en la arquitectura, sino en el contrato de entrada/salida y en el conjunto de datos de evaluación. El prompt de sistema exige una salida de un único objeto JSON estricto con las claves `verdict` (cadena) y `followups` (lista de cadenas). La evaluación se realiza con el grader oficial `eval_rfp.py` de SecQBench sobre 200 filas retenidas, balanceadas a 40 filas por veredicto, procedentes del dataset público `heartandkarma/soc2-caiq-rfp-eval-200-sample`, lo que hace reproducibles los números declarados.

## Capacidades

- Clasificación de evidencia de seguridad en cinco clases de veredicto: `PASS`, `PARTIAL`, `FAIL`, `CONTRADICTION` e `INSUFFICIENT_EVIDENCE`.
- Generación de un plan de seguimiento: lista de peticiones concretas que el auditor debe enviar al proveedor para cerrar la brecha detectada.
- Salida en JSON estricto conforme a un esquema de dos claves (`verdict` y `followups`), con una tasa declarada del 100 % de JSON válido con veredicto válido.
- Cobertura de cuatro estilos de cuestionario: SOC 2 Type II, ISO 27001:2022 Annex A, CSA CAIQ v4 y SIG Lite.
- Detección de contradicciones entre la afirmación del proveedor y su propia evidencia (recall del 65,0 % en la clase `CONTRADICTION`).
- Aplicación estricta de la política de seguimiento: lista vacía en `PASS`, lista no vacía en el resto (98,5 % de coincidencia exacta).
- Ejecución en CPU mediante `llama.cpp` u Ollama, sin necesidad de GPU.
- No dispone de capacidades de visión, audio, tool calling ni razonamiento multi-paso fuera del contrato JSON definido.

## Casos de uso

- Auditoría automatizada de cuestionarios de proveedores en compras: el modelo procesa cada ítem del cuestionario (pregunta de control, afirmación del proveedor y extracto de evidencia) y emite un veredicto JSON consumible por un pipeline de aprobación, reduciendo la tasa de falsos `PASS` respecto al modelo base (1,2 % frente a 26,2 %).
- Triaje previo de evidencia en revisiones SOC 2 Type II: el auditor humano recibe primero los veredictos `FAIL`, `CONTRADICTION` e `INSUFFICIENT_EVIDENCE` con sus peticiones de seguimiento ya redactadas, y concentra su tiempo en los casos dudosos.
- Generación automática de peticiones de seguimiento al proveedor: la lista `followups` del JSON puede enviarse directamente como correo o ticket al proveedor para solicitar configuración en producción, fechas de auditoría o informes vigentes.
- Integración en flujos de evaluación de terceros para ISO 27001:2022 Annex A y CSA CAIQ v4: el modelo se despliega en CPU dentro de una red interna para procesar cuestionarios confidenciales sin enviar datos a APIs externas.
- Control de calidad de respuestas de proveedores en un portal de procurement: el modelo actúa como filtro de primera línea que marca automáticamente las respuestas con evidencia caducada, informes Type I presentados como Type II o planes de recuperación solo documentados.
- Servicio de auditoría con coste por petición: el autor ofrece APIs de pago por petición en `x402.amberprotocol.org`, donde este modelo puede servir como motor de clasificación de bajo coste en CPU.
- Evaluación comparativa de proveedores: al producir salidas JSON estructuradas y deterministas, los resultados pueden agregarse por proveedor para construir un ranking de riesgo de terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto retenido SecQBench de 200 filas, balanceado a 40 filas por veredicto, evaluado con el grader oficial `eval_rfp.py`:

| Metrica | Base (Qwen2.5-1.5B-Instruct) | secq-vendor-auditor-1.5b |
|---|---|---|
| Exact verdict accuracy | 32,0 % | 86,5 % |
| Macro-F1 (5 clases) | 0,1892 | 0,8627 |
| Weighted-F1 | 0,1892 | 0,8627 |
| Non-PASS trap catch rate | 60,6 % | 99,4 % |
| False-PASS rate | 26,2 % | 1,2 % |
| CONTRADICTION catch rate | 0,0 % | 65,0 % |
| Follow-up count exact match | 16,0 % | 98,5 % |
| Follow-up policy (vacío en PASS, no vacío en resto) | 71,0 % | 98,5 % |
| Strict JSON con veredicto válido | 95,5 % | 100,0 % |

Recall por clase en las mismas 200 filas:

| Veredicto | Recall base | Recall 3 épocas | F1 3 épocas |
|---|---|---|---|
| `PASS` | 90,0 % | 95,0 % | 0,9620 |
| `PARTIAL` | 0,0 % | 95,0 % | 0,8736 |
| `FAIL` | 70,0 % | 77,5 % | 0,7848 |
| `CONTRADICTION` | 0,0 % | 65,0 % | 0,6933 |
| `INSUFFICIENT_EVIDENCE` | 0,0 % | 100,0 % | 1,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está pensado para ejecutarse en CPU con `llama.cpp` u Ollama. Un modelo de 1.5B en GGUF suele requerir del orden de 1 a 2 GB de memoria según la cuantización, pero el autor no publica cifras por variante.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB, pero no se indican requisitos de GPU para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2-4 GB de VRAM libres para cuantizaciones de 4 bits, aunque no se confirma en la información disponible.
- Opciones de despliegue: `llama.cpp` (build `b13171` o posterior), Ollama, y cualquier runtime compatible con GGUF. El autor también ofrece APIs de pago por petición en `x402.amberprotocol.org`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros ni de una comparativa publicada frente a otros auditores especializados. La única comparación documentada es contra el modelo base del que deriva:

| Modelo | Parametros | Contexto | Exact verdict accuracy (SecQBench 200) | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | 32,0 % | 0,1892 | Apache 2.0 | Hugging Face |
| heartandkarma/secq-vendor-auditor-1.5b-GGUF | 1.5B | No disponible | 86,5 % | 0,8627 | Apache 2.0 | Hugging Face (GGUF) |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (auditoría de cuestionarios de seguridad de proveedores).

## Limitaciones y advertencias

- La clase `CONTRADICTION` es la más débil: recall del 65,0 %, con la mayoría de errores clasificados como `FAIL`. Distinguir "la evidencia contradice la afirmación" de "el control no funciona" sigue siendo la frontera más difícil de la taxonomía.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- El modelo solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- La longitud de contexto no está documentada; el contrato de entrada asume extractos de evidencia acotados y no se garantiza el comportamiento con entradas muy largas.
- Riesgo de alucinación en la generación de `followups`: las peticiones de seguimiento son texto libre y deben revisarse antes de enviarse a un proveedor.
- El modelo está especializado exclusivamente en el contrato JSON de auditoría; fuera de ese dominio su comportamiento no está evaluado y probablemente degrade hacia el del modelo base.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor comercializa por separado los corpus etiquetados, los graders deterministas y las puertas de CI (All-13 Enterprise Eval Mega-Bundle), por lo que la reproducibilidad completa de la evaluación depende de adquirir ese paquete.
- El conjunto de entrenamiento es sintético (1.102 filas), lo que puede introducir sesgos de distribución respecto a cuestionarios reales de proveedores.
- El recuento de parámetros figura como no verificado en la información de Hugging Face; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/secq-vendor-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/soc2-caiq-rfp-eval-200-sample
- Arena de benchmarks GGUF: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Tienda (bundle de evaluación): https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
