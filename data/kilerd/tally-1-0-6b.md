# Kilerd/tally-1-0.6b

## Resumen

Tally-1 0.6B es un modelo de lenguaje especializado en contabilidad por partida doble, desarrollado por Kilerd y ajustado (fine-tuned) a partir de Qwen/Qwen3-0.6B. Su objetivo es convertir entradas heterogeneas (recibos OCR, extractos bancarios, SMS, correos o texto libre) en asientos contables estructurados compatibles con Zhang Accounting y Beancount, adaptandose dinamicamente a cualquier plan de cuentas (Chart of Accounts) mediante decodificacion restringida con GBNF o JSON Schema.

Su rasgo tecnico mas destacable es una poda de vocabulario trilingue (chino, japones e ingles) de 151.936 a 24.576 tokens, que el autor describe como sin perdida y que reduce el peso del modelo a 888 MB en BF16 y 272 MB en GGUF Q4_K_M. Con 465,6 millones de parametros, esta disenado para contabilidad personal y de pequenos negocios en dispositivo (movil y escritorio), sin conexion a red, y con salvaguardas explicitas contra alucinaciones (etiquetas centinela `__UNCERTAIN__` y `__PROPOSE_NEW__`).

El modelo es relevante porque demuestra que una tarea de dominio estrecho y con restricciones duras de formato puede resolverse con un modelo de menos de 1.000 millones de parametros que supera en su tarea especifica a modelos base mucho mayores en modo zero-shot, con licencia Apache 2.0 y datos de entrenamiento de licencia comercial permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 465.633.280 (segun metadatos del Hub; el autor lo denomina 0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF); el autor probo tambien IQ3_XS con degradacion severa |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (888 MB) y GGUF Q4_K_M (272 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only, y se ajusta para una tarea de generacion estructurada con un IR contable de 12 claves en GBNF/JSON Schema, operando con el modo de razonamiento desactivado (etiquetas think deshabilitadas). La innovacion principal es la poda de vocabulario: se reduce de 151.936 a 24.576 tokens preservando el cierre del arbol de merges BPE, los 256 bytes base, los 26 tokens especiales de Qwen3 y el formato exacto de la plantilla de chat. El autor reporta 0 discrepancias en 8.507 pruebas de ida y vuelta `decode(encode(x))` en ingles, chino y japones, con una ratio media de tokens de 1,0109x.

El entrenamiento se realizo exclusivamente con conjuntos de datos abiertos de licencia comercial permisiva: Overture Maps Places (CDLA-Permissive-2.0), DoDataThings (MIT), SROIE (MIT), Katanaml Invoices (MIT), CORD-v2 (CC-BY-4.0), prototipos CC0 y aumentacion sintetica con pesos abiertos. No se usaron datos personales de contabilidad ni conjuntos no comerciales u ODbL. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de asientos contables por partida doble en formato estructurado (IR de 12 claves) compatible con Zhang Accounting y Beancount.
- Adaptacion dinamica a planes de cuentas personalizados mediante decodificacion restringida con GBNF o JSON Schema en tiempo de ejecucion.
- Desglose en multiples asientos (multi-leg splits) y conversion de divisas con sintaxis `@` y `@@`.
- Fechas relativas implicitas y procesamiento de entradas sucias de OCR (recibos y capturas de pantalla).
- Canales de entrada multiples: texto libre, OCR de recibos, extractos bancarios, correos y SMS.
- Salvaguardas de rechazo explicito con centinelas `__UNCERTAIN__` y `__PROPOSE_NEW__` para casos fuera de distribucion.
- Capacidades multilingues en ingles, chino y japones.
- Generacion de texto general heredada de Qwen3-0.6B, aunque el ajuste esta orientado a la tarea contable.

## Casos de uso

- Contabilidad personal en movil: el modelo convierte fotos de recibos (via OCR previo) en asientos Beancount en el propio dispositivo, con 272 MB en Q4_K_M, sin enviar datos financieros a la nube.
- Gestion de gastos de pequenos negocios: procesa extractos bancarios y correos de facturas para generar asientos multi-leg con conversion de divisas, adaptandose al plan de cuentas del negocio en tiempo de ejecucion.
- Integracion con Zhang Accounting: genera entradas directamente consumibles por el ledger de Zhang, con validacion 5-Gate del 99,10% en Q4_K_M, lo que reduce la revision manual.
- Aplicaciones de finanzas personales offline: el modelo cabe en moviles y portatiles modestos, permitiendo clasificacion y registro de transacciones sin conexion en entornos con privacidad estricta.
- Automatizacion de gastos por SMS y correo: extrae transacciones de alertas bancarias y correos con un 78,53% de Top-1 en el canal Email/SMS, util para conciliacion preliminar.
- Deteccion de cuentas desconocidas: mediante el centinela `__PROPOSE_NEW__`, el modelo propone cuentas nuevas cuando el plan de cuentas no cubre una transaccion, con un F1 de rechazo OOT del 78,53% en Q4_K_M.
- Procesamiento de documentos OCR degradados: con un 86,25% de Top-1 en el test de OCR sucio (N=371), es adecuado para recibos con ruido termico, confusiones de caracteres y desorden de lineas.

## Benchmarks y rendimiento

Resultados en OpenLedger-Bench v1 (test ciego congelado, 0 leakage, N=2.000 transacciones y N=371 de estres OCR sucio):

| Variante | Formato / Disco | 5-Gate Valid | Balance Pass | Invalid Acct | Numeric Exact | Overall Top-1 | Seen CoA | Unseen CoA | OOT Refusal F1 | Multi-Leg Split F1 | Dirty OCR Top-1 (N=371) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Base Qwen3-1.7B (zero-shot) | BF16 | 33,25% | — | — | — | 3,35% | 3,57% | 2,83% | 0,00% | — | — |
| Base Qwen3-4B (zero-shot) | BF16 | 90,75% | — | — | — | 43,90% | 46,64% | 37,50% | 1,20% | 29,20% | — |
| Tally-1 0.6B v1.0.0 (Q4_K_M) | GGUF (272 MB) | 99,10% | 99,50% | 0,00% | 98,55% | 83,70% | 85,86% | 78,67% | 78,53% | 79,57% | 86,25% |
| Tally-1 0.6B v1.0.0 (BF16) | Safetensors (888 MB) | 99,40% | 99,65% | 0,00% | 98,75% | 84,80% | 86,57% | 80,67% | 77,31% | 79,81% | 88,68% |

Desglose por idioma y canal en Q4_K_M (272 MB):

| Dimension | Resultado |
|---|---|
| Chino (zh) | 88,91% |
| Japones (ja) | 83,59% |
| Ingles (en) | 79,12% |
| Texto libre | 92,52% |
| OCR de recibo limpio | 88,95% |
| OCR sucio (estres) | 86,25% |
| Email/SMS | 78,53% |
| Extracto bancario | 74,48% |

Nota de cuantizacion del autor: Q4_K_M es la cuantizacion minima recomendada para produccion; con 3 bits (IQ3_XS, 192 MB) la precision cae 8,8 puntos porcentuales en overall y 15,8 puntos en Unseen CoA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en BF16, unos 0,6-0,8 GB en Q4_K_M (pesos de 272 MB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; el modelo cabe en RTX 3060, RTX 4090, y tambien en GPUs integradas y dispositivos moviles.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y en CPU sin GPU.
- Opciones de despliegue: transformers (BF16), llama.cpp (GGUF Q4_K_M), vLLM (segun etiquetas del modelo), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles. El autor no detalla configuracion de Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tally-1 0.6B | 465,6 M | no disponible | Contabilidad estructurada (en/zh/ja) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-0.6B (base) | ~600 M (nominal) | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | ~1,7 B (nominal) | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | ~4 B (nominal) | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |

En la tarea especifica de OpenLedger-Bench v1, Tally-1 0.6B en Q4_K_M obtiene un 83,70% de Top-1 frente al 43,90% de Qwen3-4B zero-shot y el 3,35% de Qwen3-1.7B zero-shot, con un 99,10% de validez 5-Gate frente al 90,75% de Qwen3-4B. No se dispone de comparativas con otros modelos especializados en contabilidad.

## Limitaciones y advertencias

- El rendimiento es menor en ingles (79,12%) que en chino (88,91%) y japones (83,59%) en el desglose por idioma de Q4_K_M.
- El canal de extracto bancario es el mas debil (74,48% Top-1), por lo que conviene revision humana en ese flujo.
- Riesgo de alucinacion mitigado pero no eliminado: el modelo puede emitir centinelas `__UNCERTAIN__` o `__PROPOSE_NEW__` que la aplicacion debe gestionar explicitamente; ignorarlos degrada la fiabilidad.
- La cuantizacion por debajo de Q4_K_M (por ejemplo IQ3_XS) provoca una caida brusca de precision (-8,8 pp overall), por lo que no se recomienda en produccion.
- La poda de vocabulario a 24.576 tokens esta optimizada para en/zh/ja; el soporte de otros idiomas no esta garantizado y puede degradarse.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir la ventana de Qwen3-0.6B sin verificarla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta ajustado para contabilidad: no debe usarse como asesor fiscal ni para decisiones financieras sin validacion humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-25; conviene verificar la integridad y el estado del proyecto antes de adoptarlo en produccion.
- El autor recomienda fijar `revision="v1.0.0"` para builds reproducibles, ya que las actualizaciones v1.x se publican sobre `main`.

## Enlaces

- Hugging Face: https://huggingface.co/Kilerd/tally-1-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Zhang Accounting: https://github.com/zhang-accounting/zhang
- Generacion siguiente (referenciada en la model card): https://huggingface.co/Kilerd/tally-1-1.7b
- Beancount: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
